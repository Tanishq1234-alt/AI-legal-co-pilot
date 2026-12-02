import json
import os

LLM = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/llm_only_predictions_200.json"
LA = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/legalagent_predictions_200.json"

with open(LLM) as f: llm_data = json.load(f)["clauses"]
with open(LA) as f: la_data = json.load(f)["clauses"]

llm_dict = {c["clause_id"]: c for c in llm_data}
la_dict = {c["clause_id"]: c for c in la_data}

both_correct = 0
llm_correct = []
for cid, l_c in llm_dict.items():
    la_c = la_dict[cid]
    l_ok = l_c["ai_playbook_id"] == l_c["gt_playbook_id"]
    la_ok = la_c["ai_playbook_id"] == la_c["gt_playbook_id"]
    if l_ok: llm_correct.append(cid)
    if l_ok and la_ok: both_correct += 1

print(f"Both Correct: {both_correct}")
print("LLM Correct IDs:", llm_correct)
for cid in llm_correct:
    print(f"  {cid}: GT={llm_dict[cid]['gt_playbook_id']} | LLM={llm_dict[cid]['ai_playbook_id']} | LA={la_dict[cid]['ai_playbook_id']}")

# Playbook Family mapping logic
def get_family(pb_id):
    if not pb_id or pb_id == "N/A" or pb_id == "NONE":
        return "NONE"
    # Usually the family is the prefix before the first underscore, or first two parts
    # e.g. CI_DEF_100 -> CI, TERM_RF_01 -> TERM, AFFL_101 -> AFFL
    parts = pb_id.split("_")
    if len(parts) > 1:
        # custom mapping based on user example:
        if pb_id.startswith("CI_"): return "CI"
        if pb_id.startswith("TERM_"): return "TERM"
        if pb_id.startswith("AFFL_"): return "AFFL"
        if pb_id.startswith("GOV_") or pb_id.startswith("GLJ_"): return "GOV"
        if pb_id.startswith("USE_") or pb_id.startswith("PURP_"): return "USE"
        if pb_id.startswith("EXCL_") or pb_id.startswith("CARV_"): return "EXCL"
        if pb_id.startswith("RET_") or pb_id.startswith("RETURN_"): return "RET"
        if pb_id.startswith("UNR_"): return "UNR"
        return parts[0]
    return pb_id

print("\n--- Playbook Family Check ---")
for cid, l_c in llm_dict.items():
    la_c = la_dict[cid]
    gt_pb = l_c["gt_playbook_id"]
    llm_pb = l_c["ai_playbook_id"]
    
    gt_fam = get_family(gt_pb)
    llm_fam = get_family(llm_pb)
    
    if gt_fam == llm_fam and gt_pb != llm_pb:
        print(f"Family Correct but Exact Wrong: {cid} | GT={gt_pb} ({gt_fam}) | LLM={llm_pb} ({llm_fam})")

print("\n--- Category Check ---")
llm_cats = set([c["ai_category"] for c in llm_data])
gt_cats = set([c["gt_category"] for c in llm_data])
la_cats = set([c["ai_category"] for c in la_data])
print("GT Cats (first 5):", list(gt_cats)[:5])
print("LLM Cats (first 5):", list(llm_cats)[:5])
print("LA Cats (first 5):", list(la_cats)[:5])
