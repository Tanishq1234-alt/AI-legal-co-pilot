import os
import sys
import json
import logging
from collections import Counter

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, detect_relevant_categories,
    normalize_clause_type, compute_classification_metrics,
    connect_chromadb, PLAYBOOK_CATEGORIES, TYPE_MAPPER
)
from evaluation.eval_clause_classification import (
    SUPPORTED_CATEGORIES, classify_segment_keyword, classify_segment_retrieval, classify_segment_combined
)

def run_ablation(strategy_name, classify_func):
    _, legal_clauses, _ = connect_chromadb()
    test_data = load_all_test_metadata()
    
    y_true = []
    y_pred = []
    
    for contract_id, metadata in test_data:
        clause_mapping = metadata.get("clause_mapping", [])
        if not clause_mapping: continue
        raw_text = load_contract_text(contract_id)
        segments = segment_contract_text(raw_text)
        if not segments: continue
        
        alignments = align_segments_to_clauses(segments, clause_mapping)
        for alignment in alignments:
            gt_type = normalize_clause_type(alignment["clause_type"])
            if gt_type not in SUPPORTED_CATEGORIES:
                gt_type = "Policy: Unrecognized Clauses"
                
            if alignment["matched"] and alignment["matched_segment"]:
                if strategy_name == "keyword":
                    pred_type = classify_func(alignment["matched_segment"])
                elif strategy_name == "chromadb":
                    pred_type = classify_func(alignment["matched_segment"], legal_clauses)
                else: # combined
                    pred_type = classify_func(alignment["matched_segment"], legal_clauses)
            else:
                pred_type = "Policy: Unrecognized Clauses"
                
            y_true.append(gt_type)
            y_pred.append(pred_type)
            
    all_labels = sorted(set(y_true + y_pred))
    metrics = compute_classification_metrics(y_true, y_pred, labels=all_labels)
    
    print(f"\n{'='*40}")
    print(f"Strategy: {strategy_name}")
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    print(f"Macro F1: {metrics['f1_macro']:.4f}")
    print(f"Precision: {metrics['precision_macro']:.4f}")
    print(f"Recall: {metrics['recall_macro']:.4f}")
    
    print("\nPer-class F1:")
    for lbl in sorted(list(SUPPORTED_CATEGORIES.union({"Policy: Unrecognized Clauses"}))):
        if lbl in metrics['classification_report']:
            print(f"  {lbl}: {metrics['classification_report'][lbl]['f1-score']:.4f}")
            
    print("\nTop 5 Misclassifications (True -> Pred):")
    misclass_counts = Counter()
    for t, p in zip(y_true, y_pred):
        if t != p:
            misclass_counts[(t, p)] += 1
            
    for (t, p), count in misclass_counts.most_common(5):
        print(f"  {t} -> {p}: {count}")

def main():
    print("Running Ablation Study...")
    # 1. Keyword Only
    run_ablation("keyword", classify_segment_keyword)
    
    # 2. ChromaDB Only
    run_ablation("chromadb", classify_segment_retrieval)
    
    # 3. Hybrid Combined
    run_ablation("combined", classify_segment_combined)

if __name__ == "__main__":
    main()
