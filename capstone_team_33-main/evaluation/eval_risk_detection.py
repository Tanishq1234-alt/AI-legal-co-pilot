"""
eval_risk_detection.py — Module 4: Risk Detection Evaluation

Evaluates whether the pipeline's retrieval and graph-based mechanisms
correctly identify risk levels when given raw contract text.

Predictions: Generated from ChromaDB nearest-neighbor risk inference,
             Neo4j red-flag lookup, and playbook severity cross-reference.
Ground truth: Advocate-validated test metadata risk_level fields.

Risk taxonomy: LOW / MEDIUM / HIGH / CRITICAL
"""

import os
import sys
import json
import logging
from collections import Counter

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, detect_relevant_categories,
    normalize_risk_level, compute_classification_metrics,
    connect_chromadb, connect_neo4j, RED_FLAG_SEVERITY,
    save_results, get_results_dir
)

logger = logging.getLogger("eval_risk_detection")

RISK_LABELS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
RISK_SEVERITY_ORDER = {"LOW": 0, "MEDIUM": 1, "HIGH": 2, "CRITICAL": 3}


def predict_risk_chromadb(segment_text: str, legal_clauses, n_results: int = 5) -> str:
    """Predict risk level via ChromaDB nearest-neighbor severity-weighted vote."""
    try:
        results = legal_clauses.query(
            query_texts=[segment_text],
            n_results=min(n_results, legal_clauses.count()),
            include=["metadatas"]
        )
        if results["metadatas"] and results["metadatas"][0]:
            risk_levels = []
            for meta in results["metadatas"][0]:
                rl = normalize_risk_level(meta.get("risk_level", "low"))
                risk_levels.append(rl)

            if risk_levels:
                # Severity-weighted: prefer higher risk levels
                counter = Counter(risk_levels)
                # If any HIGH/CRITICAL appears, weight it higher
                weighted = {}
                for level, count in counter.items():
                    weight = RISK_SEVERITY_ORDER.get(level, 0) + 1
                    weighted[level] = count * weight
                return max(weighted, key=weighted.get)
    except Exception as e:
        logger.warning(f"ChromaDB risk query failed: {e}")

    return "LOW"


def predict_risk_neo4j(segment_text: str, neo4j_session) -> tuple:
    """
    Predict risk level via Neo4j red-flag lookup.
    Returns (risk_level, red_flag_id) or (None, None) if no match.
    """
    categories = detect_relevant_categories(segment_text)
    if not categories:
        return None, None

    try:
        result = neo4j_session.run(
            """
            MATCH (c:ClauseCategory)-[:HAS_RISK]->(r:RedFlag)
            WHERE c.name IN $categories
            WITH r.id AS flag_id, r.severity AS severity,
                 CASE r.severity
                     WHEN 'CRITICAL' THEN 4
                     WHEN 'HIGH' THEN 3
                     WHEN 'MEDIUM' THEN 2
                     WHEN 'LOW' THEN 1
                     ELSE 0
                 END AS sort_order
            RETURN flag_id, severity
            ORDER BY sort_order DESC
            LIMIT 1
            """,
            categories=categories
        )
        records = list(result)
        if records:
            flag_id = records[0]["flag_id"]
            severity = (records[0]["severity"] or "high").upper()
            return severity, flag_id
    except Exception as e:
        logger.warning(f"Neo4j risk query failed: {e}")

    return None, None


def predict_risk_combined(segment_text: str, legal_clauses, neo4j_session) -> str:
    """
    Combined risk prediction:
    - If Neo4j red-flag fires → use its severity
    - Otherwise → use ChromaDB majority vote
    """
    neo4j_risk, flag_id = predict_risk_neo4j(segment_text, neo4j_session)

    if neo4j_risk and flag_id:
        # Cross-reference with playbook severity
        playbook_severity = RED_FLAG_SEVERITY.get(flag_id)
        if playbook_severity:
            return playbook_severity
        return neo4j_risk

    return predict_risk_chromadb(segment_text, legal_clauses)


