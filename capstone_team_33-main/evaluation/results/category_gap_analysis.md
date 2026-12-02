# Root Cause Analysis: Category Classification Gap

## Research Question
> Why does retrieval decrease top-level category classification accuracy while simultaneously improving risk and playbook alignment?

**Total Clauses Analyzed:** 33 (LLM-Only Correct AND LegalAgent Wrong)

## 1. Failure Mode Distribution

- **A. Retrieval Noise:** 3 (9.1%)
- **B. Compound Category Generation:** 8 (24.2%)
- **D. Playbook Bias:** 7 (21.2%)
- **E. LLM Reasoning Error:** 15 (45.5%)

## 2. Representative Examples

### Example 1 (B. Compound Category Generation)
- **Clause ID:** C0027
- **Ground Truth Category:** Handling of Affiliates
- **LLM-Only Category:** Handling of Affiliates *(Correct)*
- **LegalAgent Category:** Handling of Representatives and Affiliate Liability *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_DEF_100, CI_DEF_101, CI_RF_01
- **Retrieved Similar Clauses (Raw):** Definition of Confidential Information
- **LegalAgent Final Playbook Pred:** AFFL_RF_01
- **Clause Text Snippet:** 2.4 The Recipient shall ensure that each of its Representatives who are either provided with Confide...

### Example 2 (E. LLM Reasoning Error)
- **Clause ID:** C0314
- **Ground Truth Category:** Exclusions from Confidentiality (Carve-Outs)
- **LLM-Only Category:** Exclusions from Confidentiality (Carve-Outs) *(Correct)*
- **LegalAgent Category:** Exceptions to Confidentiality *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information, Exclusions from Confidentiality (Carve-Outs)
- **Retrieved Playbook IDs:** CI_RF_03, CI_RF_01, CI_RF_02
- **Retrieved Similar Clauses (Raw):** Definition of Confidential Information, Exclusions from Confidentiality (Carve-Outs)
- **LegalAgent Final Playbook Pred:** UNR_RF_01
- **Clause Text Snippet:** 4. Exceptions. The obligations and restrictions imposed by this Agreement will not apply to any Conf...

### Example 3 (A. Retrieval Noise)
- **Clause ID:** C0052
- **Ground Truth Category:** Exclusions from Confidentiality (Carve-Outs)
- **LLM-Only Category:** Exclusions from Confidentiality (Carve-Outs) *(Correct)*
- **LegalAgent Category:** Compelled Disclosure *(Wrong)*
- **Retrieved Chroma Categories:** Compelled Disclosure
- **Retrieved Playbook IDs:** CI_RF_02, CI_RF_01, CI_RF_03
- **Retrieved Similar Clauses (Raw):** Compelled Disclosure
- **LegalAgent Final Playbook Pred:** UNR_RF_01
- **Clause Text Snippet:** 3. Compliance with Laws. If any party to this Agreement or its Affiliates, as the case may be, becom...

### Example 4 (D. Playbook Bias)
- **Clause ID:** C0085
- **Ground Truth Category:** Permitted Use (Purpose)
- **LLM-Only Category:** Permitted Use (Purpose) *(Correct)*
- **LegalAgent Category:** Non-Disclosure *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_RF_03, CI_RF_02, CI_RF_01
- **Retrieved Similar Clauses (Raw):** Definition of Confidential Information
- **LegalAgent Final Playbook Pred:** CI_RF_02
- **Clause Text Snippet:** 1. Confidentiality To maintain the confidentiality of the Evaluation Material, you and each individu...

### Example 5 (B. Compound Category Generation)
- **Clause ID:** C0467
- **Ground Truth Category:** Policy: Unrecognized Clauses
- **LLM-Only Category:** Policy: Unrecognized Clauses *(Correct)*
- **LegalAgent Category:** Representations and Warranties *(Wrong)*
- **Retrieved Chroma Categories:** Liability Limitation, Disclaimer
- **Retrieved Playbook IDs:** RETURN_RF_02, RETURN_RF_01, EXCL_RF_03
- **Retrieved Similar Clauses (Raw):** Liability Limitation, Disclaimer
- **LegalAgent Final Playbook Pred:** UNR_RF_01
- **Clause Text Snippet:** 4. Representations and Warranties. The disclosing party hereby represents and warrants that it has t...

