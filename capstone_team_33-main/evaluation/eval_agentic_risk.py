import os
import sys
import re
import argparse
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.legalagent import LegalAgent
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, normalize_risk_level, compute_classification_metrics,
    get_results_dir, save_results
)

RISK_LABELS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

def parse_agent_severity(response: str) -> str:
    """
    Parses the risk severity from the LLM response string.
    Looks for 'Severity : <LEVEL>'.
    """
    match = re.search(r"Severity\s*:\s*(LOW|MEDIUM|HIGH|CRITICAL)", response, re.IGNORECASE)
    if match:
        return match.group(1).upper()
    return "LOW"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0, help="Max clauses to evaluate (0 for all)")
    args = parser.parse_args()

    print("Initializing Agent for Risk Evaluation...")
    try:
        agent = LegalAgent()
    except Exception as e:
        print(f"Failed to initialize agent: {e}")
        return

    test_data = load_all_test_metadata()

    y_true = []
    y_pred = []
    total_evaluated = 0

    print(f"\nEvaluating Agentic Risk Detection (Limit: {args.limit if args.limit else 'ALL'})...")
    
    for contract_id, metadata in test_data:
        if args.limit and total_evaluated >= args.limit:
            break
            
        clause_mapping = metadata.get("clause_mapping", [])
        if not clause_mapping:
            continue

        raw_text = load_contract_text(contract_id)
        segments = segment_contract_text(raw_text)
        if not segments:
            continue

        alignments = align_segments_to_clauses(segments, clause_mapping)

        for alignment in alignments:
            if args.limit and total_evaluated >= args.limit:
                break
                
            clause = clause_mapping[alignment["clause_idx"]]
            gt_risk = normalize_risk_level(clause.get("risk_level", "low"))
            
            if not alignment["matched"] or not alignment["matched_segment"]:
                continue

            question = f"What is the risk severity of this clause? {alignment['matched_segment']}"
            
            # Temporarily redirect stdout to suppress the agent's verbose print statements during eval
            original_stdout = sys.stdout
            sys.stdout = open(os.devnull, 'w')
            try:
                response = agent.ask(question)
            except Exception as e:
                response = ""
            finally:
                sys.stdout.close()
                sys.stdout = original_stdout
            
            pred_risk = parse_agent_severity(response)

            y_true.append(gt_risk)
            y_pred.append(pred_risk)
            total_evaluated += 1

            if total_evaluated % 5 == 0:
                print(f"Processed {total_evaluated} clauses...")

    agent.close()

    # 4-class metrics
    metrics_4class = compute_classification_metrics(y_true, y_pred, labels=RISK_LABELS)

    # Binary metrics: RISKY (HIGH+CRITICAL) vs SAFE (LOW+MEDIUM)
    y_true_binary = ["RISKY" if r in ("HIGH", "CRITICAL") else "SAFE" for r in y_true]
    y_pred_binary = ["RISKY" if r in ("HIGH", "CRITICAL") else "SAFE" for r in y_pred]
    metrics_binary = compute_classification_metrics(y_true_binary, y_pred_binary, labels=["SAFE", "RISKY"])

    print("\n" + "="*50)
    print("AGENTIC RISK DETECTION EVALUATION RESULTS")
    print("="*50)
    print(f"Total Evaluated Clauses: {total_evaluated}")
    
    print("\n--- 4-Class Metrics ---")
    print(f"Accuracy: {metrics_4class['accuracy']:.4f}")
    print(f"Macro F1: {metrics_4class['f1_macro']:.4f}")
    
    print("\n--- Binary Metrics (SAFE vs RISKY) ---")
    print(f"Accuracy: {metrics_binary['accuracy']:.4f}")
    print(f"Macro F1: {metrics_binary['f1_macro']:.4f}")
    
    # Print Confusion Matrix text representation
    print("\n--- 4-Class Confusion Matrix (GT vs Pred) ---")
    cm = metrics_4class['confusion_matrix']
    print(f"{'':>10} | {'LOW':>6} | {'MEDIUM':>6} | {'HIGH':>6} | {'CRIT':>6}")
    print("-" * 45)
    for i, label in enumerate(RISK_LABELS):
        print(f"{label:>10} | {cm[i][0]:>6} | {cm[i][1]:>6} | {cm[i][2]:>6} | {cm[i][3]:>6}")
        
    print("\n--- Prediction Distribution ---")
    from collections import Counter
    pred_dist = Counter(y_pred)
    for label in RISK_LABELS:
        print(f"{label}: {pred_dist.get(label, 0)}")

    print("\n--- COMPARISON TO GRAPH-ONLY BASELINE ---")
    # Baseline metrics from numerical-sorted Neo4j eval run
    base_4c_f1 = 0.1208
    base_bin_f1 = 0.3654
    agent_4c_f1 = metrics_4class['f1_macro']
    agent_bin_f1 = metrics_binary['f1_macro']
    
    print(f"{'Method':<25} | {'4-Class F1':<10} | {'Binary F1':<10}")
    print("-" * 52)
    print(f"{'Graph-only Baseline':<25} | {base_4c_f1:<10.4f} | {base_bin_f1:<10.4f}")
    print(f"{'Agentic Risk Detection':<25} | {agent_4c_f1:<10.4f} | {agent_bin_f1:<10.4f}")

    # Save results
    output_dir = get_results_dir()
    results = {
        "four_class": metrics_4class,
        "binary": metrics_binary,
        "total_clauses_evaluated": total_evaluated,
    }
    save_results("agentic_risk_detection", results, output_dir)

if __name__ == "__main__":
    main()
