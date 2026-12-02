import os
import sys
import json
import random
from collections import Counter, defaultdict
import numpy as np

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, normalize_clause_type, connect_chromadb,
    RISK_KEYWORD_MAP
)
from evaluation.eval_clause_classification import (
    SUPPORTED_CATEGORIES, classify_segment_combined, classify_segment_retrieval, classify_segment_keyword
)

def main():
    report = []
    
    # 1. RISK_KEYWORD_MAP
    report.append("=== 1. RISK_KEYWORD_MAP ===")
    for keyword, cats in RISK_KEYWORD_MAP.items():
        report.append(f"  '{keyword}': {cats}")
        
    _, legal_clauses, _ = connect_chromadb()
    
    # 5. Chroma distribution
    report.append("\n=== 5. Chroma Retrieval Database Distribution ===")
    try:
        all_docs = legal_clauses.get(include=["metadatas"])
        chroma_types = []
        if all_docs and "metadatas" in all_docs:
            for meta in all_docs["metadatas"]:
                ct = meta.get("clause_type", "")
                if ct:
                    chroma_types.append(normalize_clause_type(ct))
        report.append(f"Total entries in DB: {len(chroma_types)}")
        for k, v in Counter(chroma_types).most_common():
            report.append(f"  {k}: {v} ({v/len(chroma_types)*100:.1f}%)")
    except Exception as e:
        report.append(f"Error querying all Chroma documents: {e}")

    # Process test data for 2, 3, 4
    test_data = load_all_test_metadata()
    
    misclassified_examples = []
    lengths_by_pred = defaultdict(list)
    lengths_by_true = defaultdict(list)
    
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
                
                # Lengths
                lengths_by_pred[pred_type].append(len(text))
                lengths_by_true[gt_type].append(len(text))
                
                if pred_type == "Definition of Confidential Information" and gt_type != "Definition of Confidential Information":
                    misclassified_examples.append({
                        "text": text,
                        "true": gt_type,
                        "pred": pred_type,
                        "contract": contract_id
                    })
                    
    # 4. Average segment length
    report.append("\n=== 4. Average Segment Length by Category ===")
    report.append("By Predicted Category:")
    for k, v in sorted(lengths_by_pred.items()):
        report.append(f"  {k}: avg {np.mean(v):.1f} chars, min {np.min(v)}, max {np.max(v)} (count: {len(v)})")
        
    report.append("\nBy True Category:")
    for k, v in sorted(lengths_by_true.items()):
        report.append(f"  {k}: avg {np.mean(v):.1f} chars, min {np.min(v)}, max {np.max(v)} (count: {len(v)})")

    # 3. Clause vs Document level
    report.append("\n=== 3. Classification Granularity (Clause vs Document) ===")
    all_lengths = []
    for v in lengths_by_pred.values():
        all_lengths.extend(v)
    if all_lengths:
        report.append(f"  Overall average segment length: {np.mean(all_lengths):.1f} characters")
        report.append(f"  Overall median segment length: {np.median(all_lengths):.1f} characters")
        report.append(f"  Max segment length: {np.max(all_lengths)} characters")
        report.append(f"  Min segment length: {np.min(all_lengths)} characters")
        report.append("  Analysis: If avg is 500-2000 chars, it's operating on clause level. If >10k, it's operating on document level.")

    # 2. Top retrieved neighbors for misclassified clauses
    report.append("\n=== 2. Top Retrieved Neighbors for 20 Misclassified Clauses ===")
    random.seed(42)
    sample = random.sample(misclassified_examples, min(20, len(misclassified_examples)))
    
    for i, ex in enumerate(sample):
        text = ex['text']
        true_lbl = ex['true']
        
        kw_pred = classify_segment_keyword(text)
        
        # Query Chroma directly for top 3
        try:
            results = legal_clauses.query(query_texts=[text], n_results=3, include=["metadatas", "documents", "distances"])
            
            report.append(f"\n--- Example {i+1} ---")
            report.append(f"True Label: {true_lbl}")
            report.append(f"Keyword Output: {kw_pred}")
            report.append(f"Segment Length: {len(text)} chars")
            report.append(f"Text Snippet: {text[:150]}...")
            
            if results and results["metadatas"] and results["metadatas"][0]:
                report.append("Top 3 Retrieved Neighbors:")
                for j in range(len(results["metadatas"][0])):
                    meta = results["metadatas"][0][j]
                    doc = results["documents"][0][j]
                    dist = results["distances"][0][j]
                    ct = normalize_clause_type(meta.get("clause_type", "Unknown"))
                    report.append(f"  Neighbor {j+1}: {ct} (Dist: {dist:.4f})")
                    report.append(f"  Neighbor snippet: {doc[:100]}...")
        except Exception as e:
            report.append(f"Error querying chroma for example {i+1}: {e}")

    with open("investigation_report.txt", "w") as f:
        f.write("\n".join(report))

if __name__ == '__main__':
    main()
