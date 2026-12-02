import json
import re

def main():
    # Read report.txt to get the categories and counts
    with open("report.txt", "r") as f:
        content = f.read()
        
    gt_section = re.search(r"=== 3. Class Distribution \(Ground Truth\) ===(.*?)=== 3. Class Distribution \(Predicted\) ===", content, re.DOTALL).group(1)
    pred_section = re.search(r"=== 3. Class Distribution \(Predicted\) ===(.*?)=== 4. Top 50 Prediction/Ground-Truth pairs ===", content, re.DOTALL).group(1)
    
    gt_counts = {}
    for line in gt_section.strip().split('\n'):
        if ':' in line:
            parts = line.split(':')
            cat = ':'.join(parts[:-1]).strip()
            count = int(parts[-1].strip())
            gt_counts[cat] = count
            
    pred_counts = {}
    for line in pred_section.strip().split('\n'):
        if ':' in line:
            parts = line.split(':')
            cat = ':'.join(parts[:-1]).strip()
            count = int(parts[-1].strip())
            pred_counts[cat] = count
            
    gt_set = set(gt_counts.keys())
    pred_set = set(pred_counts.keys())
    
    supported = gt_set.intersection(pred_set)
    unsupported = gt_set - pred_set
    pred_only = pred_set - gt_set
    
    supported_clauses = sum(gt_counts[c] for c in supported)
    unsupported_clauses = sum(gt_counts[c] for c in unsupported)
    total_clauses = supported_clauses + unsupported_clauses
    coverage = (supported_clauses / total_clauses) * 100 if total_clauses > 0 else 0
    
    report = f"""# Taxonomy Diagnostic Report

## 1. Exact Overlap Analysis
- Total Ground Truth Categories: {len(gt_set)}
- Total Predicted Categories: {len(pred_set)}
- Number of Overlapping (Supported) Categories: {len(supported)}

## 2. Category Breakdown

### Supported Categories (Present in both, {len(supported)})
"""
    for c in sorted(supported):
        report += f"- {c}\n"
        
    report += f"\n### Unsupported Categories (Ground Truth Only, {len(unsupported)})\n"
    for c in sorted(unsupported):
        report += f"- {c}\n"
        
    report += f"\n### Prediction-Only Categories ({len(pred_only)})\n"
    for c in sorted(pred_only):
        report += f"- {c}\n"
        
    report += f"""
## 3. Clause Coverage Statistics
- **Total Ground-Truth Clauses**: {total_clauses}
- **Number of Clauses in Supported Categories**: {supported_clauses}
- **Number of Clauses in Unsupported Categories**: {unsupported_clauses}
- **Percentage Coverage by Supported Categories**: {coverage:.1f}%

## 4. Recommendation for Evaluation Strategy

Given that the supported categories cover {coverage:.1f}% of the test set clauses (and the remaining {100-coverage:.1f}% of clauses belong to categories that the classifier cannot predict by design), here is an analysis of the two options:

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
4. Report the {100-coverage:.1f}% of unsupported clauses as a separate "Out-of-Scope rate" metric. This clarifies that the low overall accuracy is due to scope mismatch, not classification incompetence.
"""
    with open("taxonomy_diagnostic_report.md", "w") as f:
        f.write(report)

if __name__ == "__main__":
    main()
