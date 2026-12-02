# Category Causal Analysis Report

## Key Insight
> **Why does LegalAgent lose category accuracy but gain risk and playbook accuracy?**
The Zero-Shot LLM relies solely on intrinsic linguistic capability to map text to a provided taxonomy. LegalAgent injects vector-retrieved historical clauses and playbook rules directly into the context window. This RAG context overwhelmingly improves specific risk identification (giving the LLM the exact Playbook IDs to map against), but it frequently pulls in overlapping or multi-topic historical examples. When the LLM receives this dense, sometimes conflicting semantic context, it attempts to synthesize all provided information rather than making a strict classification decision. This leads to category drift, prompt overload, and compound category generation.

## Quantitative Results

- **Playbook Family Dominance:** 12 (36.4%)
- **Genuine LLM Reasoning Failure:** 7 (21.2%)
- **Prompt Context Overload (Compound Category):** 6 (18.2%)
- **Retrieval Category Drift:** 5 (15.2%)
- **Taxonomy Mismatch (Compound):** 3 (9.1%)

## Evidence & Representative Examples

### Playbook Family Dominance
**Definition:** The retrieved Playbook IDs strongly belonged to a different risk family than the true category. The model anchored its decision on the provided Playbook IDs rather than the clause semantics.

**Why it occurs:** In dense RAG systems, providing too much adjacent but incorrect context causes LLMs to become 'context obedient' at the expense of their own intrinsic zero-shot reasoning. The LLM trusts the retrieved metadata more than the raw text.

**Examples:**

#### Clause ID: C0314
- **Ground Truth Category:** Exclusions from Confidentiality (Carve-Outs)
- **LegalAgent Category:** Exceptions to Confidentiality *(Wrong)*
- **Retrieved Chroma Categories:** Exclusions from Confidentiality (Carve-Outs), Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_RF_01, CI_RF_02, CI_RF_03
- **Causal Flags:**
  - Correct Cat in Context: True
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: True
  - Competing Categories: True
  - Compound Output: False
  - Followed Retrieved Examples: False

#### Clause ID: C0085
- **Ground Truth Category:** Permitted Use (Purpose)
- **LegalAgent Category:** Non-Disclosure *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_RF_01, CI_RF_02, CI_RF_03
- **Causal Flags:**
  - Correct Cat in Context: False
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: True
  - Competing Categories: False
  - Compound Output: False
  - Followed Retrieved Examples: False

#### Clause ID: C0153
- **Ground Truth Category:** Handling of Affiliates
- **LegalAgent Category:** Disclosure to Representatives *(Wrong)*
- **Retrieved Chroma Categories:** Compelled Disclosure, Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_DEF_100, CI_DEF_101, CI_RF_02
- **Causal Flags:**
  - Correct Cat in Context: False
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: True
  - Competing Categories: True
  - Compound Output: False
  - Followed Retrieved Examples: False

### Genuine LLM Reasoning Failure
**Definition:** The context successfully provided the correct category (and no conflicting categories), but the LLM still failed to classify the text correctly within the LegalAgent prompt structure.

**Why it occurs:** In dense RAG systems, providing too much adjacent but incorrect context causes LLMs to become 'context obedient' at the expense of their own intrinsic zero-shot reasoning. The LLM trusts the retrieved metadata more than the raw text.

**Examples:**

#### Clause ID: C0061
- **Ground Truth Category:** Definition of Confidential Information
- **LegalAgent Category:** Permitted Use (Purpose) *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_RF_01, CI_RF_02, CI_RF_03
- **Causal Flags:**
  - Correct Cat in Context: True
  - Incorrect Cat in Context: False
  - Wrong Playbook Family: False
  - Competing Categories: False
  - Compound Output: False
  - Followed Retrieved Examples: False

#### Clause ID: C0648
- **Ground Truth Category:** Definition of Confidential Information
- **LegalAgent Category:** Permitted Use (Purpose) *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_DEF_100, CI_RF_01, CI_RF_03
- **Causal Flags:**
  - Correct Cat in Context: True
  - Incorrect Cat in Context: False
  - Wrong Playbook Family: False
  - Competing Categories: False
  - Compound Output: False
  - Followed Retrieved Examples: False

#### Clause ID: C0194
- **Ground Truth Category:** Term of Confidentiality (Duration)
- **LegalAgent Category:** Term of Agreement *(Wrong)*
- **Retrieved Chroma Categories:** Term of Confidentiality (Duration)
- **Retrieved Playbook IDs:** TERM_RF_02, TERM_101, TERM_100
- **Causal Flags:**
  - Correct Cat in Context: True
  - Incorrect Cat in Context: False
  - Wrong Playbook Family: False
  - Competing Categories: False
  - Compound Output: False
  - Followed Retrieved Examples: False

### Prompt Context Overload (Compound Category)
**Definition:** The context contained multiple conflicting categories (both correct and incorrect), causing the model to attempt to satisfy all signals by generating a merged, compound category outside the official taxonomy.

**Why it occurs:** In dense RAG systems, providing too much adjacent but incorrect context causes LLMs to become 'context obedient' at the expense of their own intrinsic zero-shot reasoning. The LLM trusts the retrieved metadata more than the raw text.

**Examples:**

#### Clause ID: C0467
- **Ground Truth Category:** Policy: Unrecognized Clauses
- **LegalAgent Category:** Representations and Warranties *(Wrong)*
- **Retrieved Chroma Categories:** Liability Limitation, Disclaimer
- **Retrieved Playbook IDs:** RETURN_RF_02, EXCL_RF_03, RETURN_RF_01
- **Causal Flags:**
  - Correct Cat in Context: False
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: True
  - Competing Categories: True
  - Compound Output: True
  - Followed Retrieved Examples: False

