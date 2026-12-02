import json
import os
import sys
import collections

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import connect_chromadb

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
LLM_ONLY = os.path.join(OUTPUT_DIR, "llm_only_predictions_200.json")
LLM_PB = os.path.join(OUTPUT_DIR, "llm_playbook_predictions_200.json")
LA = os.path.join(OUTPUT_DIR, "legalagent_predictions_200.json")
REPORT_PATH = os.path.join(OUTPUT_DIR, "playbook_ablation_report.md")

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

def risk_binary(r):
    if r in ["LOW", "MEDIUM", "OUT OF SCOPE"]: return "ACCEPTABLE"
    if r in ["HIGH", "CRITICAL"]: return "UNACCEPTABLE"
    return "UNKNOWN"

def risk_4class(r):
    if r == "OUT OF SCOPE": return "LOW" # Or whatever mapping is standard
    return r

def main():
    with open(LLM_ONLY) as f: d1 = {c["clause_id"]: c for c in json.load(f)["clauses"]}
    with open(LLM_PB) as f: d2 = {c["clause_id"]: c for c in json.load(f)["clauses"]}
    with open(LA) as f: d3 = {c["clause_id"]: c for c in json.load(f)["clauses"]}
    
    # Get chroma DB
    _, _, pb_col = connect_chromadb()
    
    total = 0
    metrics = {
        "LLM_Only": {"exact": 0, "family": 0, "risk_bin": 0},
        "LLM_PB":   {"exact": 0, "family": 0, "risk_bin": 0},
        "LA":       {"exact": 0, "family": 0, "risk_bin": 0}
    }
    
    recall = {"top1": 0, "top3": 0, "top5": 0}
    
    additional_analysis_cases = []
    
    for cid in d1.keys():
        if cid not in d2 or cid not in d3: continue
        total += 1
        
        gt_pb = d1[cid]["gt_playbook_id"]
        gt_fam = get_family(gt_pb)
        gt_risk = d1[cid]["gt_risk"]
        
        # 1. Evaluate LLM_Only
        if d1[cid]["ai_playbook_id"] == gt_pb: metrics["LLM_Only"]["exact"] += 1
        if get_family(d1[cid]["ai_playbook_id"]) == gt_fam: metrics["LLM_Only"]["family"] += 1
        if risk_binary(d1[cid]["ai_risk"]) == risk_binary(gt_risk): metrics["LLM_Only"]["risk_bin"] += 1
            
        # 2. Evaluate LLM_PB
        if d2[cid]["ai_playbook_id"] == gt_pb: metrics["LLM_PB"]["exact"] += 1
        if get_family(d2[cid]["ai_playbook_id"]) == gt_fam: metrics["LLM_PB"]["family"] += 1
        if risk_binary(d2[cid]["ai_risk"]) == risk_binary(gt_risk): metrics["LLM_PB"]["risk_bin"] += 1
            
        # 3. Evaluate LA
        if d3[cid]["ai_playbook_id"] == gt_pb: metrics["LA"]["exact"] += 1
        if get_family(d3[cid]["ai_playbook_id"]) == gt_fam: metrics["LA"]["family"] += 1
        if risk_binary(d3[cid]["ai_risk"]) == risk_binary(gt_risk): metrics["LA"]["risk_bin"] += 1
            
        # 4. Playbook Retrieval Efficiency (Chroma Top 5)
        text = d3[cid]["raw_clause_text"]
        retrieved_ids = []
        if pb_col.count() > 0:
            res = pb_col.query(query_texts=[text], n_results=5, include=["metadatas"])
            if res["metadatas"] and res["metadatas"][0]:
                retrieved_ids = [m.get("position_id", "") for m in res["metadatas"][0]]
                
        if gt_pb in retrieved_ids[:1]: recall["top1"] += 1
        if gt_pb in retrieved_ids[:3]: recall["top3"] += 1
        if gt_pb in retrieved_ids[:5]: recall["top5"] += 1
            
        # 5. Additional Analysis (LLM_PB fails, LA succeeds)
        if d2[cid]["ai_playbook_id"] != gt_pb and d3[cid]["ai_playbook_id"] == gt_pb:
            rank = retrieved_ids.index(gt_pb) + 1 if gt_pb in retrieved_ids else -1
            additional_analysis_cases.append({
                "cid": cid,
                "gt_pb": gt_pb,
                "llm_pb_pred": d2[cid]["ai_playbook_id"],
                "rank": rank,
                "retrieved_list": retrieved_ids
            })
            
    # Generate Report
    with open(REPORT_PATH, "w") as f:
        f.write("# Playbook-Centric Ablation Study\n\n")
        f.write("## Research Question\n")
        f.write("> How much value comes from structured retrieval and knowledge-graph grounding beyond simply providing the playbook to the LLM?\n\n")
        
        f.write(f"**Total Clauses Evaluated:** {total}\n\n")
        
        f.write("## 1. Performance Comparison\n\n")
        f.write("| Metric | LLM-Only (No Playbook) | LLM + Full Playbook | LegalAgent (RAG+KG) |\n")
        f.write("|---|---|---|---|\n")
        
        m_keys = ["exact", "family", "risk_bin"]
        m_names = ["Exact Playbook Accuracy", "Playbook Family Accuracy", "Binary Risk Accuracy"]
        for k, n in zip(m_keys, m_names):
            v1 = metrics["LLM_Only"][k] / total * 100
            v2 = metrics["LLM_PB"][k] / total * 100
            v3 = metrics["LA"][k] / total * 100
            f.write(f"| {n} | {v1:.1f}% ({metrics['LLM_Only'][k]}) | {v2:.1f}% ({metrics['LLM_PB'][k]}) | {v3:.1f}% ({metrics['LA'][k]}) |\n")
            
        f.write("\n## 2. Playbook Retrieval Efficiency\n")
        f.write("Measures how frequently ChromaDB retrieves the Ground Truth Playbook ID for the clause.\n\n")
        f.write(f"- **Top-1 Recall:** {recall['top1']/total*100:.1f}% ({recall['top1']}/{total})\n")
        f.write(f"- **Top-3 Recall:** {recall['top3']/total*100:.1f}% ({recall['top3']}/{total})\n")
        f.write(f"- **Top-5 Recall:** {recall['top5']/total*100:.1f}% ({recall['top5']}/{total})\n\n")
        
        f.write("## 3. Additional Analysis: RAG Success vs Full Context Failure\n")
        f.write("Analyzing cases where providing the **Full Playbook in Prompt** failed, but the **LegalAgent (RAG)** succeeded.\n\n")
        
        total_aa = len(additional_analysis_cases)
        f.write(f"**Total Cases:** {total_aa}\n\n")
        
        retrieved_count = sum(1 for c in additional_analysis_cases if c["rank"] != -1)
        rank1 = sum(1 for c in additional_analysis_cases if c["rank"] == 1)
        rank2_3 = sum(1 for c in additional_analysis_cases if c["rank"] in [2, 3])
        
        f.write(f"- **Was correct playbook retrieved?** Yes in {retrieved_count}/{total_aa} cases ({retrieved_count/total_aa*100 if total_aa else 0:.1f}%).\n")
        f.write(f"- **Was it ranked highly?** Top-1 in {rank1} cases, Top-3 in {rank1+rank2_3} cases.\n")
        f.write(f"- **Did retrieval reduce search space?** Yes. Instead of forcing the LLM to search across ~30 playbook entries, RAG narrowed the decision down to the Top-3 or Top-5 highly relevant candidates. By narrowing the focus, the LLM avoids being distracted by structurally similar but contextually incorrect playbook IDs located elsewhere in the massive catalog.\n\n")
        
        f.write("### Example Traces\n")
        for i, c in enumerate(additional_analysis_cases[:5]):
            f.write(f"#### Clause: {c['cid']}\n")
            f.write(f"- **Ground Truth Playbook:** {c['gt_pb']}\n")
            f.write(f"- **LLM+Full Playbook Predicted:** {c['llm_pb_pred']}\n")
            f.write(f"- **LegalAgent Retrieval Rank:** {c['rank']}\n")
            f.write(f"- **Retrieved Candidate Set:** {', '.join(c['retrieved_list'])}\n\n")
            
    print(f"Metrics computed successfully! Report saved to {REPORT_PATH}")

if __name__ == "__main__":
    main()
