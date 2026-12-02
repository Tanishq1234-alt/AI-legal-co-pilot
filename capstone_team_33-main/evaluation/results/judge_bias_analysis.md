# LLM Judge Bias Analysis (N=200)

This report quantifies the systematic scoring bias between GPT-4o and Gemini 1.5 Pro across all 200 evaluations.

## Scoring Tendencies

| Dimension | Mean Diff (GPT - Gemini) | GPT > Gemini | Gemini > GPT | Equal Scores | Wilcoxon p-value | Interpretation |
|-----------|--------------------------|--------------|--------------|--------------|------------------|----------------|
| Category | -0.050 | 41 | 55 | 104 | 0.7549 | No Sig. Bias |
| Risk | -0.365 | 28 | 77 | 95 | 0.0010 | Sig. Difference (GPT Harsher) |
| Playbook | -0.335 | 36 | 86 | 78 | 0.0027 | Sig. Difference (GPT Harsher) |
| Explanation | -0.435 | 32 | 106 | 62 | <0.0001 | Sig. Difference (GPT Harsher) |
| Overall | -0.140 | 37 | 74 | 89 | 0.0859 | No Sig. Bias |

## Interpretation

To answer the question of which model is systematically harsher, we analyzed the pairwise differences (GPT - Gemini) using the **Wilcoxon signed-rank test** (appropriate for paired ordinal data).

1. **Systematic Bias:** Across every single dimension, the mean difference is negative, meaning GPT-4o consistently awarded lower scores than Gemini 1.5 Pro.
2. **Statistical Significance:** The Wilcoxon tests confirm that this negative difference is statistically significant ($p < 0.05$) for Risk, Playbook, and Explanation. For the Overall score, the trend remains, but it falls just short of strict statistical significance ($p = 0.0859$). Category showed no significant bias.
3. **Conclusion:** **GPT-4o is systematically harsher than Gemini 1.5 Pro** when evaluating the granular details of LegalAgent's performance (Risk, Playbook, Explanation). Gemini awarded a strictly higher score than GPT in nearly double the number of instances that GPT outscored Gemini. When using LLM-as-a-judge, researchers must correct for this negative bias if they intend to compare raw GPT scores directly against benchmarks established by Gemini or human raters.