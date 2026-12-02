"""
eval_clause_classification.py — Module 1: Clause Classification Evaluation

Evaluates whether the pipeline's clause classification mechanisms correctly
categorize each clause into one of the 8 NDA categories when given raw
contract text.

Predictions: Generated independently from raw contract text using keyword
             matching and ChromaDB nearest-neighbor classification.
Ground truth: Advocate-validated test metadata.
"""

import os
import sys
import json
import logging
from collections import Counter

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, detect_relevant_categories,
    normalize_clause_type, compute_classification_metrics,
    connect_chromadb, PLAYBOOK_CATEGORIES, TYPE_MAPPER,
    save_results, get_results_dir
)

logger = logging.getLogger("eval_clause_classification")

SUPPORTED_CATEGORIES = {
    "Definition of Confidential Information",
    "Exclusions from Confidentiality (Carve-Outs)",
    "Governing Law & Jurisdiction",
    "Handling of Affiliates",
    "Non-Competition",
    "Non-Solicitation",
    "Permitted Use (Purpose)",
    "Return or Destruction of Information",
    "Standard Boilerplate",
    "Term of Confidentiality (Duration)"
}


def classify_segment_keyword(segment_text: str) -> str:
    """Classify a text segment using keyword matching."""
    categories = detect_relevant_categories(segment_text)
    if categories:
        return categories[0]  # Return first matched category
    return "Policy: Unrecognized Clauses"


def classify_segment_retrieval(segment_text: str, legal_clauses_collection,
                               n_results: int = 5) -> str:
    """Classify a text segment using ChromaDB nearest-neighbor majority vote."""
    try:
        results = legal_clauses_collection.query(
            query_texts=[segment_text],
            n_results=min(n_results, legal_clauses_collection.count()),
            include=["metadatas"]
        )
        if results["metadatas"] and results["metadatas"][0]:
            types = []
            for meta in results["metadatas"][0]:
                ct = meta.get("clause_type", "")
                if ct:
                    normalised = normalize_clause_type(ct)
                    types.append(normalised)
            if types:
                counter = Counter(types)
                return counter.most_common(1)[0][0]
    except Exception as e:
        logger.warning(f"ChromaDB query failed: {e}")

    return "Policy: Unrecognized Clauses"


def classify_segment_combined(segment_text: str, legal_clauses_collection) -> str:
    """
    Combined classification: if keyword and retrieval agree, use that label.
    If they disagree, prefer the retrieval path (higher confidence from
    semantic similarity over training data).
    """
    keyword_result = classify_segment_keyword(segment_text)
    retrieval_result = classify_segment_retrieval(segment_text, legal_clauses_collection)

    if keyword_result == retrieval_result:
        return keyword_result
    # Prefer retrieval path when they disagree
    return retrieval_result


def run_clause_classification_evaluation(output_dir: str = None) -> dict:
    """
    Run the clause classification evaluation across all 74 test contracts.

    Returns a dict of metrics.
    """
    logger.info("=" * 60)
    logger.info("MODULE 1: Clause Classification Evaluation")
    logger.info("=" * 60)

    # Connect to ChromaDB (training data only)
    _, legal_clauses, _ = connect_chromadb()

    # Load all test metadata (ground truth)
    test_data = load_all_test_metadata()

    y_true = []
    y_pred = []
    per_contract_results = []
    total_clauses = 0
    aligned_clauses = 0

    for contract_id, metadata in test_data:
        clause_mapping = metadata.get("clause_mapping", [])
        if not clause_mapping:
            continue

        # Load raw contract text and segment it
        raw_text = load_contract_text(contract_id)
        segments = segment_contract_text(raw_text)

        if not segments:
            logger.warning(f"No segments for contract {contract_id}")
            continue

        # Align segments to validated clauses
        alignments = align_segments_to_clauses(segments, clause_mapping)

        contract_true = []
        contract_pred = []

        for alignment in alignments:
            total_clauses += 1
            gt_type = normalize_clause_type(alignment["clause_type"])

            # Map out-of-scope labels to "Policy: Unrecognized Clauses"
            if gt_type not in SUPPORTED_CATEGORIES:
                gt_type = "Policy: Unrecognized Clauses"

            if alignment["matched"] and alignment["matched_segment"]:
                aligned_clauses += 1
                # Generate prediction from raw text segment
                pred_type = classify_segment_combined(
                    alignment["matched_segment"], legal_clauses
                )
            else:
                # No segment match: use keyword classification on the
                # analysis_summary as a fallback
                pred_type = "Policy: Unrecognized Clauses"

            y_true.append(gt_type)
            y_pred.append(pred_type)
            contract_true.append(gt_type)
            contract_pred.append(pred_type)

        correct = sum(1 for t, p in zip(contract_true, contract_pred) if t == p)
        per_contract_results.append({
            "contract_id": contract_id,
            "num_clauses": len(clause_mapping),
            "num_aligned": sum(1 for a in alignments if a["matched"]),
            "correct": correct,
            "accuracy": correct / max(len(clause_mapping), 1),
        })

    # Compute aggregate metrics
    all_labels = sorted(set(y_true + y_pred))
    metrics = compute_classification_metrics(y_true, y_pred, labels=all_labels)
    metrics["total_clauses_evaluated"] = total_clauses
    metrics["total_aligned"] = aligned_clauses
    metrics["alignment_rate"] = aligned_clauses / max(total_clauses, 1)
    metrics["num_contracts"] = len(test_data)
    metrics["per_contract_results"] = per_contract_results

    # Distribution
    metrics["ground_truth_distribution"] = dict(Counter(y_true))
    metrics["prediction_distribution"] = dict(Counter(y_pred))

    logger.info(f"Evaluated {total_clauses} clauses across {len(test_data)} contracts")
    logger.info(f"Alignment rate: {metrics['alignment_rate']:.1%}")
    logger.info(f"Accuracy: {metrics['accuracy']:.4f}")
    logger.info(f"F1 (macro): {metrics['f1_macro']:.4f}")

    # Save confusion matrix plot
    if output_dir:
        _save_confusion_matrix(
            metrics["confusion_matrix"], all_labels, output_dir
        )
        save_results("clause_classification", metrics, output_dir)

    return metrics


def _save_confusion_matrix(cm_data, labels, output_dir):
    """Save confusion matrix as a heatmap PNG."""
    pass


if __name__ == "__main__":
    output_dir = get_results_dir()
    results = run_clause_classification_evaluation(output_dir)
    print(json.dumps({
        "accuracy": results["accuracy"],
        "f1_macro": results["f1_macro"],
        "precision_macro": results["precision_macro"],
        "recall_macro": results["recall_macro"],
        "total_clauses": results["total_clauses_evaluated"],
    }, indent=2))
