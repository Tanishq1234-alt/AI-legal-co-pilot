import os
import sys
from collections import Counter

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, normalize_clause_type, compute_classification_metrics,
    connect_chromadb
)
from evaluation.eval_clause_classification import (
    SUPPORTED_CATEGORIES, classify_segment_keyword, classify_segment_retrieval
)

def get_hybrid_prediction(strategy, kw_pred, chroma_pred):
    if strategy == "keyword_first":
        if kw_pred != "Policy: Unrecognized Clauses":
            return kw_pred
        return chroma_pred
    elif strategy == "chroma_first":
        return chroma_pred
    elif strategy == "agreement":
        if kw_pred == chroma_pred:
            return kw_pred
        # Tie-break rule:
        # If Keyword says Unrecognized, trust Keyword (Chroma forces matches).
        # Otherwise, trust Chroma (Chroma is better at actual NDA clauses).
        if kw_pred == "Policy: Unrecognized Clauses":
            return kw_pred
        return chroma_pred
    return chroma_pred

def run_hybrid_evaluation(strategy_name):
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
                kw = classify_segment_keyword(alignment["matched_segment"])
                chroma = classify_segment_retrieval(alignment["matched_segment"], legal_clauses)
                pred_type = get_hybrid_prediction(strategy_name, kw, chroma)
            else:
                pred_type = "Policy: Unrecognized Clauses"
                
            y_true.append(gt_type)
            y_pred.append(pred_type)
            
    all_labels = sorted(set(y_true + y_pred))
    metrics = compute_classification_metrics(y_true, y_pred, labels=all_labels)
    
    print(f"\n{'='*40}")
    print(f"Strategy: {strategy_name}")
    if strategy_name == "agreement":
        print("Tie-Break Rule: If Keyword says 'Unrecognized', use it. Else use ChromaDB.")
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    print(f"Macro F1: {metrics['f1_macro']:.4f}")
    
    print("\nPer-class F1:")
    for lbl in sorted(list(SUPPORTED_CATEGORIES.union({"Policy: Unrecognized Clauses"}))):
        if lbl in metrics['classification_report']:
            f1 = metrics['classification_report'][lbl]['f1-score']
            if lbl == "Policy: Unrecognized Clauses":
                print(f"  ** {lbl}: {f1:.4f} **")
            else:
                print(f"  {lbl}: {f1:.4f}")

def main():
    print("Running Hybrid Strategies Evaluation...")
    run_hybrid_evaluation("keyword_first")
    run_hybrid_evaluation("chroma_first")
    run_hybrid_evaluation("agreement")

if __name__ == "__main__":
    main()
