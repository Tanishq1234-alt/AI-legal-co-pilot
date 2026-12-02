# LegalAgent Decision Trace Report (50 Clauses)

## Quantitative Analysis

- **Total clauses traced:** 50
- **Successful LegalAgent Predictions:** 18/50
- **Correct Playbook absent from Chroma (Semantic):** 36/50
- **Correct Playbook absent from KG (Graph Exact-Match):** 20/50
- **Correct Playbook present in Context but IGNORED by LLM:** 21/50

## Detailed Traces

### Clause: C0377
- **Ground Truth Playbook:** AFFL_101
- **LegalAgent Predicted Playbook:** CI_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Handling of Affiliates: Broad Affiliate Rights (ID: AFFL_RF_01)
  -> Allows unrestricted sharing with all Affiliates.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Handling of Affiliates
  [Fallback Position]  ID: AFFL_101
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

  [Standard Position]  ID: AFFL_100
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Fallback Position]  Definition of Confidential Information  (ID: CI_DEF_101)
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

- [Standard Position]  Handling of Affiliates  (ID: AFFL_100)
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


```

</details>

---
### Clause: C0582
- **Ground Truth Playbook:** RETURN_RF_02
- **LegalAgent Predicted Playbook:** RETURN_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Term of Confidentiality (Duration)  (ID: TERM_RF_02)
  Text: "Ends confidentiality too quickly."

- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_03)
  Text: "Permits indefinite retention for 'records'."

- [Red Flag | Severity: CRITICAL]  Term of Confidentiality (Duration)  (ID: TERM_RF_03)
  Text: "Ends all protection after fixed term, even for trade secrets."


```

</details>

---
### Clause: C0734
- **Ground Truth Playbook:** CI_RF_01
- **LegalAgent Predicted Playbook:** CI_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."


```

</details>

---
### Clause: C0641
- **Ground Truth Playbook:** AFFL_101
- **LegalAgent Predicted Playbook:** USE_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Handling of Affiliates: Broad Affiliate Rights (ID: AFFL_RF_01)
  -> Allows unrestricted sharing with all Affiliates.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Handling of Affiliates
  [Fallback Position]  ID: AFFL_101
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

  [Standard Position]  ID: AFFL_100
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Handling of Affiliates  (ID: AFFL_RF_01)
  Text: "Allows unrestricted sharing with all Affiliates."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


```

</details>

---
### Clause: C0765
- **Ground Truth Playbook:** USE_RF_02
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Term of Confidentiality (Duration)  (ID: TERM_100)
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."

- [Fallback Position]  Term of Confidentiality (Duration)  (ID: TERM_101)
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

- [Red Flag | Severity: HIGH]  Policy: Unrecognized Clauses  (ID: UNR_RF_01)
  Text: "The clause's content (e.g., 'Non-Solicitation', 'IP Assignment', 'Standstill') is outside the scope of the AI's current knowledge base for NDAs."


```

</details>

---
### Clause: C0613
- **Ground Truth Playbook:** EXCL_100
- **LegalAgent Predicted Playbook:** EXCL_100
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Fallback Position]  Definition of Confidential Information  (ID: CI_DEF_101)
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."


```

</details>

---
### Clause: C0218
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."


```

</details>

---
### Clause: C0396
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Handling of Affiliates: Broad Affiliate Rights (ID: AFFL_RF_01)
  -> Allows unrestricted sharing with all Affiliates.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Handling of Affiliates
  [Fallback Position]  ID: AFFL_101
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

  [Standard Position]  ID: AFFL_100
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_01)
  Text: "Lacks written proof of destruction."

- [Red Flag | Severity: MEDIUM]  Term of Confidentiality (Duration)  (ID: TERM_RF_01)
  Text: "Makes all info confidential forever; courts may invalidate it."


```

</details>

---
### Clause: C0226
- **Ground Truth Playbook:** RETURN_RF_03
- **LegalAgent Predicted Playbook:** TERM_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_03)
  Text: "Permits indefinite retention for 'records'."

- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_01)
  Text: "Lacks written proof of destruction."

- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."


