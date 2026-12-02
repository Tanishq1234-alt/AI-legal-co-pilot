# Retrieval vs Reasoning Decomposition

Analyzing the full 200-clause evaluation set to determine whether LegalAgent is constrained by **Retrieval Recall** or **LLM Selection (Reasoning)**.

## 1. Ground-Truth Presence in Context
Where was the correct playbook found during retrieval?
- **Neo4j Graph Context:** 130/200 (65.0%)
- **Chroma Semantic (Top-1):** 28/200 (14.0%)
- **Chroma Semantic (Top-3):** 59/200 (29.5%)
- **Chroma Semantic (Top-5):** 87/200 (43.5%)
- **Present ANYWHERE (Retrieval Success):** 139/200 (69.5%)

## 2. LLM Selection Behavior (When Retrieval Succeeds)
Out of the 139 clauses where the Ground Truth Playbook was successfully retrieved and placed in the prompt context:
- **LLM Selected it (Exact Match):** 41/139 (29.5%)
- **LLM Selected a Neighboring Playbook (Same Family):** 57/139 (41.0%)
- **LLM Selected a Playbook from a Different Family:** 41/139 (29.5%)

## 3. Confusion Matrix (Retrieval vs Reasoning Bottleneck)
| Outcome | Count | % of Total |
|---|---|---|
| **Retrieval Failed** (Correct ID not in Context) | 61 | 30.5% |
| **Retrieval Succeeded + LLM Failed** (ID in Context, but LLM ignored it) | 98 | 49.0% |
| **Retrieval Succeeded + LLM Succeeded** (Perfect Pipeline) | 41 | 20.5% |

## 4. Theoretical Upper Bound
> If LegalAgent possessed perfect reasoning and **always** chose the correct playbook whenever retrieval surfaced it, what would the playbook accuracy become?

- **Current LegalAgent Accuracy:** 31.5%
- **Theoretical Upper Bound (Retrieval Ceiling):** 69.5%

**Conclusion:** The absolute ceiling for the current RAG architecture is 69.5%. The LLM's reasoning failure (context overload / distraction) accounts for a 38.0% loss in accuracy. To break past 69.5%, the retrieval recall (specifically ChromaDB semantic search) must be improved.
