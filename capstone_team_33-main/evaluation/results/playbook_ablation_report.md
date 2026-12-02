# Playbook-Centric Ablation Study

## Research Question
> How much value comes from structured retrieval and knowledge-graph grounding beyond simply providing the playbook to the LLM?

**Total Clauses Evaluated:** 200

## 1. Performance Comparison

| Metric | LLM-Only (No Playbook) | LLM + Full Playbook | LegalAgent (RAG+KG) |
|---|---|---|---|
| Exact Playbook Accuracy | 4.0% (8) | 35.0% (70) | 31.5% (63) |
| Playbook Family Accuracy | 46.0% (92) | 62.5% (125) | 62.0% (124) |
| Binary Risk Accuracy | 58.0% (116) | 70.0% (140) | 51.0% (102) |

## 2. Playbook Retrieval Efficiency
Measures how frequently ChromaDB retrieves the Ground Truth Playbook ID for the clause.

- **Top-1 Recall:** 14.0% (28/200)
- **Top-3 Recall:** 29.5% (59/200)
- **Top-5 Recall:** 43.5% (87/200)

## 3. Additional Analysis: RAG Success vs Full Context Failure
Analyzing cases where providing the **Full Playbook in Prompt** failed, but the **LegalAgent (RAG)** succeeded.

**Total Cases:** 27

- **Was correct playbook retrieved?** Yes in 15/27 cases (55.6%).
- **Was it ranked highly?** Top-1 in 3 cases, Top-3 in 12 cases.
- **Did retrieval reduce search space?** Yes. Instead of forcing the LLM to search across ~30 playbook entries, RAG narrowed the decision down to the Top-3 or Top-5 highly relevant candidates. By narrowing the focus, the LLM avoids being distracted by structurally similar but contextually incorrect playbook IDs located elsewhere in the massive catalog.

### Example Traces
#### Clause: C0209
- **Ground Truth Playbook:** UNR_RF_01
- **LLM+Full Playbook Predicted:** GOV_100
- **LegalAgent Retrieval Rank:** 5
- **Retrieved Candidate Set:** GOV_RF_01, RETURN_RF_01, TERM_101, TERM_100, UNR_RF_01

#### Clause: C0723
- **Ground Truth Playbook:** UNR_RF_01
- **LLM+Full Playbook Predicted:** EXCL_101
- **LegalAgent Retrieval Rank:** -1
- **Retrieved Candidate Set:** GOV_RF_01, AFFL_101, EXCL_100, EXCL_101, EXCL_RF_02

#### Clause: C0129
- **Ground Truth Playbook:** RETURN_RF_02
- **LLM+Full Playbook Predicted:** RETURN_100
- **LegalAgent Retrieval Rank:** 1
- **Retrieved Candidate Set:** RETURN_RF_02, RETURN_RF_03, RETURN_100, RETURN_101, RETURN_RF_01

#### Clause: C0028
- **Ground Truth Playbook:** UNR_RF_01
- **LLM+Full Playbook Predicted:** EXCL_100
- **LegalAgent Retrieval Rank:** -1
- **Retrieved Candidate Set:** CI_RF_01, CI_DEF_100, CI_RF_03, CI_DEF_101, CI_RF_02

#### Clause: C0582
- **Ground Truth Playbook:** RETURN_RF_02
- **LLM+Full Playbook Predicted:** RETURN_101
- **LegalAgent Retrieval Rank:** 4
- **Retrieved Candidate Set:** TERM_RF_02, RETURN_RF_03, TERM_RF_03, RETURN_RF_02, TERM_RF_01

