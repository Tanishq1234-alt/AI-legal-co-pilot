# ChromaDB Distance & Hybrid Investigation

## 1. Hybrid Classifier Logic Validation
The investigation confirmed the bug in the `classify_segment_combined` logic. Out of 782 evaluated clauses:
* **Keyword & Chroma Agree:** 227 (29.0%)
* **Keyword & Chroma Disagree:** 555 (71.0%)

When the two methods disagree (71% of the time), the current logic **always discards the Keyword prediction** and returns the Chroma prediction. This perfectly explains why the Hybrid and ChromaDB-Only metrics were entirely identical.

## 2. ChromaDB Distance Distributions
To determine if we can use a distance threshold to filter out "Policy: Unrecognized Clauses", we analyzed the top-1 retrieval distance distributions across the dataset.

| Metric | Correct Predictions | Incorrect Predictions | Unrecognized Clauses (Ground Truth) |
|--------|---------------------|-----------------------|-------------------------------------|
| **Mean** | 0.3917 | 0.4003 | 0.4063 |
| **Median** | 0.3887 | 0.3939 | 0.4005 |
| **Min** | 0.2384 | 0.2130 | 0.2130 |
| **Max** | 0.5768 | 0.6132 | 0.6132 |
| **10th Percentile** | 0.3246 | 0.3248 | 0.3248 |
| **90th Percentile** | 0.4592 | 0.4771 | 0.4892 |

> [!WARNING]
> **Conclusion:** ChromaDB distances **cannot** be used as a reliable threshold for out-of-scope detection.
> 
> The distributions are nearly identical. A correctly predicted in-scope clause can have a distance as bad as **0.57**, while an out-of-scope "Unrecognized" clause can pull a neighbor with a distance as good as **0.21**. Because semantic embeddings map everything into a dense vector space, even completely irrelevant clauses are finding close semantic matches to the training data.

Distance thresholding will not work here without accidentally filtering out a huge percentage of valid predictions.
