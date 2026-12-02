import os
import sys
import json
import random
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.legalagent import LegalAgent

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
SELECTED_PATH = os.path.join(OUTPUT_DIR, "llm_judge_200_selected_full.json")
LA_PREDICTIONS = os.path.join(OUTPUT_DIR, "legalagent_predictions_200.json")
TRACE_REPORT_PATH = os.path.join(OUTPUT_DIR, "legalagent_decision_trace_report.md")

def main():
    if not os.path.exists(SELECTED_PATH):
        print(f"Error: {SELECTED_PATH} not found.")
        sys.exit(1)
        
    with open(SELECTED_PATH, "r") as f:
        selected = json.load(f)
        
    with open(LA_PREDICTIONS, "r") as f:
        la_preds = {c["clause_id"]: c["ai_playbook_id"] for c in json.load(f)["clauses"]}
        
    random.seed(42)
    sample_50 = random.sample(selected, 50)
    
    agent = LegalAgent()
    
    stats = {
        "absent_from_chroma": 0,
        "absent_from_kg": 0,
        "present_but_ignored": 0,
        "success": 0
    }
    
    traces = []
    
    print("Starting trace of 50 clauses...")
    for clause in tqdm(sample_50):
        cid = clause["clause_id"]
        gt_pb = clause["gt_playbook_match_id"]
        text = clause["raw_clause_text"]
        
        la_pred = la_preds.get(cid, "ERROR")
        
        # Retrieval
        graph_ctx = agent.retrieve_graph_context(text)
        remed_ctx = agent.retrieve_remediation_context(text)
        chroma_ctx = agent.retrieve_semantic_playbook_context(text, top_k=3)
        vector_ctx = agent.retrieve_vector_context(text)
        
        in_kg = (gt_pb in graph_ctx) or (gt_pb in remed_ctx)
        in_chroma = (gt_pb in chroma_ctx)
        
        if not in_chroma: stats["absent_from_chroma"] += 1
        if not in_kg: stats["absent_from_kg"] += 1
        
        if (in_kg or in_chroma) and la_pred != gt_pb:
            stats["present_but_ignored"] += 1
            
        if la_pred == gt_pb:
            stats["success"] += 1
            
        # Store trace for report
        traces.append({
            "cid": cid,
            "gt_pb": gt_pb,
            "la_pred": la_pred,
            "in_kg": in_kg,
            "in_chroma": in_chroma,
            "graph_ctx": graph_ctx,
            "remed_ctx": remed_ctx,
            "chroma_ctx": chroma_ctx
        })
        
    agent.close()
    
    # Generate Markdown Report
    with open(TRACE_REPORT_PATH, "w") as f:
        f.write("# LegalAgent Decision Trace Report (50 Clauses)\n\n")
        
        f.write("## Quantitative Analysis\n\n")
        f.write(f"- **Total clauses traced:** 50\n")
        f.write(f"- **Successful LegalAgent Predictions:** {stats['success']}/50\n")
        f.write(f"- **Correct Playbook absent from Chroma (Semantic):** {stats['absent_from_chroma']}/50\n")
        f.write(f"- **Correct Playbook absent from KG (Graph Exact-Match):** {stats['absent_from_kg']}/50\n")
        f.write(f"- **Correct Playbook present in Context but IGNORED by LLM:** {stats['present_but_ignored']}/50\n\n")
        
        f.write("## Detailed Traces\n\n")
        
        for t in traces:
            f.write(f"### Clause: {t['cid']}\n")
            f.write(f"- **Ground Truth Playbook:** {t['gt_pb']}\n")
            f.write(f"- **LegalAgent Predicted Playbook:** {t['la_pred']}\n")
            f.write(f"- **Found in Neo4j KG?** {'YES' if t['in_kg'] else 'NO'}\n")
            f.write(f"- **Found in Chroma?** {'YES' if t['in_chroma'] else 'NO'}\n\n")
            
            f.write("<details>\n<summary>Click to view full Retrieval Context</summary>\n\n")
            
            f.write("#### 1. Neo4j Risk Flags Triggered (Context 1)\n```text\n")
            f.write(t['graph_ctx'] + "\n```\n\n")
            
            f.write("#### 2. Neo4j Playbook Candidates (Context 3)\n```text\n")
            f.write(t['remed_ctx'] + "\n```\n\n")
            
            f.write("#### 3. Chroma Semantic Retrieval (Context 4)\n```text\n")
            f.write(t['chroma_ctx'] + "\n```\n\n")
            
            f.write("</details>\n\n---\n")

    print(f"Trace complete! Report saved to {TRACE_REPORT_PATH}")

if __name__ == "__main__":
    main()
