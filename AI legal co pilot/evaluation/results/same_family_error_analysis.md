# Same-Family Playbook Error Analysis

## Quantitative Breakdown

Total Same-Family Errors Analyzed: 61

| Root Cause Bucket | Count | Percentage |
|---|---|---|
| **A. Standard vs Fallback Confusion** | 3 | 4.9% |
| **B. Risk Severity Confusion** | 44 | 72.1% |
| **C. Similar Legal Language** | 13 | 21.3% |
| **D. Multiple Applicable Positions** | 1 | 1.6% |
| **E. Prompt Context Competition** | 0 | 0.0% |
| **F. Other** | 0 | 0.0% |

## Representative Examples

### Example 1: Clause C0027
- **Error:** `AFFL_101` → `AFFL_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a red flag with a standard position, incorrectly selecting a high-risk playbook when the correct one was a fallback position with more moderate requirements.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Fallback Position] Handling of Affiliates: Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable.

**Predicted:** [Red Flag - HIGH] Handling of Affiliates: Broad Affiliate Rights - Allows unrestricted sharing with all Affiliates.

</details>

---
### Example 2: Clause C0103
- **Error:** `CI_DEF_100` → `CI_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag, predicting a critical risk severity playbook when the ground truth is a standard definition of confidential information.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Definition of Confidential Information: Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions.

**Predicted:** [Red Flag - CRITICAL] Definition of Confidential Information: Strict Marking Requirement - Restricts protection to marked documents only, risking unmarked disclosures.

</details>

---
### Example 3: Clause C0635
- **Error:** `RETURN_100` → `RETURN_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a red flag with a standard position, as it incorrectly selected a playbook with a 'Red Flag - CRITICAL' severity despite the clause text aligning with the standard return or destruction of information protocol.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Return or Destruction of Information: Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing.

**Predicted:** [Red Flag - CRITICAL] Return or Destruction of Information: No Certification Requirement - Lacks written proof of destruction.

</details>

---
### Example 4: Clause C0286
- **Error:** `TERM_RF_03` → `TERM_RF_02`
- **Classification:** C. Similar Legal Language
- **Analysis:** The system confused TERM_RF_03 and TERM_RF_02 because both definitions relate to the term of confidentiality, with the main difference being the specific duration and trade secret carve-out, which are semantically similar concepts.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Red Flag - CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out - Ends all protection after fixed term, even for trade secrets.

**Predicted:** [Red Flag - HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) - Ends confidentiality too quickly.

</details>

---
### Example 5: Clause C0415
- **Error:** `RETURN_100` → `RETURN_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag, predicting a playbook with a critical severity label instead of the correct standard position, as the clause text does not indicate a lack of certification requirement.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Return or Destruction of Information: Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing.

**Predicted:** [Red Flag - CRITICAL] Return or Destruction of Information: No Certification Requirement - Lacks written proof of destruction.

</details>

---
### Example 6: Clause C0476
- **Error:** `TERM_RF_03` → `TERM_RF_02`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused two red flags of different severities, incorrectly selecting TERM_RF_02 (HIGH) instead of TERM_RF_03 (CRITICAL), which is the correct playbook ID for the given clause text.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Red Flag - CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out - Ends all protection after fixed term, even for trade secrets.

**Predicted:** [Red Flag - HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) - Ends confidentiality too quickly.

</details>

---
### Example 7: Clause C0621
- **Error:** `TERM_100` → `TERM_RF_02`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag position, predicting a high-risk playbook TERM_RF_02 instead of the correct standard position TERM_100, due to misinterpreting the risk severity of the clause text.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Term of Confidentiality (Duration): Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such.

**Predicted:** [Red Flag - HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) - Ends confidentiality too quickly.

</details>

---
### Example 8: Clause C0780
- **Error:** `CI_DEF_101` → `CI_RF_02`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a red flag with a standard position, predicting a high-risk playbook ID CI_RF_02 instead of the correct fallback position CI_DEF_101, due to misinterpreting the risk severity of the confidential information definition in the clause text.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Fallback Position] Definition of Confidential Information: Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days.

