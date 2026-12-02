import os
import sys
import json
import random
from collections import defaultdict, Counter

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.run_legalagent_predictions import collect_clauses_with_raw_text

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
SEED = 42
TOTAL_NEEDED = 200
OUT_OF_SCOPE_TARGET = 36 # ~18% of 200

def main():
    print("Collecting clauses...")
    # This function already performs the < 35 words and non-substantive filtering
    all_clauses = collect_clauses_with_raw_text()
    
    candidate_clauses = [c for c in all_clauses if c["aligned"] and c["raw_clause_text"]]
    
    print(f"Total extracted clauses: {len(all_clauses)}")
    print(f"Total substantive candidates after filtering: {len(candidate_clauses)}")
    total_filtered = len(all_clauses) - len(candidate_clauses)
    
    rng = random.Random(SEED)
    
    buckets = defaultdict(list)
    for c in candidate_clauses:
        buckets[c["normalised_category"]].append(c)
        
    selected = []
    
    # 1. Select Out of Scope clauses
    oos_pool = buckets.get("Policy: Unrecognized Clauses", [])
    oos_selected = rng.sample(oos_pool, min(OUT_OF_SCOPE_TARGET, len(oos_pool)))
    selected.extend(oos_selected)
    
    print(f"Selected {len(oos_selected)} Out of Scope clauses.")
    
    # 2. Select remaining clauses evenly from the other categories
    remaining_target = TOTAL_NEEDED - len(selected)
    other_categories = [cat for cat in buckets.keys() if cat != "Policy: Unrecognized Clauses"]
    
    # Stratify by category, prioritizing risk diversity within category
    # Simple algorithm: target ~ remaining_target / len(other_categories) per category
    
    # Let's do a round-robin allocation to reach the target exactly
    allocations = {cat: 0 for cat in other_categories}
    pools = {cat: list(buckets[cat]) for cat in other_categories}
    
    for _ in range(remaining_target):
        # Pick the category with the lowest allocation that still has clauses in its pool
        available_cats = [c for c in other_categories if len(pools[c]) > allocations[c]]
        if not available_cats:
            break
        chosen_cat = min(available_cats, key=lambda c: allocations[c])
        allocations[chosen_cat] += 1
        
    for cat in other_categories:
        n_needed = allocations[cat]
        pool = pools[cat]
        
        by_risk = defaultdict(list)
        for c in pool:
            by_risk[c["gt_risk_level"]].append(c)
            
        diversified = []
        risk_keys = list(by_risk.keys())
        rng.shuffle(risk_keys)
        
        # Round robin across risk levels
        while len(diversified) < n_needed:
            added = False
            for risk in risk_keys:
                if len(diversified) >= n_needed:
                    break
                if by_risk[risk]:
                    chosen = rng.choice(by_risk[risk])
                    by_risk[risk].remove(chosen)
                    diversified.append(chosen)
                    added = True
            if not added:
                break
                
        selected.extend(diversified)
        
    rng.shuffle(selected)
    
    print(f"Final selected count: {len(selected)}")
    
    cat_dist = Counter(c["normalised_category"] for c in selected)
    risk_dist = Counter(c["gt_risk_level"] for c in selected)
    oos_count = cat_dist.get("Policy: Unrecognized Clauses", 0)
    
    qc_data = {
        "sampling_seed": SEED,
        "total_candidate_clauses": len(candidate_clauses),
        "total_filtered_clauses": total_filtered,
        "final_selected_clauses": len(selected),
        "out_of_scope_count": oos_count,
        "category_distribution": dict(cat_dist),
        "risk_distribution": dict(risk_dist),
        "clause_ids": [c["clause_id"] for c in selected]
    }
    
    qc_path = os.path.join(OUTPUT_DIR, "llm_judge_200_qc.json")
    with open(qc_path, "w") as f:
        json.dump(qc_data, f, indent=2)
        
    print(f"Saved QC to {qc_path}")
    
    ids_data = [
        {
            "clause_id": c["clause_id"],
            "contract_id": c["contract_id"],
            "gt_category": c["normalised_category"],
            "sampling_seed": SEED
        }
        for c in selected
    ]
    
    ids_path = os.path.join(OUTPUT_DIR, "llm_judge_200_clause_ids.json")
    with open(ids_path, "w") as f:
        json.dump(ids_data, f, indent=2)
        
    print(f"Saved IDs to {ids_path}")
    
    # Save the full selected list so Phase 2 can use it without resampling
    selected_path = os.path.join(OUTPUT_DIR, "llm_judge_200_selected_full.json")
    with open(selected_path, "w") as f:
        json.dump(selected, f, indent=2)
        
if __name__ == "__main__":
    main()
