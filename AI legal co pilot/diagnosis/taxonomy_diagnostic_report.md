# Taxonomy Diagnostic Report

## 1. Exact Overlap Analysis
- Total Ground Truth Categories: 75
- Total Predicted Categories: 13
- Number of Overlapping (Supported) Categories: 10

## 2. Category Breakdown

### Supported Categories (Present in both, 10)
- Definition of Confidential Information
- Exclusions from Confidentiality (Carve-Outs)
- Governing Law & Jurisdiction
- Handling of Affiliates
- Non-Competition
- Non-Solicitation
- Permitted Use (Purpose)
- Return or Destruction of Information
- Standard Boilerplate
- Term of Confidentiality (Duration)

### Unsupported Categories (Ground Truth Only, 65)
- Antitrust / Debt Trees
- Attorney-Client Privilege
- Attorneys' Fees
- Cleansing Provision
- Click Through Agreements
- Co-Bidders & Financing
- Common Interest / Privilege
- Compelled Disclosure
- Compensation
- Compliance with Laws
- Compliance with Securities Laws
- Conflict Waiver
- Consideration/Severance
- Disclaimer
- Disclaimer and No License
- Dispute Resolution
- Employment Terms and Duties
- Equitable Relief
- Export Compliance
- Export Controls
- Export Restrictions
- Facilities and Expenses
- Feedback
- Financing Restrictions
- For Cause Definition
- Indemnification
- Independent Development
- Injunctive Relief
- Insider Trading
- Intellectual Property
- Legal Expenses
- Marketing Restrictions
- Mutual Rights
- Mutuality
- NBC Universal Exclusion
- No Grant of Rights
- No License
- No Obligation of Disclosure
- No Obligation to Proceed
- Non-Circumvention
- Non-Disclosure of Discussions
- Non-Publicity
- Non-Solicit / Non-Divert
- Non-solicitation
- Oral Disclosure Marking
- Oral Disclosure Procedure
- Preservation of Disputes
- Prevailing Party Fees
- Privilege / Common Interest
- Publicity
- Residuals
- Revenue Share / Exclusivity
- Securities Law / Insider Trading
- Specific Performance
- Standstill
- Standstill & Non-Solicit
- Standstill / Exclusivity
- Superior Proposal / Merger Integration
- Teaming / Non-Compete
- Termination
- Three-Party Structure
- Title
- Trading Limitations
- Trading Provision
- Vacations and Holidays

### Prediction-Only Categories (3)
- Policy: Unrecognized Clauses
- Required Disclosure
- Warranty Disclaimer

## 3. Clause Coverage Statistics
- **Total Ground-Truth Clauses**: 787
- **Number of Clauses in Supported Categories**: 578
- **Number of Clauses in Unsupported Categories**: 209
- **Percentage Coverage by Supported Categories**: 73.4%

## 4. Recommendation for Evaluation Strategy

Given that the supported categories cover 73.4% of the test set clauses (and the remaining 26.6% of clauses belong to categories that the classifier cannot predict by design), here is an analysis of the two options:

**Option A: Evaluate only on supported categories and report unsupported as out-of-scope.**
- *Pros*: Provides a true reflection of the classifier's performance on the tasks it was designed to handle. A system built to classify 8-10 specific clause types shouldn't be penalized for missing 60+ clause types it has never seen or been programmed to recognize.
- *Cons*: Does not reflect end-to-end system recall on arbitrary legal documents (but this is usually a product-level metric, not a component-level diagnostic metric).

**Option B: Expand the classifier taxonomy to cover all metadata categories.**
- *Pros*: Maximizes coverage and fully utilizes the ground-truth annotations.
- *Cons*: Highly resource-intensive and potentially unnecessary if the actual product requirements (the "Playbook") only care about a subset of these categories. Expanding to 70+ categories often leads to extreme class imbalance and degrades performance on the core categories of interest.

### Recommendation
**Option A is the most academically defensible evaluation strategy for the current classifier component.** 
Since the classifier relies on predefined heuristics (Keyword matching and Playbook constraints), it operates under a closed-world assumption over its specific taxonomy. Evaluating it on a 78-class open-world dataset artificially deflates the F1 score, rendering it uninterpretable.

**Proposed Implementation of Option A:**
1. Filter the evaluation dataset to only include ground-truth clauses belonging to the `Supported Categories`.
2. Map any predicted label that falls outside these supported categories to an `Out-of-Scope / Unrecognized` class.
3. Compute the Precision, Recall, and F1 strictly over the subset of supported classes.
4. Report the 26.6% of unsupported clauses as a separate "Out-of-Scope rate" metric. This clarifies that the low overall accuracy is due to scope mismatch, not classification incompetence.
