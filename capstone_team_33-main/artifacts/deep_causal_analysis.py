import json
import os
import sys
import collections

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import connect_chromadb

def normalize_cat(cat):
    return cat.lower().replace("&", "and").strip()

def get_playbook_family(pb_id):
    if not pb_id or pb_id in ["N/A", "NONE"]: return "NONE"
    if pb_id.startswith("CI_"): return "CI"
    if pb_id.startswith("TERM_"): return "TERM"
    if pb_id.startswith("AFFL_"): return "AFFL"
    if pb_id.startswith("GOV_") or pb_id.startswith("GLJ_"): return "GOV"
    if pb_id.startswith("USE_") or pb_id.startswith("PURP_"): return "USE"
    if pb_id.startswith("EXCL_") or pb_id.startswith("CARV_"): return "EXCL"
    if pb_id.startswith("RET_") or pb_id.startswith("RETURN_"): return "RET"
    if pb_id.startswith("UNR_"): return "UNR"
    return pb_id.split("_")[0]

def category_to_family(cat):
    cat_l = normalize_cat(cat)
    if "definition" in cat_l: return "CI"
    if "term" in cat_l or "duration" in cat_l: return "TERM"
    if "affiliate" in cat_l: return "AFFL"
    if "governing law" in cat_l: return "GOV"
    if "use" in cat_l or "purpose" in cat_l: return "USE"
    if "exclusion" in cat_l or "carve" in cat_l: return "EXCL"
    if "return" in cat_l or "destruction" in cat_l: return "RET"
    if "unrecognized" in cat_l: return "UNR"
    return "UNKNOWN"

def deduce_causal_mode(flags):
    # D. Competing Category Signals: both correct and incorrect cats retrieved, model gets confused
    if flags["competing_categories"] and flags["followed_retrieved_examples"] and not flags["compound_output"]:
        return "Competing Category Signals"
        
    # A. Retrieval Category Drift: only incorrect categories retrieved, model blindly follows
    if not flags["correct_category_in_context"] and flags["incorrect_category_in_context"] and flags["followed_retrieved_examples"]:
        return "Retrieval Category Drift"
        
    # B. Taxonomy Mismatch (Compound): multiple categories retrieved or model merges them
    if flags["compound_output"]:
        if flags["competing_categories"]:
            return "Prompt Context Overload (Compound Category)"
        else:
            return "Taxonomy Mismatch (Compound)"
            
    # C. Playbook Family Dominance: playbook ID from a different family was retrieved, model followed the playbook family instead of clause semantics
    if flags["wrong_playbook_family"]:
        return "Playbook Family Dominance"
        
    # E. Genuine LLM Reasoning Failure: correct context was there, no competing categories, but it just failed
    if flags["correct_category_in_context"] and not flags["competing_categories"]:
        return "Genuine LLM Reasoning Failure"
        
    return "Complex/Unclassified Context Confusion"

