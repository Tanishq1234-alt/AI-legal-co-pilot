# Oracle Family Retrieval Experiment

## Research Question
If category identification were perfect, how accurately could the LLM select the correct organizational playbook position within that category family? This experiment estimates the true reasoning ceiling independent of retrieval quality.

## Experimental Condition
- **Total Clauses:** 200
- **Method:** For each clause, the exact Ground Truth Playbook Family was identified. The LLM was provided with *all* playbook positions (standard, fallback, and red flags) belonging ONLY to that family, eliminating cross-family context distraction.

## Results

| Metric | Accuracy |
|---|---|
| **Exact Playbook Accuracy** | 56.0% (112/200) |
| **Playbook Family Accuracy** | 99.0% (198/200) |
| **Risk Severity Accuracy** | 71.0% (142/200) |

## Conclusion
This score represents the absolute ceiling of the LLM's reasoning capability for playbook selection when perfectly grounded in the correct organizational context without external distractors.
