import sys
import json

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import load_retrieval_queries, connect_chromadb, normalize_clause_type

def main():
    queries = load_retrieval_queries()
    _, legal_clauses, _ = connect_chromadb()
    
    query_results = []
    
    for q in queries:
        query_id = q["query_id"]
        query_text = q["query"]
        category = q.get("category", "unknown")
        risk_level = q.get("risk_level", "unknown")
        expected_flags = q.get("expected_risk_flags", [])
        
        if not expected_flags:
            continue  # Skip queries with no expected targets
        
        results = legal_clauses.query(
            query_texts=[query_text],
            n_results=10,
            include=["metadatas", "distances"]
        )
        
        retrieved_match_ids = []
        retrieved_details = []
        if results["metadatas"] and results["metadatas"][0]:
            for i, meta in enumerate(results["metadatas"][0]):
                mid = meta.get("match_id", "")
                ct = meta.get("clause_type", "")
                cid = meta.get("contract_id", "")
                dist = float(results["distances"][0][i]) if results["distances"] else None
                retrieved_match_ids.append(mid)
                retrieved_details.append({
                    "rank": i + 1,
                    "match_id": mid,
                    "clause_type": ct,
                    "contract_id": cid[:12] + "...",
                    "distance": round(dist, 4) if dist else None
                })
        
        # Check success
        found = any(mid in expected_flags for mid in retrieved_match_ids)
        rank_first = -1
        for i, mid in enumerate(retrieved_match_ids):
            if mid in expected_flags:
                rank_first = i + 1
                break
        
        query_results.append({
            "query_id": query_id,
            "query": query_text,
            "category": category,
            "risk_level": risk_level,
            "expected_flags": expected_flags,
            "found_in_top10": found,
            "rank_first_match": rank_first,
            "top10_match_ids": retrieved_match_ids,
            "top10_details": retrieved_details,
        })
    
    # Sort: failures first (not found), then by rank (higher rank = worse)
    failures = [r for r in query_results if not r["found_in_top10"]]
    partial = [r for r in query_results if r["found_in_top10"] and r["rank_first_match"] > 1]
    partial.sort(key=lambda x: -x["rank_first_match"])
    
    ranked = failures + partial
    
    print(f"# Failed & Degraded Retrieval Query Analysis")
    print(f"\n**Total queries with expected targets:** {len(query_results)}")
    print(f"**Complete failures (not in top 10):** {len(failures)}")
    print(f"**Partial failures (found but not rank 1):** {len(partial)}")
    print(f"**Perfect (rank 1):** {len(query_results) - len(failures) - len(partial)}")
    
    for i, r in enumerate(ranked[:20]):
        status = "NOT FOUND" if not r["found_in_top10"] else f"Found at rank {r['rank_first_match']}"
        print(f"\n{'='*70}")
        print(f"## {i+1}. {r['query_id']} [{status}]")
        print(f"**Query:** {r['query']}")
        print(f"**Category:** {r['category']} | **Risk:** {r['risk_level']}")
        print(f"**Expected:** {r['expected_flags']}")
        print(f"\n**Top 10 Retrieved:**")
        for d in r["top10_details"]:
            marker = " <<< MATCH" if d["match_id"] in r["expected_flags"] else ""
            print(f"  Rank {d['rank']}: {d['match_id']:20s} | {d['clause_type']:45s} | dist={d['distance']}{marker}")
        
        # Diagnosis
        print(f"\n**Diagnosis:**")
        expected_prefix = r["expected_flags"][0].split("_")[0] if r["expected_flags"] else ""
        retrieved_prefixes = [mid.split("_")[0] for mid in r["top10_match_ids"]]
        
        if not r["found_in_top10"]:
            # Check if correct category was retrieved but wrong specific flag
            same_category = sum(1 for p in retrieved_prefixes if p == expected_prefix)
            if same_category > 0:
                print(f"  - ChromaDB retrieved {same_category}/10 results from the CORRECT category prefix ({expected_prefix}_*)")
                print(f"  - But none matched the specific risk flag {r['expected_flags'][0]}")
                print(f"  - This suggests the specific risk variant is not well-represented in the training embeddings")
            else:
                print(f"  - ChromaDB retrieved NO results from the expected category ({expected_prefix}_*)")
                dominant = max(set(retrieved_prefixes), key=retrieved_prefixes.count)
                print(f"  - Results are dominated by '{dominant}_*' category instead")
                print(f"  - The query's semantic meaning may not align with how this category is embedded")
        else:
            print(f"  - Target found at rank {r['rank_first_match']} (not rank 1)")
            wrong_before = [d for d in r["top10_details"][:r["rank_first_match"]-1]]
            if wrong_before:
                wrong_types = [d["match_id"] for d in wrong_before]
                print(f"  - {len(wrong_before)} incorrect results ranked higher: {wrong_types}")

if __name__ == "__main__":
    main()
