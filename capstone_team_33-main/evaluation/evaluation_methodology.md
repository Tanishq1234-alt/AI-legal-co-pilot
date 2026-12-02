# Evaluation Framework Methodology

## Overview
This framework evaluates the deterministic extraction, retrieval, and classification pipeline of the Legal AI Co-Pilot without relying on an LLM-as-a-judge. Instead, it relies on a ground-truth dataset comprising 74 NDA contracts that have been manually reviewed and validated by a practicing advocate.

Groq (LLaMA-3) is strictly excluded from these evaluations to isolate the performance of the core NLP, ChromaDB, and Neo4j architectures.

## Ground Truth Reference
- **Location:** `data/metadata/test/`
- **Validation:** Advocate-reviewed. Gemini-generated initial metadata has been corrected by human review to serve as gold-standard ground truth.
- **Constraints:** The validated metadata is *only* used as evaluation targets (y_true). It is never used to assist the prediction pipeline.

## Evaluation Modules

### Module 1a: Clause Alignment
**Purpose:** Ensure raw text segments align correctly with ground truth clauses.
- **Predictions:** Regex segmentation + SentenceTransformer cosine similarity.
- **Metrics:** Alignment Coverage (%), Average Similarity Score, Unmatched Clause Rate.

### Module 1: Clause Classification
**Purpose:** Evaluate accuracy of categorizing raw contract text into playbook clause categories.
- **Predictions:** Keyword heuristics + ChromaDB semantic fallback.
- **Metrics:** Accuracy, Precision, Recall, F1 Score (Macro).

### Module 2: Retrieval Evaluation
**Purpose:** Evaluate ChromaDB's ability to fetch relevant clauses for real-world legal queries.
- **Dataset:** 30 predefined legal queries (`evaluation/ground_truth/retrieval_queries.json`).
- **Metrics:** Recall@5, Recall@10, Precision@5, MRR, nDCG.

### Module 3: Knowledge Graph Evaluation
**Purpose:** Evaluate Neo4j graph structural integrity and completeness.
- **Dataset:** Graph populated strictly from the training set (`data/metadata/train/`).
- **Metrics:** Node/edge accuracy, orphan rates, category coverage, test data contamination checks.

### Module 4: Risk Detection
**Purpose:** Evaluate severity assignment (LOW/MEDIUM/HIGH/CRITICAL).
- **Predictions:** ChromaDB nearest-neighbor majority vote cross-referenced with Neo4j red-flag severity lookup.
- **Metrics:** 4-class Accuracy/F1, Binary (SAFE vs RISKY) Accuracy/F1.

### Module 5: Playbook Matching
**Purpose:** Evaluate alignment of raw text to specific playbook rules.
- **Predictions:** Semantic matching via ChromaDB against position embeddings, constrained by Neo4j categories.
- **Metrics:** Top-1 Accuracy, Top-3 Accuracy, Red Flag Correctness.

### Module 6: End-to-End System
**Purpose:** Evaluate pipeline latency and success rates.
- **Predictions:** Full pipeline execution (metadata parsing → segmentation → Neo4j/ChromaDB queries) without LLM completion.
- **Metrics:** Processing Success Rate, Component-wise Latencies.

## Execution
Run the master orchestrator to execute all evaluations and generate a consolidated report:
```bash
python scripts/run_all_evaluations.py
```
