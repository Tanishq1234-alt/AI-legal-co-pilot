import sys
import numpy as np
from collections import Counter

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, connect_chromadb, normalize_clause_type
)
from evaluation.eval_clause_classification import (
    SUPPORTED_CATEGORIES, classify_segment_keyword
)

def main():
    print("Running Distance Investigation...")
    _, legal_clauses, _ = connect_chromadb()
    test_data = load_all_test_metadata()
    
    # Hybrid stats
    hybrid_agree = 0
    hybrid_disagree = 0
    
    # Distance lists
    dist_correct = []
    dist_incorrect = []
    dist_unrecognized = []
    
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
                segment_text = alignment["matched_segment"]
                
                # 1. Keyword prediction
                kw_pred = classify_segment_keyword(segment_text)
                
                # 2. ChromaDB prediction and distance
                chroma_pred = "Policy: Unrecognized Clauses"
                top1_dist = -1.0
                
                results = legal_clauses.query(
                    query_texts=[segment_text],
                    n_results=5,
                    include=["metadatas", "distances"]
                )
                
                if results["metadatas"] and results["metadatas"][0]:
                    types = []
                    for meta in results["metadatas"][0]:
                        ct = meta.get("clause_type", "")
                        if ct:
                            types.append(normalize_clause_type(ct))
                            
                    if types:
                        chroma_pred = Counter(types).most_common(1)[0][0]
                        top1_dist = results["distances"][0][0]  # first distance
                
                # Hybrid Logic Stats
                if kw_pred == chroma_pred:
                    hybrid_agree += 1
                else:
                    hybrid_disagree += 1
                    
                # Distance Stats
                if top1_dist >= 0:
                    if gt_type == "Policy: Unrecognized Clauses":
                        dist_unrecognized.append(top1_dist)
                    
                    if chroma_pred == gt_type:
                        dist_correct.append(top1_dist)
                    else:
                        dist_incorrect.append(top1_dist)
                        
    print("\n" + "="*40)
    print("HYBRID CLASSIFIER LOGIC STATS")
    print("="*40)
    total_hybrid = hybrid_agree + hybrid_disagree
    print(f"Total evaluations: {total_hybrid}")
    print(f"Keyword and Chroma agree: {hybrid_agree} ({hybrid_agree/total_hybrid*100:.1f}%)")
    print(f"Keyword and Chroma disagree: {hybrid_disagree} ({hybrid_disagree/total_hybrid*100:.1f}%)")
    print("Conflict resolution: The current logic ALWAYS ignores Keyword when they disagree and returns ChromaDB. This is why their metrics are identical.")
    
    print("\n" + "="*40)
    print("CHROMADB DISTANCE DISTRIBUTIONS")
    print("="*40)
    
    def print_stats(name, dists):
        if not dists:
            print(f"{name}: No data")
            return
        print(f"--- {name} (N={len(dists)}) ---")
        print(f"  Mean: {np.mean(dists):.4f}")
        print(f"  Median: {np.median(dists):.4f}")
        print(f"  Min: {np.min(dists):.4f}")
        print(f"  Max: {np.max(dists):.4f}")
        print(f"  90th percentile: {np.percentile(dists, 90):.4f}")
        print(f"  75th percentile: {np.percentile(dists, 75):.4f}")
        print(f"  25th percentile: {np.percentile(dists, 25):.4f}")
        print(f"  10th percentile: {np.percentile(dists, 10):.4f}")

    print_stats("Correct Predictions", dist_correct)
    print_stats("Incorrect Predictions", dist_incorrect)
    print_stats("Ground Truth = Unrecognized Clauses", dist_unrecognized)

if __name__ == "__main__":
    main()
