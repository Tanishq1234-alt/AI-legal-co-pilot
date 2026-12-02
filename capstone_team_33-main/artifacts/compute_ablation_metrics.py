import os
import json
import sys
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
import numpy as np

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
LLM_PREDICTIONS = os.path.join(OUTPUT_DIR, "llm_only_predictions_200.json")
LA_PREDICTIONS = os.path.join(OUTPUT_DIR, "legalagent_predictions_200.json")
RESULTS_JSON = os.path.join(OUTPUT_DIR, "llm_only_ablation_results.json")
REPORT_MD = os.path.join(OUTPUT_DIR, "llm_only_ablation_report.md")

# Load existing benchmark metrics for ChromaDB/Graph Only
def get_benchmark_metrics():
    # Helper to parse the latest json in a directory tree
    def get_latest(prefix):
        latest = None
        latest_time = ""
        for d in os.listdir(OUTPUT_DIR):
            if d.startswith("2026"):
                f = os.path.join(OUTPUT_DIR, d, prefix)
                if os.path.exists(f):
                    if d > latest_time:
                        latest_time = d
                        latest = f
        if latest:
            with open(latest, "r") as fp:
                return json.load(fp)
        return {}

    cc = get_latest("clause_classification.json")
    rd = get_latest("risk_detection.json")
    pm = get_latest("playbook_matching.json")

    return {
        "chroma_cat_acc": cc.get("accuracy", 0.0),
        "graph_risk_f1": rd.get("macro_f1_4class", 0.0),
        "chroma_pb_acc": pm.get("exact_match_accuracy", 0.0)
    }

def normalize_risk_4class(risk):
    risk = risk.upper()
    if risk == "OUT OF SCOPE":
        return "LOW"
    return risk if risk in ["LOW", "MEDIUM", "HIGH", "CRITICAL"] else "LOW"

def normalize_risk_binary(risk):
    risk = normalize_risk_4class(risk)
    if risk in ["LOW", "MEDIUM"]:
        return "LOW"
    return "HIGH"

def compute_metrics(predictions):
    gt_cats = []
    ai_cats = []
    gt_risks_4c = []
    ai_risks_4c = []
    gt_risks_bin = []
    ai_risks_bin = []
    gt_pbs = []
    ai_pbs = []

    for c in predictions["clauses"]:
        gt_cats.append(c["gt_category"])
        ai_cats.append(c["ai_category"])
        
        gt_risks_4c.append(normalize_risk_4class(c["gt_risk"]))
        ai_risks_4c.append(normalize_risk_4class(c["ai_risk"]))
        
        gt_risks_bin.append(normalize_risk_binary(c["gt_risk"]))
        ai_risks_bin.append(normalize_risk_binary(c["ai_risk"]))
        
        gt_pbs.append(c["gt_playbook_id"])
        ai_pbs.append(c["ai_playbook_id"])

    metrics = {}
    metrics["category_accuracy"] = accuracy_score(gt_cats, ai_cats)
    metrics["category_macro_f1"] = f1_score(gt_cats, ai_cats, average="macro", zero_division=0)
    
    metrics["risk_4class_accuracy"] = accuracy_score(gt_risks_4c, ai_risks_4c)
    metrics["risk_4class_macro_f1"] = f1_score(gt_risks_4c, ai_risks_4c, average="macro", zero_division=0)
    
    metrics["risk_binary_accuracy"] = accuracy_score(gt_risks_bin, ai_risks_bin)
    metrics["risk_binary_macro_f1"] = f1_score(gt_risks_bin, ai_risks_bin, average="macro", zero_division=0)
    
    metrics["playbook_exact_accuracy"] = accuracy_score(gt_pbs, ai_pbs)
    
    # Category-Level Playbook Accuracy (accuracy among clauses where category was predicted correctly)
    correct_cat_indices = [i for i in range(len(gt_cats)) if gt_cats[i] == ai_cats[i]]
    if correct_cat_indices:
        sub_gt_pbs = [gt_pbs[i] for i in correct_cat_indices]
        sub_ai_pbs = [ai_pbs[i] for i in correct_cat_indices]
        metrics["category_level_playbook_accuracy"] = accuracy_score(sub_gt_pbs, sub_ai_pbs)
    else:
        metrics["category_level_playbook_accuracy"] = 0.0
        
    return metrics

