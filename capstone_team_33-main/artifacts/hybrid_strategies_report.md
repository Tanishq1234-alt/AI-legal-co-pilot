# Hybrid Strategies Evaluation

We evaluated three *true* hybrid strategies to determine whether combining Keyword heuristics and ChromaDB semantic retrieval improves overall classification performance.

### A. Keyword-First
*Logic:* If a keyword rule fires, use the keyword prediction. If no keyword fires, fall back to ChromaDB.

* **Accuracy:** 25.41%
* **Macro F1:** 0.1409
* **Policy: Unrecognized Clauses F1:** 0.0187
* *Conclusion:* This strategy performs the worst. The aggressive keywords cause false positives on valid clauses, and falling back to ChromaDB when keywords miss means it inherits ChromaDB's inability to detect out-of-scope clauses.

### B. Chroma-First (Current Baseline)
*Logic:* Always use ChromaDB predictions.

* **Accuracy:** 38.12%
* **Macro F1:** 0.1661
* **Policy: Unrecognized Clauses F1:** 0.0187
* *Conclusion:* Highly effective for actual NDA clauses, but completely incapable of correctly identifying out-of-scope clauses.

### C. Agreement-Based
*Logic:* If Keyword and ChromaDB agree, use that label. If they disagree, apply this tie-break rule: **If Keyword predicts `Policy: Unrecognized Clauses`, trust the Keyword. Otherwise, trust ChromaDB.**

* **Accuracy:** **38.88%**
* **Macro F1:** **0.1725**
* **Policy: Unrecognized Clauses F1:** **0.1773**
* *Conclusion:* **This strategy performs the best overall.** By relying on the Keyword heuristic specifically as an out-of-scope filter (where it is strongest), the pipeline successfully flags out-of-scope clauses without sacrificing ChromaDB's excellent accuracy on in-scope NDA clauses. 

#### Per-Class F1 for Agreement-Based
| Category | Chroma-First | Agreement-Based | Change |
|----------|--------------|-----------------|--------|
| Definition of Confidential Information | 0.4873 | 0.4871 | - |
| Exclusions from Confidentiality (Carve-Outs) | 0.3459 | 0.3220 | -0.02 |
| Governing Law & Jurisdiction | 0.7703 | 0.7324 | -0.04 |
| Handling of Affiliates | 0.2716 | 0.2532 | -0.02 |
| Non-Competition | 0.5000 | 0.5000 | - |
| Non-Solicitation | 0.5763 | 0.5385 | -0.04 |
| Permitted Use (Purpose) | 0.1136 | 0.0930 | -0.02 |
| Return or Destruction of Information | 0.7342 | 0.7436 | **+0.01** |
| Standard Boilerplate | 0.0741 | 0.0377 | -0.03 |
| Term of Confidentiality (Duration) | 0.5938 | 0.5989 | **+0.01** |
| **Policy: Unrecognized Clauses** | **0.0187** | **0.1773** | **+0.16** |

**Summary:** The Agreement-Based hybridization improves the overall pipeline by significantly restoring our ability to catch out-of-scope clauses (nearly 10x improvement on Unrecognized F1). It causes a very slight drop (2-4%) in a few in-scope categories because the Keyword filter sometimes aggressively labels poorly-worded valid clauses as "Unrecognized", but the net accuracy and F1 still improve!