def run_risk_detection_evaluation(output_dir: str = None) -> dict:
    """Run risk detection evaluation across all 74 test contracts."""
    logger.info("=" * 60)
    logger.info("MODULE 4: Risk Detection Evaluation")
    logger.info("=" * 60)

    _, legal_clauses, _ = connect_chromadb()
    neo4j_driver = connect_neo4j()

    test_data = load_all_test_metadata()

    y_true = []
    y_pred = []
    per_contract_results = []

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

                contract_true = []
                contract_pred = []

                for alignment in alignments:
                    gt_risk = normalize_risk_level(
                        clause_mapping[alignment["clause_idx"]].get("risk_level", "low")
                    )

                    if alignment["matched"] and alignment["matched_segment"]:
                        pred_risk = predict_risk_combined(
                            alignment["matched_segment"],
                            legal_clauses, neo4j_session
                        )
                    else:
                        pred_risk = "LOW"

                    y_true.append(gt_risk)
                    y_pred.append(pred_risk)
                    contract_true.append(gt_risk)
                    contract_pred.append(pred_risk)

                correct = sum(1 for t, p in zip(contract_true, contract_pred) if t == p)
                per_contract_results.append({
                    "contract_id": contract_id,
                    "num_clauses": len(clause_mapping),
                    "correct": correct,
                    "accuracy": correct / max(len(clause_mapping), 1),
                })
    finally:
        neo4j_driver.close()

    # 4-class metrics
    metrics_4class = compute_classification_metrics(y_true, y_pred, labels=RISK_LABELS)

    # Binary metrics: RISKY (HIGH+CRITICAL) vs SAFE (LOW+MEDIUM)
    y_true_binary = ["RISKY" if r in ("HIGH", "CRITICAL") else "SAFE" for r in y_true]
    y_pred_binary = ["RISKY" if r in ("HIGH", "CRITICAL") else "SAFE" for r in y_pred]
    metrics_binary = compute_classification_metrics(y_true_binary, y_pred_binary,
                                                    labels=["SAFE", "RISKY"])

    results = {
        "four_class": metrics_4class,
        "binary": metrics_binary,
        "total_clauses_evaluated": len(y_true),
        "num_contracts": len(test_data),
        "ground_truth_distribution": dict(Counter(y_true)),
        "prediction_distribution": dict(Counter(y_pred)),
        "per_contract_results": per_contract_results,
    }

    logger.info(f"4-Class Accuracy: {metrics_4class['accuracy']:.4f}")
    logger.info(f"4-Class F1 (macro): {metrics_4class['f1_macro']:.4f}")
    logger.info(f"Binary Accuracy: {metrics_binary['accuracy']:.4f}")
    logger.info(f"Binary F1 (macro): {metrics_binary['f1_macro']:.4f}")

    if output_dir:
        _save_risk_confusion_matrix(
            metrics_4class["confusion_matrix"], RISK_LABELS, output_dir
        )
        save_results("risk_detection", results, output_dir)

    return results


def _save_risk_confusion_matrix(cm_data, labels, output_dir):
    """Save risk detection confusion matrix as a heatmap."""
    try:
        cm = np.array(cm_data)
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt="d", cmap="OrRd",
                    xticklabels=labels, yticklabels=labels, ax=ax)
        ax.set_xlabel("Predicted Risk Level")
        ax.set_ylabel("Ground Truth (Validated)")
        ax.set_title("Risk Detection — Confusion Matrix")
        plt.tight_layout()

        path = os.path.join(output_dir, "risk_detection_confusion_matrix.png")
        fig.savefig(path, dpi=150)
        plt.close(fig)
        logger.info(f"Risk confusion matrix saved: {path}")
    except Exception as e:
        logger.warning(f"Failed to save risk confusion matrix: {e}")


if __name__ == "__main__":
    output_dir = get_results_dir()
    results = run_risk_detection_evaluation(output_dir)
    print(json.dumps({
        "4class_accuracy": results["four_class"]["accuracy"],
        "4class_f1": results["four_class"]["f1_macro"],
        "binary_accuracy": results["binary"]["accuracy"],
        "binary_f1": results["binary"]["f1_macro"],
    }, indent=2))