def compare_predictions(llm_data, la_data):
    llm_dict = {c["clause_id"]: c for c in llm_data["clauses"]}
    la_dict = {c["clause_id"]: c for c in la_data["clauses"]}
    
    buckets = {
        "both_correct": [],
        "la_correct_llm_wrong": [],
        "llm_correct_la_wrong": [],
        "both_wrong": []
    }
    
    for cid, llm_c in llm_dict.items():
        la_c = la_dict.get(cid)
        if not la_c: continue
        
        # We define "correct" here as getting the exact Playbook ID right
        llm_correct = (llm_c["ai_playbook_id"] == llm_c["gt_playbook_id"])
        la_correct = (la_c["ai_playbook_id"] == la_c["gt_playbook_id"])
        
        item = {
            "clause_id": cid,
            "text": llm_c["raw_clause_text"][:200] + "...",
            "gt": llm_c["gt_playbook_id"],
            "llm_pred": llm_c["ai_playbook_id"],
            "llm_reasoning": llm_c["ai_explanation"],
            "la_pred": la_c["ai_playbook_id"],
            "la_reasoning": la_c["ai_explanation"]
        }
        
        if llm_correct and la_correct:
            buckets["both_correct"].append(item)
        elif la_correct and not llm_correct:
            buckets["la_correct_llm_wrong"].append(item)
        elif llm_correct and not la_correct:
            buckets["llm_correct_la_wrong"].append(item)
        else:
            buckets["both_wrong"].append(item)
            
    # Add new categorization for LLM errors specifically
    buckets["llm_error_wrong_category"] = []
    buckets["llm_error_correct_cat_wrong_playbook"] = []
    for cid, llm_c in llm_dict.items():
        if llm_c["ai_playbook_id"] != llm_c["gt_playbook_id"]:
            if llm_c["ai_category"] != llm_c["gt_category"]:
                buckets["llm_error_wrong_category"].append(cid)
            else:
                buckets["llm_error_correct_cat_wrong_playbook"].append(cid)
            
    return buckets

