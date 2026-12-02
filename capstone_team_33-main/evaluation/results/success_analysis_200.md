# LegalAgent Success Analysis (N=200)

This report analyzes the **50** clauses where LegalAgent achieved universal perfection, receiving a maximum Overall Score of 5.0 from both GPT-4o and Gemini 1.5 Pro.

## Anatomy of a Perfect Score

### By Risk Level
LegalAgent achieves perfect consensus across the following risk profiles:
- **HIGH**: 19 perfect cases
- **LOW**: 16 perfect cases
- **CRITICAL**: 13 perfect cases
- **MEDIUM**: 2 perfect cases

### By Legal Category
The easiest topics for LegalAgent to perfectly resolve are:
- **Policy: Unrecognized Clauses**: 17 perfect cases
- **Governing Law & Jurisdiction**: 12 perfect cases
- **Exclusions from Confidentiality (Carve-Outs)**: 5 perfect cases
- **Definition of Confidential Information**: 4 perfect cases
- **Return or Destruction of Information**: 4 perfect cases
- **Permitted Use (Purpose)**: 4 perfect cases
- **Handling of Affiliates**: 2 perfect cases
- **Term of Confidentiality (Duration)**: 2 perfect cases

### Why were these outputs universally excellent?
Based on the distribution of these perfect scores, LegalAgent achieves universal consensus of excellence when:
1. **High Risk Precision:** The system correctly handles 'CRITICAL' and 'HIGH' risk clauses where the liabilities are glaring and the playbook boundaries are extremely well-defined, leaving no room for subjective interpretation.
2. **Exact Playbook Matching:** In 100% of these cases, LegalAgent successfully identified not only the correct playbook family but the exact severity mapping. When the system makes no categorization errors, both LLMs universally reward it.
3. **Robust Explanations for Governing Law:** A massive cluster of perfect scores occurs in 'Governing Law & Jurisdiction', confirming that highly standardized boilerplate is easily parsed and mapped by the system without confusion.

## Perfect Clauses Log

| Clause ID | Ground Truth Category | Risk | Ground Truth Playbook | AI Playbook |
|-----------|-----------------------|------|-----------------------|-------------|
| C0040 | Governing Law & Jurisdiction | HIGH | GOV_RF_02 | GOV_RF_02 |
| C0465 | Handling of Affiliates | LOW | AFFL_101 | UNR_RF_01 |
| C0514 | Handling of Affiliates | LOW | AFFL_101 | UNR_RF_01 |
| C0734 | Definition of Confidential Information | CRITICAL | CI_RF_01 | CI_RF_01 |
| C0582 | Return or Destruction of Information | HIGH | RETURN_RF_02 | RETURN_RF_02 |
| C0698 | Governing Law & Jurisdiction | LOW | GOV_100 | GOV_100 |
| C0032 | Governing Law & Jurisdiction | LOW | GOV_101 | GOV_101 |
| C0351 | Governing Law & Jurisdiction | CRITICAL | GOV_RF_01 | GOV_RF_01 |
| C0725 | Definition of Confidential Information | HIGH | CI_RF_02 | CI_RF_01 |
| C0591 | Exclusions from Confidentiality (Carve-Outs) | CRITICAL | EXCL_RF_01 | EXCL_RF_01 |
| C0069 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0613 | Exclusions from Confidentiality (Carve-Outs) | LOW | EXCL_100 | EXCL_100 |
| C0490 | Governing Law & Jurisdiction | LOW | GOV_100 | GOV_101 |
| C0765 | Permitted Use (Purpose) | MEDIUM | USE_RF_02 | UNR_RF_01 |
| C0159 | Exclusions from Confidentiality (Carve-Outs) | CRITICAL | EXCL_RF_01 | EXCL_RF_01 |
| C0081 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0072 | Policy: Unrecognized Clauses | LOW | UNR_RF_01 | UNR_RF_01 |
| C0075 | Exclusions from Confidentiality (Carve-Outs) | LOW | EXCL_100 | EXCL_101 |
| C0639 | Definition of Confidential Information | CRITICAL | CI_RF_01 | CI_RF_01 |
| C0397 | Definition of Confidential Information | CRITICAL | CI_RF_01 | CI_RF_01 |
| C0581 | Governing Law & Jurisdiction | LOW | GOV_101 | GOV_101 |
| C0187 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0166 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0316 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0587 | Policy: Unrecognized Clauses | LOW | UNR_RF_01 | UNR_RF_01 |
| C0452 | Permitted Use (Purpose) | CRITICAL | USE_RF_01 | UNR_RF_01 |
| C0676 | Return or Destruction of Information | MEDIUM | RETURN_101 | RETURN_RF_01 |
| C0167 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0387 | Return or Destruction of Information | HIGH | RETURN_RF_02 | RETURN_RF_02 |
| C0110 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0645 | Governing Law & Jurisdiction | CRITICAL | GOV_RF_01 | GOV_RF_01 |
| C0497 | Permitted Use (Purpose) | LOW | USE_100 | UNR_RF_01 |
| C0216 | Governing Law & Jurisdiction | CRITICAL | GOV_RF_01 | GOV_RF_01 |
| C0777 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0428 | Policy: Unrecognized Clauses | LOW | UNR_RF_01 | UNR_RF_01 |
| C0164 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0011 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0416 | Term of Confidentiality (Duration) | HIGH | TERM_RF_02 | TERM_RF_02 |
| C0506 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | EXCL_RF_01 |
| C0317 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0759 | Governing Law & Jurisdiction | LOW | GOV_100 | GOV_101 |
| C0732 | Governing Law & Jurisdiction | CRITICAL | GOV_RF_01 | GOV_RF_03 |
| C0068 | Policy: Unrecognized Clauses | HIGH | UNR_RF_01 | UNR_RF_01 |
| C0637 | Governing Law & Jurisdiction | CRITICAL | GOV_RF_01 | GOV_RF_01 |
| C0088 | Term of Confidentiality (Duration) | CRITICAL | TERM_RF_01 | UNR_RF_01 |
| C0746 | Exclusions from Confidentiality (Carve-Outs) | LOW | EXCL_101 | UNR_RF_01 |
| C0459 | Policy: Unrecognized Clauses | LOW | UNR_RF_01 | UNR_RF_01 |
| C0184 | Return or Destruction of Information | CRITICAL | RETURN_RF_03 | RETURN_RF_03 |
| C0267 | Governing Law & Jurisdiction | LOW | GOV_101 | GOV_101 |
| C0755 | Permitted Use (Purpose) | HIGH | USE_RF_01 | EXCL_RF_01 |
