# LegalAgent Failure Analysis (N=200)

This report analyzes all clauses where either GPT-4o or Gemini 1.5 Pro assigned a 'Low Quality' Overall Score ($\le$ 2). Total failures identified: **106** out of 200 clauses.

## Taxonomy of Failure Modes

- **Cross-Family Category Error**: 38 cases
- **In-Family Severity Mismatch**: 34 cases
- **Judge Disapproved of Correct Mapping (Likely Explanation Failure)**: 17 cases
- **False Negative Mapping (Fell back to UNR)**: 14 cases
- **False Positive Mapping (Should have been UNR)**: 3 cases

## Detailed Failure Log

| Clause ID | Ground Truth | AI Prediction | GPT | Gemini | Failure Mode | Snippet of AI Explanation |
|-----------|--------------|---------------|-----|--------|--------------|---------------------------|
| C0009 | AFFL_101 | USE_RF_02 | 2 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Disclosure to Representatives • Violation     : USE_RF_02 —... |
| C0061 | CI_DEF_100 | USE_RF_01 | 1 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_01 — Broad... |
| C0084 | CI_DEF_100 | AFFL_RF_01 | 2 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Handling of Representatives • Violation     : AFFL_RF_01 — ... |
| C0085 | USE_100 | CI_RF_02 | 1 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Non-Disclosure • Violation     : CI_RF_02 — Exclusion of Or... |
| C0089 | AFFL_101 | CI_RF_02 | 1 | 1 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Exceptions to Confidentiality • Violation     : CI_RF_02 — ... |
| C0107 | TERM_RF_02 | GOV_RF_01 | 1 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Governing Law & Jurisdiction • Violation     : GOV_RF_01 — ... |
| C0136 | EXCL_RF_02 | USE_RF_01 | 1 | 1 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_01 — Broad... |
| C0146 | CI_RF_02 | EXCL_RF_01 | 2 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Exclusions from Confidentiality (Carve-Outs) • Violation   ... |
| C0149 | EXCL_101 | USE_RF_01 | 2 | 1 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Non-Disclosure Obligation • Violation     : USE_RF_01 — Bro... |
| C0153 | AFFL_100 | USE_RF_02 | 2 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Disclosure to Representatives • Violation     : USE_RF_02 —... |
| C0170 | EXCL_RF_01 | CI_RF_01 | 2 | 5 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0227 | AFFL_101 | CI_RF_01 | 1 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0244 | AFFL_101 | CI_RF_01 | 1 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information / Standard of Care •... |
| C0263 | CI_DEF_100 | USE_RF_01 | 1 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) / Definition of Representatives • V... |
| C0265 | USE_RF_02 | TERM_RF_02 | 1 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) / Term of Confidentiality (Duration... |
| C0312 | CI_RF_01 | RETURN_RF_01 | 2 | 4 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Handling of Information and Materials • Violation     : RET... |
| C0362 | USE_100 | RETURN_RF_02 | 3 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0377 | AFFL_101 | CI_RF_02 | 2 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0385 | EXCL_101 | USE_RF_01 | 1 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Confidentiality and Non-Disclosure • Violation     : USE_RF... |
| C0419 | CI_DEF_101 | EXCL_RF_01 | 1 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Exclusions from Confidentiality (Carve-Outs) • Violation   ... |
| C0424 | AFFL_101 | USE_RF_01 | 2 | 4 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Non-Disclosure Obligation • Violation     : USE_RF_01 — Bro... |
| C0451 | CI_DEF_100 | USE_RF_02 | 2 | 5 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Disclosure to Representatives and Permitted Use (Purpose) •... |
| C0509 | EXCL_RF_01 | TERM_RF_02 | 2 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Term of Confidentiality (Duration) • Violation     : TERM_R... |
| C0532 | TERM_RF_01 | CI_RF_02 | 1 | 1 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0551 | USE_101 | CI_RF_01 | 1 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0553 | EXCL_101 | RETURN_RF_01 | 1 | 5 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0555 | TERM_RF_01 | CI_RF_01 | 2 | 1 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information and Permitted Use (P... |
| C0594 | AFFL_101 | CI_RF_03 | 1 | 1 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Third-Party Confidential Information • Violation     : CI_R... |
| C0631 | EXCL_101 | CI_RF_01 | 1 | 1 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Prior Knowledge or Pre-Existing Information Exclusion • Vio... |
| C0641 | AFFL_101 | USE_RF_02 | 2 | 4 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_02 — Omiss... |
| C0648 | CI_DEF_100 | USE_RF_01 | 1 | 4 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_01 — Broad... |
| C0678 | UNKNOWN | USE_RF_02 | 2 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Disclosure to Representatives and Permitted Use (Purpose) •... |
| C0707 | AFFL_101 | CI_RF_02 | 1 | 1 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Restrictions on Use and Disclosure • Violation     : CI_RF_... |
| C0735 | USE_100 | CI_RF_01 | 2 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information and Handling of Affi... |
| C0743 | CI_RF_02 | TERM_RF_02 | 1 | 4 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Term of Confidentiality (Duration) • Violation     : TERM_R... |
| C0764 | TERM_RF_01 | CI_RF_02 | 1 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0766 | EXCL_101 | CI_RF_01 | 3 | 2 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0769 | AFFL_RF_01 | CI_RF_02 | 1 | 3 | Cross-Family Category Error | **RISK IDENTIFIED** • Clause Type   : Non-Disclosure • Violation     : CI_RF_02 — Exclusion of Or... |
| C0035 | EXCL_RF_01 | UNR_RF_01 | 5 | 2 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : No Warranties / Disclaimer • Violation     : UNR_RF_01 — Un... |
| C0052 | EXCL_100 | UNR_RF_01 | 2 | 2 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Compelled Disclosure • Violation     : UNR_RF_01 — Unrecogn... |
| C0058 | TERM_RF_03 | UNR_RF_01 | 3 | 2 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Compelled Disclosure • Violation     : UNR_RF_01 — Unrecogn... |
| C0119 | GOV_RF_02 | UNR_RF_01 | 3 | 1 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Injunctive Relief • Violation     : UNR_RF_01 — Unrecognize... |
| C0180 | USE_101 | UNR_RF_01 | 5 | 1 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Entire Agreement / Amendment • Violation     : UNR_RF_01 — ... |
| C0186 | GOV_RF_01 | UNR_RF_01 | 2 | 4 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Remedies • Violation     : UNR_RF_01 — Unrecognized / Out-o... |
| C0201 | AFFL_101 | UNR_RF_01 | 4 | 1 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Compelled Disclosure • Violation     : UNR_RF_01 — Unrecogn... |
| C0211 | USE_101 | UNR_RF_01 | 5 | 1 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Entire Agreement • Violation     : UNR_RF_01 — Unrecognized... |
| C0246 | RETURN_RF_01 | UNR_RF_01 | 4 | 1 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Remedy Upon Violation / Equitable Remedies • Violation     ... |
| C0278 | USE_RF_02 | UNR_RF_01 | 2 | 5 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Compelled Disclosure • Violation     : UNR_RF_01 — Unrecogn... |
| C0314 | EXCL_100 | UNR_RF_01 | 1 | 1 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Exceptions to Confidentiality • Violation     : UNR_RF_01 —... |
| C0336 | EXCL_101 | UNR_RF_01 | 3 | 1 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Exclusions from Confidentiality (Carve-Outs) • Violation   ... |
| C0355 | EXCL_100 | UNR_RF_01 | 2 | 2 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Non-Disclosure of Discussions • Violation     : UNR_RF_01 —... |
| C0383 | USE_100 | UNR_RF_01 | 5 | 1 | False Negative Mapping (Fell back to UNR) | **RISK IDENTIFIED** • Clause Type   : Warranty Disclaimer / Representation • Violation     : UNR_... |
| C0150 | UNR_RF_01 | EXCL_RF_01 | 1 | 2 | False Positive Mapping (Should have been UNR) | **RISK IDENTIFIED** • Clause Type   : Exclusions from Confidentiality (Carve-Outs) • Violation   ... |
| C0177 | UNR_RF_01 | GOV_RF_01 | 2 | 3 | False Positive Mapping (Should have been UNR) | **RISK IDENTIFIED** • Clause Type   : Governing Law & Jurisdiction • Violation     : GOV_RF_01 — ... |
| C0499 | UNR_RF_01 | EXCL_RF_01 | 2 | 2 | False Positive Mapping (Should have been UNR) | **RISK IDENTIFIED** • Clause Type   : Exclusions from Confidentiality (Carve-Outs) • Violation   ... |
| C0024 | CI_DEF_100 | CI_RF_02 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0027 | AFFL_101 | AFFL_RF_01 | 2 | 3 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Handling of Representatives and Affiliate Liability • Viola... |
| C0030 | TERM_100 | TERM_RF_02 | 2 | 5 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Term of Confidentiality (Duration) • Violation     : TERM_R... |
| C0065 | TERM_100 | TERM_RF_02 | 2 | 4 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Term of Confidentiality (Duration) • Violation     : TERM_R... |
| C0103 | CI_DEF_100 | CI_RF_01 | 2 | 3 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0104 | USE_100 | USE_RF_01 | 2 | 3 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Non-Disclosure Obligation • Violation     : USE_RF_01 — Bro... |
| C0192 | USE_100 | USE_RF_02 | 2 | 4 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_02 — Permi... |
| C0222 | USE_100 | USE_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_01 — Broad... |
| C0255 | USE_100 | USE_RF_01 | 2 | 4 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information and Permitted Use • ... |
| C0266 | EXCL_RF_02 | EXCL_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Exclusions from Confidentiality (Carve-Outs) • Violation   ... |
| C0334 | CI_DEF_100 | CI_RF_01 | 1 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0343 | CI_DEF_100 | CI_RF_02 | 1 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0344 | USE_100 | USE_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_01 — Broad... |
| C0356 | TERM_100 | TERM_RF_03 | 4 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Term of Confidentiality (Duration) • Violation     : TERM_R... |
| C0372 | USE_100 | USE_RF_02 | 2 | 1 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_02 — Permi... |
| C0430 | USE_100 | USE_RF_01 | 2 | 4 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_01 — Broad... |
| C0461 | USE_100 | USE_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Permitted Use (Purpose) • Violation     : USE_RF_01 — Broad... |
| C0484 | CI_DEF_100 | CI_RF_01 | 2 | 1 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0501 | RETURN_100 | RETURN_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0520 | TERM_RF_02 | TERM_RF_03 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Term of Confidentiality (Duration) • Violation     : TERM_R... |
| C0554 | RETURN_RF_01 | RETURN_RF_02 | 2 | 4 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0571 | CI_DEF_100 | CI_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0634 | TERM_RF_01 | TERM_RF_03 | 3 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Term of Confidentiality (Duration) • Violation     : TERM_R... |
| C0635 | RETURN_100 | RETURN_RF_01 | 1 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0664 | RETURN_100 | RETURN_RF_02 | 2 | 4 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0685 | RETURN_100 | RETURN_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0687 | AFFL_101 | AFFL_RF_01 | 2 | 3 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Handling of Representatives • Violation     : AFFL_RF_01 — ... |
| C0715 | USE_100 | USE_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Non-Disclosure Obligation • Violation     : USE_RF_01 — Bro... |
| C0749 | RETURN_100 | RETURN_RF_01 | 2 | 3 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0754 | CI_DEF_101 | CI_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0756 | EXCL_101 | EXCL_RF_01 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Exclusions from Confidentiality (Carve-Outs) • Violation   ... |
| C0757 | TERM_100 | TERM_RF_02 | 2 | 4 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Term of Agreement • Violation     : TERM_RF_02 — Term of Co... |
| C0763 | CI_DEF_101 | CI_RF_01 | 2 | 3 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Non-Disclosure / Confidentiality • Violation     : CI_RF_01... |
| C0780 | CI_DEF_101 | CI_RF_02 | 2 | 2 | In-Family Severity Mismatch | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information • Violation     : CI... |
| C0028 | UNR_RF_01 | UNR_RF_01 | 4 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Compelled Disclosure • Violation     : UNR_RF_01 — Unrecogn... |
| C0031 | UNR_RF_01 | UNR_RF_01 | 5 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Public Announcements / Press Releases • Violation     : UNR... |
| C0033 | UNR_RF_01 | UNR_RF_01 | 5 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Injunctive Relief • Violation     : UNR_RF_01 — Unrecognize... |
| C0129 | RETURN_RF_02 | RETURN_RF_02 | 2 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Return or Destruction of Information • Violation     : RETU... |
| C0209 | UNR_RF_01 | UNR_RF_01 | 5 | 1 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Severability • Violation     : UNR_RF_01 — Unrecognized / O... |
| C0218 | UNR_RF_01 | UNR_RF_01 | 4 | 1 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Compelled Disclosure • Violation     : UNR_RF_01 — Unrecogn... |
| C0350 | TERM_RF_02 | TERM_RF_02 | 2 | 5 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Term of Confidentiality (Duration) • Violation     : TERM_R... |
| C0352 | UNR_RF_01 | UNR_RF_01 | 5 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Injunctive Relief • Violation     : UNR_RF_01 — Unrecognize... |
| C0396 | UNR_RF_01 | UNR_RF_01 | 5 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Warranty Disclaimer / Representation • Violation     : UNR_... |
| C0467 | UNR_RF_01 | UNR_RF_01 | 5 | 1 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Representations and Warranties • Violation     : UNR_RF_01 ... |
| C0470 | UNR_RF_01 | UNR_RF_01 | 5 | 1 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Standstill • Violation     : UNR_RF_01 — Unrecognized / Out... |
| C0536 | UNR_RF_01 | UNR_RF_01 | 3 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Disclaimer of Warranties • Violation     : UNR_RF_01 — Unre... |
| C0550 | UNR_RF_01 | UNR_RF_01 | 5 | 1 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Representation and Warranty Disclaimer • Violation     : UN... |
| C0572 | UNR_RF_01 | UNR_RF_01 | 5 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Covenants • Violation     : UNR_RF_01 — Unrecognized / Out-... |
| C0595 | UNR_RF_01 | UNR_RF_01 | 4 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Compelled Disclosure • Violation     : UNR_RF_01 — Unrecogn... |
| C0723 | UNR_RF_01 | UNR_RF_01 | 5 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Financing / Non-Disclosure • Violation     : UNR_RF_01 — Un... |
| C0726 | CI_RF_01 | CI_RF_01 | 1 | 2 | Judge Disapproved of Correct Mapping (Likely Explanation Failure) | **RISK IDENTIFIED** • Clause Type   : Definition of Confidential Information / Standard of Care •... |
