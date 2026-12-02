import os
import sys
import json
import time
from langchain_groq import ChatGroq

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
SELECTED_PATH = os.path.join(OUTPUT_DIR, "llm_judge_200_selected_full.json")
RESULTS_PATH = os.path.join(OUTPUT_DIR, "llm_playbook_predictions_200.json")
PLAYBOOK_PATH = "/Users/prekshakreddy/Desktop/capstone_team_33/data/playbook/playbookv1.3.json"

def get_playbook_text():
    with open(PLAYBOOK_PATH, "r") as f:
        pb = json.load(f)
        
    text = "### FULL PLAYBOOK CATALOG\n\n"
    for cat in pb.get("clauses", []):
        text += f"==== CATEGORY: {cat.get('clause_name', 'Unknown')} ====\n"
        
        # Standard Position
        sp = cat.get("standard_position", {})
        if sp and sp.get("id") != "N/A":
            text += f"ID: {sp.get('id')}\n"
            text += f"Type: Standard Position (Risk: LOW)\n"
            text += f"Description/Text: {sp.get('text', '')}\n\n"
            
        # Fallback Position
        fp = cat.get("fallback_position", {})
        if fp and fp.get("id") != "N/A":
            text += f"ID: {fp.get('id')}\n"
            text += f"Type: Fallback Position (Risk: MEDIUM)\n"
            text += f"Description/Text: {fp.get('text', '')}\n\n"
            
        # Red Flags
        for rf in cat.get("red_flags", []):
            text += f"ID: {rf['id']}\n"
            text += f"Name: {rf.get('name', '')}\n"
            text += f"Type: Red Flag (Risk: {rf.get('severity', 'HIGH').upper()})\n"
            text += f"Description: {rf.get('description', '')}\n\n"
            
    return text

def get_prompt_template(playbook_text):
    return f"""You are an expert legal AI analyzing an NDA clause.

You must categorize the clause, evaluate its risk, and match it to a specific Playbook ID from the provided catalog.

### NDA CATEGORIES
- Definition of Confidential Information
- Exclusions from Confidentiality (Carve-Outs)
- Term of Confidentiality (Duration)
- Permitted Use (Purpose)
- Governing Law & Jurisdiction
- Handling of Affiliates
- Return or Destruction of Information
- Policy: Unrecognized Clauses

### RISK DEFINITIONS
- LOW: Compliant with standard or fallback positions.
- MEDIUM: Acceptable but non-standard deviation.
- HIGH: Significant risk requiring mitigation.
- CRITICAL: Deal-breaker, severe risk.
- OUT OF SCOPE: Does not match any recognized substantive category (use Policy: Unrecognized Clauses).

{playbook_text}

### TASK
Analyze the following clause and output a JSON object containing EXACTLY four keys (do not include any text outside the JSON):
{{
  "Category": "(One of the exact category strings above)",
  "Risk": "(LOW, MEDIUM, HIGH, CRITICAL, or OUT OF SCOPE)",
  "Playbook_ID": "(The EXACT playbook ID from the catalog that this clause maps to, e.g. CI_DEF_100, TERM_RF_01. If none fits, use UNR_RF_01)",
  "Explanation": "(A short reasoning for your decision)"
}}

### CLAUSE TEXT
{{clause_text}}
"""

def main():
    if not os.path.exists(SELECTED_PATH):
        print(f"Error: {SELECTED_PATH} not found.")
        sys.exit(1)
        
    with open(SELECTED_PATH, "r") as f:
        selected = json.load(f)
        
    pb_text = get_playbook_text()
    prompt_template = get_prompt_template(pb_text)
    
    print("Initializing LLM (llama-3.3-70b-versatile)...")
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.0)
    
    results = []
    total = len(selected)
    
    print(f"Starting LLM+Playbook predictions for {total} clauses...")
    
    for i, clause in enumerate(selected):
        print(f"\n[{i+1}/{total}] Processing {clause['clause_id']}...")
        
        prompt = prompt_template.replace("{clause_text}", clause['raw_clause_text'])
        
        max_attempts = 3
        attempt = 1
        valid = False
        parsed = None
        
        while attempt <= max_attempts and not valid:
            try:
                response = llm.invoke(prompt)
                
                text = response.content
                if "```json" in text:
                    text = text.split("```json")[1].split("```")[0]
                elif "```" in text:
                    text = text.split("```")[1].split("```")[0]
                    
                parsed_json = json.loads(text.strip())
                
                # Check required keys
                if "Category" not in parsed_json or "Risk" not in parsed_json or "Playbook_ID" not in parsed_json:
                    raise ValueError("Missing required fields")
                    
                parsed = parsed_json
                valid = True
            except Exception as e:
                print(f"  Attempt {attempt} failed: {e}")
                attempt += 1
                time.sleep(2)
                
        if valid:
            print(f"  Success (Risk: {parsed.get('Risk')}, ID: {parsed.get('Playbook_ID')})")
        else:
            print("  FAILED after max retries!")
            parsed = {"Category": "ERROR", "Risk": "ERROR", "Playbook_ID": "ERROR", "Explanation": "Failed to generate valid JSON"}
            
        result = {
            "clause_id": clause["clause_id"],
            "contract_id": clause["contract_id"],
            "clause_idx": clause["clause_idx"],
            "raw_clause_text": clause["raw_clause_text"],
            "gt_category": clause["normalised_category"],
            "gt_risk": clause["gt_risk_level"],
            "gt_playbook_id": clause["gt_playbook_match_id"],
            
            "ai_category": parsed.get("Category", ""),
            "ai_risk": parsed.get("Risk", "").upper(),
            "ai_playbook_id": parsed.get("Playbook_ID", ""),
            "ai_explanation": parsed.get("Explanation", ""),
        }
        
        results.append(result)
        time.sleep(1) # rate limiting
        
    with open(RESULTS_PATH, "w") as f:
        json.dump({
            "total_clauses": len(results),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "clauses": results,
        }, f, indent=2)
        
    print(f"\nDone! Saved to {RESULTS_PATH}")

if __name__ == "__main__":
    main()
