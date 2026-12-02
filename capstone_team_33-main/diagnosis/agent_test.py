import sys
sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from src.legalagent import LegalAgent

def main():
    agent = LegalAgent()
    
    # Test a compliant clause
    print("--- Test 1: Compliant Clause ---")
    clause = "This Agreement shall be governed by the laws of the State of Delaware."
    res = agent.ask(f"Is this clause compliant with the playbook? {clause}")
    print(res)

    # Test a risky clause
    print("\n--- Test 2: Risky Clause ---")
    clause = "This Agreement shall be governed by the laws of England and Wales."
    res = agent.ask(f"Is this clause compliant with the playbook? {clause}")
    print(res)

    agent.close()

if __name__ == "__main__":
    main()
