import os
import sys
import re
import argparse
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.legalagent import LegalAgent
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, correct_match_id
)

def get_category_prefix(flag: str) -> str:
    """Extract category prefix: TERM_RF_03 -> TERM, EXCL_101 -> EXCL"""
    if not flag or flag == "UNKNOWN":
        return "UNKNOWN"
    return flag.split("_")[0]

def parse_agent_response(response: str) -> str:
    """
    Parses the playbook match ID from the LLM response string.
    Looks for Violation ID first, falls back to Position ID.
    """
    if not response or not isinstance(response, str):
        return "UNKNOWN"
        
    violation_match = re.search(r"Violation\s*:\s*([A-Z0-9_]+)", response, re.IGNORECASE)
    if violation_match:
        vid = violation_match.group(1).upper()
        if vid not in ("NONE", "N/A", "UNKNOWN"):
            return vid

    position_match = re.search(r"Position ID\s*:\s*([A-Z0-9_]+)", response, re.IGNORECASE)
    if position_match:
        pid = position_match.group(1).upper()
        if pid not in ("NONE", "N/A", "UNKNOWN"):
            return pid
            
    return "UNKNOWN"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0, help="Max clauses to evaluate (0 for all)")
    args = parser.parse_args()

    print("Initializing Agent for Evaluation...")
    try:
        agent = LegalAgent()
    except Exception as e:
        print(f"Failed to initialize agent: {e}")
        return

    test_data = load_all_test_metadata()

    exact_matches = 0
    correct_category_wrong_variant = 0
    wrong_category = 0
    total_evaluated = 0

    print(f"\nEvaluating Agentic Playbook Matching (Limit: {args.limit if args.limit else 'ALL'})...")
    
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
            gt_match_id = correct_match_id(clause.get("playbook_match_id") or "")
            
            if not alignment["matched"] or not alignment["matched_segment"]:
                continue

            question = f"Is this clause compliant with the playbook? {alignment['matched_segment']}"
            
            # Temporarily redirect stdout to suppress the agent's verbose print statements during eval
            original_stdout = sys.stdout
            try:
                sys.stdout = open(os.devnull, 'w')
                response = agent.ask(question)
            except Exception as e:
                response = ""
            finally:
                sys.stdout.close()
                sys.stdout = original_stdout
            
            pred_id = parse_agent_response(response)
            pred_id = correct_match_id(pred_id)
            
            gt_prefix = get_category_prefix(gt_match_id)
            pred_prefix = get_category_prefix(pred_id)

            total_evaluated += 1

            if pred_id == gt_match_id:
                exact_matches += 1
            elif pred_prefix == gt_prefix and gt_prefix != "UNKNOWN":
                correct_category_wrong_variant += 1
            else:
                wrong_category += 1
                
            if total_evaluated % 5 == 0:
                print(f"Processed {total_evaluated} clauses... (Exact: {exact_matches}, Category: {exact_matches+correct_category_wrong_variant})")

    agent.close()

    print("\n" + "="*50)
    print("AGENTIC PLAYBOOK FAILURE TAXONOMY")
    print("="*50)
    print(f"Total Evaluated Clauses: {total_evaluated}")
    
    if total_evaluated > 0:
        print(f"1. Exact Match: {exact_matches} ({exact_matches/total_evaluated*100:.1f}%)")
        print(f"2. Correct Category, Wrong Variant: {correct_category_wrong_variant} ({correct_category_wrong_variant/total_evaluated*100:.1f}%)")
        print(f"3. Wrong Category: {wrong_category} ({wrong_category/total_evaluated*100:.1f}%)")
        
        print("\n--- Accuracy Comparison ---")
        category_accuracy = (exact_matches + correct_category_wrong_variant) / total_evaluated
        exact_accuracy = exact_matches / total_evaluated
        print(f"A. Category-Level Playbook Accuracy: {category_accuracy*100:.1f}%")
        print(f"B. Exact Playbook Accuracy (End-to-End System): {exact_accuracy*100:.1f}%")
    else:
        print("No clauses were evaluated. Please check dataset, metadata, or API credentials.")

if __name__ == "__main__":
    main()
