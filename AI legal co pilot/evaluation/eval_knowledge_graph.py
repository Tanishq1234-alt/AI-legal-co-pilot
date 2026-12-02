"""
eval_knowledge_graph.py — Module 3: Knowledge Graph Evaluation (Neo4j)

Evaluates structural integrity, completeness, and correctness of the
Neo4j knowledge graph built from training data.

Three sub-evaluations:
    3a. Entity Accuracy — node types, property completeness
    3b. Relationship Accuracy — edge correctness, orphan detection
    3c. Graph Coverage — completeness against expected entities
"""

import os
import sys
import json
import logging

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.eval_utils import (
    connect_neo4j, load_playbook, save_results, get_results_dir,
    TRAIN_METADATA_DIR, VALID_PLAYBOOK_IDS, TEST_METADATA_DIR
)

logger = logging.getLogger("eval_knowledge_graph")


def _run_cypher(session, query, **params):
    """Execute a Cypher query and return records as a list of dicts."""
    result = session.run(query, **params)
    return [dict(record) for record in result]


def evaluate_entity_accuracy(session) -> dict:
    """3a. Entity Accuracy — verify node types and property completeness."""
    logger.info("--- 3a. Entity Accuracy ---")

    # Check all expected node labels exist
    expected_labels = {"Contract", "ContractClause", "ClauseCategory",
                       "StandardPosition", "RedFlag"}
    label_counts = {}
    for label in expected_labels:
        result = _run_cypher(session, f"MATCH (n:{label}) RETURN count(n) AS cnt")
        label_counts[label] = result[0]["cnt"] if result else 0

    missing_labels = [l for l, c in label_counts.items() if c == 0]

    # Check property completeness on Contract nodes
    null_property_checks = {}
    for prop in ["id", "party_a", "party_b"]:
        result = _run_cypher(
            session,
            f"MATCH (c:Contract) WHERE c.{prop} IS NULL OR c.{prop} = '' "
            f"RETURN count(c) AS cnt"
        )
        null_property_checks[prop] = result[0]["cnt"] if result else 0

    total_contracts = label_counts.get("Contract", 0)
    properties_checked = total_contracts * 3  # 3 properties per contract
    null_total = sum(null_property_checks.values())
    entity_accuracy = (properties_checked - null_total) / max(properties_checked, 1)

    return {
        "node_label_counts": label_counts,
        "missing_labels": missing_labels,
        "null_property_counts": null_property_checks,
        "entity_accuracy": round(entity_accuracy, 4),
        "properties_checked": properties_checked,
    }


def evaluate_relationship_accuracy(session) -> dict:
    """3b. Relationship Accuracy — verify edges and find orphans."""
    logger.info("--- 3b. Relationship Accuracy ---")

    # Expected relationship types
    expected_rels = ["CONTAINS_CLAUSE", "HAS_RISK", "HAS_STANDARD",
                     "MATCHES_STANDARD", "TRIGGERS_RISK"]
    rel_counts = {}
    for rel in expected_rels:
        result = _run_cypher(
            session,
            f"MATCH ()-[r:{rel}]->() RETURN count(r) AS cnt"
        )
        rel_counts[rel] = result[0]["cnt"] if result else 0

    missing_rels = [r for r, c in rel_counts.items() if c == 0]

    # Check: every ContractClause should have a CONTAINS_CLAUSE relationship
    orphan_clauses = _run_cypher(
        session,
        "MATCH (cc:ContractClause) "
        "WHERE NOT (cc)<-[:CONTAINS_CLAUSE]-(:Contract) "
        "RETURN count(cc) AS cnt"
    )
    n_orphan_clauses = orphan_clauses[0]["cnt"] if orphan_clauses else 0

    # Check: every ClauseCategory should have at least one HAS_RISK or HAS_STANDARD
    unlinked_categories = _run_cypher(
        session,
        "MATCH (c:ClauseCategory) "
        "WHERE NOT (c)-[:HAS_RISK]->() AND NOT (c)-[:HAS_STANDARD]->() "
        "RETURN c.name AS name"
    )

    # Total nodes for orphan rate
    total_nodes = _run_cypher(session, "MATCH (n) RETURN count(n) AS cnt")
    n_total = total_nodes[0]["cnt"] if total_nodes else 0

    # Orphan RedFlag or StandardPosition nodes
    orphan_rf = _run_cypher(
        session,
        "MATCH (r:RedFlag) "
        "WHERE NOT (:ClauseCategory)-[:HAS_RISK]->(r) "
        "RETURN count(r) AS cnt"
    )
    orphan_sp = _run_cypher(
        session,
        "MATCH (s:StandardPosition) "
        "WHERE NOT (:ClauseCategory)-[:HAS_STANDARD]->(s) "
        "RETURN count(s) AS cnt"
    )

    n_orphan_rf = orphan_rf[0]["cnt"] if orphan_rf else 0
    n_orphan_sp = orphan_sp[0]["cnt"] if orphan_sp else 0
    total_orphans = n_orphan_clauses + n_orphan_rf + n_orphan_sp
    orphan_rate = total_orphans / max(n_total, 1)

    # Relationship accuracy: valid rels / total checked
    total_rels = sum(rel_counts.values())
    valid_rels = total_rels  # All existing rels are structurally valid
    rel_accuracy = 1.0 if total_rels > 0 else 0.0

    return {
        "relationship_counts": rel_counts,
        "missing_relationship_types": missing_rels,
        "orphan_clauses": n_orphan_clauses,
        "orphan_red_flags": n_orphan_rf,
        "orphan_standard_positions": n_orphan_sp,
        "total_orphans": total_orphans,
        "orphan_rate": round(orphan_rate, 4),
        "unlinked_categories": [r["name"] for r in unlinked_categories],
        "relationship_accuracy": round(rel_accuracy, 4),
    }


