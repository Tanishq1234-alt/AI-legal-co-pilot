import os
import sys
import json
import time
from collections import Counter

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.run_legalagent_predictions import parse_agent_response, load_playbook_lookup
from src.legalagent import LegalAgent

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
SELECTED_PATH = os.path.join(OUTPUT_DIR, "llm_judge_200_selected_full.json")
RESULTS_PATH = os.path.join(OUTPUT_DIR, "legalagent_predictions_200.json")

def is_valid(parsed):
    return all(parsed.get(k) for k in [
        "predicted_clause_type", 
        "predicted_risk", 
        "predicted_playbook_id", 
        "predicted_playbook_title", 
        "full_explanation"
    ])

def main():
    if not os.path.exists(SELECTED_PATH):
        print(f"Error: {SELECTED_PATH} not found.")
        sys.exit(1)
        
    with open(SELECTED_PATH, "r") as f:
        selected = json.load(f)
        
    print("Loading playbook...")
    playbook_lookup = load_playbook_lookup()
    
    print("Initializing LegalAgent...")
    agent = LegalAgent()
    
    results = []
    
    success_count = 0
    failure_count = 0
    retry_count = 0
    
    total = len(selected)
    
    print(f"Starting predictions for {total} clauses...")
    
    for i, clause in enumerate(selected):
        print(f"\n[{i+1}/{total}] Processing {clause['clause_id']}...")
        question = (
            f"Is this clause compliant with the playbook? "
            f"Analyze this clause: {clause['raw_clause_text']}"
        )
        
        max_attempts = 3
        attempt = 1
        valid = False
        parsed = None
        
        while attempt <= max_attempts and not valid:
            original_stdout = sys.stdout
            try:
                sys.stdout = open(os.devnull, 'w')
                response = agent.ask(question)
            except Exception as e:
                response = f"ERROR: {str(e)}"
            finally:
                sys.stdout.close()
                sys.stdout = original_stdout
                
            parsed = parse_agent_response(response)
            
            pred_id = parsed["predicted_playbook_id"]
            if pred_id and pred_id in playbook_lookup:
                pb_info = playbook_lookup[pred_id]
                if not parsed["predicted_playbook_title"]:
                    parsed["predicted_playbook_title"] = pb_info["title"]
                if not parsed["predicted_guidance"]:
                    parsed["predicted_guidance"] = pb_info["guidance"]
                    
            if is_valid(parsed):
                valid = True
            else:
                print(f"  Attempt {attempt} failed validation (missing fields). Retrying...")
                retry_count += 1
                attempt += 1
                time.sleep(2)
                
        if valid:
            success_count += 1
            print(f"  Success (Risk: {parsed['predicted_risk']}, ID: {parsed['predicted_playbook_id']})")
        else:
            failure_count += 1
            print("  FAILED after max retries!")
            
        result = {
            "clause_id": clause["clause_id"],
            "contract_id": clause["contract_id"],
            "clause_idx": clause["clause_idx"],
            "raw_clause_text": clause["raw_clause_text"],
            "alignment_similarity": clause["alignment_similarity"],
            "gt_category": clause["normalised_category"],
            "gt_risk": clause["gt_risk_level"],
            "gt_playbook_id": clause["gt_playbook_match_id"],
            "gt_analysis_summary": clause["gt_analysis_summary"],
            
            "ai_category": parsed["predicted_clause_type"],
            "ai_risk": parsed["predicted_risk"],
            "ai_playbook_id": parsed["predicted_playbook_id"],
            "ai_playbook_title": parsed["predicted_playbook_title"],
            "ai_guidance": parsed["predicted_guidance"],
            "ai_explanation": parsed["full_explanation"],
        }
        
        results.append(result)
        time.sleep(1) # rate limiting
        
    agent.close()
    
    # Save raw outputs
    with open(RESULTS_PATH, "w") as f:
        json.dump({
            "total_clauses": len(results),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "clauses": results,
        }, f, indent=2)
        
    # QC Summary
    oos_count = sum(1 for r in results if r["ai_risk"] == "OUT OF SCOPE")
    ai_cats = Counter(r["ai_category"] for r in results)
    ai_risks = Counter(r["ai_risk"] for r in results)
    
    print("\n" + "="*50)
    print(" PREDICTION QC SUMMARY")
    print("="*50)
    print(f"Total processed: {total}")
    print(f"Total successful predictions: {success_count}")
    print(f"Total failed predictions: {failure_count}")
    print(f"Total retries: {retry_count}")
    print(f"Number of OUT OF SCOPE predictions: {oos_count}")
    
    print("\nPrediction Category Distribution:")
    for cat, count in ai_cats.most_common():
        print(f"  {cat}: {count}")
        
    print("\nPrediction Risk Distribution:")
    for risk, count in ai_risks.most_common():
        print(f"  {risk}: {count}")
        
if __name__ == "__main__":
    main()
