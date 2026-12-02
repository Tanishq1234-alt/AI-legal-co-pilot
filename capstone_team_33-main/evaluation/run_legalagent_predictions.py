"""
run_legalagent_predictions.py — Run the full LegalAgent pipeline on 30 stratified clauses.

This script:
  1. Loads all test metadata and groups clauses by playbook category.
  2. Performs stratified sampling (30 clauses across 8 categories, diverse risks).
  3. Extracts raw clause text from segmented contracts (NOT analysis_summary).
  4. Runs the LegalAgent.ask() pipeline on each clause.
  5. Parses the structured response for:
       - Predicted Category (Clause Type)
       - Predicted Risk (Severity)
       - Predicted Playbook ID (Violation or Position ID)
       - Predicted Playbook Title
       - Predicted Playbook Guidance (replacement text)
       - Generated Explanation (full agent response)
  6. Saves all results as a JSON file for review before generating Excel workbooks.

Requirements:
  - GROQ_API_KEY environment variable set
  - Neo4j running at neo4j://127.0.0.1:7687
  - ChromaDB populated at data/chroma_db/
"""

import os
import sys
import re
import json
import time
import random
from collections import defaultdict, Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from evaluation.eval_utils import (
    load_all_test_metadata,
    load_contract_text,
    segment_contract_text,
    align_segments_to_clauses,
    normalize_clause_type,
    normalize_risk_level,
    correct_match_id,
    TYPE_MAPPER,
    PLAYBOOK_PATH,
)

# ─────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────

SEED = 42
OUTPUT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "evaluation", "results",
)

# Stratified distribution (total = 30)
CATEGORY_QUOTAS = {
    "Definition of Confidential Information": 4,
    "Exclusions from Confidentiality (Carve-Outs)": 4,
    "Term of Confidentiality (Duration)": 4,
    "Permitted Use (Purpose)": 4,
    "Governing Law & Jurisdiction": 4,
    "Handling of Affiliates": 3,
    "Return or Destruction of Information": 3,
    "Policy: Unrecognized Clauses": 4,
}

# Risk levels we want diversity across
RISK_LEVELS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

# Map raw clause_type → normalised category
CATEGORY_MAP = {
    "confidentiality": "Definition of Confidential Information",
    "exclusions": "Exclusions from Confidentiality (Carve-Outs)",
    "duration": "Term of Confidentiality (Duration)",
    "use": "Permitted Use (Purpose)",
    "governing_law": "Governing Law & Jurisdiction",
    "affiliates": "Handling of Affiliates",
    "return_destruction": "Return or Destruction of Information",
    "default_handler": "Policy: Unrecognized Clauses",
    "boilerplate": "Policy: Unrecognized Clauses",
}


# ─────────────────────────────────────────────────────────────
# PLAYBOOK LOADER
# ─────────────────────────────────────────────────────────────

def load_playbook_lookup() -> dict:
    """Build lookup from playbook_id → {title, guidance, type}."""
    with open(PLAYBOOK_PATH, "r") as f:
        playbook = json.load(f)

    lookup = {}
    for clause in playbook.get("clauses", []):
        clause_name = clause.get("clause_name", "")

        std = clause.get("standard_position", {})
        if std.get("id") and std["id"] != "N/A":
            lookup[std["id"]] = {
                "title": clause_name,
                "guidance": std.get("text", ""),
                "type": "Standard Position",
            }

        fb = clause.get("fallback_position", {})
        if fb.get("id") and fb["id"] != "N/A":
            lookup[fb["id"]] = {
                "title": clause_name,
                "guidance": fb.get("text", ""),
                "type": "Fallback Position",
            }

        for rf in clause.get("red_flags", []):
            rf_id = rf.get("id", "")
            if rf_id:
                lookup[rf_id] = {
                    "title": f"{clause_name} — {rf.get('name', '')}",
                    "guidance": rf.get("explanation_for_user", rf.get("description", "")),
                    "type": f"Red Flag ({rf.get('severity', 'unknown').upper()})",
                }

    return lookup


