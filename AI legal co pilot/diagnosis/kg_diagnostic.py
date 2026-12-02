import sys
sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import connect_neo4j

def _run_cypher(session, query, **params):
    result = session.run(query, **params)
    return [dict(record) for record in result]

def main():
    driver = connect_neo4j()
    try:
        with driver.session() as session:
            # Check property completeness on Contract nodes
            null_property_checks = {}
            for prop in ["contract_id", "party_a", "party_b"]:
                result = _run_cypher(
                    session,
                    f"MATCH (c:Contract) WHERE c.{prop} IS NULL OR c.{prop} = '' RETURN count(c) AS cnt"
                )
                null_property_checks[prop] = result[0]["cnt"] if result else 0
            
            result = _run_cypher(session, "MATCH (c:Contract) RETURN count(c) AS cnt")
            total_contracts = result[0]["cnt"]
            
            print(f"Total contracts: {total_contracts}")
            print(f"Null property counts: {null_property_checks}")
            
            # Let's see some examples of the null properties
            print("\nExamples of missing properties:")
            for prop, count in null_property_checks.items():
                if count > 0:
                    examples = _run_cypher(session, f"MATCH (c:Contract) WHERE c.{prop} IS NULL OR c.{prop} = '' RETURN c.contract_id AS cid, c.party_a AS a, c.party_b AS b LIMIT 5")
                    print(f"\nMissing {prop} (Total {count}):")
                    for ex in examples:
                        print(f"  {ex}")
            
    finally:
        driver.close()

if __name__ == "__main__":
    main()