#### Clause ID: C0726
- **Ground Truth Category:** Definition of Confidential Information
- **LegalAgent Category:** Definition of Confidential Information / Standard of Care *(Wrong)*
- **Retrieved Chroma Categories:** Compelled Disclosure, Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_DEF_100, CI_RF_01, CI_RF_02
- **Causal Flags:**
  - Correct Cat in Context: True
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: False
  - Competing Categories: True
  - Compound Output: True
  - Followed Retrieved Examples: False

#### Clause ID: C0763
- **Ground Truth Category:** Definition of Confidential Information
- **LegalAgent Category:** Non-Disclosure / Confidentiality *(Wrong)*
- **Retrieved Chroma Categories:** Permitted Use (Purpose), Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_RF_01, CI_RF_02, CI_RF_03
- **Causal Flags:**
  - Correct Cat in Context: True
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: False
  - Competing Categories: True
  - Compound Output: True
  - Followed Retrieved Examples: False

### Retrieval Category Drift
**Definition:** The vector database failed to retrieve the correct category entirely, only surfacing incorrect categories. The model abandoned its internal reasoning and blindly followed the retrieved incorrect categories.

**Why it occurs:** In dense RAG systems, providing too much adjacent but incorrect context causes LLMs to become 'context obedient' at the expense of their own intrinsic zero-shot reasoning. The LLM trusts the retrieved metadata more than the raw text.

**Examples:**

#### Clause ID: C0052
- **Ground Truth Category:** Exclusions from Confidentiality (Carve-Outs)
- **LegalAgent Category:** Compelled Disclosure *(Wrong)*
- **Retrieved Chroma Categories:** Compelled Disclosure
- **Retrieved Playbook IDs:** CI_RF_01, CI_RF_02, CI_RF_03
- **Causal Flags:**
  - Correct Cat in Context: False
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: True
  - Competing Categories: False
  - Compound Output: False
  - Followed Retrieved Examples: True

#### Clause ID: C0735
- **Ground Truth Category:** Permitted Use (Purpose)
- **LegalAgent Category:** Definition of Confidential Information and Handling of Affiliates *(Wrong)*
- **Retrieved Chroma Categories:** Handling of Affiliates
- **Retrieved Playbook IDs:** CI_DEF_100, AFFL_RF_01, CI_RF_03
- **Causal Flags:**
  - Correct Cat in Context: False
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: True
  - Competing Categories: False
  - Compound Output: True
  - Followed Retrieved Examples: True

#### Clause ID: C0119
- **Ground Truth Category:** Governing Law & Jurisdiction
- **LegalAgent Category:** Injunctive Relief *(Wrong)*
- **Retrieved Chroma Categories:** Injunctive Relief
- **Retrieved Playbook IDs:** RETURN_RF_02, EXCL_RF_03, GOV_RF_02
- **Causal Flags:**
  - Correct Cat in Context: False
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: True
  - Competing Categories: False
  - Compound Output: False
  - Followed Retrieved Examples: True

### Taxonomy Mismatch (Compound)
**Definition:** The model generated a compound string (e.g. 'Handling of Affiliates / Non-Disclosure') because it perceived the clause as spanning multiple intents, breaking the strict evaluation schema.

**Why it occurs:** In dense RAG systems, providing too much adjacent but incorrect context causes LLMs to become 'context obedient' at the expense of their own intrinsic zero-shot reasoning. The LLM trusts the retrieved metadata more than the raw text.

**Examples:**

#### Clause ID: C0027
- **Ground Truth Category:** Handling of Affiliates
- **LegalAgent Category:** Handling of Representatives and Affiliate Liability *(Wrong)*
- **Retrieved Chroma Categories:** Definition of Confidential Information
- **Retrieved Playbook IDs:** CI_DEF_100, CI_RF_01, CI_DEF_101
- **Causal Flags:**
  - Correct Cat in Context: False
  - Incorrect Cat in Context: True
  - Wrong Playbook Family: True
  - Competing Categories: False
  - Compound Output: True
  - Followed Retrieved Examples: False

#### Clause ID: C0406
- **Ground Truth Category:** Term of Confidentiality (Duration)
- **LegalAgent Category:** Term of Confidentiality (Duration) and Governing Law *(Wrong)*
- **Retrieved Chroma Categories:** Term of Confidentiality (Duration)
- **Retrieved Playbook IDs:** TERM_RF_02, TERM_101, TERM_100
- **Causal Flags:**
  - Correct Cat in Context: True
  - Incorrect Cat in Context: False
  - Wrong Playbook Family: False
  - Competing Categories: False
  - Compound Output: True
  - Followed Retrieved Examples: False

#### Clause ID: C0226
- **Ground Truth Category:** Return or Destruction of Information
- **LegalAgent Category:** Term of Confidentiality (Duration) and Return or Destruction of Information *(Wrong)*
- **Retrieved Chroma Categories:** Return or Destruction of Information
- **Retrieved Playbook IDs:** RETURN_RF_02, RETURN_RF_03, RETURN_RF_01
- **Causal Flags:**
  - Correct Cat in Context: True
  - Incorrect Cat in Context: False
  - Wrong Playbook Family: False
  - Competing Categories: False
  - Compound Output: True
  - Followed Retrieved Examples: False