# ─────────────────────────────────────────────────────────────
# CLAUSE COLLECTION WITH RAW TEXT EXTRACTION
# ─────────────────────────────────────────────────────────────

def get_normalised_category(clause_type_raw: str) -> str:
    lower = clause_type_raw.strip().lower()
    if lower in CATEGORY_MAP:
        return CATEGORY_MAP[lower]
    mapped = TYPE_MAPPER.get(lower)
    if mapped and mapped in CATEGORY_QUOTAS:
        return mapped
    return "Policy: Unrecognized Clauses"


def collect_clauses_with_raw_text() -> list:
    """
    Load all clauses from test metadata, segment the raw contract text,
    and align each clause to its best-matching text segment.
    
    Returns a flat list of clause dicts with raw_clause_text populated.
    """
    test_data = load_all_test_metadata()
    all_clauses = []
    clause_counter = 0

    print(f"   Processing {len(test_data)} contracts...")

    for contract_id, metadata in test_data:
        clause_mapping = metadata.get("clause_mapping", [])
        if not clause_mapping:
            continue

        # Load and segment raw contract text
        raw_text = load_contract_text(contract_id)
        segments = segment_contract_text(raw_text)

        if not segments:
            continue

        # Align segments to clauses using embeddings
        alignments = align_segments_to_clauses(segments, clause_mapping)

        for idx, (clause, alignment) in enumerate(zip(clause_mapping, alignments)):
            clause_counter += 1
            raw_type = clause.get("clause_type", "unknown")
            norm_cat = get_normalised_category(raw_type)

            playbook_id = correct_match_id(clause.get("playbook_match_id", ""))
            risk_raw = clause.get("risk_level", "low")
            risk_norm = normalize_risk_level(risk_raw)

            # Use the aligned raw segment text (not analysis_summary)
            raw_clause_text = alignment.get("matched_segment") or ""
            similarity = alignment.get("similarity_score", 0.0)

            # Filter out non-substantive clauses
            word_count = len(raw_clause_text.split())
            lower_text = raw_clause_text.lower().strip()
            
            is_header = any(lower_text.startswith(p) for p in ["ex-", "exhibit", "teaming", "amendment to"])
            
            # If it's a header or very short fragment, skip it
            if is_header or word_count < 35:
                continue
                
            # If it's between 35 and 50 words, we keep it only if it doesn't look like a title
            if word_count < 50 and (lower_text.isupper() or "agreement" in lower_text[:20] and not "." in lower_text):
                continue

            all_clauses.append({
                "clause_id": f"C{clause_counter:04d}",
                "contract_id": contract_id,
                "clause_idx": idx,
                "raw_clause_type": raw_type,
                "normalised_category": norm_cat,
                "gt_playbook_match_id": playbook_id,
                "gt_risk_level": risk_norm,
                "gt_analysis_summary": clause.get("analysis_summary", ""),
                "raw_clause_text": raw_clause_text,
                "alignment_similarity": similarity,
                "aligned": alignment.get("matched", False),
            })

    return all_clauses


# ─────────────────────────────────────────────────────────────
# STRATIFIED SAMPLING WITH RISK DIVERSITY
# ─────────────────────────────────────────────────────────────

