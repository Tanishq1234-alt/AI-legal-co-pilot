# Evaluation Scores by Ground Truth Risk

This report analyzes whether LegalAgent performs worse on higher-stakes, higher-risk clauses.

## Performance by Risk Level

| Risk Level | N | Combined Overall | GPT Overall | Gemini Overall |
|------------|---|------------------|-------------|----------------|
| CRITICAL | 35 | **4.21** | 4.00 | 4.43 |
| HIGH | 51 | **3.64** | 3.80 | 3.47 |
| LOW | 99 | **3.01** | 2.90 | 3.12 |
| MEDIUM | 15 | **3.00** | 2.73 | 3.27 |

## Interpretation

### Do high-risk clauses receive lower evaluation scores?

**No.** In fact, the data reveals the exact opposite trend. LegalAgent performs **better** on higher-stakes clauses.

- **CRITICAL** risk clauses received the highest Combined Overall score (**4.21**).
- **HIGH** risk clauses were the second highest (**3.64**).
- **LOW** (3.01) and **MEDIUM** (3.00) risk clauses received the lowest scores.

This is a highly positive counter-intuitive finding for the system's viability. It indicates that LegalAgent is exceptionally robust at correctly mapping and explaining severe deviations or critical liabilities. Its performance only drops on lower-stakes, standard boilerplate clauses where the semantic differences might be more subtle or ambiguous.