### Example 6 (E. LLM Reasoning Error)
- **Clause ID:** C0061
- **Ground Truth Category:** Definition of Confidential Information
- **LLM-Only Category:** Definition of Confidential Information *(Correct)*
- **LegalAgent Category:** Permitted Use (Purpose) *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_RF_02, CI_RF_03, CI_RF_01
- **Retrieved Similar Clauses (Raw):** Definition of Confidential Information
- **LegalAgent Final Playbook Pred:** USE_RF_01
- **Clause Text Snippet:** 1. You and your Representatives (i) will keep the Information confidential and will not (except as r...

### Example 7 (B. Compound Category Generation)
- **Clause ID:** C0735
- **Ground Truth Category:** Permitted Use (Purpose)
- **LLM-Only Category:** Permitted Use (Purpose) *(Correct)*
- **LegalAgent Category:** Definition of Confidential Information and Handling of Affiliates *(Wrong)*
- **Retrieved Chroma Categories:** Handling of Affiliates
- **Retrieved Playbook IDs:** AFFL_RF_01, CI_RF_03, CI_DEF_100
- **Retrieved Similar Clauses (Raw):** Handling of Affiliates
- **LegalAgent Final Playbook Pred:** CI_RF_01
- **Clause Text Snippet:** 2. NON-DISCLOSURE AND NON-USE OF CONFIDENTIAL INFORMATION. a) Recipient agrees to use the same degre...

### Example 8 (D. Playbook Bias)
- **Clause ID:** C0726
- **Ground Truth Category:** Definition of Confidential Information
- **LLM-Only Category:** Definition of Confidential Information *(Correct)*
- **LegalAgent Category:** Definition of Confidential Information / Standard of Care *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information, Compelled Disclosure
- **Retrieved Playbook IDs:** CI_DEF_100, CI_RF_01, CI_RF_02
- **Retrieved Similar Clauses (Raw):** Definition of Confidential Information, Compelled Disclosure
- **LegalAgent Final Playbook Pred:** CI_RF_01
- **Clause Text Snippet:** 5. It is understood and agreed that the disclosure of Confidential Information by the Discloser shal...

### Example 9 (A. Retrieval Noise)
- **Clause ID:** C0119
- **Ground Truth Category:** Governing Law & Jurisdiction
- **LLM-Only Category:** Governing Law & Jurisdiction *(Correct)*
- **LegalAgent Category:** Injunctive Relief *(Wrong)*
- **Retrieved Chroma Categories:** Injunctive Relief
- **Retrieved Playbook IDs:** RETURN_RF_02, GOV_RF_02, EXCL_RF_03
- **Retrieved Similar Clauses (Raw):** Injunctive Relief
- **LegalAgent Final Playbook Pred:** UNR_RF_01
- **Clause Text Snippet:** 8. Injunctive Relief: Each party acknowledges and agrees that Confidential Information disclosed by ...

### Example 10 (D. Playbook Bias)
- **Clause ID:** C0763
- **Ground Truth Category:** Definition of Confidential Information
- **LLM-Only Category:** Definition of Confidential Information *(Correct)*
- **LegalAgent Category:** Non-Disclosure / Confidentiality *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information, Permitted Use (Purpose)
- **Retrieved Playbook IDs:** CI_RF_02, CI_RF_03, CI_RF_01
- **Retrieved Similar Clauses (Raw):** Definition of Confidential Information, Permitted Use (Purpose)
- **LegalAgent Final Playbook Pred:** CI_RF_01
- **Clause Text Snippet:** IV. Treatment of Confidential Information A. Non-Disclosure. Executive recognizes that Freddie Mac i...

