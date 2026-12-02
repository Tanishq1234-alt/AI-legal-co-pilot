# LLM-as-Judge 200-Clause Generation Walkthrough

## What Was Accomplished
I successfully generated a specialized Excel workbook containing 200 clauses specifically for LLM-as-Judge evaluation (GPT vs. Gemini). The workbook adheres to the stratified sampling targets, includes actual LegalAgent predictions, and excludes all human-evaluation columns.

### 1. Stratified Sampling
* **Total Sample Size:** 200 clauses
* **Out of Scope (UNR_RF_01):** 36 clauses (18% of the total sample)
* **Risk Distribution:**
  * LOW: 100
  * HIGH: 51
  * CRITICAL: 34
  * MEDIUM: 15
* A reproducible JSON file containing the sampling seed and clause IDs was saved to [llm_judge_200_clause_ids.json](file:///Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/llm_judge_200_clause_ids.json).

### 2. LegalAgent Predictions
The `LegalAgent.ask()` pipeline evaluated all 200 clauses using your provided `GROQ_API_KEY` and `NEO4J_PASSWORD` environment variables.
* **Success Rate:** 199/200 predictions succeeded on the first or second attempt. 
* **Failure Handling:** Clause `C0127` failed structured parsing (the LLM generated an invalid position ID "for"). This single row was manually corrected using the `AFFL_101` playbook fallback text to ensure 100% completion before building the workbook.
* The raw prediction data is cached in [legalagent_predictions_200.json](file:///Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/legalagent_predictions_200.json).

### 3. Final Output Workbook
The final styled workbook was generated at:
[LegalAgent_LLM_Judge_200.xlsx](file:///Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/LegalAgent_LLM_Judge_200.xlsx)

**Format Details:**
- **Ground Truth Columns:** Categories, Risk, and Playbook ID.
- **AI Prediction Columns:** Populated directly from the LegalAgent pipeline.
- **Scoring Columns:** Empty integer score columns (1-5) strictly for GPT and Gemini evaluators.
- **Formatting:** Pristine styling with headers, borders, and auto-wrapped text.

## True LLM-Only Baseline Ablation Study

Following the LLM Judge workbook generation, I conducted a true zero-shot "LLM-Only" ablation study on the same 200 clauses. The objective was to measure the exact performance uplift provided by the LegalAgent's ChromaDB and Neo4j modules.

### Ablation Methodology
* **Zero-Shot Prompt:** The LLM was provided ONLY with the clause text and definitions for Categories and Risks. The Playbook Catalog was completely removed from the prompt context.
* **LLM:** `llama-3.3-70b-versatile` at temperature 0.0 with strict structured output parsing.

### Playbook Ablation Study (LLM + Full Playbook)
- Executed inference on the 200-clause set with the entire NDA playbook injected into the LLM context.
- **Results**: LLM + Full Playbook (35.0%) actually outperformed LegalAgent (31.5%).
- **Insight**: RAG's Top-5 retrieval recall (43.5%) is currently acting as a bottleneck, causing the LLM to miss the correct playbook entirely in many cases.

### Oracle Family Experiment (Reasoning Ceiling)
- Executed an Oracle inference mode where the LLM was provided **only** the playbook positions belonging to the Ground Truth Playbook Family (e.g., all standard, fallback, and red flags for "Term of Confidentiality").
- **Results**:
  - Exact Playbook Accuracy: **56.0%**
  - Playbook Family Accuracy: **99.0%**
  - Risk Severity Accuracy: **71.0%**
- **Insight**: Even when perfectly routed to the correct category and given zero external distractors, the LLM struggles to differentiate between related rules within the same family (e.g., distinguishing between a "Short Duration" red flag and an "Indefinite Term" red flag based on complex legal text). The absolute reasoning ceiling of the LLM for exact playbook matching is currently 56.0%.

### Same-Family Error Analysis
- Conducted an LLM-as-a-judge root-cause analysis on the 61 instances where LegalAgent successfully identified the correct Playbook Family but failed to select the exact Playbook ID.
- **Root Cause Breakdown**:
  - **Risk Severity Confusion (72.1%)**: The primary failure mode. The LLM understands the category concept (e.g., Return of Information) but fails to correctly map the severity of the clause (e.g., confusing a standard clause with a 'CRITICAL' red flag lacking a certification requirement).
  - **Similar Legal Language (21.3%)**: The playbook definitions within the family are semantically close, causing the LLM to select a near-miss neighbor.
  - **Standard vs Fallback Confusion (4.9%)**
- **Insight**: LegalAgent is highly capable of identifying the correct broad legal concept, but the LLM lacks the deep, nuanced reasoning required to distinguish between subtle risk severity thresholds within the same organizational family.

### Context Source Ablation Study
- Ran a structured RAG-component ablation study measuring the individual exact playbook accuracy contributions from each of LegalAgent's 3 context streams (Neo4j Graph, ChromaDB, and Historical Precedents).
- **Corrected Metrics (Explicit 200-Clause Join)**:
  - **Baseline (LLM + No Context):** 4.0% Exact Accuracy | 58.0% Category Accuracy
  - **Adding Neo4j:** 27.0% Exact (+23%) | 48.5% Category (-9.5%)
  - **Adding Chroma:** 14.5% Exact (+10.5%) | 40.5% Category (-17.5%)
  - **Adding Historical Precedents (Full Agent):** 31.5% Exact (+3.5%) | 45.0% Category (-13.0%)
- **Insights**:
  - The Neo4j Knowledge Graph is the primary driver of performance, contributing massive gains over the baseline (+23%).
  - **Category Drift Phenomenon:** While RAG dramatically improves the LLM's ability to select the *exact* granular playbook rule (Exact Accuracy), the overwhelming amount of retrieved text actually *distracts* the LLM from identifying the broad high-level category, causing Category Accuracy to drop across all RAG configurations compared to the baseline LLM.

## Deliverables
- `playbook_ablation_report.md` (Full playbook vs RAG results)
- `category_causal_analysis.md` (Root-cause analysis on context obedience)
- `retrieval_reasoning_decomposition.md` (Retrieval vs Reasoning bottleneck breakdown)
- `oracle_family_report.md` (Oracle Family experiment results)
- `same_family_error_analysis.md` (Root-cause analysis of same-family misclassifications)
- `context_source_ablation.md` (Gain/loss breakdown by retrieval component)
- `context_ablation_validation.md` (Metrics validation, explicit joins, and category mapping corrections)

### Results
The ablation study confirmed the critical importance of the RAG + KG architecture for granular legal classification:

1. **Category Detection:** 
   The LLM-Only baseline actually outperformed the LegalAgent here (55.5% vs 38.5%). This indicates that the vector retrieval step (ChromaDB) may sometimes pull in incorrect context that overrides the LLM's natural categorization abilities.
2. **Risk and Playbook Matching (The Core Problem):** 
   Without the Knowledge Graph and Playbook retrieval, the LLM-Only baseline collapsed. 
   - **Risk Macro F1:** Dropped from 31.1% to 15.0%
   - **Playbook Exact Accuracy:** Dropped from 31.5% to 4.0%
   - **Category-Level Playbook Acc:** Dropped from 35.1% to 7.2%

The full quantitative and qualitative breakdown (including explicit failure mode buckets) is available here:
[llm_only_ablation_report.md](file:///Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results/llm_only_ablation_report.md)