def main():
    if not os.path.exists(LLM_PREDICTIONS) or not os.path.exists(LA_PREDICTIONS):
        print("Missing prediction files. Ensure LLM-Only and LegalAgent predictions are generated.")
        return
        
    with open(LLM_PREDICTIONS, "r") as f:
        llm_data = json.load(f)
    with open(LA_PREDICTIONS, "r") as f:
        la_data = json.load(f)
        
    benchmarks = get_benchmark_metrics()
    llm_metrics = compute_metrics(llm_data)
    la_metrics = compute_metrics(la_data)
    buckets = compare_predictions(llm_data, la_data)
    
    # Save JSON results
    results = {
        "benchmarks_full_set": benchmarks,
        "llm_only_200": llm_metrics,
        "legalagent_200": la_metrics,
        "bucket_counts": {k: len(v) for k, v in buckets.items()}
    }
    with open(RESULTS_JSON, "w") as f:
        json.dump(results, f, indent=2)
        
    # Generate Markdown Report
    with open(REPORT_MD, "w") as f:
        f.write("# LLM-Only Baseline Ablation Study\n\n")
        f.write("## Research Question\n")
        f.write("> How much performance improvement is attributable to Knowledge Graph retrieval and structured legal reasoning beyond the capabilities of the underlying LLM?\n\n")
        
        f.write("## 1. Baseline Context (Full Test Set)\n\n")
        f.write("| Component Baseline | Category Accuracy | Risk Macro F1 | Playbook Exact Accuracy |\n")
        f.write("| --- | --- | --- | --- |\n")
        f.write(f"| ChromaDB Only (Vector Search) | {benchmarks['chroma_cat_acc']:.1%} | N/A | {benchmarks['chroma_pb_acc']:.1%} |\n")
        f.write(f"| Neo4j Graph Only (Risk Mapping) | N/A | {benchmarks['graph_risk_f1']:.1%} | N/A |\n\n")
        
        f.write("## 2. Head-to-Head Evaluation (200-Clause Set)\n\n")
        f.write("| Method | Category Accuracy | Risk Macro F1 | Playbook Exact Accuracy | Category-Level Playbook Acc |\n")
        f.write("| --- | --- | --- | --- | --- |\n")
        f.write(f"| LLM Only Baseline (Zero-Shot) | {llm_metrics['category_accuracy']:.1%} | {llm_metrics['risk_4class_macro_f1']:.1%} | {llm_metrics['playbook_exact_accuracy']:.1%} | {llm_metrics['category_level_playbook_accuracy']:.1%} |\n")
        f.write(f"| LegalAgent (KG + RAG + LLM) | {la_metrics['category_accuracy']:.1%} | {la_metrics['risk_4class_macro_f1']:.1%} | {la_metrics['playbook_exact_accuracy']:.1%} | {la_metrics['category_level_playbook_accuracy']:.1%} |\n")
        
        f.write("\n### Improvement Metrics\n\n")
        f.write("| Metric | LLM Only | LegalAgent | Absolute Improvement |\n")
        f.write("| --- | --- | --- | --- |\n")
        cat_imp = la_metrics['category_accuracy'] - llm_metrics['category_accuracy']
        f.write(f"| Category Accuracy | {llm_metrics['category_accuracy']:.1%} | {la_metrics['category_accuracy']:.1%} | {'+' if cat_imp>0 else ''}{cat_imp:.1%} |\n")
        risk_imp = la_metrics['risk_4class_macro_f1'] - llm_metrics['risk_4class_macro_f1']
        f.write(f"| Risk Macro F1 | {llm_metrics['risk_4class_macro_f1']:.1%} | {la_metrics['risk_4class_macro_f1']:.1%} | {'+' if risk_imp>0 else ''}{risk_imp:.1%} |\n")
        pb_imp = la_metrics['playbook_exact_accuracy'] - llm_metrics['playbook_exact_accuracy']
        f.write(f"| Playbook Exact Accuracy | {llm_metrics['playbook_exact_accuracy']:.1%} | {la_metrics['playbook_exact_accuracy']:.1%} | {'+' if pb_imp>0 else ''}{pb_imp:.1%} |\n")
        cat_pb_imp = la_metrics['category_level_playbook_accuracy'] - llm_metrics['category_level_playbook_accuracy']
        f.write(f"| Category-Level Playbook Acc | {llm_metrics['category_level_playbook_accuracy']:.1%} | {la_metrics['category_level_playbook_accuracy']:.1%} | {'+' if cat_pb_imp>0 else ''}{cat_pb_imp:.1%} |\n\n")

        f.write("## 3. Clause-Level Error Analysis\n\n")
        f.write(f"**Total Evaluated:** 200 Clauses\n")
        f.write(f"- Both Correct: {len(buckets['both_correct'])}\n")
        f.write(f"- LegalAgent Correct / LLM-Only Wrong: {len(buckets['la_correct_llm_wrong'])}\n")
        f.write(f"- LLM-Only Correct / LegalAgent Wrong: {len(buckets['llm_correct_la_wrong'])}\n")
        f.write(f"- Both Wrong: {len(buckets['both_wrong'])}\n\n")
        
        f.write(f"### LLM-Only Failure Modes\n")
        f.write(f"- Wrong Category Predicted: {len(buckets['llm_error_wrong_category'])}\n")
        f.write(f"- Correct Category, Wrong Variant/Risk: {len(buckets['llm_error_correct_cat_wrong_playbook'])}\n\n")
        
        f.write("### Representative Examples (Playbook ID Match)\n\n")
        
        if buckets['la_correct_llm_wrong']:
            ex = buckets['la_correct_llm_wrong'][0]
            f.write(f"#### LegalAgent Correct / LLM-Only Wrong\n")
            f.write(f"**Clause ID:** {ex['clause_id']}\n")
            f.write(f"**Ground Truth:** {ex['gt']}\n")
            f.write(f"**LegalAgent Pred:** {ex['la_pred']} (Correct)\n")
            f.write(f"**LLM-Only Pred:** {ex['llm_pred']} (Wrong)\n")
            f.write(f"**Text:** {ex['text']}\n\n")
            
        if buckets['llm_correct_la_wrong']:
            ex = buckets['llm_correct_la_wrong'][0]
            f.write(f"#### LLM-Only Correct / LegalAgent Wrong\n")
            f.write(f"**Clause ID:** {ex['clause_id']}\n")
            f.write(f"**Ground Truth:** {ex['gt']}\n")
            f.write(f"**LLM-Only Pred:** {ex['llm_pred']} (Correct)\n")
            f.write(f"**LegalAgent Pred:** {ex['la_pred']} (Wrong)\n")
            f.write(f"**Text:** {ex['text']}\n\n")
            
        if buckets['both_wrong']:
            ex = buckets['both_wrong'][0]
            f.write(f"#### Both Wrong\n")
            f.write(f"**Clause ID:** {ex['clause_id']}\n")
            f.write(f"**Ground Truth:** {ex['gt']}\n")
            f.write(f"**LLM-Only Pred:** {ex['llm_pred']}\n")
            f.write(f"**LegalAgent Pred:** {ex['la_pred']}\n")
            f.write(f"**Text:** {ex['text']}\n\n")

    print(f"Generated metrics report at {REPORT_MD}")
    
if __name__ == "__main__":
    main()
