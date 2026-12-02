import os
import sys
import json
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.legalagent import LegalAgent
from evaluation.eval_utils import connect_chromadb

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
SELECTED_PATH = os.path.join(OUTPUT_DIR, "llm_judge_200_selected_full.json")
LA_PREDICTIONS = os.path.join(OUTPUT_DIR, "legalagent_predictions_200.json")
REPORT_PATH = os.path.join(OUTPUT_DIR, "retrieval_reasoning_decomposition.md")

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

def main():
    if not os.path.exists(SELECTED_PATH):
        print(f"Error: {SELECTED_PATH} not found.")
        sys.exit(1)
        
    with open(SELECTED_PATH, "r") as f:
        selected = json.load(f)
        
    with open(LA_PREDICTIONS, "r") as f:
        la_preds = {c["clause_id"]: c["ai_playbook_id"] for c in json.load(f)["clauses"]}
        
    # Get chroma DB directly for exact Top-1,3,5 IDs
    _, _, pb_col = connect_chromadb()
    
    agent = LegalAgent()
    
    # Metrics
    total = 0
    in_neo4j = 0
    in_c_top1 = 0
    in_c_top3 = 0
    in_c_top5 = 0
    
    retrieval_success_count = 0
    
    llm_selected_exact = 0
    llm_selected_neighbor = 0
    llm_selected_diff = 0
    
    confusion = {
        "retrieval_failed": 0,
        "retrieval_succeeded_llm_failed": 0,
        "retrieval_succeeded_llm_succeeded": 0
    }
    
    print("Decomposing Retrieval vs Reasoning for 200 clauses...")
    for clause in tqdm(selected):
        total += 1
        cid = clause["clause_id"]
        gt_pb = clause["gt_playbook_match_id"]
        text = clause["raw_clause_text"]
        la_pred = la_preds.get(cid, "ERROR")
        
        # 1. Neo4j Playbook Candidates (Graph + Remediation)
        graph_ctx = agent.retrieve_graph_context(text)
        remed_ctx = agent.retrieve_remediation_context(text)
        present_in_neo4j = (gt_pb in graph_ctx) or (gt_pb in remed_ctx)
        if present_in_neo4j:
            in_neo4j += 1
            
        # 2. Chroma Top-5 retrieval
        retrieved_ids = []
        if pb_col.count() > 0:
            res = pb_col.query(query_texts=[text], n_results=5, include=["metadatas"])
            if res["metadatas"] and res["metadatas"][0]:
                retrieved_ids = [m.get("position_id", "") for m in res["metadatas"][0]]
                
        present_top1 = gt_pb in retrieved_ids[:1]
        present_top3 = gt_pb in retrieved_ids[:3]
        present_top5 = gt_pb in retrieved_ids[:5]
        
        if present_top1: in_c_top1 += 1
        if present_top3: in_c_top3 += 1
        if present_top5: in_c_top5 += 1
            
        # Present Anywhere?
        present_anywhere = present_in_neo4j or present_top5
        
        if present_anywhere:
            retrieval_success_count += 1
            if la_pred == gt_pb:
                llm_selected_exact += 1
                confusion["retrieval_succeeded_llm_succeeded"] += 1
            elif get_family(la_pred) == get_family(gt_pb):
                llm_selected_neighbor += 1
                confusion["retrieval_succeeded_llm_failed"] += 1
            else:
                llm_selected_diff += 1
                confusion["retrieval_succeeded_llm_failed"] += 1
        else:
            confusion["retrieval_failed"] += 1
            # Note: Theoretically LLM could guess it correctly without retrieval (zero-shot),
            # but since RAG context dictates the playbooks, it's very rare. 
            # We don't log it if retrieval failed per the prompt instructions.

    agent.close()
    
    theoretical_upper_bound = retrieval_success_count / total * 100
    actual_accuracy = sum(1 for cid in la_preds if la_preds[cid] == next(c["gt_playbook_match_id"] for c in selected if c["clause_id"] == cid)) / total * 100
    
    # Generate Markdown Report
    with open(REPORT_PATH, "w") as f:
        f.write("# Retrieval vs Reasoning Decomposition\n\n")
        f.write("Analyzing the full 200-clause evaluation set to determine whether LegalAgent is constrained by **Retrieval Recall** or **LLM Selection (Reasoning)**.\n\n")
        
        f.write("## 1. Ground-Truth Presence in Context\n")
        f.write("Where was the correct playbook found during retrieval?\n")
        f.write(f"- **Neo4j Graph Context:** {in_neo4j}/{total} ({in_neo4j/total*100:.1f}%)\n")
        f.write(f"- **Chroma Semantic (Top-1):** {in_c_top1}/{total} ({in_c_top1/total*100:.1f}%)\n")
        f.write(f"- **Chroma Semantic (Top-3):** {in_c_top3}/{total} ({in_c_top3/total*100:.1f}%)\n")
        f.write(f"- **Chroma Semantic (Top-5):** {in_c_top5}/{total} ({in_c_top5/total*100:.1f}%)\n")
        f.write(f"- **Present ANYWHERE (Retrieval Success):** {retrieval_success_count}/{total} ({retrieval_success_count/total*100:.1f}%)\n\n")
        
        f.write("## 2. LLM Selection Behavior (When Retrieval Succeeds)\n")
        f.write(f"Out of the {retrieval_success_count} clauses where the Ground Truth Playbook was successfully retrieved and placed in the prompt context:\n")
        f.write(f"- **LLM Selected it (Exact Match):** {llm_selected_exact}/{retrieval_success_count} ({llm_selected_exact/retrieval_success_count*100:.1f}%)\n")
        f.write(f"- **LLM Selected a Neighboring Playbook (Same Family):** {llm_selected_neighbor}/{retrieval_success_count} ({llm_selected_neighbor/retrieval_success_count*100:.1f}%)\n")
        f.write(f"- **LLM Selected a Playbook from a Different Family:** {llm_selected_diff}/{retrieval_success_count} ({llm_selected_diff/retrieval_success_count*100:.1f}%)\n\n")
        
        f.write("## 3. Confusion Matrix (Retrieval vs Reasoning Bottleneck)\n")
        f.write("| Outcome | Count | % of Total |\n")
        f.write("|---|---|---|\n")
        f.write(f"| **Retrieval Failed** (Correct ID not in Context) | {confusion['retrieval_failed']} | {confusion['retrieval_failed']/total*100:.1f}% |\n")
        f.write(f"| **Retrieval Succeeded + LLM Failed** (ID in Context, but LLM ignored it) | {confusion['retrieval_succeeded_llm_failed']} | {confusion['retrieval_succeeded_llm_failed']/total*100:.1f}% |\n")
        f.write(f"| **Retrieval Succeeded + LLM Succeeded** (Perfect Pipeline) | {confusion['retrieval_succeeded_llm_succeeded']} | {confusion['retrieval_succeeded_llm_succeeded']/total*100:.1f}% |\n\n")
        
        f.write("## 4. Theoretical Upper Bound\n")
        f.write("> If LegalAgent possessed perfect reasoning and **always** chose the correct playbook whenever retrieval surfaced it, what would the playbook accuracy become?\n\n")
        f.write(f"- **Current LegalAgent Accuracy:** {actual_accuracy:.1f}%\n")
        f.write(f"- **Theoretical Upper Bound (Retrieval Ceiling):** {theoretical_upper_bound:.1f}%\n\n")
        
        gap = theoretical_upper_bound - actual_accuracy
        f.write(f"**Conclusion:** The absolute ceiling for the current RAG architecture is {theoretical_upper_bound:.1f}%. The LLM's reasoning failure (context overload / distraction) accounts for a {gap:.1f}% loss in accuracy. To break past {theoretical_upper_bound:.1f}%, the retrieval recall (specifically ChromaDB semantic search) must be improved.\n")

    print(f"Decomposition complete! Report saved to {REPORT_PATH}")

if __name__ == "__main__":
    main()
