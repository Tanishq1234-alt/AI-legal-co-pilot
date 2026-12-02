import os
import sys
import json
import random
from collections import Counter, defaultdict

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, normalize_clause_type, connect_chromadb,
    compute_classification_metrics
)
from evaluation.eval_clause_classification import (
    classify_segment_combined, SUPPORTED_CATEGORIES
)

def main():
    _, legal_clauses, _ = connect_chromadb()
    test_data = load_all_test_metadata()
    
    y_true = []
    y_pred = []
    examples_by_class = defaultdict(lambda: {"correct": [], "incorrect": []})
    misclassifications = []
    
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
                
            segment_text = alignment["matched_segment"]
            if alignment["matched"] and segment_text:
                pred_type = classify_segment_combined(segment_text, legal_clauses)
                text = segment_text
            else:
                pred_type = "Policy: Unrecognized Clauses"
                text = "<No aligned text>"
                
            y_true.append(gt_type)
            y_pred.append(pred_type)
            
            ex = {"text": text, "pred": pred_type, "true": gt_type}
            if gt_type == pred_type:
                examples_by_class[gt_type]["correct"].append(ex)
            else:
                examples_by_class[gt_type]["incorrect"].append(ex)
                misclassifications.append((pred_type, gt_type))

    # Compute metrics
    labels = sorted(set(y_true + y_pred))
    metrics = compute_classification_metrics(y_true, y_pred, labels=labels)
    
    report = []
    report.append("=== 1. Per-Class Metrics ===")
    cr = metrics.get("classification_report", {})
    for lbl in labels:
        res = cr.get(lbl, {})
        report.append(f"{lbl}:")
        report.append(f"  Precision: {res.get('precision', 0):.4f}")
        report.append(f"  Recall:    {res.get('recall', 0):.4f}")
        report.append(f"  F1:        {res.get('f1-score', 0):.4f}")
        report.append(f"  Support:   {res.get('support', 0)}")
        
    report.append("\n=== 2. Top 20 Misclassification Pairs (Pred | True) ===")
    for (p, t), count in Counter(misclassifications).most_common(20):
        report.append(f"  Pred: {p} | True: {t} -> {count}")
        
    report.append("\n=== 3. Distribution ===")
    report.append("Ground Truth:")
    for k, v in Counter(y_true).most_common():
        report.append(f"  {k}: {v}")
    report.append("Predicted:")
    for k, v in Counter(y_pred).most_common():
        report.append(f"  {k}: {v}")
        
    report.append("\n=== 5. Examples per Major Category ===")
    random.seed(42)
    # Output examples for a few key categories to keep the file size manageable
    key_categories = [
        "Definition of Confidential Information",
        "Policy: Unrecognized Clauses",
        "Term of Confidentiality (Duration)",
        "Return or Destruction of Information",
        "Exclusions from Confidentiality (Carve-Outs)"
    ]
    for cat in key_categories:
        report.append(f"\n--- Category: {cat} ---")
        correct_pool = examples_by_class[cat]["correct"]
        incorrect_pool = examples_by_class[cat]["incorrect"]
        
        c_sample = random.sample(correct_pool, min(10, len(correct_pool)))
        i_sample = random.sample(incorrect_pool, min(10, len(incorrect_pool)))
        
        report.append(f"  Correct Examples ({len(c_sample)} shown):")
        for i, ex in enumerate(c_sample):
            report.append(f"    {i+1}. [PRED: {ex['pred']}] {ex['text'][:250]}...")
            
        report.append(f"  Incorrect Examples ({len(i_sample)} shown):")
        for i, ex in enumerate(i_sample):
            report.append(f"    {i+1}. [PRED: {ex['pred']}] {ex['text'][:250]}...")

    with open("error_analysis_report.txt", "w") as f:
        f.write("\n".join(report))
        
if __name__ == '__main__':
    main()
