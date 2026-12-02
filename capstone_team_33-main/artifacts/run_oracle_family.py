import os
import sys
import json
import time
from tqdm import tqdm
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
SELECTED_PATH = os.path.join(OUTPUT_DIR, "llm_judge_200_selected_full.json")
PLAYBOOK_PATH = "/Users/prekshakreddy/Desktop/capstone_team_33/data/playbook/playbookv1.3.json"
ORACLE_PREDICTIONS = os.path.join(OUTPUT_DIR, "oracle_family_predictions_200.json")

def get_family_key(pb_id):
    if not pb_id or pb_id in ["N/A", "NONE", "ERROR"]: return "NONE"
    if pb_id.startswith("CI_"): return "CI"
    if pb_id.startswith("TERM_"): return "TERM"
    if pb_id.startswith("AFFL_"): return "AFFL"
    if pb_id.startswith("GOV_") or pb_id.startswith("GLJ_"): return "GOV"
    if pb_id.startswith("USE_") or pb_id.startswith("PURP_"): return "USE"
    if pb_id.startswith("EXCL_") or pb_id.startswith("CARV_"): return "EXCL"
    if pb_id.startswith("RET_") or pb_id.startswith("RETURN_"): return "RET"
    if pb_id.startswith("UNR_"): return "UNR"
    return pb_id.split("_")[0]

def build_family_contexts():
    with open(PLAYBOOK_PATH, "r") as f:
        playbook = json.load(f)
        
    family_contexts = {}
    
    for clause in playbook.get("clauses", []):
        cat = clause.get("clause_name")
        family_str = ""
        all_ids = []
        if "standard_position" in clause and clause["standard_position"]["id"] != "N/A":
            all_ids.append(clause["standard_position"]["id"])
            family_str += f"- [Standard Position] {cat} (ID: {clause['standard_position']['id']})\n  Text: \"{clause['standard_position']['text']}\"\n\n"
            
        if "fallback_position" in clause and clause["fallback_position"]["id"] != "N/A":
            all_ids.append(clause["fallback_position"]["id"])
            family_str += f"- [Fallback Position] {cat} (ID: {clause['fallback_position']['id']})\n  Text: \"{clause['fallback_position']['text']}\"\n\n"
            
        for rf in clause.get("red_flags", []):
            if rf["id"] != "N/A":
                all_ids.append(rf["id"])
                family_str += f"- [{rf['severity'].upper()}] {cat}: {rf['name']} (ID: {rf['id']})\n  Description: {rf['description']}\n\n"
                
        if all_ids:
            family_key = get_family_key(all_ids[0])
            family_contexts[family_key] = family_str
            
    return family_contexts

PROMPT_TEMPLATE = """You are an expert Legal AI Analyst evaluating a Non-Disclosure Agreement (NDA).

Your task is to analyze the following clause and predict its risk and the corresponding Playbook ID from the provided candidate list.

AVAILABLE PLAYBOOK CANDIDATES:
{candidates}

CLAUSE TEXT:
"{clause_text}"

INSTRUCTIONS:
1. Review the clause text carefully.
2. Select the SINGLE most appropriate Playbook ID from the list of available candidates.
3. If it perfectly matches a Standard or Fallback position, select that ID.
4. If it violates the playbook, select the most severe applicable Red Flag ID.
5. Return your response in STRICT JSON format. Do not include any other text or markdown outside the JSON object.

EXPECTED JSON FORMAT:
{{
  "category": "<String - The broad category of the clause>",
  "risk_severity": "<String - LOW, MEDIUM, HIGH, or CRITICAL>",
  "playbook_id": "<String - The exact ID chosen from the candidates>"
}}
"""

def extract_json(response_content):
    content = response_content.strip()
    if content.startswith("```json"):
        content = content[7:]
    if content.startswith("```"):
        content = content[3:]
    if content.endswith("```"):
        content = content[:-3]
    return json.loads(content.strip())

def main():
    if not GROQ_API_KEY:
        print("Error: GROQ_API_KEY is not set.")
        sys.exit(1)
        
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.0,
        api_key=GROQ_API_KEY
    )
    
    with open(SELECTED_PATH, "r") as f:
        clauses = json.load(f)
        
    family_contexts = build_family_contexts()
    
    results = {"metadata": {"experiment": "oracle_family"}, "clauses": []}
    
    print(f"Running Oracle Family inference on {len(clauses)} clauses...")
    
    for clause in tqdm(clauses):
        cid = clause["clause_id"]
        gt_pb = clause["gt_playbook_match_id"]
        text = clause["raw_clause_text"]
        
        family_key = get_family_key(gt_pb)
        candidates_str = family_contexts.get(family_key, "No candidates found for this family.")
        
        prompt = PROMPT_TEMPLATE.format(candidates=candidates_str, clause_text=text)
        
        max_retries = 5
        pred_obj = None
        for attempt in range(max_retries):
            try:
                response = llm.invoke([HumanMessage(content=prompt)])
                pred_obj = extract_json(response.content)
                
                # Check if hallucinated
                if "playbook_id" not in pred_obj:
                    raise ValueError("Missing playbook_id")
                    
                break
            except Exception as e:
                err_str = str(e).lower()
                if "429" in err_str or "rate" in err_str or "quota" in err_str:
                    wait_time = 10 * (2 ** attempt)
                    print(f"Rate limit. Waiting {wait_time}s...")
                    time.sleep(wait_time)
                elif "json" in err_str or "expecting value" in err_str:
                    print(f"JSON Parse error. Retrying...")
                    time.sleep(2)
                else:
                    print(f"LLM Error: {e}")
                    time.sleep(5)
        
        if not pred_obj:
            pred_obj = {
                "category": "ERROR",
                "risk_severity": "ERROR",
                "playbook_id": "ERROR"
            }
            
        results["clauses"].append({
            "clause_id": cid,
            "raw_clause_text": text,
            "gt_playbook_match_id": gt_pb,
            "ai_playbook_id": pred_obj.get("playbook_id", "ERROR"),
            "ai_category": pred_obj.get("category", "ERROR"),
            "ai_risk": pred_obj.get("risk_severity", "ERROR")
        })
        
        # Save incrementally
        with open(ORACLE_PREDICTIONS, "w") as f:
            json.dump(results, f, indent=2)

    print(f"Finished. Saved to {ORACLE_PREDICTIONS}")

if __name__ == "__main__":
    main()
