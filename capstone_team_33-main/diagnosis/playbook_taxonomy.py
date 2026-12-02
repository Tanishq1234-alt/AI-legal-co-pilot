import os
import sys

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, correct_match_id, connect_chromadb
)

def get_category_prefix(flag: str) -> str:
    """Extract category prefix: TERM_RF_03 -> TERM, EXCL_101 -> EXCL"""
    if not flag or flag == "UNKNOWN":
        return "UNKNOWN"
    return flag.split("_")[0]

def predict_playbook_chromadb(segment_text: str, playbook_collection, n_results: int = 1) -> str:
    try:
        total = playbook_collection.count()
        if total == 0:
            return "UNKNOWN"
        results = playbook_collection.query(
            query_texts=[segment_text],
            n_results=1,
            include=["metadatas"]
        )
        if results["metadatas"] and results["metadatas"][0]:
            return results["metadatas"][0][0].get("position_id", "UNKNOWN")
    except Exception:
        pass
    return "UNKNOWN"

def main():
    print("Loading databases and test metadata...")
    _, _, playbook_positions = connect_chromadb()
    test_data = load_all_test_metadata()

    exact_matches = 0
    correct_category_wrong_variant = 0
    wrong_category = 0
    total_evaluated = 0

    print("Running playbook failure taxonomy analysis...")
    for contract_id, metadata in test_data:
        clause_mapping = metadata.get("clause_mapping", [])
        if not clause_mapping:
            continue

        raw_text = load_contract_text(contract_id)
        segments = segment_contract_text(raw_text)
        if not segments:
            continue

        alignments = align_segments_to_clauses(segments, clause_mapping)

        for alignment in alignments:
            clause = clause_mapping[alignment["clause_idx"]]
            gt_match_id = correct_match_id(clause.get("playbook_match_id", ""))
            
            if not alignment["matched"] or not alignment["matched_segment"]:
                continue

            pred_top1 = predict_playbook_chromadb(alignment["matched_segment"], playbook_positions)
            pred_top1 = correct_match_id(pred_top1)
            
            gt_prefix = get_category_prefix(gt_match_id)
            pred_prefix = get_category_prefix(pred_top1)

            total_evaluated += 1

            if pred_top1 == gt_match_id:
                exact_matches += 1
            elif pred_prefix == gt_prefix and gt_prefix != "UNKNOWN":
                correct_category_wrong_variant += 1
            else:
                wrong_category += 1

    print("\n" + "="*50)
    print("PLAYBOOK FAILURE TAXONOMY")
    print("="*50)
    print(f"Total Evaluated Clauses: {total_evaluated}")
    print(f"1. Exact Match: {exact_matches} ({exact_matches/total_evaluated*100:.1f}%)")
    print(f"2. Correct Category, Wrong Variant: {correct_category_wrong_variant} ({correct_category_wrong_variant/total_evaluated*100:.1f}%)")
    print(f"3. Wrong Category: {wrong_category} ({wrong_category/total_evaluated*100:.1f}%)")
    
    print("\n--- Accuracy Comparison ---")
    category_accuracy = (exact_matches + correct_category_wrong_variant) / total_evaluated
    exact_accuracy = exact_matches / total_evaluated
    print(f"A. Category-Level Playbook Accuracy: {category_accuracy*100:.1f}%")
    print(f"B. Exact Playbook Accuracy (Baseline): {exact_accuracy*100:.1f}%")
    print(f"   Gap (Category vs Exact): {(category_accuracy - exact_accuracy)*100:.1f}%")

if __name__ == "__main__":
    main()
