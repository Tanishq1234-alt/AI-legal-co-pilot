# LegalAgent Quality by Playbook Family (N=200)

This report breaks down LegalAgent's performance across different legal concept families, ordered from Highest Quality to Lowest Quality (based on Combined Overall Score).

| Rank | Family | N | Combined Overall | GPT Overall | Gemini Overall | Combined Category | Combined Risk | Combined Playbook |
|------|--------|---|------------------|-------------|----------------|-------------------|---------------|-------------------|
| 1 | **GOV** | 22 | **4.43** | 4.45 | 4.41 | 4.68 | 4.52 | 4.59 |
| 2 | **UNR** | 36 | **3.99** | 4.56 | 3.42 | 4.10 | 4.19 | 3.92 |
| 3 | **RETURN** | 24 | **3.62** | 3.42 | 3.83 | 4.69 | 3.42 | 3.65 |
| 4 | **TERM** | 23 | **3.26** | 2.91 | 3.61 | 4.02 | 3.07 | 3.30 |
| 5 | **EXCL** | 24 | **3.02** | 2.92 | 3.12 | 3.50 | 2.96 | 2.88 |
| 6 | **USE** | 24 | **2.96** | 2.96 | 2.96 | 3.81 | 2.56 | 2.98 |
| 7 | **AFFL** | 22 | **2.89** | 2.50 | 3.27 | 3.27 | 3.05 | 2.89 |
| 8 | **CI** | 24 | **2.65** | 2.21 | 3.08 | 3.73 | 2.54 | 2.75 |

## Key Highlights

### Best Handled: GOV
LegalAgent performs exceptionally well when negotiating clauses in the **GOV** family, achieving the highest combined overall score. The system's ability to map these clauses to the correct category and assess risk is robust and highly trusted by both LLM judges.

### Worst Handled: CI
LegalAgent struggles the most with the **CI** (Definition of Confidential Information) family, achieving the lowest combined overall score of standard clauses (2.65). The data suggests that the system has difficulty accurately navigating the nuances or definitions within this specific legal domain, resulting in poorer playbook mapping and risk analysis.

### The 'UNR' (Unrecognized) Divergence
For the **UNR** (Unrecognized Clauses) family, we observe a severe divergence between judges. GPT-4o awarded it an average Overall score of 4.56, while Gemini 1.5 Pro severely punished it with an average of 3.42. This confirms the earlier finding that Gemini treats the fallback mechanism as a failure, whereas GPT-4o rewards it as a successful boundary-handling mechanism.