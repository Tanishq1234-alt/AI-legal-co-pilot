"""
eval_end_to_end.py — Module 6: End-to-End System Evaluation

Evaluates the full pipeline on all 74 test contracts — without invoking Groq.

Measures:
    - Processing Success Rate
    - Retrieval Success Rate (ChromaDB)
    - Graph Query Success Rate (Neo4j)
    - Average Latency
    - Component-wise Latency Breakdown
"""

import os
import sys
import json
import time
import logging

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    detect_relevant_categories, connect_chromadb, connect_neo4j,
    save_results, get_results_dir
)

logger = logging.getLogger("eval_end_to_end")


def run_end_to_end_evaluation(output_dir: str = None) -> dict:
    """
    Run end-to-end pipeline evaluation on all 74 test contracts.

    For each contract:
        1. Load metadata → check for parse errors
        2. Load raw text → segment it
        3. For each clause, run ChromaDB and Neo4j queries
        4. Record success/failure and latencies per component
    """
    logger.info("=" * 60)
    logger.info("MODULE 6: End-to-End System Evaluation")
    logger.info("=" * 60)

    _, legal_clauses, playbook_positions = connect_chromadb()
    neo4j_driver = connect_neo4j()

    test_data = load_all_test_metadata()

    # Counters
    processing_success = 0
    processing_fail = 0
    retrieval_success = 0
    retrieval_fail = 0
    graph_success = 0
    graph_fail = 0
    total_contracts = len(test_data)

    # Latency accumulators
    metadata_latencies = []
    segmentation_latencies = []
    chroma_clause_latencies = []
    chroma_playbook_latencies = []
    neo4j_latencies = []
    total_latencies = []

    per_contract_results = []

    try:
        with neo4j_driver.session() as neo4j_session:
            for contract_id, metadata in test_data:
                contract_start = time.time()
                contract_ok = True

                # ── Step 1: Metadata parsing ──────────────────────
                t0 = time.time()
                try:
                    clause_mapping = metadata.get("clause_mapping", [])
                    basic_info = metadata.get("basic_info", {})
                    _ = basic_info.get("party_a", "")
                    t_metadata = time.time() - t0
                    metadata_latencies.append(t_metadata)
                except Exception as e:
                    logger.error(f"Metadata parse failed for {contract_id}: {e}")
                    processing_fail += 1
                    continue

                # ── Step 2: Text loading & segmentation ───────────
                t0 = time.time()
                raw_text = load_contract_text(contract_id)
                segments = segment_contract_text(raw_text)
                t_segment = time.time() - t0
                segmentation_latencies.append(t_segment)

                if not clause_mapping:
                    processing_fail += 1
                    continue

                processing_success += 1

                # ── Step 3: Per-clause retrieval & graph queries ──
                clause_retrieval_ok = True
                clause_graph_ok = True

                for clause in clause_mapping:
                    query_text = clause.get("analysis_summary", "")
                    if not query_text:
                        query_text = f"{clause.get('clause_type', '')} clause"

                    # ChromaDB: legal_clauses query
                    t0 = time.time()
                    try:
                        cr = legal_clauses.query(
                            query_texts=[query_text],
                            n_results=min(5, legal_clauses.count()),
                            include=["metadatas"]
                        )
                        t_chroma = time.time() - t0
                        chroma_clause_latencies.append(t_chroma)

                        if not cr["metadatas"] or not cr["metadatas"][0]:
                            clause_retrieval_ok = False
                    except Exception:
                        chroma_clause_latencies.append(time.time() - t0)
                        clause_retrieval_ok = False

                    # ChromaDB: playbook_positions query
                    t0 = time.time()
                    try:
                        pb_count = playbook_positions.count()
                        if pb_count > 0:
                            pr = playbook_positions.query(
                                query_texts=[query_text],
                                n_results=min(3, pb_count),
                                include=["metadatas"]
                            )
                        t_pb = time.time() - t0
                        chroma_playbook_latencies.append(t_pb)
                    except Exception:
                        chroma_playbook_latencies.append(time.time() - t0)

                    # Neo4j: red flag query
                    t0 = time.time()
                    try:
                        categories = detect_relevant_categories(query_text)
                        if categories:
                            result = neo4j_session.run(
                                "MATCH (c:ClauseCategory)-[:HAS_RISK]->(r:RedFlag) "
                                "WHERE c.name IN $categories "
                                "RETURN r.id AS id, r.severity AS sev "
                                "ORDER BY r.severity DESC LIMIT 5",
                                categories=categories
                            )
                            records = list(result)
                            if not records:
                                clause_graph_ok = False
                        t_neo4j = time.time() - t0
                        neo4j_latencies.append(t_neo4j)
                    except Exception:
                        neo4j_latencies.append(time.time() - t0)
                        clause_graph_ok = False

                if clause_retrieval_ok:
                    retrieval_success += 1
                else:
                    retrieval_fail += 1

                if clause_graph_ok:
                    graph_success += 1
                else:
                    graph_fail += 1

                t_total = time.time() - contract_start
                total_latencies.append(t_total)

                per_contract_results.append({
                    "contract_id": contract_id,
                    "processing_ok": True,
                    "retrieval_ok": clause_retrieval_ok,
                    "graph_ok": clause_graph_ok,
                    "num_clauses": len(clause_mapping),
                    "total_latency_s": round(t_total, 4),
                })
    finally:
        neo4j_driver.close()

    # Compute rates
    proc_rate = processing_success / max(total_contracts, 1)
    retr_rate = retrieval_success / max(processing_success, 1)
    graph_rate = graph_success / max(processing_success, 1)

    results = {
        "processing_success_rate": round(proc_rate, 4),
        "retrieval_success_rate": round(retr_rate, 4),
        "graph_query_success_rate": round(graph_rate, 4),
        "processing_success": processing_success,
        "processing_fail": processing_fail,
        "retrieval_success": retrieval_success,
        "retrieval_fail": retrieval_fail,
        "graph_success": graph_success,
        "graph_fail": graph_fail,
        "total_contracts": total_contracts,
        "latency": {
            "avg_total_s": round(float(np.mean(total_latencies)), 4) if total_latencies else 0,
            "std_total_s": round(float(np.std(total_latencies)), 4) if total_latencies else 0,
            "avg_metadata_s": round(float(np.mean(metadata_latencies)), 6) if metadata_latencies else 0,
            "avg_segmentation_s": round(float(np.mean(segmentation_latencies)), 6) if segmentation_latencies else 0,
            "avg_chroma_clause_s": round(float(np.mean(chroma_clause_latencies)), 6) if chroma_clause_latencies else 0,
            "avg_chroma_playbook_s": round(float(np.mean(chroma_playbook_latencies)), 6) if chroma_playbook_latencies else 0,
            "avg_neo4j_s": round(float(np.mean(neo4j_latencies)), 6) if neo4j_latencies else 0,
        },
        "per_contract_results": per_contract_results,
    }

    logger.info(f"Processing Success Rate: {proc_rate:.1%}")
    logger.info(f"Retrieval Success Rate:  {retr_rate:.1%}")
    logger.info(f"Graph Query Success Rate: {graph_rate:.1%}")
    logger.info(f"Avg Total Latency: {results['latency']['avg_total_s']:.4f}s")

    if output_dir:
        save_results("end_to_end", results, output_dir)

    return results


if __name__ == "__main__":
    output_dir = get_results_dir()
    results = run_end_to_end_evaluation(output_dir)
    print(json.dumps({
        "processing_success_rate": results["processing_success_rate"],
        "retrieval_success_rate": results["retrieval_success_rate"],
        "graph_query_success_rate": results["graph_query_success_rate"],
        "avg_latency_s": results["latency"]["avg_total_s"],
    }, indent=2))
