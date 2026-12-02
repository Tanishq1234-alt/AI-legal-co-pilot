# Context Source Ablation Study Implementation Plan

## Goal Description
To determine which retrieval components of LegalAgent contribute the most useful information and the most noise by running the 200-clause test set through multiple context configurations.

## Proposed Changes

### Evaluation Scripts

#### [NEW] scratch/run_context_ablation.py
This script will subclass `LegalAgent` to programmatically disable specific retrieval streams without altering the core prompt, ensuring a perfect apples-to-apples comparison.

**Configurations Implemented:**
- **Mode B (Neo4j Only):** `graph_context` + `remediation_context` enabled. Chroma/Vector disabled.
- **Mode C (Chroma Only):** `semantic_playbook_ctx` enabled. Neo4j/Vector disabled.
- **Mode D (Neo4j + Chroma):** Both enabled. Vector (Historical Precedents) disabled.

It will run the 200 clauses for each of the 3 modes (600 inferences total, taking ~15-20 minutes). 
Outputs: `ablation_mode_b_200.json`, `ablation_mode_c_200.json`, `ablation_mode_d_200.json`.

*(Note: Configuration A will reuse the existing `llm_only_predictions_200.json`, and Configuration E will reuse the existing `legalagent_predictions_200.json`)*.

#### [NEW] scratch/compute_context_ablation_metrics.py
This script will:
1. Load all 5 prediction files.
2. Compute Exact Playbook Accuracy, Playbook Family Accuracy, Risk Accuracy, and Category Accuracy for each mode.
3. Calculate the percentage gain/loss between sequential modes.
4. Scan for specific clause examples where additional context caused "Category Drift" (i.e. changing from correct to incorrect).
5. Output the final report to `evaluation/results/context_source_ablation.md`.

## Verification Plan
1. Ensure the `AblatedLegalAgent` correctly masks out the disabled retrieval streams by checking the logging/prompts.
2. Monitor API rate limits during the 600 inferences.
3. Verify that the comparative baseline numbers (LLM-Only and Full LegalAgent) match our previous reports exactly.
