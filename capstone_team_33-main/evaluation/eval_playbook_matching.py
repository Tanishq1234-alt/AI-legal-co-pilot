"""
eval_playbook_matching.py — Module 5: Playbook Matching Evaluation

Evaluates whether the pipeline's retrieval mechanisms link each clause to
the correct playbook rule ID when given raw contract text.

Predictions: ChromaDB semantic playbook search (top-1/top-3) + Neo4j
             category→position graph lookup, run on raw contract text.
Ground truth: Advocate-validated test metadata playbook_match_id fields.
"""

import os
import sys
import json
import logging
from collections import Counter, defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, detect_relevant_categories,
    correct_match_id, is_red_flag_id, normalize_clause_type,
    connect_chromadb, connect_neo4j,
    save_results, get_results_dir
)

logger = logging.getLogger("eval_playbook_matching")


def predict_playbook_chromadb(segment_text: str, playbook_collection,
                              n_results: int = 3) -> list:
    """
    Predict playbook match via ChromaDB semantic search.
    Returns list of (position_id, score) tuples in rank order.
    """
    try:
        total = playbook_collection.count()
        if total == 0:
            return []

        results = playbook_collection.query(
            query_texts=[segment_text],
            n_results=min(n_results, total),
            include=["metadatas", "distances"]
        )

        if results["metadatas"] and results["metadatas"][0]:
            matches = []
            for i, meta in enumerate(results["metadatas"][0]):
                pid = meta.get("position_id", "UNKNOWN")
                dist = results["distances"][0][i] if results["distances"] else 1.0
                matches.append((pid, float(dist)))
            return matches
    except Exception as e:
        logger.warning(f"Playbook ChromaDB query failed: {e}")

    return []


def predict_playbook_neo4j(segment_text: str, neo4j_session) -> list:
    """
    Get candidate playbook IDs from Neo4j via category detection.
    Returns list of candidate position/red-flag IDs.
    """
    categories = detect_relevant_categories(segment_text)
    if not categories:
        return []

    try:
        # Get standard positions
        sp_result = neo4j_session.run(
            """
            MATCH (c:ClauseCategory)-[:HAS_STANDARD]->(s:StandardPosition)
            WHERE c.name IN $categories
            RETURN s.id AS id
            """,
            categories=categories
        )
        candidates = [r["id"] for r in sp_result]

        # Get red flags
        rf_result = neo4j_session.run(
            """
            MATCH (c:ClauseCategory)-[:HAS_RISK]->(r:RedFlag)
            WHERE c.name IN $categories
            RETURN r.id AS id
            """,
            categories=categories
        )
        candidates.extend([r["id"] for r in rf_result])

        return candidates
    except Exception as e:
        logger.warning(f"Neo4j playbook query failed: {e}")
        return []


