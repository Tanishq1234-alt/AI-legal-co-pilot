"""
eval_retrieval.py — Module 2: Retrieval Evaluation (ChromaDB)

Evaluates whether ChromaDB returns the correct clauses/contracts for
realistic legal queries.

Ground truth: retrieval_queries.json (30 queries with expected relevant clause IDs)
Predictions: Live ChromaDB query results using the same embedding function
             (all-MiniLM-L6-v2)

Metrics: Recall@5, Recall@10, Precision@5, Precision@10, MRR, nDCG
"""

import os
import sys
import json
import logging
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import (
    load_retrieval_queries, connect_chromadb,
    compute_retrieval_metrics, save_results, get_results_dir
)

logger = logging.getLogger("eval_retrieval")


def run_retrieval_evaluation(output_dir: str = None) -> dict:
    """
    Run retrieval evaluation using 30 pre-defined queries.

    For each query:
        1. Query ChromaDB legal_clauses collection
        2. Compare returned IDs against expected relevant IDs
        3. Compute per-query and aggregate metrics
    """
    logger.info("=" * 60)
    logger.info("MODULE 2: Retrieval Evaluation (ChromaDB)")
    logger.info("=" * 60)

    # Load queries
    queries = load_retrieval_queries()
    logger.info(f"Loaded {len(queries)} retrieval queries")

    # Connect to ChromaDB
    _, legal_clauses, _ = connect_chromadb()

    per_query_results = []
    all_metrics = defaultdict(list)
    by_category = defaultdict(lambda: defaultdict(list))
    by_risk_level = defaultdict(lambda: defaultdict(list))
    
    diagnostic_table = []

    for q in queries:
        query_id = q["query_id"]
        query_text = q["query"]
        category = q.get("category", "unknown")
        risk_level = q.get("risk_level", "unknown")
        
        # 1. Use expected_risk_flags as ground truth.
        expected_ids = q.get("expected_risk_flags", [])

        # Query ChromaDB
        try:
            results = legal_clauses.query(
                query_texts=[query_text],
                n_results=min(10, legal_clauses.count()),
                include=["metadatas", "distances"]
            )
        except Exception as e:
            logger.error(f"Query {query_id} failed: {e}")
            per_query_results.append({
                "query_id": query_id, "error": str(e)
            })
            continue

        # Extract retrieved IDs
        retrieved_ids = []
        retrieved_details = []
        if results["metadatas"] and results["metadatas"][0]:
            for i, meta in enumerate(results["metadatas"][0]):
                rid = meta.get("contract_id", f"unknown_{i}")
                clause_type = meta.get("clause_type", "")
                match_id = meta.get("match_id", "")
                risk = meta.get("risk_level", "")
                
                # 2. Use retrieved match_id values as retrieved identifiers.
                retrieved_ids.append(match_id)
                
                retrieved_details.append({
                    "contract_id": rid,
                    "clause_type": clause_type,
                    "match_id": match_id,
                    "risk_level": risk,
                    "distance": float(results["distances"][0][i]) if results["distances"] else None,
                })

        # Rank of first correct match
        rank_first_match = -1
        for rank, r_id in enumerate(retrieved_ids, start=1):
            if r_id in expected_ids:
                rank_first_match = rank
                break

        # Compute metrics
        metrics = compute_retrieval_metrics(expected_ids, retrieved_ids)

        per_query_results.append({
            "query_id": query_id,
            "category": category,
            "risk_level": risk_level,
            "num_expected": len(expected_ids),
            "num_retrieved": len(retrieved_ids),
            "rank_first_match": rank_first_match,
            **{k: round(v, 4) for k, v in metrics.items()},
            "retrieved_details": retrieved_details[:5],
        })

        # Add to diagnostic table
        diagnostic_table.append({
            "query_id": query_id,
            "expected_risk_flags": expected_ids,
            "top_10_match_ids": retrieved_ids[:10],
            "rank_first_match": rank_first_match
        })

        # Only aggregate queries that actually have expected targets
        # Otherwise Recall and MRR of 0 are falsely averaged in
        if len(expected_ids) > 0:
            for mk, mv in metrics.items():
                all_metrics[mk].append(mv)
                by_category[category][mk].append(mv)
                by_risk_level[risk_level][mk].append(mv)

    # Compute aggregates
    aggregate = {}
    for mk, values in all_metrics.items():
        aggregate[f"{mk}_mean"] = round(float(np.mean(values)), 4)
        aggregate[f"{mk}_std"] = round(float(np.std(values)), 4)

    # Per-category breakdown
    category_breakdown = {}
    for cat, cat_metrics in by_category.items():
        category_breakdown[cat] = {
            mk: round(float(np.mean(values)), 4)
            for mk, values in cat_metrics.items()
        }

    # Per-risk-level breakdown
    risk_breakdown = {}
    for rl, rl_metrics in by_risk_level.items():
        risk_breakdown[rl] = {
            mk: round(float(np.mean(values)), 4)
            for mk, values in rl_metrics.items()
        }

    results = {
        "aggregate_metrics": aggregate,
        "category_breakdown": category_breakdown,
        "risk_level_breakdown": risk_breakdown,
        "num_queries": len(queries),
        "per_query_results": per_query_results,
        "diagnostic_table": diagnostic_table
    }

    logger.info(f"Recall@5  mean: {aggregate.get('recall@5_mean', 0):.4f}")
    logger.info(f"Recall@10 mean: {aggregate.get('recall@10_mean', 0):.4f}")
    logger.info(f"Precision@5 mean: {aggregate.get('precision@5_mean', 0):.4f}")
    logger.info(f"Precision@10 mean: {aggregate.get('precision@10_mean', 0):.4f}")
    logger.info(f"MRR mean: {aggregate.get('mrr_mean', 0):.4f}")
    logger.info(f"nDCG mean: {aggregate.get('ndcg_mean', 0):.4f}")

    if output_dir:
        save_results("retrieval", results, output_dir)

    return results


if __name__ == "__main__":
    output_dir = get_results_dir()
    results = run_retrieval_evaluation(output_dir)
    print(json.dumps(results["aggregate_metrics"], indent=2))

    print("\n" + "="*50)
    print("--- Diagnostic Table (First 5 Queries) ---")
    print("="*50)
    for row in results["diagnostic_table"][:5]:
        print(f"Query ID: {row['query_id']}")
        print(f"Expected Flags: {row['expected_risk_flags']}")
        print(f"Top 10 Retrieved: {row['top_10_match_ids']}")
        print(f"Rank First Match: {row['rank_first_match']}\n")
