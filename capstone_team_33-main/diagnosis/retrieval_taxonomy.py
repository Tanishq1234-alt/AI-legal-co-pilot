import sys
from collections import Counter

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import load_retrieval_queries, connect_chromadb

def get_category_prefix(flag):
    """Extract category prefix: TERM_RF_03 -> TERM, AFFL_RF_01 -> AFFL, CI_DEF_100 -> CI"""
    parts = flag.split("_")
    return parts[0]

def main():
    queries = load_retrieval_queries()
    _, legal_clauses, _ = connect_chromadb()

    category_failures = []  # Expected category not in top 10
    riskflag_failures = []  # Correct category but wrong risk flag
    successes = []

    category_correct = 0
    riskflag_correct = 0
    total_with_targets = 0

    for q in queries:
        expected_flags = q.get("expected_risk_flags", [])
        if not expected_flags:
            continue
        total_with_targets += 1

        results = legal_clauses.query(
            query_texts=[q["query"]],
            n_results=10,
            include=["metadatas"]
        )

        retrieved_match_ids = []
        if results["metadatas"] and results["metadatas"][0]:
            for meta in results["metadatas"][0]:
                retrieved_match_ids.append(meta.get("match_id", ""))

        expected_flag = expected_flags[0]
        expected_prefix = get_category_prefix(expected_flag)

        # Check strict risk-flag match
        strict_hit = any(mid == expected_flag for mid in retrieved_match_ids)

        # Check category-level match (ignore RF_01/RF_02/RF_03 distinctions)
        retrieved_prefixes = [get_category_prefix(mid) for mid in retrieved_match_ids]
        category_hit = expected_prefix in retrieved_prefixes

        if strict_hit:
            riskflag_correct += 1
            category_correct += 1
            successes.append(q["query_id"])
        elif category_hit:
            # Right category, wrong risk flag
            category_correct += 1
            riskflag_failures.append({
                "query_id": q["query_id"],
                "query": q["query"],
                "category": q.get("category", ""),
                "expected": expected_flag,
                "expected_prefix": expected_prefix,
                "retrieved_from_category": [mid for mid in retrieved_match_ids if get_category_prefix(mid) == expected_prefix],
            })
        else:
            # Wrong category entirely
            category_failures.append({
                "query_id": q["query_id"],
                "query": q["query"],
                "category": q.get("category", ""),
                "expected": expected_flag,
                "expected_prefix": expected_prefix,
                "retrieved_prefixes": retrieved_prefixes,
                "dominant_prefix": Counter(retrieved_prefixes).most_common(1)[0][0] if retrieved_prefixes else "N/A",
            })

    total_failures = len(category_failures) + len(riskflag_failures)

    print("=" * 70)
    print("RETRIEVAL FAILURE TAXONOMY ANALYSIS")
    print("=" * 70)

    print(f"\nTotal queries with expected targets: {total_with_targets}")
    print(f"Successes (strict risk-flag match in top 10): {len(successes)}")
    print(f"Total failures: {total_failures}")

    print(f"\n--- Group 1: Category Retrieval Failures ---")
    print(f"Count: {len(category_failures)}")
    print(f"Percentage of total failures: {len(category_failures)/max(total_failures,1)*100:.1f}%")
    for f in category_failures:
        print(f"  {f['query_id']}: Expected {f['expected']} ({f['expected_prefix']}_*)")
        print(f"    Query: {f['query'][:80]}...")
        print(f"    Retrieved dominated by: {f['dominant_prefix']}_*")

    print(f"\n--- Group 2: Risk-Flag Discrimination Failures ---")
    print(f"Count: {len(riskflag_failures)}")
    print(f"Percentage of total failures: {len(riskflag_failures)/max(total_failures,1)*100:.1f}%")
    for f in riskflag_failures:
        print(f"  {f['query_id']}: Expected {f['expected']}")
        print(f"    Query: {f['query'][:80]}...")
        print(f"    Retrieved from same category: {f['retrieved_from_category'][:5]}")

    print(f"\n--- Accuracy Comparison ---")
    print(f"A. Category-level Retrieval Accuracy: {category_correct}/{total_with_targets} = {category_correct/total_with_targets*100:.1f}%")
    print(f"B. Risk-Flag Retrieval Accuracy:      {riskflag_correct}/{total_with_targets} = {riskflag_correct/total_with_targets*100:.1f}%")
    print(f"   Gap (category - riskflag):          {(category_correct - riskflag_correct)}/{total_with_targets} = {(category_correct - riskflag_correct)/total_with_targets*100:.1f}%")

if __name__ == "__main__":
    main()