def stratified_sample(all_clauses: list, quotas: dict, seed: int) -> list:
    """
    Select 30 clauses with stratified sampling over categories.
    Within each category, prefer diversity of risk levels and
    only include clauses that have a non-empty raw text alignment.
    """
    rng = random.Random(seed)

    # Group clauses by category — only those with raw text
    buckets = defaultdict(list)
    for c in all_clauses:
        if c["aligned"] and c["raw_clause_text"]:
            buckets[c["normalised_category"]].append(c)

    selected = []
    for category, n_needed in quotas.items():
        pool = buckets.get(category, [])
        if not pool:
            print(f"   ⚠️  No aligned clauses for '{category}'")
            continue

        if len(pool) <= n_needed:
            selected.extend(pool)
            continue

        # Try to diversify by risk level within each category
        by_risk = defaultdict(list)
        for c in pool:
            by_risk[c["gt_risk_level"]].append(c)

        diversified = []
        risk_keys = list(by_risk.keys())
        rng.shuffle(risk_keys)

        # Round-robin across risk levels
        while len(diversified) < n_needed:
            added_any = False
            for risk in risk_keys:
                if len(diversified) >= n_needed:
                    break
                if by_risk[risk]:
                    chosen = rng.choice(by_risk[risk])
                    by_risk[risk].remove(chosen)
                    diversified.append(chosen)
                    added_any = True
            if not added_any:
                break

        # If we still need more, fill from the full pool
        if len(diversified) < n_needed:
            remaining = [c for c in pool if c not in diversified]
            needed = n_needed - len(diversified)
            diversified.extend(rng.sample(remaining, min(needed, len(remaining))))

        selected.extend(diversified)

    # Shuffle final selection for presentation order
    rng.shuffle(selected)
    return selected


# ─────────────────────────────────────────────────────────────
# LLM RESPONSE PARSER
# ─────────────────────────────────────────────────────────────

def parse_agent_response(response: str) -> dict:
    """
    Parse the structured LegalAgent response into components.
    
    Extracts:
      - clause_type: from '• Clause Type : <type>'
      - violation_id: from '• Violation : <ID> — <description>' 
      - severity: from '• Severity : <level>'
      - position_id: from '• Position ID : <ID>'
      - position_type: from '• Position Type : <type>'
      - replacement_text: from '• Replace with : "<text>"'
      - status: from '• Status : <status>' (for fallback/compliant assessments)
    """
    result = {
        "predicted_clause_type": "",
        "predicted_risk": "",
        "predicted_playbook_id": "",
        "predicted_playbook_title": "",
        "predicted_guidance": "",
        "full_explanation": response or "",
    }

    if not response:
        return result

    # Extract Clause Type
    ct_match = re.search(r"Clause Type\s*:\s*(.+?)(?:\n|$)", response)
    if ct_match:
        result["predicted_clause_type"] = ct_match.group(1).strip()

    # Extract Severity
    sev_match = re.search(r"Severity\s*:\s*(CRITICAL|HIGH|MEDIUM|LOW|OUT OF SCOPE)", response, re.IGNORECASE)
    if sev_match:
        result["predicted_risk"] = sev_match.group(1).strip().upper()

    # Extract Violation ID  (e.g., "TERM_RF_03 — No Trade Secret Carve-Out")
    viol_match = re.search(r"Violation\s*:\s*([A-Z0-9_]+)\s*(?:—|[-–])\s*(.+?)(?:\n|$)", response, re.IGNORECASE)
    if viol_match:
        result["predicted_playbook_id"] = viol_match.group(1).strip()
        result["predicted_playbook_title"] = viol_match.group(2).strip()
    else:
        # Try simpler Violation match
        viol_match2 = re.search(r"Violation\s*:\s*([A-Z0-9_]+)", response, re.IGNORECASE)
        if viol_match2:
            result["predicted_playbook_id"] = viol_match2.group(1).strip()

    # If no violation, check for Position ID (compliant/fallback cases)
    if not result["predicted_playbook_id"]:
        pos_match = re.search(r"Position ID\s*:\s*([A-Z0-9_]+)", response, re.IGNORECASE)
        if pos_match:
            result["predicted_playbook_id"] = pos_match.group(1).strip()

    # If still no ID, check for Status line (fallback assessment)
    if not result["predicted_playbook_id"]:
        status_match = re.search(
            r"Status\s*:\s*(?:ACCEPTABLE|COMPLIANT)\s*(?:—|[-–])\s*(?:matches\s+)?(?:fallback|standard)\s+position\s+([A-Z0-9_]+)",
            response, re.IGNORECASE
        )
        if status_match:
            result["predicted_playbook_id"] = status_match.group(1).strip()
            if not result["predicted_risk"]:
                result["predicted_risk"] = "LOW"

    # Extract Replace with (guidance/replacement text)
    replace_match = re.search(r"Replace with\s*:\s*\"(.+?)\"", response, re.DOTALL)
    if replace_match:
        result["predicted_guidance"] = replace_match.group(1).strip()

    # Extract Position Type
    pt_match = re.search(r"Position Type\s*:\s*(.+?)(?:\n|$)", response)
    if pt_match:
        ptype = pt_match.group(1).strip()
        if not result["predicted_playbook_title"]:
            result["predicted_playbook_title"] = ptype

    # If no severity was found but we have an assessment
    if not result["predicted_risk"]:
        if "COMPLIANT" in response.upper():
            result["predicted_risk"] = "LOW"
        elif "ACCEPTABLE" in response.upper():
            result["predicted_risk"] = "LOW"
        elif "OUT OF SCOPE" in response.upper():
            result["predicted_risk"] = "HIGH"

    return result


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────