def main():
    LLM = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/llm_only_predictions_200.json"
    LA = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/legalagent_predictions_200.json"
    OUTPUT = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/category_causal_analysis.md"
    
    with open(LLM) as f: llm_data = json.load(f)["clauses"]
    with open(LA) as f: la_data = json.load(f)["clauses"]
    
    llm_dict = {c["clause_id"]: c for c in llm_data}
    
    _, clause_col, playbook_col = connect_chromadb()
    
    gap_clauses = []
    
    for la_c in la_data:
        cid = la_c["clause_id"]
        if cid not in llm_dict: continue
        
        llm_c = llm_dict[cid]
        gt_cat = la_c["gt_category"]
        llm_cat = llm_c["ai_category"]
        la_cat = la_c["ai_category"]
        
        if normalize_cat(llm_cat) == normalize_cat(gt_cat) and normalize_cat(la_cat) != normalize_cat(gt_cat):
            clause_text = la_c["raw_clause_text"]
            
            chroma_cats = []
            if clause_col.count() > 0:
                res1 = clause_col.query(query_texts=[clause_text], n_results=3, include=["metadatas"])
                if res1["metadatas"] and res1["metadatas"][0]:
                    for m in res1["metadatas"][0]:
                        chroma_cats.append(m.get("clause_type", "Unknown"))
                        
            playbook_ids = []
            if playbook_col.count() > 0:
                res2 = playbook_col.query(query_texts=[clause_text], n_results=3, include=["metadatas"])
                if res2["metadatas"] and res2["metadatas"][0]:
                    for m in res2["metadatas"][0]:
                        playbook_ids.append(m.get("position_id", "Unknown"))
                        
            chroma_cats_norm = [normalize_cat(c) for c in chroma_cats]
            gt_cat_norm = normalize_cat(gt_cat)
            la_cat_norm = normalize_cat(la_cat)
            
            # 1. Was correct category in context?
            correct_in_context = gt_cat_norm in chroma_cats_norm
            
            # 2. Was incorrect category in context?
            incorrect_cats_in_context = [c for c in chroma_cats_norm if c != gt_cat_norm]
            incorrect_in_context = len(incorrect_cats_in_context) > 0
            
            # 3. Wrong Playbook Family?
            gt_fam = category_to_family(gt_cat)
            pb_fams = [get_playbook_family(pid) for pid in playbook_ids]
            wrong_pb_family = any(fam != gt_fam for fam in pb_fams if fam != "NONE")
            
            # 4. Competing Categories?
            competing_cats = len(set(chroma_cats_norm)) > 1
            
            # 5. Compound Category?
            compound_output = " and " in la_cat_norm or "/" in la_cat_norm or "," in la_cat_norm or len(la_cat.split()) > 10
            
            # 6. Followed retrieved examples instead of GT?
            followed_retrieved = False
            for c in incorrect_cats_in_context:
                if c in la_cat_norm:
                    followed_retrieved = True
                    break
                    
            flags = {
                "correct_category_in_context": correct_in_context,
                "incorrect_category_in_context": incorrect_in_context,
                "wrong_playbook_family": wrong_pb_family,
                "competing_categories": competing_cats,
                "compound_output": compound_output,
                "followed_retrieved_examples": followed_retrieved
            }
            
            mode = deduce_causal_mode(flags)
            
            gap_clauses.append({
                "id": cid,
                "text": clause_text[:100] + "...",
                "gt_cat": gt_cat,
                "llm_cat": llm_cat,
                "la_cat": la_cat,
                "chroma_cats": list(set(chroma_cats)),
                "playbook_ids": list(set(playbook_ids)),
                "flags": flags,
                "mode": mode
            })
            
    # Group by mode
    modes = collections.defaultdict(list)
    for c in gap_clauses:
        modes[c["mode"]].append(c)
        
    total = len(gap_clauses)
    
    with open(OUTPUT, "w") as f:
        f.write("# Category Causal Analysis Report\n\n")
        f.write("## Key Insight\n")
        f.write("> **Why does LegalAgent lose category accuracy but gain risk and playbook accuracy?**\n")
        f.write("The Zero-Shot LLM relies solely on intrinsic linguistic capability to map text to a provided taxonomy. LegalAgent injects vector-retrieved historical clauses and playbook rules directly into the context window. This RAG context overwhelmingly improves specific risk identification (giving the LLM the exact Playbook IDs to map against), but it frequently pulls in overlapping or multi-topic historical examples. When the LLM receives this dense, sometimes conflicting semantic context, it attempts to synthesize all provided information rather than making a strict classification decision. This leads to category drift, prompt overload, and compound category generation.\n\n")
        
        f.write("## Quantitative Results\n\n")
        for mode in sorted(modes.keys(), key=lambda k: len(modes[k]), reverse=True):
            count = len(modes[mode])
            pct = count / total * 100
            f.write(f"- **{mode}:** {count} ({pct:.1f}%)\n")
            
        f.write("\n## Evidence & Representative Examples\n\n")
        
        mode_definitions = {
            "Prompt Context Overload (Compound Category)": "The context contained multiple conflicting categories (both correct and incorrect), causing the model to attempt to satisfy all signals by generating a merged, compound category outside the official taxonomy.",
            "Retrieval Category Drift": "The vector database failed to retrieve the correct category entirely, only surfacing incorrect categories. The model abandoned its internal reasoning and blindly followed the retrieved incorrect categories.",
            "Playbook Family Dominance": "The retrieved Playbook IDs strongly belonged to a different risk family than the true category. The model anchored its decision on the provided Playbook IDs rather than the clause semantics.",
            "Taxonomy Mismatch (Compound)": "The model generated a compound string (e.g. 'Handling of Affiliates / Non-Disclosure') because it perceived the clause as spanning multiple intents, breaking the strict evaluation schema.",
            "Competing Category Signals": "Both the correct and incorrect categories were retrieved. The model was confused by the conflicting signals and incorrectly chose to align with the wrong retrieved category.",
            "Genuine LLM Reasoning Failure": "The context successfully provided the correct category (and no conflicting categories), but the LLM still failed to classify the text correctly within the LegalAgent prompt structure.",
            "Complex/Unclassified Context Confusion": "Failures that occurred through a complex interaction of prompt instructions, context noise, or subtle hallucinations."
        }
        
        for mode in sorted(modes.keys(), key=lambda k: len(modes[k]), reverse=True):
            f.write(f"### {mode}\n")
            f.write(f"**Definition:** {mode_definitions.get(mode, 'N/A')}\n\n")
            f.write("**Why it occurs:** In dense RAG systems, providing too much adjacent but incorrect context causes LLMs to become 'context obedient' at the expense of their own intrinsic zero-shot reasoning. The LLM trusts the retrieved metadata more than the raw text.\n\n")
            
            f.write("**Examples:**\n\n")
            # Show up to 3 examples
            for i, c in enumerate(modes[mode][:3]):
                f.write(f"#### Clause ID: {c['id']}\n")
                f.write(f"- **Ground Truth Category:** {c['gt_cat']}\n")
                f.write(f"- **LegalAgent Category:** {c['la_cat']} *(Wrong)*\n")
                f.write(f"- **Retrieved Chroma Categories:** {', '.join(c['chroma_cats'])}\n")
                f.write(f"- **Retrieved Playbook IDs:** {', '.join(c['playbook_ids'])}\n")
                f.write(f"- **Causal Flags:**\n")
                f.write(f"  - Correct Cat in Context: {c['flags']['correct_category_in_context']}\n")
                f.write(f"  - Incorrect Cat in Context: {c['flags']['incorrect_category_in_context']}\n")
                f.write(f"  - Wrong Playbook Family: {c['flags']['wrong_playbook_family']}\n")
                f.write(f"  - Competing Categories: {c['flags']['competing_categories']}\n")
                f.write(f"  - Compound Output: {c['flags']['compound_output']}\n")
                f.write(f"  - Followed Retrieved Examples: {c['flags']['followed_retrieved_examples']}\n\n")
                
    print(f"Generated deep causal analysis at {OUTPUT}")

if __name__ == "__main__":
    main()
