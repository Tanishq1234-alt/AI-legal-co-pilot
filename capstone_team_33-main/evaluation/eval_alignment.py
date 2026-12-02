"""
eval_alignment.py — Module 1a: Clause Alignment Evaluation

Evaluates how well the deterministic text segmenter + similarity matcher maps
raw contract paragraphs to the advocate-validated clause entries.

Modules 1, 4, and 5 all depend on this alignment step. Evaluating it
independently allows distinguishing alignment errors from classification errors.

Metrics:
    - Alignment Coverage (%)
    - Average Similarity Score
    - Unmatched Clause Rate (%)
"""

import os
import sys
import json
import logging

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, save_results, get_results_dir
)

logger = logging.getLogger("eval_alignment")


def run_alignment_evaluation(output_dir: str = None) -> dict:
    """
    Run alignment evaluation across all 74 test contracts.

    For each contract:
        1. Load raw text, segment it
        2. Load validated metadata
        3. Align segments to clauses
        4. Compute alignment quality metrics
    """
    logger.info("=" * 60)
    logger.info("MODULE 1a: Clause Alignment Evaluation")
    logger.info("=" * 60)

    test_data = load_all_test_metadata()

    all_coverage = []
    all_similarities = []
    all_unmatched_rates = []
    per_contract = []
    total_clauses = 0
    total_matched = 0
    total_unmatched = 0
    low_coverage_contracts = []

    for contract_id, metadata in test_data:
        clause_mapping = metadata.get("clause_mapping", [])
        if not clause_mapping:
            continue

        raw_text = load_contract_text(contract_id)
        segments = segment_contract_text(raw_text)

        n_clauses = len(clause_mapping)
        total_clauses += n_clauses

        if not segments:
            # No segments means 0% coverage
            all_coverage.append(0.0)
            all_unmatched_rates.append(1.0)
            total_unmatched += n_clauses
            per_contract.append({
                "contract_id": contract_id,
                "num_clauses": n_clauses,
                "num_segments": 0,
                "num_matched": 0,
                "alignment_coverage": 0.0,
                "avg_similarity": 0.0,
                "unmatched_rate": 1.0,
            })
            low_coverage_contracts.append(contract_id)
            continue

        alignments = align_segments_to_clauses(segments, clause_mapping)

        matched = sum(1 for a in alignments if a["matched"])
        unmatched = n_clauses - matched
        total_matched += matched
        total_unmatched += unmatched

        coverage = matched / max(n_clauses, 1)
        unmatched_rate = unmatched / max(n_clauses, 1)
        similarities = [a["similarity_score"] for a in alignments if a["matched"]]
        avg_sim = float(np.mean(similarities)) if similarities else 0.0

        all_coverage.append(coverage)
        all_unmatched_rates.append(unmatched_rate)
        all_similarities.extend(similarities)

        if coverage < 0.7:
            low_coverage_contracts.append(contract_id)

        per_contract.append({
            "contract_id": contract_id,
            "num_clauses": n_clauses,
            "num_segments": len(segments),
            "num_matched": matched,
            "alignment_coverage": round(coverage, 4),
            "avg_similarity": round(avg_sim, 4),
            "unmatched_rate": round(unmatched_rate, 4),
        })

    # Aggregate metrics
    results = {
        "alignment_coverage_pct": round(float(np.mean(all_coverage)) * 100, 2) if all_coverage else 0.0,
        "alignment_coverage_std": round(float(np.std(all_coverage)) * 100, 2) if all_coverage else 0.0,
        "average_similarity_score": round(float(np.mean(all_similarities)), 4) if all_similarities else 0.0,
        "similarity_std": round(float(np.std(all_similarities)), 4) if all_similarities else 0.0,
        "unmatched_clause_rate_pct": round(float(np.mean(all_unmatched_rates)) * 100, 2) if all_unmatched_rates else 0.0,
        "total_clauses": total_clauses,
        "total_matched": total_matched,
        "total_unmatched": total_unmatched,
        "num_contracts": len(test_data),
        "low_coverage_contracts": low_coverage_contracts,
        "num_low_coverage": len(low_coverage_contracts),
        "per_contract_results": per_contract,
    }

    logger.info(f"Alignment Coverage: {results['alignment_coverage_pct']:.1f}%")
    logger.info(f"Average Similarity: {results['average_similarity_score']:.4f}")
    logger.info(f"Unmatched Clause Rate: {results['unmatched_clause_rate_pct']:.1f}%")
    logger.info(f"Low-coverage contracts (<70%): {results['num_low_coverage']}")

    if output_dir:
        save_results("alignment", results, output_dir)

    return results


if __name__ == "__main__":
    output_dir = get_results_dir()
    results = run_alignment_evaluation(output_dir)
    print(json.dumps({
        "alignment_coverage_pct": results["alignment_coverage_pct"],
        "average_similarity_score": results["average_similarity_score"],
        "unmatched_clause_rate_pct": results["unmatched_clause_rate_pct"],
        "low_coverage_contracts": results["num_low_coverage"],
    }, indent=2))
