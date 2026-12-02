# Diagnostic Analysis: "Out of Scope" Categorization

Here are the results from the diagnostic analysis regarding how "Out of Scope" clauses are handled in the evaluation pipeline.

### 1. Clause Classification Counts (782-clause test set)
We analyzed the 782-clause test set to see how often clauses are categorized as "Policy: Unrecognized Clauses":
* **Ground Truth = Policy: Unrecognized Clauses**: **209** clauses 
  *(Calculated by mapping any ground truth category outside the 10 supported playbook categories to the fallback label)*
* **Predicted Category = Policy: Unrecognized Clauses**: **5** clauses
  *(This low number reflects ChromaDB's tendency to force a closest-neighbor match rather than falling back to "Unrecognized")*

### 2. Agent Output Responses
By simulating the fallback keyword detection logic that triggers the agent's `UNR_RF_01` (Unrecognized/Out-of-Scope) escalation rule:
* **Agent responses containing "OUT OF SCOPE" / "UNRECOGNIZED"**: **56** clauses

### 3. Risk Normalization Impact
* **Predictions converted to LOW risk**: **56** predictions
  *(Because `parse_agent_severity()` and `normalize_risk_level()` only recognize `LOW`, `MEDIUM`, `HIGH`, and `CRITICAL`, these 56 "OUT OF SCOPE" predictions are silently mapped to `LOW` risk)*

### 4. Risk Metrics Comparison
Here is the comparison of the risk detection performance under the current methodology versus excluding the out-of-scope clauses entirely.

| Metric | A) Current (OUT OF SCOPE → LOW) | B) Excluding OUT OF SCOPE | Difference |
| :--- | :--- | :--- | :--- |
| **4-Class Accuracy** | 0.4727 | 0.4761 | +0.0034 |
| **4-Class F1 (Macro)** | 0.3640 | 0.3695 | +0.0055 |
| **Binary Accuracy** | 0.5972 | 0.6101 | +0.0129 |
| **Binary F1 (Macro)** | 0.5930 | 0.6021 | +0.0091 |

### Key Takeaways
1. **Silent Penalty**: By forcing "Out of Scope" predictions into "LOW", we artificially degrade the metrics. These are correctly identified as out-of-playbook by the agent, but the 4-class evaluation structure penalizes this by mapping it to a valid risk tier (LOW).
2. **Ground Truth Misalignment**: There is a large discrepancy between the true number of unrecognized clauses (209) and the agent/system's ability to confidently label them as such (56). ChromaDB's vector search often "hallucinates" a match instead of abstaining.
3. **Metric Improvement**: Removing these 56 clauses from the evaluation yields a small but consistent improvement across all metrics, indicating that the pipeline handles in-scope clauses slightly better than the baseline metrics suggest.
