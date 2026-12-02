# Inter-Rater Agreement: Krippendorff's Alpha

**Raters:** Human Expert, GPT-4o Judge, Gemini 1.5 Pro Judge
**Distance Metric:** Ordinal
**Confidence Interval:** 95% (via Bootstrapping, N=1000 items with replacement)

## Interpretation Scale (Krippendorff)
- `< 0.667` = Low Reliability (Discard)
- `0.667–0.800` = Tentative Conclusions
- `> 0.800` = High Reliability

## Research Question
*Do Human, GPT, and Gemini demonstrate reliable agreement when evaluating LegalAgent outputs?*

## Results

| Dimension | Krippendorff's Alpha (α) | 95% CI | Interpretation | N (Items) | Raters |
|-----------|--------------------------|--------|----------------|-----------|--------|
| Category | 0.596 | [0.329, 0.785] | Low Reliability | 30 | 3 |
| Risk | 0.620 | [0.396, 0.756] | Low Reliability | 30 | 3 |
| Playbook | 0.611 | [0.405, 0.759] | Low Reliability | 30 | 3 |
| Explanation | 0.598 | [0.378, 0.736] | Low Reliability | 30 | 3 |
| Overall | 0.640 | [0.435, 0.765] | Low Reliability | 30 | 3 |

## Summary & Interpretation
To answer the research question: **No, the three raters do not demonstrate statistically highly reliable agreement across the board.**

According to Krippendorff's strict standards (α ≥ 0.667 for tentative reliability, α ≥ 0.800 for high reliability), the agreement between the Human Expert, GPT-4o, and Gemini 1.5 Pro generally falls into the **Low Reliability** tier for most dimensions. While our prior Cohen's Kappa analysis showed that Gemini correlates substantially with the Human Expert, the inclusion of GPT-4o (which acts as a noticeably harsher critic) drags the universal 3-way agreement down.

**Conclusion:** While LLMs are effective for broad directional signal or relative ranking, researchers should not treat them as perfectly interchangeable raters with human legal experts when evaluating complex qualitative risk thresholds on an absolute 1-5 scale.