def main():
    print("=" * 65)
    print("  LegalAgent Prediction Pipeline for Evaluation Workbooks")
    print("=" * 65)

    # 1. Load playbook
    print("\n📚 Loading playbook definitions...")
    playbook_lookup = load_playbook_lookup()
    print(f"   Loaded {len(playbook_lookup)} playbook entries")

    # 2. Collect all clauses with raw text extraction
    print("\n📄 Collecting clauses with raw text extraction...")
    print("   (This involves embedding-based alignment — may take ~1 minute)")
    all_clauses = collect_clauses_with_raw_text()
    aligned = sum(1 for c in all_clauses if c["aligned"])
    print(f"   Total clauses: {len(all_clauses)}")
    print(f"   Aligned (with raw text): {aligned}")

    # Category distribution
    dist = Counter(c["normalised_category"] for c in all_clauses if c["aligned"])
    print("\n   Category distribution (aligned only):")
    for cat, count in sorted(dist.items(), key=lambda x: -x[1]):
        print(f"     {cat}: {count}")

    # Risk distribution
    risk_dist = Counter(c["gt_risk_level"] for c in all_clauses if c["aligned"])
    print("\n   Risk distribution (aligned only):")
    for risk in RISK_LEVELS:
        print(f"     {risk}: {risk_dist.get(risk, 0)}")

    # 3. Stratified sampling
    print(f"\n🎲 Performing stratified sampling (seed={SEED})...")
    selected = stratified_sample(all_clauses, CATEGORY_QUOTAS, SEED)
    print(f"   Selected {len(selected)} clauses")

    sampled_cat = Counter(c["normalised_category"] for c in selected)
    sampled_risk = Counter(c["gt_risk_level"] for c in selected)
    print("\n   Sampled by category:")
    for cat, target in CATEGORY_QUOTAS.items():
        print(f"     {cat}: {sampled_cat.get(cat, 0)} (target: {target})")
    print(f"\n   Sampled by risk level:")
    for risk in RISK_LEVELS:
        print(f"     {risk}: {sampled_risk.get(risk, 0)}")

    # 4. Show 3 sample raw texts before running LegalAgent
    print("\n" + "=" * 65)
    print("  SAMPLE RAW CLAUSE TEXTS (before running LegalAgent)")
    print("=" * 65)
    for i, clause in enumerate(selected[:3]):
        print(f"\n--- Sample {i+1} ---")
        print(f"  Clause ID:     {clause['clause_id']}")
        print(f"  Contract:      {clause['contract_id']}")
        print(f"  GT Category:   {clause['normalised_category']}")
        print(f"  GT Risk:       {clause['gt_risk_level']}")
        print(f"  GT Playbook:   {clause['gt_playbook_match_id']}")
        print(f"  Alignment:     {clause['alignment_similarity']:.3f}")
        text_preview = clause["raw_clause_text"][:300]
        if len(clause["raw_clause_text"]) > 300:
            text_preview += "..."
        print(f"  Raw Text:      {text_preview}")

    # 5. Initialize LegalAgent and run predictions
    print("\n" + "=" * 65)
    print("  RUNNING LEGALAGENT PIPELINE ON 30 CLAUSES")
    print("=" * 65)

    # Check if API key is set
    if not os.environ.get("GROQ_API_KEY"):
        print("\n⚠️  GROQ_API_KEY not set!")
        print("   Set it with: export GROQ_API_KEY='your_key_here'")
        print("   Saving sampled clauses without predictions for now...")
        _save_results_without_predictions(selected, playbook_lookup)
        return

    from src.legalagent import LegalAgent

    print("\n🤖 Initializing LegalAgent...")
    try:
        agent = LegalAgent()
    except Exception as e:
        print(f"\n❌ Failed to initialize agent: {e}")
        print("   Saving sampled clauses without predictions for now...")
        _save_results_without_predictions(selected, playbook_lookup)
        return

    results = []
    total = len(selected)

    for i, clause in enumerate(selected):
        print(f"\n{'─'*50}")
        print(f"  [{i+1}/{total}] Processing {clause['clause_id']}...")
        print(f"  Category: {clause['normalised_category']}")
        print(f"  Risk (GT): {clause['gt_risk_level']}")

        question = (
            f"Is this clause compliant with the playbook? "
            f"Analyze this clause: {clause['raw_clause_text']}"
        )

        # Suppress agent's verbose prints
        original_stdout = sys.stdout
        try:
            sys.stdout = open(os.devnull, 'w')
            response = agent.ask(question)
        except Exception as e:
            response = f"ERROR: {str(e)}"
        finally:
            sys.stdout.close()
            sys.stdout = original_stdout

        # Parse the structured response
        parsed = parse_agent_response(response)

        # Enrich the playbook title from lookup if we got an ID
        pred_id = parsed["predicted_playbook_id"]
        if pred_id and pred_id in playbook_lookup:
            pb_info = playbook_lookup[pred_id]
            if not parsed["predicted_playbook_title"]:
                parsed["predicted_playbook_title"] = pb_info["title"]
            if not parsed["predicted_guidance"]:
                parsed["predicted_guidance"] = pb_info["guidance"]

        result = {
            # Identification
            "clause_id": clause["clause_id"],
            "contract_id": clause["contract_id"],
            "clause_idx": clause["clause_idx"],
            # Raw text
            "raw_clause_text": clause["raw_clause_text"],
            "alignment_similarity": clause["alignment_similarity"],
            # Ground truth
            "gt_category": clause["normalised_category"],
            "gt_risk": clause["gt_risk_level"],
            "gt_playbook_id": clause["gt_playbook_match_id"],
            "gt_analysis_summary": clause["gt_analysis_summary"],
            # AI Predictions
            "ai_category": parsed["predicted_clause_type"],
            "ai_risk": parsed["predicted_risk"],
            "ai_playbook_id": parsed["predicted_playbook_id"],
            "ai_playbook_title": parsed["predicted_playbook_title"],
            "ai_guidance": parsed["predicted_guidance"],
            "ai_explanation": parsed["full_explanation"],
        }

        results.append(result)

        # Brief progress summary
        print(f"  AI Category:  {parsed['predicted_clause_type']}")
        print(f"  AI Risk:      {parsed['predicted_risk']}")
        print(f"  AI Playbook:  {parsed['predicted_playbook_id']}")

        # Rate limiting: small delay between calls
        if i < total - 1:
            time.sleep(1)

    agent.close()

    # 6. Save results
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "legalagent_predictions_30.json")
    with open(output_path, "w") as f:
        json.dump({
            "seed": SEED,
            "total_clauses": len(results),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "category_distribution": dict(Counter(r["gt_category"] for r in results)),
            "risk_distribution": dict(Counter(r["gt_risk"] for r in results)),
            "clauses": results,
        }, f, indent=2)

    print(f"\n\n{'='*65}")
    print(f"  ✅ DONE! Predictions saved to:")
    print(f"     {output_path}")
    print(f"{'='*65}")

    # 7. Show 3 sample rows with predictions
    print("\n" + "=" * 65)
    print("  3 SAMPLE ROWS (with LegalAgent predictions)")
    print("=" * 65)

    for i, r in enumerate(results[:3]):
        print(f"\n{'━'*65}")
        print(f"  SAMPLE ROW {i+1}: {r['clause_id']}")
        print(f"{'━'*65}")
        print(f"  Contract ID:        {r['contract_id']}")
        text_preview = r['raw_clause_text'][:200]
        if len(r['raw_clause_text']) > 200:
            text_preview += "..."
        print(f"  Raw Clause Text:    {text_preview}")
        print()
        print(f"  ┌─ GROUND TRUTH ─────────────────────────────")
        print(f"  │  Category:       {r['gt_category']}")
        print(f"  │  Risk:           {r['gt_risk']}")
        print(f"  │  Playbook:       {r['gt_playbook_id']}")
        print()
        print(f"  ┌─ AI PREDICTIONS (LegalAgent) ──────────────")
        print(f"  │  Category:       {r['ai_category']}")
        print(f"  │  Risk:           {r['ai_risk']}")
        print(f"  │  Playbook ID:    {r['ai_playbook_id']}")
        print(f"  │  Playbook Title: {r['ai_playbook_title']}")
        guidance_preview = r['ai_guidance'][:150]
        if len(r['ai_guidance']) > 150:
            guidance_preview += "..."
        print(f"  │  Guidance:       {guidance_preview}")
        explanation_preview = r['ai_explanation'][:200]
        if len(r['ai_explanation']) > 200:
            explanation_preview += "..."
        print(f"  │  Explanation:    {explanation_preview}")