**Predicted:** [Red Flag - HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information - Invalidates oral disclosures lacking written summaries.

</details>

---
### Example 9: Clause C0664
- **Error:** `RETURN_100` → `RETURN_RF_02`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag position of high severity, as evidenced by predicting RETURN_RF_02, a red flag playbook, instead of the correct standard playbook RETURN_100.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Return or Destruction of Information: Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing.

**Predicted:** [Red Flag - HIGH] Return or Destruction of Information: Recipient’s Sole Discretion - Lets recipient choose return or destruction.

</details>

---
### Example 10: Clause C0484
- **Error:** `CI_DEF_100` → `CI_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a red flag with a standard position, predicting a critical red flag playbook when the ground truth is a standard definition of confidential information.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Definition of Confidential Information: Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions.

**Predicted:** [Red Flag - CRITICAL] Definition of Confidential Information: Strict Marking Requirement - Restricts protection to marked documents only, risking unmarked disclosures.

</details>

---
### Example 11: Clause C0283
- **Error:** `GOV_RF_02` → `GOV_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused two different red flag severities, incorrectly selecting the CRITICAL severity playbook GOV_RF_01 instead of the HIGH severity playbook GOV_RF_02, which is the correct match for the non-exclusive jurisdiction clause.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Red Flag - HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction - Allows suits anywhere.

**Predicted:** [Red Flag - CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction - Counterparty’s home state or unpredictable forum.

</details>

---
### Example 12: Clause C0697
- **Error:** `RETURN_RF_01` → `RETURN_RF_03`
- **Classification:** C. Similar Legal Language
- **Analysis:** The system confused RETURN_RF_01 and RETURN_RF_03 because both playbook definitions relate to return or destruction of information, and the clause text contains similar legal language regarding retention and destruction of confidential information.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Red Flag - CRITICAL] Return or Destruction of Information: No Certification Requirement - Lacks written proof of destruction.

**Predicted:** [Red Flag - CRITICAL] Return or Destruction of Information: Broad Retention Rights - Permits indefinite retention for 'records'.

</details>

---
### Example 13: Clause C0334
- **Error:** `CI_DEF_100` → `CI_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag, predicting a critical playbook ID that implies a stricter marking requirement, whereas the ground truth playbook ID represents a standard definition of Confidential Information.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Definition of Confidential Information: Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions.

**Predicted:** [Red Flag - CRITICAL] Definition of Confidential Information: Strict Marking Requirement - Restricts protection to marked documents only, risking unmarked disclosures.

</details>

---
### Example 14: Clause C0055
- **Error:** `RETURN_RF_01` → `RETURN_RF_02`
- **Classification:** C. Similar Legal Language
- **Analysis:** The system confused RETURN_RF_01 and RETURN_RF_02 because both playbook definitions relate to the return or destruction of information, which is a central theme in the given clause text.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Red Flag - CRITICAL] Return or Destruction of Information: No Certification Requirement - Lacks written proof of destruction.

**Predicted:** [Red Flag - HIGH] Return or Destruction of Information: Recipient’s Sole Discretion - Lets recipient choose return or destruction.

</details>

---
### Example 15: Clause C0077
- **Error:** `GOV_100` → `GOV_101`
- **Classification:** C. Similar Legal Language
- **Analysis:** The system was confused because the definitions of both GOV_100 and GOV_101 are semantically similar, as both deal with governing law and jurisdiction, but differ in the specific state and location, causing the system to incorrectly select GOV_101 instead of the correct GOV_100.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Governing Law & Jurisdiction: Delaware law governs; exclusive jurisdiction in New Castle County, Delaware.

**Predicted:** [Fallback Position] Governing Law & Jurisdiction: New York law governs; exclusive jurisdiction in Manhattan courts.

</details>

---
### Example 16: Clause C0749
- **Error:** `RETURN_100` → `RETURN_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag position, predicting a playbook with a critical severity label instead of the correct standard position with a certification requirement.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Return or Destruction of Information: Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing.

**Predicted:** [Red Flag - CRITICAL] Return or Destruction of Information: No Certification Requirement - Lacks written proof of destruction.

</details>

---
### Example 17: Clause C0318
- **Error:** `RETURN_101` → `RETURN_RF_03`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag position, predicting a playbook with a 'CRITICAL' red flag definition instead of the correct fallback position, indicating confusion between risk severities.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Fallback Position] Return or Destruction of Information: Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms.

**Predicted:** [Red Flag - CRITICAL] Return or Destruction of Information: Broad Retention Rights - Permits indefinite retention for 'records'.

</details>

---
### Example 18: Clause C0725
- **Error:** `CI_RF_02` → `CI_RF_01`
- **Classification:** C. Similar Legal Language
- **Analysis:** The system confused CI_RF_01 and CI_RF_02 because the definitions of both playbooks involve specific requirements for confidential information, such as marking or summarizing, which are semantically similar and caused confusion.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Red Flag - HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information - Invalidates oral disclosures lacking written summaries.

**Predicted:** [Red Flag - CRITICAL] Definition of Confidential Information: Strict Marking Requirement - Restricts protection to marked documents only, risking unmarked disclosures.

</details>

---
### Example 19: Clause C0222
- **Error:** `USE_100` → `USE_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag, incorrectly selecting a critical red flag playbook despite the clause text aligning with the standard permitted use definition.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Permitted Use (Purpose): Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose.

**Predicted:** [Red Flag - CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose - Allows general or internal business use.

</details>

---
### Example 20: Clause C0344
- **Error:** `USE_100` → `USE_RF_01`
- **Classification:** B. Risk Severity Confusion
- **Analysis:** The system confused a standard position with a red flag, incorrectly selecting a critical red flag playbook despite the clause text aligning with the standard position of permitted use for evaluating an acquisition.

<details>
<summary>View Definitions</summary>

**Ground Truth:** [Standard Position] Permitted Use (Purpose): Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose.

**Predicted:** [Red Flag - CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose - Allows general or internal business use.

</details>

---
