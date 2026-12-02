# LegalAgent Quality by Ground Truth Category (N=200)

This report evaluates LegalAgent's performance across granular legal topics, ordered from Strongest to Weakest based on the Combined Overall Score from both LLM judges.

| Rank | Legal Topic (Category) | N | Combined Overall | Combined Category | Combined Playbook | Combined Explanation |
|------|------------------------|---|------------------|-------------------|-------------------|----------------------|
| 1 | **Governing Law & Jurisdiction** | 22 | **4.43** | 4.68 | 4.59 | 4.25 |
| 2 | **Policy: Unrecognized Clauses** | 36 | **3.99** | 4.10 | 3.92 | 3.74 |
| 3 | **Return or Destruction of Information** | 24 | **3.62** | 4.69 | 3.65 | 3.48 |
| 4 | **Term of Confidentiality (Duration)** | 23 | **3.26** | 4.02 | 3.30 | 3.15 |
| 5 | **Exclusions from Confidentiality (Carve-Outs)** | 24 | **3.02** | 3.50 | 2.88 | 3.00 |
| 6 | **Permitted Use (Purpose)** | 24 | **2.96** | 3.81 | 2.98 | 2.85 |
| 7 | **Handling of Affiliates** | 23 | **2.87** | 3.24 | 2.85 | 2.83 |
| 8 | **Definition of Confidential Information** | 24 | **2.65** | 3.73 | 2.75 | 2.71 |

## Key Highlights

### Strongest Legal Topic: Governing Law & Jurisdiction
LegalAgent performs exceptionally well when negotiating clauses regarding **Governing Law & Jurisdiction**, achieving the highest combined overall score (4.43). The system's ability to identify the correct category and generate accurate playbook mappings is highly reliable in this domain.

### Weakest Legal Topic: Definition of Confidential Information
LegalAgent struggles the most with clauses involving **Definition of Confidential Information**, achieving the lowest combined overall score (2.65). The data suggests that the nuanced definitions or boundaries of this specific legal topic are the primary source of classification errors and downstream playbook mismatching.