def _save_results_without_predictions(selected, playbook_lookup):
    """Save clause sample without running the agent (for structural review)."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "legalagent_predictions_30.json")

    results = []
    for clause in selected:
        results.append({
            "clause_id": clause["clause_id"],
            "contract_id": clause["contract_id"],
            "clause_idx": clause["clause_idx"],
            "raw_clause_text": clause["raw_clause_text"],
            "alignment_similarity": clause["alignment_similarity"],
            "gt_category": clause["normalised_category"],
            "gt_risk": clause["gt_risk_level"],
            "gt_playbook_id": clause["gt_playbook_match_id"],
            "gt_analysis_summary": clause["gt_analysis_summary"],
            "ai_category": "PENDING — run with GROQ_API_KEY",
            "ai_risk": "PENDING",
            "ai_playbook_id": "PENDING",
            "ai_playbook_title": "PENDING",
            "ai_guidance": "PENDING",
            "ai_explanation": "PENDING — LegalAgent not run",
        })

    with open(output_path, "w") as f:
        json.dump({
            "seed": SEED,
            "total_clauses": len(results),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "status": "PREDICTIONS PENDING — GROQ_API_KEY not set or agent init failed",
            "category_distribution": dict(Counter(r["gt_category"] for r in results)),
            "risk_distribution": dict(Counter(r["gt_risk"] for r in results)),
            "clauses": results,
        }, f, indent=2)

    print(f"\n💾 Saved clause sample (without predictions): {output_path}")
    print("   Re-run with GROQ_API_KEY set to generate AI predictions.")

    # Show 3 sample rows
    print("\n" + "=" * 65)
    print("  3 SAMPLE ROWS (ground truth only — predictions pending)")
    print("=" * 65)
    for i, r in enumerate(results[:3]):
        print(f"\n--- Sample Row {i+1}: {r['clause_id']} ---")
        print(f"  Contract:    {r['contract_id']}")
        text_preview = r['raw_clause_text'][:250]
        if len(r['raw_clause_text']) > 250:
            text_preview += "..."
        print(f"  Clause Text: {text_preview}")
        print(f"  GT Category: {r['gt_category']}")
        print(f"  GT Risk:     {r['gt_risk']}")
        print(f"  GT Playbook: {r['gt_playbook_id']}")
        print(f"  AI Status:   {r['ai_category']}")


if __name__ == "__main__":
    main()
