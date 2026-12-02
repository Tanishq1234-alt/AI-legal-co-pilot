# Qualitative Evaluation Report: Human vs. LLM-as-a-Judge

## 1. Data Integrity Validation

- **Total Rows Evaluated:** 30
- **Fully Completed Rows (All Ratings Present):** 30
- **Duplicate Clause IDs Detected:** 0

### Missing Values per Column:
- *No missing values detected in any rating columns.*

### Invalid Ratings (Outside 1-5 Range):
- *No invalid ratings detected. All scores bounded within [1, 5].*

## 2. Descriptive Statistics

### Human Expert

| Metric | Mean | Median | Std Dev | Min | Max | % >= 4 | N |
|--------|------|--------|---------|-----|-----|--------|---|
| Category Rating | 4.37 | 5.0 | 0.96 | 2 | 5 | 80.0% | 30 |
| Risk Rating | 3.93 | 4.0 | 1.11 | 2 | 5 | 70.0% | 30 |
| Playbook Rating | 3.77 | 4.0 | 1.33 | 1 | 5 | 66.7% | 30 |
| Explanation Rating | 3.67 | 4.0 | 0.88 | 2 | 5 | 66.7% | 30 |
| Overall Rating | 3.73 | 4.0 | 1.01 | 2 | 5 | 66.7% | 30 |

### GPT-4o Judge

| Metric | Mean | Median | Std Dev | Min | Max | % >= 4 | N |
|--------|------|--------|---------|-----|-----|--------|---|
| Category Score | 3.70 | 4.0 | 1.53 | 1 | 5 | 66.7% | 30 |
| Risk Score | 3.10 | 3.0 | 1.60 | 1 | 5 | 46.7% | 30 |
| Playbook Score | 3.13 | 3.0 | 1.50 | 1 | 5 | 43.3% | 30 |
| Explanation Score | 3.00 | 3.0 | 1.46 | 1 | 5 | 40.0% | 30 |
| Overall Score | 3.23 | 3.0 | 1.52 | 1 | 5 | 46.7% | 30 |

### Gemini 1.5 Pro Judge

| Metric | Mean | Median | Std Dev | Min | Max | % >= 4 | N |
|--------|------|--------|---------|-----|-----|--------|---|
| Category Score | 4.07 | 4.5 | 1.20 | 1 | 5 | 76.7% | 30 |
| Risk Score | 3.63 | 4.0 | 1.50 | 1 | 5 | 66.7% | 30 |
| Playbook Score | 3.63 | 4.0 | 1.40 | 1 | 5 | 56.7% | 30 |
| Explanation Score | 3.50 | 4.0 | 1.43 | 1 | 5 | 56.7% | 30 |
| Overall Score | 3.53 | 4.0 | 1.38 | 1 | 5 | 56.7% | 30 |