```

</details>

---
### Clause: C0028
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."

- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."


```

</details>

---
### Clause: C0759
- **Ground Truth Playbook:** GOV_100
- **LegalAgent Predicted Playbook:** GOV_101
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Fallback Position]  Governing Law & Jurisdiction  (ID: GOV_101)
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

- [Standard Position]  Governing Law & Jurisdiction  (ID: GOV_100)
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."

- [Red Flag | Severity: CRITICAL]  Governing Law & Jurisdiction  (ID: GOV_RF_01)
  Text: "Counterparty’s home state or unpredictable forum."


```

</details>

---
### Clause: C0406
- **Ground Truth Playbook:** TERM_RF_01
- **LegalAgent Predicted Playbook:** TERM_RF_03
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Term of Confidentiality (Duration)  (ID: TERM_100)
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."

- [Fallback Position]  Term of Confidentiality (Duration)  (ID: TERM_101)
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

- [Red Flag | Severity: HIGH]  Term of Confidentiality (Duration)  (ID: TERM_RF_02)
  Text: "Ends confidentiality too quickly."


```

</details>

---
### Clause: C0723
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Governing Law & Jurisdiction  (ID: GOV_RF_01)
  Text: "Counterparty’s home state or unpredictable forum."

- [Fallback Position]  Handling of Affiliates  (ID: AFFL_101)
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

- [Standard Position]  Exclusions from Confidentiality (Carve-Outs)  (ID: EXCL_100)
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


```

</details>

---
### Clause: C0428
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Governing Law & Jurisdiction  (ID: GOV_RF_02)
  Text: "Allows suits anywhere."

- [Fallback Position]  Handling of Affiliates  (ID: AFFL_101)
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

- [Standard Position]  Handling of Affiliates  (ID: AFFL_100)
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


```

</details>

---
### Clause: C0536
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_03)
  Text: "Permits indefinite retention for 'records'."

- [Red Flag | Severity: CRITICAL]  Term of Confidentiality (Duration)  (ID: TERM_RF_03)
  Text: "Ends all protection after fixed term, even for trade secrets."


```

</details>

---
### Clause: C0314
- **Ground Truth Playbook:** EXCL_100
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Handling of Affiliates: Broad Affiliate Rights (ID: AFFL_RF_01)
  -> Allows unrestricted sharing with all Affiliates.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Handling of Affiliates
  [Fallback Position]  ID: AFFL_101
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

  [Standard Position]  ID: AFFL_100
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."


```

</details>

---
### Clause: C0635
- **Ground Truth Playbook:** RETURN_100
- **LegalAgent Predicted Playbook:** RETURN_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_03)
  Text: "Permits indefinite retention for 'records'."

- [Standard Position]  Return or Destruction of Information  (ID: RETURN_100)
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


```

</details>

---
### Clause: C0180
- **Ground Truth Playbook:** USE_101
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [HIGH] Policy: Unrecognized Clauses: Unrecognized Clause (ID: UNR_RF_01)
  -> The clause's content (e.g., 'Non-Solicitation', 'IP Assignment', 'Standstill') is outside the scope of the AI's current knowledge base for NDAs.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Handling of Affiliates: Broad Affiliate Rights (ID: AFFL_RF_01)
  -> Allows unrestricted sharing with all Affiliates.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


### Handling of Affiliates
  [Fallback Position]  ID: AFFL_101
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

  [Standard Position]  ID: AFFL_100
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Term of Confidentiality (Duration)  (ID: TERM_100)
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."

- [Red Flag | Severity: HIGH]  Policy: Unrecognized Clauses  (ID: UNR_RF_01)
  Text: "The clause's content (e.g., 'Non-Solicitation', 'IP Assignment', 'Standstill') is outside the scope of the AI's current knowledge base for NDAs."

- [Red Flag | Severity: MEDIUM]  Term of Confidentiality (Duration)  (ID: TERM_RF_01)
  Text: "Makes all info confidential forever; courts may invalidate it."


```

</details>

---
### Clause: C0247
- **Ground Truth Playbook:** GOV_100
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: MEDIUM]  Term of Confidentiality (Duration)  (ID: TERM_RF_01)
  Text: "Makes all info confidential forever; courts may invalidate it."

