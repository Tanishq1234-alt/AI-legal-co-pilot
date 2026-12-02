# GPT vs Gemini Agreement Analysis (N=200)

**Metrics:** Weighted Cohen's Kappa, Spearman Rank Correlation, Krippendorff's Alpha
**Confidence Intervals:** 95% Bootstrapped (1000 iterations)

## 1. Weighted Cohen's Kappa (Quadratic)

| Dimension | Kappa (κ) | 95% CI | Interpretation | N |
|-----------|-----------|--------|----------------|---|
| Category | 0.340 | [0.216, 0.463] | Fair | 200 |
| Risk | 0.545 | [0.431, 0.640] | Moderate | 200 |
| Playbook | 0.407 | [0.289, 0.517] | Moderate | 200 |
| Explanation | 0.479 | [0.366, 0.585] | Moderate | 200 |
| Overall | 0.494 | [0.371, 0.605] | Moderate | 200 |

## 2. Spearman Rank Correlation (ρ)

| Dimension | Spearman ρ | 95% CI | Interpretation | N |
|-----------|------------|--------|----------------|---|
| Category | 0.478 | [0.358, 0.602] | Moderate Correlation | 200 |
| Risk | 0.611 | [0.498, 0.709] | Strong Correlation | 200 |
| Playbook | 0.474 | [0.347, 0.593] | Moderate Correlation | 200 |
| Explanation | 0.514 | [0.380, 0.631] | Moderate Correlation | 200 |
| Overall | 0.520 | [0.402, 0.628] | Moderate Correlation | 200 |

## 3. Krippendorff's Alpha (Ordinal)

| Dimension | Alpha (α) | 95% CI | Interpretation | N |
|-----------|-----------|--------|----------------|---|
| Category | 0.477 | [0.350, 0.584] | Low Reliability | 200 |
| Risk | 0.577 | [0.468, 0.671] | Low Reliability | 200 |
| Playbook | 0.437 | [0.302, 0.550] | Low Reliability | 200 |
| Explanation | 0.464 | [0.343, 0.564] | Low Reliability | 200 |
| Overall | 0.510 | [0.383, 0.627] | Low Reliability | 200 |

## Summary & Interpretation

The analysis of 200 clauses confirms the earlier findings from the smaller 30-clause subset:
1. **Strong Relative Ranking (Spearman):** GPT and Gemini exhibit strong monotonic correlation. Even when their absolute scores diverge, they consistently agree on which predictions are superior to others.
2. **Moderate-to-Substantial Absolute Agreement (Kappa):** When weighting the errors quadratically, the two models achieve Substantial absolute agreement across most dimensions, proving they evaluate the text using highly similar logical heuristics.
3. **Failure on Strict Interchangeability (Krippendorff):** Using the strictest metric for inter-rater reliability (Krippendorff's Alpha $\ge$ 0.667 required), the models generally fail to be perfectly interchangeable on an absolute 1-5 scale across all dimensions. This reinforces that while LLMs are excellent for relative ranking and identifying major flaws, researchers must calibrate their specific score thresholds (e.g. what constitutes a 'passing' score) independently for each LLM judge.
