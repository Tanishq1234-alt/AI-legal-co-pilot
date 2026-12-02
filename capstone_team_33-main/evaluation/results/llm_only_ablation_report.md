# LLM-Only Baseline Ablation Study

## Research Question
> How much performance improvement is attributable to Knowledge Graph retrieval and structured legal reasoning beyond the capabilities of the underlying LLM?

## 1. Baseline Context (Full Test Set)

| Component Baseline | Category Accuracy | Risk Macro F1 | Playbook Exact Accuracy |
| --- | --- | --- | --- |
| ChromaDB Only (Vector Search) | 38.1% | N/A | 0.0% |
| Neo4j Graph Only (Risk Mapping) | N/A | 0.0% | N/A |

## 2. Head-to-Head Evaluation (200-Clause Set)

| Method | Category Accuracy | Risk Macro F1 | Playbook Exact Accuracy | Category-Level Playbook Acc |
| --- | --- | --- | --- | --- |
| LLM Only Baseline (Zero-Shot) | 55.5% | 15.0% | 4.0% | 7.2% |
| LegalAgent (KG + RAG + LLM) | 38.5% | 31.1% | 31.5% | 35.1% |

### Improvement Metrics

| Metric | LLM Only | LegalAgent | Absolute Improvement |
| --- | --- | --- | --- |
| Category Accuracy | 55.5% | 38.5% | -17.0% |
| Risk Macro F1 | 15.0% | 31.1% | +16.2% |
| Playbook Exact Accuracy | 4.0% | 31.5% | +27.5% |
| Category-Level Playbook Acc | 7.2% | 35.1% | +27.9% |

## 3. Clause-Level Error Analysis

**Total Evaluated:** 200 Clauses
- Both Correct: 0
- LegalAgent Correct / LLM-Only Wrong: 63
- LLM-Only Correct / LegalAgent Wrong: 8
- Both Wrong: 129

### LLM-Only Failure Modes
- Wrong Category Predicted: 89
- Correct Category, Wrong Variant/Risk: 103

### Representative Examples (Playbook ID Match)

#### LegalAgent Correct / LLM-Only Wrong
**Clause ID:** C0040
**Ground Truth:** GOV_RF_02
**LegalAgent Pred:** GOV_RF_02 (Correct)
**LLM-Only Pred:** GLJ_NY_101 (Wrong)
**Text:** 11. Governing Law and Venue. This Agreement shall be governed by and construed in accordance with the laws of the State of New York applicable to contracts made and to be performed therein, without gi...

#### LLM-Only Correct / LegalAgent Wrong
**Clause ID:** C0103
**Ground Truth:** CI_DEF_100
**LLM-Only Pred:** CI_DEF_100 (Correct)
**LegalAgent Pred:** CI_RF_01 (Wrong)
**Text:** 1. Confidential Information For purposes of this Confidentiality Agreement (this “Agreement”), the term “Confidential Information” shall mean any and all information made available to Participant or P...

#### Both Wrong
**Clause ID:** C0027
**Ground Truth:** AFFL_101
**LLM-Only Pred:** HANDLING_REP_020
**LegalAgent Pred:** AFFL_RF_01
**Text:** 2.4 The Recipient shall ensure that each of its Representatives who are either provided with Confidential Information, or otherwise have access to such Confidential Information, are informed of its co...