- [Red Flag | Severity: HIGH]  Policy: Unrecognized Clauses  (ID: UNR_RF_01)
  Text: "The clause's content (e.g., 'Non-Solicitation', 'IP Assignment', 'Standstill') is outside the scope of the AI's current knowledge base for NDAs."

- [Fallback Position]  Term of Confidentiality (Duration)  (ID: TERM_101)
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."


```

</details>

---
### Clause: C0550
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Fallback Position]  Definition of Confidential Information  (ID: CI_DEF_101)
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Standard Position]  Term of Confidentiality (Duration)  (ID: TERM_100)
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

</details>

---
### Clause: C0090
- **Ground Truth Playbook:** GOV_100
- **LegalAgent Predicted Playbook:** GOV_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Fallback Position]  Governing Law & Jurisdiction  (ID: GOV_101)
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

- [Standard Position]  Governing Law & Jurisdiction  (ID: GOV_100)
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."

- [Red Flag | Severity: HIGH]  Governing Law & Jurisdiction  (ID: GOV_RF_02)
  Text: "Allows suits anywhere."


```

</details>

---
### Clause: C0338
- **Ground Truth Playbook:** RETURN_RF_02
- **LegalAgent Predicted Playbook:** RETURN_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_03)
  Text: "Permits indefinite retention for 'records'."

- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."


```

</details>

---
### Clause: C0420
- **Ground Truth Playbook:** USE_101
- **LegalAgent Predicted Playbook:** USE_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0501
- **Ground Truth Playbook:** RETURN_100
- **LegalAgent Predicted Playbook:** RETURN_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Standard Position]  Return or Destruction of Information  (ID: RETURN_100)
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."

- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_03)
  Text: "Permits indefinite retention for 'records'."


```

</details>

---
### Clause: C0593
- **Ground Truth Playbook:** GOV_RF_01
- **LegalAgent Predicted Playbook:** GOV_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Governing Law & Jurisdiction  (ID: GOV_RF_02)
  Text: "Allows suits anywhere."

- [Standard Position]  Governing Law & Jurisdiction  (ID: GOV_100)
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."

- [Fallback Position]  Governing Law & Jurisdiction  (ID: GOV_101)
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."


```

</details>

---
### Clause: C0278
- **Ground Truth Playbook:** USE_RF_02
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0030
- **Ground Truth Playbook:** TERM_100
- **LegalAgent Predicted Playbook:** TERM_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Fallback Position]  Term of Confidentiality (Duration)  (ID: TERM_101)
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

- [Standard Position]  Term of Confidentiality (Duration)  (ID: TERM_100)
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."

- [Red Flag | Severity: CRITICAL]  Term of Confidentiality (Duration)  (ID: TERM_RF_03)
  Text: "Ends all protection after fixed term, even for trade secrets."


```

</details>

---
### Clause: C0089
- **Ground Truth Playbook:** AFFL_101
- **LegalAgent Predicted Playbook:** CI_RF_02
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0725
- **Ground Truth Playbook:** CI_RF_02
- **LegalAgent Predicted Playbook:** CI_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


```

</details>

---
### Clause: C0104
- **Ground Truth Playbook:** USE_100
- **LegalAgent Predicted Playbook:** USE_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."


```

</details>

---
### Clause: C0757
- **Ground Truth Playbook:** TERM_100
- **LegalAgent Predicted Playbook:** TERM_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Term of Confidentiality (Duration)  (ID: TERM_100)
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."

- [Red Flag | Severity: HIGH]  Term of Confidentiality (Duration)  (ID: TERM_RF_02)
  Text: "Ends confidentiality too quickly."

- [Fallback Position]  Term of Confidentiality (Duration)  (ID: TERM_101)
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."


