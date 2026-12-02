import os
import sys
import json
import random
from collections import Counter

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, normalize_clause_type, connect_chromadb
)
from evaluation.eval_clause_classification import classify_segment_combined

def main():
    _, legal_clauses, _ = connect_chromadb()
    test_data = load_all_test_metadata()
    
    pairs = []
    examples = []
    
    for contract_id, metadata in test_data:
        clause_mapping = metadata.get("clause_mapping", [])
        if not clause_mapping: continue
        raw_text = load_contract_text(contract_id)
        segments = segment_contract_text(raw_text)
        if not segments: continue
        alignments = align_segments_to_clauses(segments, clause_mapping)
        
        for alignment in alignments:
            gt_type = normalize_clause_type(alignment["clause_type"])
            segment_text = alignment["matched_segment"]
            if alignment["matched"] and segment_text:
                pred_type = classify_segment_combined(segment_text, legal_clauses)
                text = segment_text
            else:
                pred_type = "Policy: Unrecognized Clauses"
                text = "<No aligned text>"
                
            pairs.append((pred_type, gt_type))
            examples.append({
                "text": text,
                "pred": pred_type,
                "true": gt_type
            })

    print("=== 1. Unique Ground-Truth Labels ===")
    gt_unique = set(p[1] for p in pairs)
    for lbl in sorted(gt_unique): print("  -", lbl)
    
    print("\n=== 2. Unique Predicted Labels ===")
    pred_unique = set(p[0] for p in pairs)
    for lbl in sorted(pred_unique): print("  -", lbl)
    
    print("\n=== 3. Class Distribution (Ground Truth) ===")
    for k, v in Counter(p[1] for p in pairs).most_common():
        print(f"  {k}: {v}")
        
    print("\n=== 3. Class Distribution (Predicted) ===")
    for k, v in Counter(p[0] for p in pairs).most_common():
        print(f"  {k}: {v}")
        
    print("\n=== 4. Top 50 Prediction/Ground-Truth pairs ===")
    for (p, t), count in Counter(pairs).most_common(50):
        print(f"  Pred: {p} | True: {t} -> {count}")
        
    print("\n=== 5. Confusion Matrix (Row: True, Col: Pred) ===")
    all_labels = sorted(set(list(gt_unique) + list(pred_unique)))
    print("Labels order:")
    for i, lbl in enumerate(all_labels):
        print(f"  {i}: {lbl}")
    
    cm = [[0]*len(all_labels) for _ in range(len(all_labels))]
    lbl_to_idx = {l: i for i, l in enumerate(all_labels)}
    for p, t in pairs:
        cm[lbl_to_idx[t]][lbl_to_idx[p]] += 1
        
    print("Matrix:")
    for row in cm:
        print("  " + " ".join(f"{v:3d}" for v in row))
        
    print("\n=== 6. 20 Random Examples ===")
    random.seed(42)
    sample = random.sample(examples, min(20, len(examples)))
    for i, ex in enumerate(sample):
        print(f"\n--- Example {i+1} ---")
        print(f"Pred: {ex['pred']}")
        print(f"True: {ex['true']}")
        print(f"Text: {ex['text'][:200]}...")

if __name__ == '__main__':
    main()
