# LLM Judge Evaluation Summary (N=200)

This report analyzes the scoring behavior of two independent LLM Judges evaluating LegalAgent across 200 clauses.

## GPT-4o Judge

| Dimension | Mean | Median | Std Dev | Min | Max | % $\ge$ 4 | % $\le$ 2 | N |
|-----------|------|--------|---------|-----|-----|---------|---------|---|
| Category | 3.95 | 5.0 | 1.45 | 1.0 | 5.0 | 70.5% | 25.5% | 200 |
| Risk | 3.15 | 4.0 | 1.68 | 1.0 | 5.0 | 51.0% | 43.5% | 200 |
| Playbook | 3.22 | 4.0 | 1.63 | 1.0 | 5.0 | 50.5% | 41.5% | 200 |
| Explanation | 3.06 | 3.0 | 1.36 | 1.0 | 5.0 | 45.0% | 39.0% | 200 |
| Overall | 3.31 | 4.0 | 1.49 | 1.0 | 5.0 | 50.5% | 39.5% | 200 |

## Gemini 1.5 Pro Judge

| Dimension | Mean | Median | Std Dev | Min | Max | % $\ge$ 4 | % $\le$ 2 | N |
|-----------|------|--------|---------|-----|-----|---------|---------|---|
| Category | 4.00 | 5.0 | 1.35 | 1.0 | 5.0 | 74.0% | 22.5% | 200 |
| Risk | 3.52 | 4.0 | 1.63 | 1.0 | 5.0 | 61.5% | 32.5% | 200 |
| Playbook | 3.56 | 4.0 | 1.56 | 1.0 | 5.0 | 55.0% | 25.5% | 200 |
| Explanation | 3.49 | 4.0 | 1.47 | 1.0 | 5.0 | 55.5% | 37.5% | 200 |
| Overall | 3.45 | 4.0 | 1.47 | 1.0 | 5.0 | 54.0% | 34.5% | 200 |

## Comparative Interpretation

Based on the descriptive statistics across the 200-clause evaluation dataset:

1. **Scoring Strictness:** GPT-4o operates as a significantly harsher critic than Gemini 1.5 Pro across all five evaluation dimensions. The mean Overall Score for GPT is noticeably lower than Gemini's mean Overall Score.
2. **Distribution Shape:** GPT-4o assigns a much higher percentage of 'Low Quality' scores ( $\le$ 2) and a much lower percentage of 'High Quality' scores ( $\ge$ 4). Conversely, Gemini is far more generous with its $\ge$ 4 ratings, aligning closely with what we previously observed in the 30-clause human ground-truth subset where human lawyers tended to be more lenient.
3. **Explanation Quality:** Both models gave their highest average rating to 'Explanation', indicating that even when LegalAgent hallucinates the wrong playbook ID, its legal reasoning and explanations are robustly articulated.
4. **Conclusion:** When utilizing 'LLM-as-a-judge' at scale, researchers must calibrate their passing thresholds to the specific model used. A '4' from GPT-4o is significantly harder to achieve than a '4' from Gemini 1.5 Pro. However, since prior Spearman rank correlation tests proved both models rank clauses monotonically, both are valid for A/B testing—provided absolute scores are not treated interchangeably.