```

</details>

---
### Clause: C0159
- **Ground Truth Playbook:** EXCL_RF_01
- **LegalAgent Predicted Playbook:** EXCL_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Exclusions from Confidentiality (Carve-Outs)  (ID: EXCL_RF_01)
  Text: "Allows use of 'unaided memory' info."

- [Red Flag | Severity: MEDIUM]  Term of Confidentiality (Duration)  (ID: TERM_RF_01)
  Text: "Makes all info confidential forever; courts may invalidate it."

- [Red Flag | Severity: CRITICAL]  Term of Confidentiality (Duration)  (ID: TERM_RF_03)
  Text: "Ends all protection after fixed term, even for trade secrets."


```

</details>

---
### Clause: C0027
- **Ground Truth Playbook:** AFFL_101
- **LegalAgent Predicted Playbook:** AFFL_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Handling of Affiliates: Broad Affiliate Rights (ID: AFFL_RF_01)
  -> Allows unrestricted sharing with all Affiliates.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Handling of Affiliates
  [Fallback Position]  ID: AFFL_101
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

  [Standard Position]  ID: AFFL_100
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Fallback Position]  Definition of Confidential Information  (ID: CI_DEF_101)
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0697
- **Ground Truth Playbook:** RETURN_RF_01
- **LegalAgent Predicted Playbook:** RETURN_RF_03
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Red Flag | Severity: CRITICAL]  Return or Destruction of Information  (ID: RETURN_RF_03)
  Text: "Permits indefinite retention for 'records'."

- [Fallback Position]  Return or Destruction of Information  (ID: RETURN_101)
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."


```

</details>

---
### Clause: C0746
- **Ground Truth Playbook:** EXCL_101
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Fallback Position]  Definition of Confidential Information  (ID: CI_DEF_101)
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

- [Standard Position]  Term of Confidentiality (Duration)  (ID: TERM_100)
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0367
- **Ground Truth Playbook:** GOV_RF_01
- **LegalAgent Predicted Playbook:** GOV_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Governing Law & Jurisdiction  (ID: GOV_RF_01)
  Text: "Counterparty’s home state or unpredictable forum."

- [Red Flag | Severity: HIGH]  Governing Law & Jurisdiction  (ID: GOV_RF_02)
  Text: "Allows suits anywhere."

- [Fallback Position]  Governing Law & Jurisdiction  (ID: GOV_101)
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."


```

</details>

---
### Clause: C0266
- **Ground Truth Playbook:** EXCL_RF_02
- **LegalAgent Predicted Playbook:** EXCL_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0032
- **Ground Truth Playbook:** GOV_101
- **LegalAgent Predicted Playbook:** GOV_101
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Fallback Position]  Governing Law & Jurisdiction  (ID: GOV_101)
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

- [Standard Position]  Governing Law & Jurisdiction  (ID: GOV_100)
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."

- [Red Flag | Severity: CRITICAL]  Governing Law & Jurisdiction  (ID: GOV_RF_01)
  Text: "Counterparty’s home state or unpredictable forum."


```

</details>

---
### Clause: C0637
- **Ground Truth Playbook:** GOV_RF_01
- **LegalAgent Predicted Playbook:** GOV_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Governing Law & Jurisdiction: Non-Exclusive Jurisdiction (ID: GOV_RF_02)
  -> Allows suits anywhere.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Governing Law & Jurisdiction: Unfavorable Jurisdiction (ID: GOV_RF_01)
  -> Counterparty’s home state or unpredictable forum.
- [CRITICAL] Governing Law & Jurisdiction: Foreign Governing Law (ID: GOV_RF_03)
  -> Specifies non-US law.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Governing Law & Jurisdiction
  [Fallback Position]  ID: GOV_101
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

  [Standard Position]  ID: GOV_100
  Text: "Delaware law governs; exclusive jurisdiction in New Castle County, Delaware."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Fallback Position]  Governing Law & Jurisdiction  (ID: GOV_101)
  Text: "New York law governs; exclusive jurisdiction in Manhattan courts."

- [Red Flag | Severity: HIGH]  Governing Law & Jurisdiction  (ID: GOV_RF_02)
  Text: "Allows suits anywhere."

- [Red Flag | Severity: CRITICAL]  Governing Law & Jurisdiction  (ID: GOV_RF_01)
  Text: "Counterparty’s home state or unpredictable forum."


```

</details>

