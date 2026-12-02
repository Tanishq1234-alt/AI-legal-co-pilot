import os
import sys
import json
import time
from tqdm import tqdm

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from src.legalagent import LegalAgent
from evaluation.run_legalagent_predictions import parse_agent_response, load_playbook_lookup

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
SELECTED_PATH = os.path.join(OUTPUT_DIR, "llm_judge_200_selected_full.json")

class AblatedLegalAgent(LegalAgent):
    def __init__(self, mode="E"):
        super().__init__()
        self.mode = mode
        
    def retrieve_vector_context(self, q, fetch_k=10, top_k=5):
        if self.mode in ["B", "C", "D"]:
            return "No relevant clauses found in the vector database."
        return super().retrieve_vector_context(q, fetch_k, top_k)
        
    def retrieve_graph_context(self, q):
        if self.mode in ["C"]:
            return "No matching playbook rules found in graph."
        return super().retrieve_graph_context(q)
        
    def retrieve_remediation_context(self, q):
        if self.mode in ["C"]:
            return "PLAYBOOK APPROVED LANGUAGE:\nNo pre-approved positions found.\n"
        return super().retrieve_remediation_context(q)
        
    def retrieve_semantic_playbook_context(self, q, top_k=3):
        if self.mode in ["B"]:
            return "PLAYBOOK APPROVED LANGUAGE (semantic):\nNo relevant entries found.\n"
        return super().retrieve_semantic_playbook_context(q, top_k)

def is_valid(parsed):
    if not parsed: return False
    return all(parsed.get(k) for k in [
        "predicted_clause_type", 
        "predicted_risk", 
        "predicted_playbook_id", 
        "predicted_playbook_title", 
        "full_explanation"
    ])

def run_mode(mode_letter, clauses, playbook_lookup):
    print(f"\n========== RUNNING MODE {mode_letter} ==========")
    agent = AblatedLegalAgent(mode=mode_letter)
    
    results = []
    
    for clause in tqdm(clauses, desc=f"Mode {mode_letter}"):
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
                sys.stdout.close()
                sys.stdout = original_stdout
            except Exception as e:
                if sys.stdout != original_stdout:
                    sys.stdout.close()
                    sys.stdout = original_stdout
                err_str = str(e).lower()
                if "429" in err_str or "rate" in err_str or "quota" in err_str:
                    time.sleep(10 * (2 ** attempt))
                    attempt += 1
                    continue
                else:
                    response = f"ERROR: {str(e)}"
                
            parsed = parse_agent_response(response)
            
            if parsed:
                pred_id = parsed.get("predicted_playbook_id")
                if pred_id and pred_id in playbook_lookup:
                    pb_info = playbook_lookup[pred_id]
                    if not parsed.get("predicted_playbook_title"):
                        parsed["predicted_playbook_title"] = pb_info["title"]
                    if not parsed.get("predicted_guidance"):
                        parsed["predicted_guidance"] = pb_info["guidance"]
                    
            if is_valid(parsed):
                valid = True
            else:
                attempt += 1
                time.sleep(2)
                
        if not parsed:
            parsed = {
                "predicted_clause_type": "ERROR",
                "predicted_risk": "ERROR",
                "predicted_playbook_id": "ERROR",
                "predicted_playbook_title": "ERROR",
                "predicted_guidance": "ERROR",
                "full_explanation": "ERROR"
            }
                
        results.append({
            "clause_id": clause["clause_id"],
            "contract_id": clause["contract_id"],
            "clause_idx": clause["clause_idx"],
            "raw_clause_text": clause["raw_clause_text"],
            "alignment_similarity": clause["alignment_similarity"],
            "gt_category": clause["normalised_category"],
            "gt_risk": clause["gt_risk_level"],
            "gt_playbook_id": clause["gt_playbook_match_id"],
            "gt_analysis_summary": clause["gt_analysis_summary"],
            
            "ai_category": parsed.get("predicted_clause_type", "ERROR"),
            "ai_risk": parsed.get("predicted_risk", "ERROR"),
            "ai_playbook_id": parsed.get("predicted_playbook_id", "ERROR"),
            "ai_playbook_title": parsed.get("predicted_playbook_title", "ERROR"),
            "ai_guidance": parsed.get("predicted_guidance", "ERROR"),
            "ai_explanation": parsed.get("full_explanation", "ERROR"),
        })
        time.sleep(1) # Base rate limit
        
        # Save checkpoints just in case
        if len(results) % 20 == 0:
            out_path = os.path.join(OUTPUT_DIR, f"ablation_mode_{mode_letter.lower()}_200.json")
            with open(out_path, "w") as f:
                json.dump({
                    "mode": mode_letter,
                    "total_clauses": len(results),
                    "clauses": results,
                }, f, indent=2)
        
    agent.close()
    
    out_path = os.path.join(OUTPUT_DIR, f"ablation_mode_{mode_letter.lower()}_200.json")
    with open(out_path, "w") as f:
        json.dump({
            "mode": mode_letter,
            "total_clauses": len(results),
            "clauses": results,
        }, f, indent=2)
    print(f"\nSaved Mode {mode_letter} to {out_path}")

def main():
    if not os.environ.get("GROQ_API_KEY"):
        print("GROQ_API_KEY not set.")
        sys.exit(1)
        
    with open(SELECTED_PATH, "r") as f:
        clauses = json.load(f)
        
    playbook_lookup = load_playbook_lookup()
    
    for mode in ["B", "C", "D"]:
        out_path = os.path.join(OUTPUT_DIR, f"ablation_mode_{mode.lower()}_200.json")
        # Ensure we don't skip if it was only partially completed (checked by total_clauses)
        if os.path.exists(out_path):
            with open(out_path, "r") as f:
                data = json.load(f)
                if len(data.get("clauses", [])) == len(clauses):
                    print(f"Mode {mode} already completed. Skipping.")
                    continue
            print(f"Mode {mode} partially completed or missing. Rerunning...")
            
        run_mode(mode, clauses, playbook_lookup)

if __name__ == "__main__":
    main()
