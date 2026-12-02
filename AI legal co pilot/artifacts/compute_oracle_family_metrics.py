import os
import sys
import json
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLAYBOOK_PATH = "/Users/prekshakreddy/Desktop/capstone_team_33/data/playbook/playbookv1.3.json"
OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
ORACLE_PREDICTIONS = os.path.join(OUTPUT_DIR, "oracle_family_predictions_200.json")
REPORT_PATH = os.path.join(OUTPUT_DIR, "oracle_family_report.md")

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

def get_risk_mapping():
    mapping = {}
    with open(PLAYBOOK_PATH, "r") as f:
        playbook = json.load(f)
    for clause in playbook.get("clauses", []):
        if "standard_position" in clause and clause["standard_position"]["id"] != "N/A":
            mapping[clause["standard_position"]["id"]] = "LOW"
        if "fallback_position" in clause and clause["fallback_position"]["id"] != "N/A":
            mapping[clause["fallback_position"]["id"]] = "LOW"
        for rf in clause.get("red_flags", []):
            if rf["id"] != "N/A":
                mapping[rf["id"]] = rf["severity"].upper()
    return mapping

def main():
    if not os.path.exists(ORACLE_PREDICTIONS):
        print(f"Error: {ORACLE_PREDICTIONS} not found.")
        sys.exit(1)
        
    with open(ORACLE_PREDICTIONS, "r") as f:
        oracle_data = json.load(f)["clauses"]
        
    risk_mapping = get_risk_mapping()
        
    exact_match = 0
    family_match = 0
    risk_match = 0
    total = len(oracle_data)
    
    for c in oracle_data:
        gt_pb = c["gt_playbook_match_id"]
        ai_pb = c["ai_playbook_id"]
        
        # 1. Exact Match
        if ai_pb == gt_pb:
            exact_match += 1
            
        # 2. Family Match
        if get_family_key(ai_pb) == get_family_key(gt_pb):
            family_match += 1
            
        # 3. Risk Match
        gt_risk = risk_mapping.get(gt_pb, "UNKNOWN")
        ai_risk = risk_mapping.get(ai_pb, "UNKNOWN")
        if ai_risk == gt_risk:
            risk_match += 1
            
    exact_acc = (exact_match / total) * 100
    family_acc = (family_match / total) * 100
    risk_acc = (risk_match / total) * 100
    
    # Generate Markdown Report
    with open(REPORT_PATH, "w") as f:
        f.write("# Oracle Family Retrieval Experiment\n\n")
        f.write("## Research Question\n")
        f.write("If category identification were perfect, how accurately could the LLM select the correct organizational playbook position within that category family? This experiment estimates the true reasoning ceiling independent of retrieval quality.\n\n")
        
        f.write("## Experimental Condition\n")
        f.write("- **Total Clauses:** 200\n")
        f.write("- **Method:** For each clause, the exact Ground Truth Playbook Family was identified. The LLM was provided with *all* playbook positions (standard, fallback, and red flags) belonging ONLY to that family, eliminating cross-family context distraction.\n\n")
        
        f.write("## Results\n\n")
        f.write("| Metric | Accuracy |\n")
        f.write("|---|---|\n")
        f.write(f"| **Exact Playbook Accuracy** | {exact_acc:.1f}% ({exact_match}/{total}) |\n")
        f.write(f"| **Playbook Family Accuracy** | {family_acc:.1f}% ({family_match}/{total}) |\n")
        f.write(f"| **Risk Severity Accuracy** | {risk_acc:.1f}% ({risk_match}/{total}) |\n\n")
        
        f.write("## Conclusion\n")
        f.write("This score represents the absolute ceiling of the LLM's reasoning capability for playbook selection when perfectly grounded in the correct organizational context without external distractors.\n")

    print(f"Metrics complete! Report saved to {REPORT_PATH}")

if __name__ == "__main__":
    main()
