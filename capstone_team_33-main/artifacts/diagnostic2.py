import sys, os, json
from collections import Counter
sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import load_all_test_metadata, segment_contract_text, align_segments_to_clauses, detect_relevant_categories, normalize_risk_level, load_contract_text, connect_chromadb

_, legal_clauses, _ = connect_chromadb()
test_data = load_all_test_metadata()

y_true = []
y_pred_original = []
y_pred_modified = []

total_converted = 0
unrec_agent = 0

for contract_id, metadata in test_data:
    clause_mapping = metadata.get("clause_mapping", [])
    if not clause_mapping: continue
    raw_text = load_contract_text(contract_id)
    segments = segment_contract_text(raw_text)
    if not segments: continue
    alignments = align_segments_to_clauses(segments, clause_mapping)
    for alignment in alignments:
        gt_risk = normalize_risk_level(clause_mapping[alignment["clause_idx"]].get("risk_level", "low"))
        if not alignment["matched"] or not alignment["matched_segment"]:
            y_true.append(gt_risk)
            y_pred_original.append("LOW")
            y_pred_modified.append("LOW")
            continue
            
        seg_text = alignment["matched_segment"]
        cats = detect_relevant_categories(seg_text)
        
        chroma_risk_raw = "LOW"
        try:
            c_res = legal_clauses.query(query_texts=[seg_text], n_results=5, include=["metadatas"])
            if c_res["metadatas"] and c_res["metadatas"][0]:
                risk_levels = [m.get("risk_level", "low") for m in c_res["metadatas"][0]]
                weighted = {}
                order = {"LOW": 0, "MEDIUM": 1, "HIGH": 2, "CRITICAL": 3}
                for level, count in Counter(risk_levels).items():
                    weight = order.get(level.upper(), 0) + 1
                    weighted[level.upper()] = count * weight
                if weighted: chroma_risk_raw = max(weighted, key=weighted.get)
        except: pass

        pred_risk_raw = chroma_risk_raw
        
        # Simulated Agent response
        if cats and "Policy: Unrecognized Clauses" in cats:
            pred_risk_raw = "OUT OF SCOPE"
            unrec_agent += 1
            
        y_true.append(gt_risk)
        
        if pred_risk_raw == "OUT OF SCOPE":
            total_converted += 1
            y_pred_original.append("LOW")
            y_pred_modified.append("OUT OF SCOPE")
        else:
            y_pred_original.append(pred_risk_raw)
            y_pred_modified.append(pred_risk_raw)

print(f"2. Simulated Agent Responses with OUT OF SCOPE / UNRECOGNIZED: {unrec_agent}")
print(f"3. Predictions converted from OUT OF SCOPE -> LOW: {total_converted}")

RISK_LABELS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

def get_metrics(y_t, y_p):
    from sklearn.metrics import accuracy_score, classification_report
    acc = accuracy_score(y_t, y_p)
    rep = classification_report(y_t, y_p, labels=RISK_LABELS, output_dict=True, zero_division=0)
    
    y_t_bin = ["RISKY" if r in ("HIGH", "CRITICAL") else "SAFE" for r in y_t]
    y_p_bin = ["RISKY" if r in ("HIGH", "CRITICAL") else "SAFE" for r in y_p]
    acc_bin = accuracy_score(y_t_bin, y_p_bin)
    rep_bin = classification_report(y_t_bin, y_p_bin, labels=["SAFE", "RISKY"], output_dict=True, zero_division=0)
    return acc, rep['macro avg']['f1-score'], acc_bin, rep_bin['macro avg']['f1-score']

print("\nA) Current Methodology (OUT OF SCOPE -> LOW)")
a1, a2, a3, a4 = get_metrics(y_true, y_pred_original)
print(f"4-Class Accuracy: {a1:.4f}")
print(f"4-Class F1 (macro): {a2:.4f}")
print(f"Binary Accuracy: {a3:.4f}")
print(f"Binary F1 (macro): {a4:.4f}")

print("\nB) Excluding OUT OF SCOPE clauses entirely")
filtered_t = [t for t, p in zip(y_true, y_pred_modified) if p != "OUT OF SCOPE"]
filtered_p = [p for p in y_pred_modified if p != "OUT OF SCOPE"]
b1, b2, b3, b4 = get_metrics(filtered_t, filtered_p)
print(f"4-Class Accuracy: {b1:.4f}")
print(f"4-Class F1 (macro): {b2:.4f}")
print(f"Binary Accuracy: {b3:.4f}")
print(f"Binary F1 (macro): {b4:.4f}")

print(f"2. Simulated Agent Responses with OUT OF SCOPE / UNRECOGNIZED: {unrec_agent}")
print(f"3. Predictions converted from OUT OF SCOPE -> LOW: {total_converted}")

RISK_LABELS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

def get_metrics(y_t, y_p):
    from sklearn.metrics import accuracy_score, classification_report
    acc = accuracy_score(y_t, y_p)
    rep = classification_report(y_t, y_p, labels=RISK_LABELS, output_dict=True, zero_division=0)
    
    y_t_bin = ["RISKY" if r in ("HIGH", "CRITICAL") else "SAFE" for r in y_t]
    y_p_bin = ["RISKY" if r in ("HIGH", "CRITICAL") else "SAFE" for r in y_p]
    acc_bin = accuracy_score(y_t_bin, y_p_bin)
    rep_bin = classification_report(y_t_bin, y_p_bin, labels=["SAFE", "RISKY"], output_dict=True, zero_division=0)
    return acc, rep['macro avg']['f1-score'], acc_bin, rep_bin['macro avg']['f1-score']

print("\nA) Current Methodology (OUT OF SCOPE -> LOW)")
a1, a2, a3, a4 = get_metrics(y_true, y_pred_original)
print(f"4-Class Accuracy: {a1:.4f}")
print(f"4-Class F1 (macro): {a2:.4f}")
print(f"Binary Accuracy: {a3:.4f}")
print(f"Binary F1 (macro): {a4:.4f}")

print("\nB) Excluding OUT OF SCOPE clauses entirely")
filtered_t = [t for t, p in zip(y_true, y_pred_modified) if p != "OUT OF SCOPE"]
filtered_p = [p for p in y_pred_modified if p != "OUT OF SCOPE"]
b1, b2, b3, b4 = get_metrics(filtered_t, filtered_p)
print(f"4-Class Accuracy: {b1:.4f}")
print(f"4-Class F1 (macro): {b2:.4f}")
print(f"Binary Accuracy: {b3:.4f}")
print(f"Binary F1 (macro): {b4:.4f}")
