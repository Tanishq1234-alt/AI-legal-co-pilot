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
LA_PREDICTIONS = os.path.join(OUTPUT_DIR, "legalagent_predictions_200.json")
PLAYBOOK_PATH = "/Users/prekshakreddy/Desktop/capstone_team_33/data/playbook/playbookv1.3.json"
REPORT_PATH = os.path.join(OUTPUT_DIR, "same_family_error_analysis.md")

def get_family(pb_id):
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

def get_pb_dict():
    pb_dict = {}
    with open(PLAYBOOK_PATH, "r") as f:
        playbook = json.load(f)
    for clause in playbook.get("clauses", []):
        cat = clause.get("clause_name")
        if "standard_position" in clause and clause["standard_position"]["id"] != "N/A":
            pb_dict[clause["standard_position"]["id"]] = f"[Standard Position] {cat}: {clause['standard_position']['text']}"
        if "fallback_position" in clause and clause["fallback_position"]["id"] != "N/A":
            pb_dict[clause["fallback_position"]["id"]] = f"[Fallback Position] {cat}: {clause['fallback_position']['text']}"
        for rf in clause.get("red_flags", []):
            if rf["id"] != "N/A":
                pb_dict[rf["id"]] = f"[Red Flag - {rf['severity'].upper()}] {cat}: {rf['name']} - {rf['description']}"
    return pb_dict

PROMPT_TEMPLATE = """You are an expert Legal AI Analyst conducting a root-cause error analysis on a Legal AI system.
The system predicted the correct Playbook Family, but selected the WRONG specific Playbook ID.

CLAUSE TEXT:
"{clause_text}"

GROUND TRUTH PLAYBOOK (Correct):
ID: {gt_id}
Definition: {gt_def}

PREDICTED PLAYBOOK (Incorrect):
ID: {pred_id}
Definition: {pred_def}

Your task is to classify this error into EXACTLY ONE of the following root-cause buckets:
A. Standard vs Fallback Confusion (System confused the standard vs fallback positions)
B. Risk Severity Confusion (System confused a red flag with a standard position, or confused red flags of different severities)
C. Similar Legal Language (The definitions of both positions are semantically very similar, causing confusion)
D. Multiple Applicable Positions (The clause text actually contains BOTH issues, making both technically applicable, but GT expects one)
E. Prompt Context Competition (System likely got distracted because both were in the context window)
F. Other (None of the above fit cleanly)

Respond in STRICT JSON format:
{{
  "bucket": "<A, B, C, D, E, or F>",
  "bucket_name": "<Name of the bucket>",
  "explanation": "<1-sentence concise explanation of WHY it belongs in this bucket based on the clause text>"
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
    with open(SELECTED_PATH, "r") as f:
        selected = json.load(f)
        
    with open(LA_PREDICTIONS, "r") as f:
        la_preds = {c["clause_id"]: c["ai_playbook_id"] for c in json.load(f)["clauses"]}
        
    pb_dict = get_pb_dict()
    
    # Isolate Same-Family Errors
    errors = []
    for c in selected:
        cid = c["clause_id"]
        gt_pb = c["gt_playbook_match_id"]
        la_pred = la_preds.get(cid, "ERROR")
        
        if gt_pb == "NONE" or la_pred == "ERROR": continue
        
        if gt_pb != la_pred and get_family(gt_pb) == get_family(la_pred):
            errors.append({
                "cid": cid,
                "text": c["raw_clause_text"],
                "gt_id": gt_pb,
                "gt_def": pb_dict.get(gt_pb, "Unknown Definition"),
                "pred_id": la_pred,
                "pred_def": pb_dict.get(la_pred, "Unknown Definition")
            })
            
    print(f"Found {len(errors)} Same-Family Errors.")
    
    if not GROQ_API_KEY:
        print("Error: GROQ_API_KEY is not set.")
        sys.exit(1)
        
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.0,
        api_key=GROQ_API_KEY
    )
    
    results = []
    bucket_counts = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0, "F": 0}
    bucket_names = {
        "A": "Standard vs Fallback Confusion",
        "B": "Risk Severity Confusion",
        "C": "Similar Legal Language",
        "D": "Multiple Applicable Positions",
        "E": "Prompt Context Competition",
        "F": "Other"
    }
    
    for err in tqdm(errors):
        prompt = PROMPT_TEMPLATE.format(
            clause_text=err["text"],
            gt_id=err["gt_id"],
            gt_def=err["gt_def"],
            pred_id=err["pred_id"],
            pred_def=err["pred_def"]
        )
        
        max_retries = 3
        pred_obj = None
        for attempt in range(max_retries):
            try:
                resp = llm.invoke([HumanMessage(content=prompt)])
                pred_obj = extract_json(resp.content)
                bucket = pred_obj.get("bucket", "F")[0] # Get first letter
                if bucket not in bucket_counts: bucket = "F"
                pred_obj["bucket"] = bucket
                break
            except Exception as e:
                err_str = str(e).lower()
                if "429" in err_str or "rate" in err_str:
                    time.sleep(10 * (2**attempt))
                else:
                    time.sleep(2)
        
        if not pred_obj:
            pred_obj = {"bucket": "F", "bucket_name": "Other", "explanation": "Error calling LLM."}
            
        bucket_counts[pred_obj["bucket"]] += 1
        
        results.append({
            "cid": err["cid"],
            "gt_id": err["gt_id"],
            "gt_def": err["gt_def"],
            "pred_id": err["pred_id"],
            "pred_def": err["pred_def"],
            "bucket": pred_obj["bucket"],
            "bucket_name": bucket_names[pred_obj["bucket"]],
            "explanation": pred_obj.get("explanation", "")
        })
        
    # Generate Report
    with open(REPORT_PATH, "w") as f:
        f.write("# Same-Family Playbook Error Analysis\n\n")
        f.write("## Quantitative Breakdown\n\n")
        f.write(f"Total Same-Family Errors Analyzed: {len(errors)}\n\n")
        
        f.write("| Root Cause Bucket | Count | Percentage |\n")
        f.write("|---|---|---|\n")
        for k in sorted(bucket_counts.keys()):
            pct = (bucket_counts[k] / len(errors)) * 100 if errors else 0
            f.write(f"| **{k}. {bucket_names[k]}** | {bucket_counts[k]} | {pct:.1f}% |\n")
            
        f.write("\n## Representative Examples\n\n")
        
        # Display 20 representative examples (or all if < 20)
        display_limit = min(20, len(results))
        for i, res in enumerate(results[:display_limit]):
            f.write(f"### Example {i+1}: Clause {res['cid']}\n")
            f.write(f"- **Error:** `{res['gt_id']}` → `{res['pred_id']}`\n")
            f.write(f"- **Classification:** {res['bucket']}. {res['bucket_name']}\n")
            f.write(f"- **Analysis:** {res['explanation']}\n\n")
            f.write(f"<details>\n<summary>View Definitions</summary>\n\n")
            f.write(f"**Ground Truth:** {res['gt_def']}\n\n")
            f.write(f"**Predicted:** {res['pred_def']}\n\n")
            f.write(f"</details>\n\n---\n")
            
    print(f"Analysis complete! Saved to {REPORT_PATH}")

if __name__ == "__main__":
    main()