---
### Clause: C0350
- **Ground Truth Playbook:** TERM_RF_02
- **LegalAgent Predicted Playbook:** TERM_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** YES

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Term of Confidentiality (Duration)  (ID: TERM_100)
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: HIGH]  Term of Confidentiality (Duration)  (ID: TERM_RF_02)
  Text: "Ends confidentiality too quickly."


```

</details>

---
### Clause: C0337
- **Ground Truth Playbook:** AFFL_101
- **LegalAgent Predicted Playbook:** AFFL_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Handling of Affiliates: Broad Affiliate Rights (ID: AFFL_RF_01)
  -> Allows unrestricted sharing with all Affiliates.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Handling of Affiliates
  [Fallback Position]  ID: AFFL_101
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."

  [Standard Position]  ID: AFFL_100
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."


```

</details>

---
### Clause: C0088
- **Ground Truth Playbook:** TERM_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Handling of Affiliates  (ID: AFFL_100)
  Text: "Disclosing Party includes its Affiliates; Recipient may not share with its Affiliates without prior written consent."

- [Fallback Position]  Term of Confidentiality (Duration)  (ID: TERM_101)
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

- [Fallback Position]  Handling of Affiliates  (ID: AFFL_101)
  Text: "Recipient may share only with need-to-know Affiliates bound by equal confidentiality; Recipient remains jointly liable."


```

</details>

---
### Clause: C0201
- **Ground Truth Playbook:** AFFL_101
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Return or Destruction of Information  (ID: RETURN_RF_02)
  Text: "Lets recipient choose return or destruction."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Exclusions from Confidentiality (Carve-Outs)  (ID: EXCL_RF_03)
  Text: "Restricts lawful reporting to regulators."


```

</details>

---
### Clause: C0780
- **Ground Truth Playbook:** CI_DEF_101
- **LegalAgent Predicted Playbook:** CI_RF_02
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."


```

</details>

---
### Clause: C0170
- **Ground Truth Playbook:** EXCL_RF_01
- **LegalAgent Predicted Playbook:** CI_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."


```

</details>

---
### Clause: C0265
- **Ground Truth Playbook:** USE_RF_02
- **LegalAgent Predicted Playbook:** TERM_RF_02
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0344
- **Ground Truth Playbook:** USE_100
- **LegalAgent Predicted Playbook:** USE_RF_01
- **Found in Neo4j KG?** YES
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0769
- **Ground Truth Playbook:** AFFL_RF_01
- **LegalAgent Predicted Playbook:** CI_RF_02
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Term of Confidentiality (Duration): Indefinite Term for All Information (ID: TERM_RF_01)
  -> Makes all info confidential forever; courts may invalidate it.
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Term of Confidentiality (Duration): Short Duration (<3 Years) (ID: TERM_RF_02)
  -> Ends confidentiality too quickly.
- [HIGH] Return or Destruction of Information: Recipient’s Sole Discretion (ID: RETURN_RF_02)
  -> Lets recipient choose return or destruction.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Term of Confidentiality (Duration): No Trade Secret Carve-Out (ID: TERM_RF_03)
  -> Ends all protection after fixed term, even for trade secrets.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Return or Destruction of Information: No Certification Requirement (ID: RETURN_RF_01)
  -> Lacks written proof of destruction.
- [CRITICAL] Return or Destruction of Information: Broad Retention Rights (ID: RETURN_RF_03)
  -> Permits indefinite retention for 'records'.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


### Return or Destruction of Information
  [Fallback Position]  ID: RETURN_101
  Text: "Recipient destroys all materials post-termination; may retain one legal copy and automated backups, bound by NDA terms."

  [Standard Position]  ID: RETURN_100
  Text: "Upon request or termination, Recipient must return or destroy all materials as elected by Discloser and certify completion in writing."


### Term of Confidentiality (Duration)
  [Fallback Position]  ID: TERM_101
  Text: "Obligations expire three (3) years after termination; trade secrets remain protected as long as legally recognized."

  [Standard Position]  ID: TERM_100
  Text: "Obligations expire five (5) years from disclosure; trade secrets remain protected as long as they qualify as such."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
