# Context Source Ablation Study

## Research Question
Which component of LegalAgent contributes the most useful information and which contributes the most noise?

## 1. Comparison Table

| Configuration | Category Accuracy | Exact Accuracy | Family Accuracy | Risk Accuracy |
|---|---|---|---|---|
| **A (Text Only)** | 58.0% | 4.0% | 46.0% | 36.0% |
| **B (Text + Neo4j)** | 48.5% | 27.0% | 59.0% | 18.0% |
| **C (Text + Chroma)** | 40.5% | 14.5% | 22.5% | 14.5% |
| **D (Text + Neo4j + Chroma)** | 48.0% | 28.0% | 61.0% | 18.0% |
| **E (Full LegalAgent)** | 45.0% | 31.5% | 62.0% | 24.0% |

## 2. Component Impact (Gain/Loss)

- **Neo4j Addition:** +23.0% Exact Accuracy
- **Chroma Addition:** +10.5% Exact Accuracy
- **Chroma + Neo4j Synergy:** +1.0% Exact Accuracy (over Neo4j alone)
- **Historical Precedents Addition:** +3.5% Exact Accuracy

## 3. Qualitative Examples

### A. Where Neo4j Graph Context Saved the LLM
- **Clause C0536**: LLM originally predicted `RETURN_DESTRUCTION_01`, but adding Neo4j grounded it to the correct `UNR_RF_01`.

### B. Where Historical Precedents Caused Category Drift
- **Clause C0399**: Context D (Neo4j+Chroma) correctly predicted `USE_RF_01`. Adding Historical Precedents caused the LLM to hallucinate or drift to `USE_RF_02`.
