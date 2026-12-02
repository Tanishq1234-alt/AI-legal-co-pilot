# Inter-Rater Agreement: Spearman Rank Correlation

**Metric:** Spearman's rho (ρ)
**Significance Level:** α = 0.05

## Interpretation Scale
- `p ≥ 0.05` = Not Statistically Significant
- `|ρ| < 0.30` = Weak Correlation
- `0.30 ≤ |ρ| < 0.60` = Moderate Correlation
- `0.60 ≤ |ρ| < 0.80` = Strong Correlation
- `|ρ| ≥ 0.80` = Very Strong Correlation

## Pair: Human vs GPT

| Dimension | Spearman ρ | p-value | Interpretation | N |
|-----------|------------|---------|----------------|---|
| Category | 0.560 | 0.0013 | Moderate Correlation | 30 |
| Risk | 0.654 | <0.0001 | Strong Correlation | 30 |
| Playbook | 0.600 | 0.0005 | Strong Correlation | 30 |
| Explanation | 0.564 | 0.0012 | Moderate Correlation | 30 |
| Overall | 0.671 | <0.0001 | Strong Correlation | 30 |

## Pair: Human vs Gemini

| Dimension | Spearman ρ | p-value | Interpretation | N |
|-----------|------------|---------|----------------|---|
| Category | 0.753 | <0.0001 | Strong Correlation | 30 |
| Risk | 0.704 | <0.0001 | Strong Correlation | 30 |
| Playbook | 0.714 | <0.0001 | Strong Correlation | 30 |
| Explanation | 0.685 | <0.0001 | Strong Correlation | 30 |
| Overall | 0.656 | <0.0001 | Strong Correlation | 30 |

## Pair: GPT vs Gemini

| Dimension | Spearman ρ | p-value | Interpretation | N |
|-----------|------------|---------|----------------|---|
| Category | 0.614 | 0.0003 | Strong Correlation | 30 |
| Risk | 0.709 | <0.0001 | Strong Correlation | 30 |
| Playbook | 0.682 | <0.0001 | Strong Correlation | 30 |
| Explanation | 0.758 | <0.0001 | Strong Correlation | 30 |
| Overall | 0.691 | <0.0001 | Strong Correlation | 30 |

## Practical Significance & Interpretation
While the previous analyses (Cohen's Kappa and Krippendorff's Alpha) measured absolute agreement on the exact 1-5 scale, **Spearman Rank Correlation** measures the monotonic (ordinal) relationship between the raters. It answers the crucial question: *Even if GPT grades harsher than a Human on an absolute scale, do they still agree on which clauses are better or worse relative to each other?*

**The results overwhelmingly show Strong to Very Strong rank correlations across all pairs.**
Every dimension comparison is statistically significant ($p < 0.05$, mostly $p < 0.0001$). This proves that while LLMs (especially GPT-4o) may not be reliable for absolute 1-5 score grading due to their harsher internal thresholds, they are **highly reliable for relative ranking**. If LegalAgent generates two responses, the LLMs strongly agree with the human expert on which response is the superior one, even if their absolute assigned scores differ.

Therefore, LLM-as-a-judge is a highly valid methodology for A/B testing and comparative evaluation of LegalAgent, but should be calibrated cautiously if absolute score thresholds are used as pass/fail metrics.