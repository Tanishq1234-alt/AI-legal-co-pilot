import json
import os
import sys
import collections

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import connect_chromadb

def normalize_cat(cat):
    return cat.lower().replace("&", "and").strip()

def determine_failure_bucket(gt_cat, la_cat, chroma_cats):
    """
    Classify the failure into buckets based on the user's definitions.
    """
    la_cat_lower = la_cat.lower()
    
    # B. Compound Category Generation
    if " and " in la_cat_lower and normalize_cat(la_cat) != normalize_cat(gt_cat):
        # ensure it's actually compound and not just 'governing law and jurisdiction'
        if la_cat_lower != "governing law and jurisdiction" and la_cat_lower != "return or destruction of information":
            return "B. Compound Category Generation"
            
    if "," in la_cat_lower or len(la_cat.split()) > 10:
        return "B. Compound Category Generation"
        
    # C. Out-of-Scope Retrieval (e.g. Severability, Reps & Warranties, Boilerplate)
    out_of_scope_keywords = ["severability", "representation", "warranties", "boilerplate", 
                             "assignment", "amendment", "waiver", "entire agreement", 
                             "consideration", "dispute resolution", "notice"]
    if any(k in la_cat_lower for k in out_of_scope_keywords):
        return "C. Out-of-Scope Retrieval"
        
    # Check if retrieved categories match the wrong category predicted
    if la_cat in chroma_cats:
        return "A. Retrieval Noise"
        
    # E. LLM Reasoning Error (fallback if none of above)
    return "E. LLM Reasoning Error"

def main():
    LLM = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/llm_only_predictions_200.json"
    LA = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/legalagent_predictions_200.json"
    OUTPUT = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/category_gap_analysis.md"
    
    with open(LLM) as f: llm_data = json.load(f)["clauses"]
    with open(LA) as f: la_data = json.load(f)["clauses"]
    
    llm_dict = {c["clause_id"]: c for c in llm_data}
    
    # Connect to ChromaDB
    _, clause_col, playbook_col = connect_chromadb()
    
    gap_clauses = []
    
    for la_c in la_data:
        cid = la_c["clause_id"]
        if cid not in llm_dict: continue
        
        llm_c = llm_dict[cid]
        gt_cat = la_c["gt_category"]
        llm_cat = llm_c["ai_category"]
        la_cat = la_c["ai_category"]
        
        # Check condition: LLM Correct AND LA Wrong (using normalized strings)
        if normalize_cat(llm_cat) == normalize_cat(gt_cat) and normalize_cat(la_cat) != normalize_cat(gt_cat):
            clause_text = la_c["raw_clause_text"]
            
            # Retrieve Chroma Category (from contract_clauses)
            chroma_cats = []
            similar_clauses = []
            if clause_col.count() > 0:
                res1 = clause_col.query(query_texts=[clause_text], n_results=3, include=["metadatas"])
                if res1["metadatas"] and res1["metadatas"][0]:
                    for m in res1["metadatas"][0]:
                        cat = m.get("clause_type", "Unknown")
                        chroma_cats.append(cat)
                        similar_clauses.append(m.get("clause_type", "Unknown"))
                        
            # Retrieved Playbook IDs (from playbook_positions)
            playbook_ids = []
            if playbook_col.count() > 0:
                res2 = playbook_col.query(query_texts=[clause_text], n_results=3, include=["metadatas"])
                if res2["metadatas"] and res2["metadatas"][0]:
                    for m in res2["metadatas"][0]:
                        pid = m.get("position_id", "Unknown")
                        playbook_ids.append(pid)
                        
            # Determine bucket
            bucket = determine_failure_bucket(gt_cat, la_cat, chroma_cats)
            
            # Special check for Playbook Bias
            # If LegalAgent guessed a Playbook ID, and its category aligns with the LA_cat rather than the GT_cat, it's playbook bias.
            # E.g. GT = EXCL, LA_cat = CI, LA_Playbook = CI_RF_01.
            if bucket == "E. LLM Reasoning Error" and playbook_ids:
                if la_c["ai_playbook_id"] in playbook_ids and la_c["ai_playbook_id"].split("_")[0] != gt_cat[:3].upper():
                    bucket = "D. Playbook Bias"
            
            gap_clauses.append({
                "id": cid,
                "text": clause_text[:100] + "...",
                "gt_cat": gt_cat,
                "llm_cat": llm_cat,
                "la_cat": la_cat,
                "la_pb": la_c["ai_playbook_id"],
                "chroma_cats": list(set(chroma_cats)),
                "playbook_ids": playbook_ids,
                "similar_clauses": list(set(similar_clauses)),
                "bucket": bucket
            })
            
    # Count buckets
    bucket_counts = collections.Counter(c["bucket"] for c in gap_clauses)
    total = len(gap_clauses)
    
    with open(OUTPUT, "w") as f:
        f.write("# Root Cause Analysis: Category Classification Gap\n\n")
        f.write("## Research Question\n")
        f.write("> Why does retrieval decrease top-level category classification accuracy while simultaneously improving risk and playbook alignment?\n\n")
        
        f.write(f"**Total Clauses Analyzed:** {total} (LLM-Only Correct AND LegalAgent Wrong)\n\n")
        
        f.write("## 1. Failure Mode Distribution\n\n")
        for b in sorted(bucket_counts.keys()):
            count = bucket_counts[b]
            pct = count / total * 100
            f.write(f"- **{b}:** {count} ({pct:.1f}%)\n")
            
        f.write("\n## 2. Representative Examples\n\n")
        
        for i, c in enumerate(gap_clauses[:10]):
            f.write(f"### Example {i+1} ({c['bucket']})\n")
            f.write(f"- **Clause ID:** {c['id']}\n")
            f.write(f"- **Ground Truth Category:** {c['gt_cat']}\n")
            f.write(f"- **LLM-Only Category:** {c['llm_cat']} *(Correct)*\n")
            f.write(f"- **LegalAgent Category:** {c['la_cat']} *(Wrong)*\n")
            f.write(f"- **Retrieved Chroma Categories:** {', '.join(c['chroma_cats'])}\n")
            f.write(f"- **Retrieved Playbook IDs:** {', '.join(c['playbook_ids'])}\n")
            f.write(f"- **Retrieved Similar Clauses (Raw):** {', '.join(c['similar_clauses'])}\n")
            f.write(f"- **LegalAgent Final Playbook Pred:** {c['la_pb']}\n")
            f.write(f"- **Clause Text Snippet:** {c['text']}\n\n")
            
    print(f"Generated analysis at {OUTPUT}")

if __name__ == "__main__":
    main()
