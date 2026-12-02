# Ablation Study Results

This report compares the three variations of the classifier: Keyword-only, ChromaDB-only, and the current Hybrid approach. 

## 1. Top-Line Metrics

| Metric | Keyword-Only | ChromaDB-Only | Hybrid (Current) |
|--------|--------------|---------------|------------------|
| **Accuracy** | 28.46% | 38.12% | 38.12% |
| **Macro F1** | 0.2079 | 0.1661 | 0.1661 |
| **Precision** | 0.2298 | 0.1910 | 0.1910 |
| **Recall** | 0.2398 | 0.1819 | 0.1819 |

> [!WARNING]
> **Major Code Logic Bug Detected:** The Hybrid and ChromaDB-Only results are **exactly identical**. 
> Upon inspecting `classify_segment_combined` in `eval_clause_classification.py`, the code says:
> ```python
> if keyword_result == retrieval_result:
>     return keyword_result
> return retrieval_result
> ```
> This logic ALWAYS returns the `retrieval_result` (ChromaDB), completely ignoring the keyword path whenever there is a disagreement. The "hybrid" classifier is currently just a pure ChromaDB classifier!

## 2. Per-Class F1 Scores

| Category | Keyword F1 | ChromaDB/Hybrid F1 |
|----------|------------|--------------------|
| Definition of Confidential Information | 0.1778 | **0.4873** |
| Exclusions from Confidentiality (Carve-Outs) | 0.1284 | **0.3459** |
| Governing Law & Jurisdiction | 0.6065 | **0.7703** |
| Handling of Affiliates | 0.1053 | **0.2716** |
| Non-Competition | 0.0000 | **0.5000** |
| Non-Solicitation | 0.0000 | **0.5763** |
| Permitted Use (Purpose) | 0.0583 | **0.1136** |
| Return or Destruction of Information | 0.6179 | **0.7342** |
| Standard Boilerplate | 0.0000 | **0.0741** |
| Term of Confidentiality (Duration) | 0.3209 | **0.5938** |
| Policy: Unrecognized Clauses | **0.2719** | 0.0187 |

**Observation:** ChromaDB massively outperforms Keyword rules on almost every single actual NDA clause. Keyword rules completely fail (F1=0.0) on categories like Non-Compete, Non-Solicitation, and Boilerplate because it lacks heuristic triggers for them. 

However, Keyword rules perform better on `Policy: Unrecognized Clauses` because if no keyword triggers, it correctly defaults to "Unrecognized". ChromaDB struggles here because it tries to map everything to the closest neighbor in the vector space, even if the clause is genuinely out of scope (hence the low 0.0187 F1).

## 3. Top 5 Misclassifications (True -> Predicted)

### Keyword-Only
1. `Policy: Unrecognized Clauses` -> `Term of Confidentiality (Duration)` (57)
2. `Definition of Confidential Information` -> `Term of Confidentiality (Duration)` (46)
3. `Policy: Unrecognized Clauses` -> `Definition of Confidential Information` (38)
4. `Permitted Use (Purpose)` -> `Definition of Confidential Information` (30)
5. `Return or Destruction of Information` -> `Term of Confidentiality (Duration)` (29)

### ChromaDB / Hybrid
1. `Permitted Use (Purpose)` -> `Definition of Confidential Information` (39)
2. `Policy: Unrecognized Clauses` -> `Injunctive Relief` (39)
3. `Policy: Unrecognized Clauses` -> `Compelled Disclosure` (38)
4. `Policy: Unrecognized Clauses` -> `Definition of Confidential Information` (30)
5. `Handling of Affiliates` -> `Definition of Confidential Information` (22)

**Observation:**
For ChromaDB, the biggest issues are:
1. `Permitted Use` getting sucked into the `Definition of Confidential Information` semantic space.
2. `Policy: Unrecognized Clauses` (out of scope clauses) getting forced into specific categories like `Injunctive Relief` or `Compelled Disclosure` because ChromaDB doesn't natively have an "Unknown" fallback—it always returns the closest neighbor.
