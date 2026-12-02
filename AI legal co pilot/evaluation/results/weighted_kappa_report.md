# Inter-Rater Agreement: Weighted Cohen's Kappa

**Weighting:** Quadratic
**Confidence Interval:** 95% (via Bootstrapping, N=1000)

## Interpretation Scale
- `<0.00` = Poor
- `0.00–0.20` = Slight
- `0.21–0.40` = Fair
- `0.41–0.60` = Moderate
- `0.61–0.80` = Substantial
- `0.81–1.00` = Almost Perfect

## Pair: Human vs GPT

| Dimension | Weighted Kappa (κ) | 95% CI | Interpretation | N |
|-----------|-------------------|--------|----------------|---|
| Category | 0.484 | [0.188, 0.772] | Moderate | 30 |
| Risk | 0.475 | [0.224, 0.671] | Moderate | 30 |
| Playbook | 0.511 | [0.233, 0.742] | Moderate | 30 |
| Explanation | 0.429 | [0.191, 0.610] | Moderate | 30 |
| Overall | 0.570 | [0.332, 0.740] | Moderate | 30 |

## Pair: Human vs Gemini

| Dimension | Weighted Kappa (κ) | 95% CI | Interpretation | N |
|-----------|-------------------|--------|----------------|---|
| Category | 0.706 | [0.385, 0.902] | Substantial | 30 |
| Risk | 0.623 | [0.422, 0.781] | Substantial | 30 |
| Playbook | 0.669 | [0.496, 0.812] | Substantial | 30 |
| Explanation | 0.578 | [0.354, 0.763] | Moderate | 30 |
| Overall | 0.607 | [0.399, 0.794] | Substantial | 30 |

## Pair: GPT vs Gemini

| Dimension | Weighted Kappa (κ) | 95% CI | Interpretation | N |
|-----------|-------------------|--------|----------------|---|
| Category | 0.658 | [0.384, 0.835] | Substantial | 30 |
| Risk | 0.690 | [0.457, 0.861] | Substantial | 30 |
| Playbook | 0.669 | [0.410, 0.857] | Substantial | 30 |
| Explanation | 0.729 | [0.508, 0.874] | Substantial | 30 |
| Overall | 0.705 | [0.472, 0.863] | Substantial | 30 |