def run_playbook_matching_evaluation(output_dir: str = None) -> dict:
    """Run playbook matching evaluation across all 74 test contracts."""
    logger.info("=" * 60)
    logger.info("MODULE 5: Playbook Matching Evaluation")
    logger.info("=" * 60)

    _, _, playbook_positions = connect_chromadb()
    neo4j_driver = connect_neo4j()

    test_data = load_all_test_metadata()

    top1_correct = 0
    top3_correct = 0
    total_evaluated = 0
    rf_correct = 0
    rf_total = 0
    position_type_correct = 0
    position_type_total = 0

    per_contract_results = []
    by_category = defaultdict(lambda: {"top1_correct": 0, "top3_correct": 0, "total": 0})

    try:
        with neo4j_driver.session() as neo4j_session:
            for contract_id, metadata in test_data:
                clause_mapping = metadata.get("clause_mapping", [])
                if not clause_mapping:
                    continue

                raw_text = load_contract_text(contract_id)
                segments = segment_contract_text(raw_text)

                if not segments:
                    continue

                alignments = align_segments_to_clauses(segments, clause_mapping)

                contract_top1 = 0
                contract_top3 = 0
                contract_total = 0

                for alignment in alignments:
                    clause = clause_mapping[alignment["clause_idx"]]
                    gt_match_id = correct_match_id(clause.get("playbook_match_id", ""))
                    gt_clause_type = normalize_clause_type(clause.get("clause_type", ""))

                    if not alignment["matched"] or not alignment["matched_segment"]:
                        total_evaluated += 1
                        contract_total += 1
                        by_category[gt_clause_type]["total"] += 1
                        continue

                    # ChromaDB prediction
                    chroma_matches = predict_playbook_chromadb(
                        alignment["matched_segment"], playbook_positions
                    )

                    # Neo4j candidates
                    neo4j_candidates = predict_playbook_neo4j(
                        alignment["matched_segment"], neo4j_session
                    )

                    # Top-1 prediction: ChromaDB top result
                    pred_top1 = correct_match_id(chroma_matches[0][0]) if chroma_matches else "UNKNOWN"

                    # Top-3 IDs
                    pred_top3_ids = [correct_match_id(m[0]) for m in chroma_matches[:3]]

                    # Evaluate
                    total_evaluated += 1
                    contract_total += 1
                    by_category[gt_clause_type]["total"] += 1

                    if pred_top1 == gt_match_id:
                        top1_correct += 1
                        contract_top1 += 1
                        by_category[gt_clause_type]["top1_correct"] += 1

                    if gt_match_id in pred_top3_ids:
                        top3_correct += 1
                        contract_top3 += 1
                        by_category[gt_clause_type]["top3_correct"] += 1

                    # Red flag correctness
                    if is_red_flag_id(gt_match_id):
                        rf_total += 1
                        if pred_top1 == gt_match_id:
                            rf_correct += 1

                    # Position type accuracy
                    gt_is_rf = is_red_flag_id(gt_match_id)
                    pred_is_rf = is_red_flag_id(pred_top1)
                    position_type_total += 1
                    if gt_is_rf == pred_is_rf:
                        position_type_correct += 1

                per_contract_results.append({
                    "contract_id": contract_id,
                    "num_clauses": len(clause_mapping),
                    "top1_correct": contract_top1,
                    "top3_correct": contract_top3,
                    "total": contract_total,
                    "top1_accuracy": contract_top1 / max(contract_total, 1),
                    "top3_accuracy": contract_top3 / max(contract_total, 1),
                })
    finally:
        neo4j_driver.close()

    # Aggregate
    top1_accuracy = top1_correct / max(total_evaluated, 1)
    top3_accuracy = top3_correct / max(total_evaluated, 1)
    rf_accuracy = rf_correct / max(rf_total, 1)
    pt_accuracy = position_type_correct / max(position_type_total, 1)

    category_breakdown = {}
    for cat, stats in by_category.items():
        category_breakdown[cat] = {
            "top1_accuracy": round(stats["top1_correct"] / max(stats["total"], 1), 4),
            "top3_accuracy": round(stats["top3_correct"] / max(stats["total"], 1), 4),
            "total": stats["total"],
        }

    results = {
        "top1_match_accuracy": round(top1_accuracy, 4),
        "top3_match_accuracy": round(top3_accuracy, 4),
        "red_flag_correctness": round(rf_accuracy, 4),
        "position_type_accuracy": round(pt_accuracy, 4),
        "total_evaluated": total_evaluated,
        "top1_correct": top1_correct,
        "top3_correct": top3_correct,
        "rf_total": rf_total,
        "rf_correct": rf_correct,
        "num_contracts": len(test_data),
        "category_breakdown": category_breakdown,
        "per_contract_results": per_contract_results,
    }

    logger.info(f"Top-1 Match Accuracy: {top1_accuracy:.4f}")
    logger.info(f"Top-3 Match Accuracy: {top3_accuracy:.4f}")
    logger.info(f"Red Flag Correctness: {rf_accuracy:.4f}")
    logger.info(f"Position Type Accuracy: {pt_accuracy:.4f}")

    if output_dir:
        save_results("playbook_matching", results, output_dir)

    return results


if __name__ == "__main__":
    output_dir = get_results_dir()
    results = run_playbook_matching_evaluation(output_dir)
    print(json.dumps({
        "top1_accuracy": results["top1_match_accuracy"],
        "top3_accuracy": results["top3_match_accuracy"],
        "red_flag_correctness": results["red_flag_correctness"],
        "position_type_accuracy": results["position_type_accuracy"],
    }, indent=2))