### Clause: C0167
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** UNR_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Standard Position]  Permitted Use (Purpose)  (ID: USE_100)
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."

- [Standard Position]  Definition of Confidential Information  (ID: CI_DEF_100)
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."

- [Red Flag | Severity: HIGH]  Exclusions from Confidentiality (Carve-Outs)  (ID: EXCL_RF_02)
  Text: "Doesn’t state development was without use/reference to confidential info."


```

</details>

---
### Clause: C0499
- **Ground Truth Playbook:** UNR_RF_01
- **LegalAgent Predicted Playbook:** EXCL_RF_01
- **Found in Neo4j KG?** NO
- **Found in Chroma?** NO

<details>
<summary>Click to view full Retrieval Context</summary>

#### 1. Neo4j Risk Flags Triggered (Context 1)
```text
COMPANY PLAYBOOK RED FLAGS:
- [MEDIUM] Permitted Use (Purpose): Omission of 'Solely' (ID: USE_RF_02)
  -> Weakens exclusivity of purpose.
- [HIGH] Definition of Confidential Information: Exclusion of Oral or Unsummarized Information (ID: CI_RF_02)
  -> Invalidates oral disclosures lacking written summaries.
- [HIGH] Exclusions from Confidentiality (Carve-Outs): Weak Independent Development Language (ID: EXCL_RF_02)
  -> Doesn’t state development was without use/reference to confidential info.
- [CRITICAL] Definition of Confidential Information: Strict Marking Requirement (ID: CI_RF_01)
  -> Restricts protection to marked documents only, risking unmarked disclosures.
- [CRITICAL] Definition of Confidential Information: Exclusion of Derived Information (ID: CI_RF_03)
  -> Excludes analyses or notes created from confidential data.
- [CRITICAL] Permitted Use (Purpose): Broad or Vague Purpose (ID: USE_RF_01)
  -> Allows general or internal business use.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): Residuals Clause (ID: EXCL_RF_01)
  -> Allows use of 'unaided memory' info.
- [CRITICAL] Exclusions from Confidentiality (Carve-Outs): SEC Whistleblower Impediment (ID: EXCL_RF_03)
  -> Restricts lawful reporting to regulators.

```

#### 2. Neo4j Playbook Candidates (Context 3)
```text
PLAYBOOK APPROVED LANGUAGE (graph exact-match):

### Definition of Confidential Information
  [Fallback Position]  ID: CI_DEF_101
  Text: "Confidential Information means all non-public information disclosed by a Party, including marked information and information reasonably understood as confidential; oral/visual information covered if summarized within 30 days."

  [Standard Position]  ID: CI_DEF_100
  Text: "Confidential Information means all non-public, proprietary, or confidential information in any form disclosed by a Party that should reasonably be understood as confidential, including analyses derived therefrom and the fact of the discussions."


### Exclusions from Confidentiality (Carve-Outs)
  [Fallback Position]  ID: EXCL_101
  Text: "Recipient must demonstrate the exclusion applies; same four standard categories."

  [Standard Position]  ID: EXCL_100
  Text: "Recipient must prove exclusions via written records; applies to public, previously known, third-party, or independently developed info."


### Permitted Use (Purpose)
  [Fallback Position]  ID: USE_101
  Text: "Use only for evaluating a specific, defined relationship; no use for competing products or services."

  [Standard Position]  ID: USE_100
  Text: "Receiving Party shall use Confidential Information solely to evaluate or consummate the defined business transaction and for no other purpose."


```

#### 3. Chroma Semantic Retrieval (Context 4)
```text
PLAYBOOK APPROVED LANGUAGE (semantic search):
- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_03)
  Text: "Excludes analyses or notes created from confidential data."

- [Red Flag | Severity: HIGH]  Definition of Confidential Information  (ID: CI_RF_02)
  Text: "Invalidates oral disclosures lacking written summaries."

- [Red Flag | Severity: CRITICAL]  Definition of Confidential Information  (ID: CI_RF_01)
  Text: "Restricts protection to marked documents only, risking unmarked disclosures."


```

</details>

---
