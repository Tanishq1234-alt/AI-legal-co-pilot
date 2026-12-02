import sys
import json
import os

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import load_retrieval_queries, connect_chromadb

def generate_report():
    queries = load_retrieval_queries()
    _, legal_clauses, _ = connect_chromadb()
    
    print("# Retrieval Identifier Diagnostic Report\n")
    
    for q in queries[:5]:
        query_id = q["query_id"]
        expected_ids = q.get("expected_relevant_ids", [])
        expected_flags = q.get("expected_risk_flags", [])
        
        print(f"## {query_id}")
        print(f"**Query:** {q['query']}")
        print(f"**Expected Relevant IDs:** {expected_ids}")
        print(f"**Expected Risk Flags:** {expected_flags}")
        
        results = legal_clauses.query(
            query_texts=[q["query"]],
            n_results=10,
            include=["metadatas"]
        )
        
        retrieved_contract_ids = []
        retrieved_match_ids = []
        retrieved_clause_types = []
        
        if results["metadatas"] and results["metadatas"][0]:
            for meta in results["metadatas"][0]:
                retrieved_contract_ids.append(meta.get("contract_id", "None"))
                retrieved_match_ids.append(meta.get("match_id", "None"))
                retrieved_clause_types.append(meta.get("clause_type", "None"))
                
        print("\n**Top 10 Retrieved:**")
        print(f"Contract IDs: {retrieved_contract_ids}")
        print(f"Match IDs:    {retrieved_match_ids}")
        print(f"Clause Types: {retrieved_clause_types}")
        print("-" * 60 + "\n")

if __name__ == "__main__":
    generate_report()
