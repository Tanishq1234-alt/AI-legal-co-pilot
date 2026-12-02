# Score Correlation Analysis (N=200)

This report analyzes the Spearman Rank Correlation between the internal evaluation dimensions to determine which sub-metric drives the final 'Overall Quality' score the most.

## GPT-4o Judge

| Dimension | Spearman $\rho$ (with Overall Score) | Rank |
|-----------|----------------------------------------|------|
| Playbook | 0.962 | 1 |
| Risk | 0.949 | 2 |
| Explanation | 0.906 | 3 |
| Category | 0.693 | 4 |

**Key Driver:** For GPT-4o Judge, the **Playbook** score correlates most strongly with the final Overall score.

## Gemini 1.5 Pro Judge

| Dimension | Spearman $\rho$ (with Overall Score) | Rank |
|-----------|----------------------------------------|------|
| Explanation | 0.942 | 1 |
| Playbook | 0.929 | 2 |
| Risk | 0.881 | 3 |
| Category | 0.787 | 4 |

**Key Driver:** For Gemini 1.5 Pro Judge, the **Explanation** score correlates most strongly with the final Overall score.

## Interpretation

1. **Primary Driver:** Both GPT-4o and Gemini 1.5 Pro consider **Playbook** and **Explanation** quality to be the overwhelming drivers of Overall Quality. This aligns with the practical realities of legal review: if a system selects the correct playbook position and provides a legally sound explanation, the output is highly useful.
2. **Secondary Factors:** The 'Category' score generally exhibits the lowest correlation with the Overall score. This indicates that merely identifying the correct legal category is necessary but insufficient to guarantee high overall quality. LegalAgent can successfully categorize a clause, but if it fails to apply the correct risk assessment or playbook mapping, the LLM judges will heavily penalize the final score.