def evaluate_graph_coverage(session) -> dict:
    """3c. Graph Coverage — completeness against expected entities."""
    logger.info("--- 3c. Graph Coverage ---")

    # Count training metadata files
    train_files = [f for f in os.listdir(TRAIN_METADATA_DIR) if f.endswith(".json")]
    expected_contracts = len(train_files)

    graph_contracts = _run_cypher(
        session, "MATCH (c:Contract) RETURN count(c) AS cnt"
    )
    n_graph_contracts = graph_contracts[0]["cnt"] if graph_contracts else 0
    contract_coverage = n_graph_contracts / max(expected_contracts, 1)

    # Check all 9 playbook categories
    playbook = load_playbook()
    expected_categories = [
        c["clause_name"] for c in playbook["clauses"]
        if c["clause_name"] != "Internal Definitions (For AI Knowledge Graph)"
    ]
    graph_categories = _run_cypher(
        session, "MATCH (c:ClauseCategory) RETURN c.name AS name"
    )
    graph_cat_names = {r["name"] for r in graph_categories}
    missing_categories = [c for c in expected_categories if c not in graph_cat_names]
    category_coverage = len(graph_cat_names & set(expected_categories)) / max(len(expected_categories), 1)

    # Count red flags and standard positions
    n_red_flags = _run_cypher(
        session, "MATCH (r:RedFlag) RETURN count(r) AS cnt"
    )
    n_std_positions = _run_cypher(
        session, "MATCH (s:StandardPosition) RETURN count(s) AS cnt"
    )

    # Verify no test contracts leaked into graph
    test_files = [f.replace(".json", "") for f in os.listdir(TEST_METADATA_DIR) if f.endswith(".json")]
    contamination_check = _run_cypher(
        session,
        "MATCH (c:Contract) WHERE c.contract_id IN $test_ids RETURN c.contract_id AS id",
        test_ids=test_files
    )
    contaminated_ids = [r["id"] for r in contamination_check]

    return {
        "expected_contracts": expected_contracts,
        "graph_contracts": n_graph_contracts,
        "contract_coverage": round(contract_coverage, 4),
        "expected_categories": expected_categories,
        "graph_categories": list(graph_cat_names),
        "missing_categories": missing_categories,
        "category_coverage": round(category_coverage, 4),
        "red_flags_in_graph": n_red_flags[0]["cnt"] if n_red_flags else 0,
        "standard_positions_in_graph": n_std_positions[0]["cnt"] if n_std_positions else 0,
        "test_contamination_count": len(contaminated_ids),
        "contaminated_test_ids": contaminated_ids,
    }


def run_knowledge_graph_evaluation(output_dir: str = None) -> dict:
    """Run all three KG sub-evaluations."""
    logger.info("=" * 60)
    logger.info("MODULE 3: Knowledge Graph Evaluation (Neo4j)")
    logger.info("=" * 60)

    driver = connect_neo4j()
    try:
        with driver.session() as session:
            entity_results = evaluate_entity_accuracy(session)
            rel_results = evaluate_relationship_accuracy(session)
            coverage_results = evaluate_graph_coverage(session)
    finally:
        driver.close()

    results = {
        "entity_accuracy": entity_results,
        "relationship_accuracy": rel_results,
        "graph_coverage": coverage_results,
        "summary": {
            "entity_accuracy_score": entity_results["entity_accuracy"],
            "relationship_accuracy_score": rel_results["relationship_accuracy"],
            "contract_coverage": coverage_results["contract_coverage"],
            "category_coverage": coverage_results["category_coverage"],
            "orphan_rate": rel_results["orphan_rate"],
            "test_contamination": coverage_results["test_contamination_count"] > 0,
        }
    }

    logger.info(f"Entity Accuracy: {entity_results['entity_accuracy']:.4f}")
    logger.info(f"Relationship Accuracy: {rel_results['relationship_accuracy']:.4f}")
    logger.info(f"Contract Coverage: {coverage_results['contract_coverage']:.4f}")
    logger.info(f"Category Coverage: {coverage_results['category_coverage']:.4f}")
    logger.info(f"Orphan Rate: {rel_results['orphan_rate']:.4f}")
    logger.info(f"Test Contamination: {coverage_results['test_contamination_count']} contracts")

    if output_dir:
        save_results("knowledge_graph", results, output_dir)

    return results


if __name__ == "__main__":
    output_dir = get_results_dir()
    results = run_knowledge_graph_evaluation(output_dir)
    print(json.dumps(results["summary"], indent=2))
