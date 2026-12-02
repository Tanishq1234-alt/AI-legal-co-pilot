import os
import sys
from collections import Counter
from neo4j import GraphDatabase, basic_auth
import chromadb
from chromadb.utils import embedding_functions

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import (
    load_all_test_metadata, load_contract_text, segment_contract_text,
    align_segments_to_clauses, detect_relevant_categories,
    normalize_risk_level, connect_chromadb, connect_neo4j, RED_FLAG_SEVERITY
)

def analyze_risk_failures():
    _, legal_clauses, _ = connect_chromadb()
    neo4j_driver = connect_neo4j()

    test_data = load_all_test_metadata()

    results = []
    
    neo4j_count = 0
    chroma_count = 0
    total_count = 0
    
    neo4j_preds = []
    chroma_preds = []
    
    neo4j_categories_triggered = Counter()
    red_flag_severities = Counter()
    
    chroma_raw_distributions = []
    
    misclassifications = Counter()
    
    neo4j_confusion = {"LOW": Counter(), "MEDIUM": Counter(), "HIGH": Counter(), "CRITICAL": Counter()}
    chroma_confusion = {"LOW": Counter(), "MEDIUM": Counter(), "HIGH": Counter(), "CRITICAL": Counter()}

    with neo4j_driver.session() as neo4j_session:
        for contract_id, metadata in test_data:
            clause_mapping = metadata.get("clause_mapping", [])
            if not clause_mapping:
                continue

            raw_text = load_contract_text(contract_id)
            segments = segment_contract_text(raw_text)

            if not segments:
                continue

            alignments = align_segments_to_clauses(segments, clause_mapping)

            for alignment in alignments:
                gt_risk = normalize_risk_level(
                    clause_mapping[alignment["clause_idx"]].get("risk_level", "low")
                )

                if not (alignment["matched"] and alignment["matched_segment"]):
                    continue
                    
                total_count += 1
                segment_text = alignment["matched_segment"]
                
                # Check Neo4j
                categories = detect_relevant_categories(segment_text)
                neo4j_risk = None
                flag_id = None
                
                if categories:
                    result = neo4j_session.run(
                        """
                        MATCH (c:ClauseCategory)-[:HAS_RISK]->(r:RedFlag)
                        WHERE c.name IN $categories
                        RETURN r.id AS flag_id, r.severity AS severity, c.name AS category
                        ORDER BY r.severity DESC
                        LIMIT 1
                        """,
                        categories=categories
                    )
                    records = list(result)
                    if records:
                        flag_id = records[0]["flag_id"]
                        neo4j_categories_triggered[records[0]["category"]] += 1
                        neo4j_risk = (records[0]["severity"] or "high").upper()
                        
                pred_risk = None
                source = None
                
                if neo4j_risk and flag_id:
                    playbook_severity = RED_FLAG_SEVERITY.get(flag_id)
                    pred_risk = playbook_severity if playbook_severity else neo4j_risk
                    source = "Neo4j"
                    neo4j_count += 1
                    neo4j_preds.append(pred_risk)
                    red_flag_severities[pred_risk] += 1
                    neo4j_confusion[gt_risk][pred_risk] += 1
                else:
                    # Check ChromaDB
                    try:
                        res = legal_clauses.query(
                            query_texts=[segment_text],
                            n_results=min(5, legal_clauses.count()),
                            include=["metadatas"]
                        )
                        if res["metadatas"] and res["metadatas"][0]:
                            risk_levels = [normalize_risk_level(m.get("risk_level", "low")) for m in res["metadatas"][0]]
                            counter = Counter(risk_levels)
                            chroma_raw_distributions.append(dict(counter))
                            
                            weighted = {}
                            RISK_SEVERITY_ORDER = {"LOW": 0, "MEDIUM": 1, "HIGH": 2, "CRITICAL": 3}
                            for level, count in counter.items():
                                weight = RISK_SEVERITY_ORDER.get(level, 0) + 1
                                weighted[level] = count * weight
                            pred_risk = max(weighted, key=weighted.get)
                            source = "ChromaDB"
                            chroma_count += 1
                            chroma_preds.append(pred_risk)
                            chroma_confusion[gt_risk][pred_risk] += 1
                    except:
                        pred_risk = "LOW"
                        source = "ChromaDB (Error)"
                
                if pred_risk != gt_risk:
                    misclassifications[f"GT: {gt_risk} -> Pred: {pred_risk} (Source: {source})"] += 1

    print("\n" + "="*50)
    print("RISK DETECTION FAILURE ANALYSIS")
    print("="*50)
    
    print(f"\n1. Source of prediction")
    print(f"Neo4j: {neo4j_count}")
    print(f"ChromaDB: {chroma_count}")
    print(f"Total: {total_count}")
    
    print(f"\n2. Predicted risk distribution by source")
    print(f"Neo4j: {dict(Counter(neo4j_preds))}")
    print(f"ChromaDB: {dict(Counter(chroma_preds))}")
    
    print(f"\n3. Neo4j category trigger frequencies")
    for k, v in neo4j_categories_triggered.most_common():
        print(f"  {k}: {v}")
        
    print(f"\n4. Red flag severity frequencies")
    for k, v in red_flag_severities.most_common():
        print(f"  {k}: {v}")
        
    print(f"\n5. ChromaDB nearest-neighbor risk distribution summary")
    # Count how often MEDIUM appears in the 5 neighbors
    medium_in_neighbors = sum(1 for d in chroma_raw_distributions if "MEDIUM" in d)
    print(f"  Clauses where MEDIUM was among nearest neighbors: {medium_in_neighbors}/{len(chroma_raw_distributions)}")
    
    print(f"\n6. Confusion matrix separated by Neo4j vs ChromaDB")
    print("Neo4j Confusion (GT -> Pred):")
    for gt in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]:
        print(f"  GT {gt}: {dict(neo4j_confusion[gt])}")
        
    print("\nChromaDB Confusion (GT -> Pred):")
    for gt in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]:
        print(f"  GT {gt}: {dict(chroma_confusion[gt])}")

    print(f"\n7. Top 20 most common misclassifications")
    for k, v in misclassifications.most_common(20):
        print(f"  {k}: {v}")
        
    print(f"\n8. Percentage of clauses where:")
    print(f"  Neo4j path was used: {neo4j_count/total_count*100:.1f}%")
    print(f"  ChromaDB fallback was used: {chroma_count/total_count*100:.1f}%")

if __name__ == "__main__":
    analyze_risk_failures()
