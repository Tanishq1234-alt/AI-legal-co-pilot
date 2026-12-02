"""
eval_utils.py — Shared utilities for the Legal AI Co-Pilot Evaluation Framework.

Provides:
    - Data loaders for test metadata, playbook, and contract text
    - Normalisation functions (clause types, risk levels, playbook IDs)
    - Metric computation helpers (classification, retrieval, alignment)
    - Connection factories for Neo4j and ChromaDB (Docker-direct)
    - Text segmentation and clause alignment
    - Result persistence
"""

import os
import re
import json
import math
import logging
from collections import Counter
from datetime import datetime

import numpy as np
from neo4j import GraphDatabase, basic_auth
import chromadb
from chromadb.utils import embedding_functions
from sentence_transformers import SentenceTransformer

# ──────────────────────────────────────────────────────────────
# CONFIGURATION
# ──────────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("eval_utils")

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEST_METADATA_DIR = os.path.join(_BASE_DIR, "data", "metadata", "test")
TRAIN_METADATA_DIR = os.path.join(_BASE_DIR, "data", "metadata", "train")
CORPUS_DIR = os.path.join(_BASE_DIR, "data", "Corpus-TXT")
PLAYBOOK_PATH = os.path.join(_BASE_DIR, "data", "playbook", "playbookv1.3.json")
RESULTS_DIR = os.path.join(_BASE_DIR, "evaluation", "results")
CHROMA_DB_DIR = os.environ.get("CHROMA_DB_DIR", os.path.join(_BASE_DIR, "data", "chroma_db"))

NEO4J_URI = os.environ.get("NEO4J_URI", "neo4j://127.0.0.1:7687")
NEO4J_PASSWORD = os.environ.get("NEO4J_PASSWORD", "09876543210")

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# ──────────────────────────────────────────────────────────────
# NORMALISATION TABLES (mirrored from build_knowledge_graph.py)
# ──────────────────────────────────────────────────────────────

TYPE_MAPPER = {
    "confidentiality":    "Definition of Confidential Information",
    "duration":           "Term of Confidentiality (Duration)",
    "governing_law":      "Governing Law & Jurisdiction",
    "return_destruction": "Return or Destruction of Information",
    "exclusions":         "Exclusions from Confidentiality (Carve-Outs)",
    "use":                "Permitted Use (Purpose)",
    "affiliates":         "Handling of Affiliates",
    "boilerplate":        "Standard Boilerplate",
    "default_handler":    "Policy: Unrecognized Clauses",
}

STRING_NORMALIZER = {
    "non_compete": "Non-Competition", "non-compete": "Non-Competition",
    "Non-Compete": "Non-Competition", "non-competition": "Non-Competition",
    "Non-Competition Agreement": "Non-Competition",
    "non_solicitation": "Non-Solicitation", "Non-Solicitation / Hire": "Non-Solicitation",
    "Non-Solicitation (Employees)": "Non-Solicitation",
    "Non-Solicitation (Customers)": "Non-Solicitation",
    "Standstill and Non-Solicitation": "Non-Solicitation",
    "non-solicitation": "Non-Solicitation",
    "Attorney Fees": "Attorneys' Fees", "Fee Shifting": "Attorneys' Fees",
    "Remedies / Fees": "Attorneys' Fees", "attorneys fees": "Attorneys' Fees",
    "Export Control": "Export Controls", "export_control": "Export Controls",
    "export control": "Export Controls",
    "severance_condition": "Severance", "Severance / Change in Control": "Severance",
    "Severance/Employment Terms": "Severance",
    "at_will_employment": "Employment Terms", "at-will employment": "Employment Terms",
    "tax_compliance": "Tax Compliance", "Tax Compliance Agreement": "Tax Compliance",
    "indemnification": "Indemnification", "Indemnity": "Indemnification",
    "ip_assignment": "IP Assignment", "IP Ownership": "IP Assignment",
    "Intellectual Property Assignment": "IP Assignment",
    "arbitration": "Dispute Resolution", "Arbitration": "Dispute Resolution",
    "dispute_resolution": "Dispute Resolution", "Mediation": "Dispute Resolution",
    "non_disparagement": "Non-Disparagement",
    "Non-Disparagement Agreement": "Non-Disparagement",
    "standstill": "Standstill", "Standstill Agreement": "Standstill",
    "Boilerplate": "Standard Boilerplate", "boilerplate": "Standard Boilerplate",
    "Miscellaneous": "Standard Boilerplate", "miscellaneous": "Standard Boilerplate",
}

# All canonical playbook category names
PLAYBOOK_CATEGORIES = list(TYPE_MAPPER.values())

ID_CORRECTIONS = {
    'NON_SOL_100': 'UNR_RF_01', 'STND_100': 'UNR_RF_01',
    'REMEDY_100': 'UNR_RF_01', 'TERM_SURV_101': 'UNR_RF_01',
    'TERM_SURV_102': 'UNR_RF_01', 'CI_DEF_RF_01': 'CI_RF_01',
    'CI_DEF_102': 'CI_DEF_101', 'CI_MARK_101': 'CI_RF_01',
    'INDEM_100': 'UNR_RF_01', 'DISC_100': 'UNR_RF_01',
    'DISC_REQ_100': 'UNR_RF_01', 'NON_COMP_RE_01': 'UNR_RF_01',
    'NON_COMP_101': 'UNR_RF_01', 'RESID_101': 'EXCL_RF_01',
    'SEC_LAW_100': 'UNR_RF_01', 'INSIDER_101': 'UNR_RF_01',
    'INSIDER_100': 'UNR_RF_01', 'REGFD_100': 'UNR_RF_01',
    'PURP_100': 'USE_100', 'COMM_101': 'UNR_RF_01',
    'CLEAN_702': 'UNR_RF_01', 'REM_100': 'UNR_RF_01',
    'IND_702': 'UNR_RF_01', 'CONTACT_RESTR_101': 'UNR_RF_01',
    'ASSIGN_100': 'UNR_RF_01', 'ARB_100': 'UNR_RF_01',
    'ARB_101': 'UNR_RF_01', 'CNFL_WAV_01': 'UNR_RF_01',
    'NC_01': 'UNR_RF_01', 'COMP_101': 'UNR_RF_01',
    'REV_ENG_101': 'UNR_RF_01', 'REV_ENG_100': 'UNR_RF_01',
    'VOTE_101': 'UNR_RF_01', 'EMP_LIAB_100': 'UNR_RF_01',
    'REL_NDA_101': 'UNR_RF_01', 'FIN_RESTR_101': 'UNR_RF_01',
    'LEGAL_101': 'UNR_RF_01', 'FEE_SHIFT_101': 'UNR_RF_01',
    'FEE_SHIFT_100': 'UNR_RF_01', 'USE_REST_101': 'UNR_RF_01',
    'ITAR_EAR_100': 'UNR_RF_01', 'ITAR_100': 'UNR_RF_01',
    'LIMIT_LIAB_101': 'UNR_RF_01', 'PROXY_STND_100': 'UNR_RF_01',
    'DISPARAGE_100': 'UNR_RF_01', 'EMP_DISC_100': 'UNR_RF_01',
    'SK_REP_100': 'UNR_RF_01', 'CTP_101': 'UNR_RF_01',
    'CIV_100': 'UNR_RF_01', 'PW_MGMT_100': 'UNR_RF_01',
    'CLIENT_NON_SOL_101': 'UNR_RF_01', 'OWN_CHANGE_100': 'UNR_RF_01',
    'TRADE_REST_101': 'UNR_RF_01', 'COMP_DISC_100': 'UNR_RF_01',
    'GOV_RF_00': 'GOV_RF_01', 'DEF_101': 'CI_DEF_101',
    'DEF_102': 'CI_DEF_101', 'CARE_101': 'UNR_RF_01',
    'RET_100': 'RETURN_100', 'RET_101': 'RETURN_101',
    'RET_102': 'RETURN_101', 'IP_100': 'UNR_RF_01',
    'IP_101': 'UNR_RF_01', 'IP_102': 'UNR_RF_01',
    'IP_103': 'UNR_RF_01', 'IP_104': 'UNR_RF_01',
    'IP_201': 'UNR_RF_01', 'IP_202': 'UNR_RF_01',
    'IP_203': 'UNR_RF_01', 'IP_204': 'UNR_RF_01',
    'IP_205': 'UNR_RF_01', 'IP_206': 'UNR_RF_01',
    'IP_207': 'UNR_RF_01', 'REM_101': 'UNR_RF_01',
    'REM_102': 'UNR_RF_01', 'REM_103': 'UNR_RF_01',
    'REM_104': 'UNR_RF_01', 'REM_201': 'UNR_RF_01',
    'REM_205': 'UNR_RF_01', 'USE_102': 'USE_101',
    'USE_103': 'UNR_RF_01', 'USE_104': 'UNR_RF_01',
    'DISP_101': 'UNR_RF_01', 'DISP_102': 'UNR_RF_01',
    'IPR_101': 'UNR_RF_01', 'BOIL_101': 'UNR_RF_01',
    'MISC_101': 'UNR_RF_01', 'MISC_102': 'UNR_RF_01',
    'MISC_103': 'UNR_RF_01', 'MISC_104': 'UNR_RF_01',
    'MISC_105': 'UNR_RF_01', 'MISC_106': 'UNR_RF_01',
    'NON_101': 'UNR_RF_01', 'NON_102': 'UNR_RF_01',
    'NON_103': 'UNR_RF_01', 'NON_104': 'UNR_RF_01',
    'NON_105': 'UNR_RF_01', 'NON_106': 'UNR_RF_01',
    'NON_110': 'UNR_RF_01', 'NON_201': 'UNR_RF_01',
    'REL_101': 'UNR_RF_01', 'REG_101': 'UNR_RF_01',
    'TXN_100': 'UNR_RF_01', 'TXN_101': 'UNR_RF_01',
    'TXN_102': 'UNR_RF_01', 'TXN_103': 'UNR_RF_01',
    'TXN_110': 'UNR_RF_01', 'TXN_201': 'UNR_RF_01',
    'TXN_202': 'UNR_RF_01', 'TXN_204': 'UNR_RF_01',
    'TXN_205': 'UNR_RF_01', 'CONF_101': 'CI_DEF_100',
    'CONF_102': 'CI_DEF_101', 'CONF_103': 'UNR_RF_01',
    'CONF_104': 'UNR_RF_01', 'CONF_105': 'UNR_RF_01',
    'CONF_106': 'UNR_RF_01', 'CONF_107': 'UNR_RF_01',
    'CONF_108': 'UNR_RF_01', 'CONF_109': 'UNR_RF_01',
    'CONF_201': 'UNR_RF_01', 'CONF_202': 'UNR_RF_01',
    'CONF_203': 'UNR_RF_01', 'CONF_205': 'UNR_RF_01',
    'EMP_101': 'UNR_RF_01', 'EMP_102': 'UNR_RF_01',
    'EMP_103': 'UNR_RF_01', 'EMP_104': 'UNR_RF_01',
    'EXC_101': 'EXCL_101', 'TECH_101': 'UNR_RF_01',
    'TECH_102': 'UNR_RF_01', 'LIA_101': 'UNR_RF_01',
    'REP_101': 'UNR_RF_01', 'PROC_101': 'UNR_RF_01',
    'PROC_102': 'UNR_RF_01', 'PRIV_101': 'UNR_RF_01',
    'SEC_101': 'UNR_RF_01', 'STAND_101': 'UNR_RF_01',
    'STAT_101': 'UNR_RF_01', 'TERM_102': 'TERM_101',
    'NC_101': 'UNR_RF_01', 'NC_103': 'UNR_RF_01',
    'NC_201': 'UNR_RF_01', 'NC_202': 'UNR_RF_01',
    'COMP_102': 'UNR_RF_01', 'COMP_103': 'UNR_RF_01',
    'COMP_202': 'UNR_RF_01', 'COMP_203': 'UNR_RF_01',
    'COMP_301': 'UNR_RF_01', 'M&A_201': 'UNR_RF_01',
    'DIS_101': 'UNR_RF_01', 'DIS_102': 'UNR_RF_01',
    'CI_100': 'CI_DEF_100',
    'AFF_101': 'AFFL_101', 'AFF_RF_01': 'AFFL_RF_01',
    'UN_RF_01': 'UNR_RF_01', 'RES_RF_01': 'EXCL_RF_01',
    'NC_RF_01': 'UNR_RF_01', 'NS_100': 'UNR_RF_01',
    'SEV_RF_01': 'UNR_RF_01', 'AW_100': 'UNR_RF_01',
    'N/A': 'UNKNOWN',
}

VALID_PLAYBOOK_IDS = {
    'CI_DEF_100', 'CI_DEF_101',
    'TERM_100', 'TERM_101',
    'GOV_100', 'GOV_101',
    'RETURN_100', 'RETURN_101',
    'EXCL_100', 'EXCL_101',
    'USE_100', 'USE_101',
    'AFFL_100', 'AFFL_101',
    'CI_RF_01', 'CI_RF_02', 'CI_RF_03',
    'TERM_RF_01', 'TERM_RF_02', 'TERM_RF_03',
    'GOV_RF_01', 'GOV_RF_02', 'GOV_RF_03',
    'RETURN_RF_01', 'RETURN_RF_02', 'RETURN_RF_03',
    'EXCL_RF_01', 'EXCL_RF_02', 'EXCL_RF_03',
    'USE_RF_01', 'USE_RF_02',
    'AFFL_RF_01',
    'UNR_RF_01',
    'UNKNOWN',
}

# Red flag severity from the playbook
RED_FLAG_SEVERITY = {
    'CI_RF_01': 'CRITICAL', 'CI_RF_02': 'HIGH', 'CI_RF_03': 'CRITICAL',
    'TERM_RF_01': 'MEDIUM', 'TERM_RF_02': 'HIGH', 'TERM_RF_03': 'CRITICAL',
    'USE_RF_01': 'CRITICAL', 'USE_RF_02': 'MEDIUM',
    'EXCL_RF_01': 'CRITICAL', 'EXCL_RF_02': 'HIGH', 'EXCL_RF_03': 'CRITICAL',
    'GOV_RF_01': 'CRITICAL', 'GOV_RF_02': 'HIGH', 'GOV_RF_03': 'CRITICAL',
    'RETURN_RF_01': 'CRITICAL', 'RETURN_RF_02': 'HIGH', 'RETURN_RF_03': 'CRITICAL',
    'AFFL_RF_01': 'HIGH',
    'UNR_RF_01': 'HIGH',
}

# Risk keyword map (from rag.py / legalagent.py)
RISK_KEYWORD_MAP = {
    "confidential": ["Definition of Confidential Information"],
    "marking": ["Definition of Confidential Information"],
    "marked": ["Definition of Confidential Information"],
    "oral": ["Definition of Confidential Information"],
    "verbal": ["Definition of Confidential Information"],
    "derived": ["Definition of Confidential Information"],
    "commercially reasonable": ["Definition of Confidential Information"],
    "reasonable efforts": ["Definition of Confidential Information"],
    "reasonable care": ["Definition of Confidential Information"],
    "standard of care": ["Definition of Confidential Information"],
    "best efforts": ["Definition of Confidential Information"],
    "term": ["Term of Confidentiality (Duration)"],
    "duration": ["Term of Confidentiality (Duration)"],
    "trade secret": ["Term of Confidentiality (Duration)"],
    "expire": ["Term of Confidentiality (Duration)"],
    "expiry": ["Term of Confidentiality (Duration)"],
    "carve-out": ["Term of Confidentiality (Duration)"],
    "perpetual": ["Term of Confidentiality (Duration)"],
    "governing law": ["Governing Law & Jurisdiction"],
    "jurisdiction": ["Governing Law & Jurisdiction"],
    "delaware": ["Governing Law & Jurisdiction"],
    "new york": ["Governing Law & Jurisdiction"],
    "foreign law": ["Governing Law & Jurisdiction"],
    "venue": ["Governing Law & Jurisdiction"],
    "return": ["Return or Destruction of Information"],
    "destroy": ["Return or Destruction of Information"],
    "destruction": ["Return or Destruction of Information"],
    "certification": ["Return or Destruction of Information"],
    "certif": ["Return or Destruction of Information"],
    "retention": ["Return or Destruction of Information"],
    "exclusion": ["Exclusions from Confidentiality (Carve-Outs)"],
    "carve": ["Exclusions from Confidentiality (Carve-Outs)"],
    "residual": ["Exclusions from Confidentiality (Carve-Outs)"],
    "unaided memory": ["Exclusions from Confidentiality (Carve-Outs)"],
    "whistleblower": ["Exclusions from Confidentiality (Carve-Outs)"],
    "sec": ["Exclusions from Confidentiality (Carve-Outs)"],
    "independent develop": ["Exclusions from Confidentiality (Carve-Outs)"],
    "use": ["Permitted Use (Purpose)"],
    "purpose": ["Permitted Use (Purpose)"],
    "solely": ["Permitted Use (Purpose)"],
    "competitive": ["Permitted Use (Purpose)"],
    "affiliate": ["Handling of Affiliates"],
    "subsidiary": ["Handling of Affiliates"],
    "announcement": ["Policy: Unrecognized Clauses"],
    "public statement": ["Policy: Unrecognized Clauses"],
    "press release": ["Policy: Unrecognized Clauses"],
    "publicity": ["Policy: Unrecognized Clauses"],
    "non-announcement": ["Policy: Unrecognized Clauses"],
}


# ──────────────────────────────────────────────────────────────
# NORMALISATION FUNCTIONS
# ──────────────────────────────────────────────────────────────

def normalize_clause_type(raw_type: str) -> str:
    """Two-step normalisation: TYPE_MAPPER → STRING_NORMALIZER → raw."""
    if not raw_type:
        return "Policy: Unrecognized Clauses"
    mapped = TYPE_MAPPER.get(raw_type.lower().strip())
    if mapped:
        return mapped
    normalized = STRING_NORMALIZER.get(raw_type.strip())
    if normalized:
        return normalized
    return raw_type.strip()


def normalize_risk_level(raw_level: str) -> str:
    """Normalise risk level to one of LOW / MEDIUM / HIGH / CRITICAL."""
    if not raw_level:
        return "LOW"
    level = raw_level.strip().upper()
    mapping = {
        "LOW": "LOW", "MEDIUM": "MEDIUM", "HIGH": "HIGH",
        "CRITICAL": "CRITICAL", "NONE": "LOW", "NO RISK": "LOW",
        "MODERATE": "MEDIUM", "SEVERE": "CRITICAL",
    }
    return mapping.get(level, "LOW")


def correct_match_id(match_id: str) -> str:
    """Correct and validate a playbook match ID."""
    if not match_id:
        return "UNKNOWN"
    corrected = ID_CORRECTIONS.get(match_id, match_id)
    if corrected not in VALID_PLAYBOOK_IDS:
        return "UNKNOWN"
    return corrected


def is_red_flag_id(match_id: str) -> bool:
    """Check if a playbook ID is a red flag (contains _RF_)."""
    return "_RF_" in (match_id or "")


# ──────────────────────────────────────────────────────────────
# DATA LOADERS
# ──────────────────────────────────────────────────────────────

def load_test_metadata(contract_id: str) -> dict:
    """Load a single test metadata file by contract ID."""
    path = os.path.join(TEST_METADATA_DIR, f"{contract_id}.json")
    with open(path, "r") as f:
        return json.load(f)


def load_all_test_metadata() -> list:
    """Load all 74 validated test metadata files. Returns list of (contract_id, metadata)."""
    results = []
    for fname in sorted(os.listdir(TEST_METADATA_DIR)):
        if not fname.endswith(".json"):
            continue
        contract_id = fname.replace(".json", "")
        path = os.path.join(TEST_METADATA_DIR, fname)
        with open(path, "r") as f:
            metadata = json.load(f)
        results.append((contract_id, metadata))
    logger.info(f"Loaded {len(results)} test metadata files")
    return results


def load_contract_text(contract_id: str) -> str:
    """Load raw contract text from the corpus."""
    path = os.path.join(CORPUS_DIR, f"{contract_id}.txt")
    if not os.path.exists(path):
        logger.warning(f"Contract text not found: {path}")
        return ""
    with open(path, "r", errors="replace") as f:
        return f.read()


def load_playbook() -> dict:
    """Load the playbook JSON."""
    with open(PLAYBOOK_PATH, "r") as f:
        return json.load(f)


def load_retrieval_queries() -> list:
    """Load retrieval evaluation queries."""
    path = os.path.join(_BASE_DIR, "evaluation", "ground_truth", "retrieval_queries.json")
    with open(path, "r") as f:
        return json.load(f)


# ──────────────────────────────────────────────────────────────
# TEXT SEGMENTATION
# ──────────────────────────────────────────────────────────────

def segment_contract_text(text: str) -> list:
    """
    Segment raw contract text into clause-like paragraphs.

    Uses a deterministic regex-based approach:
    1. Split on section headers (Section X, Article X, numbered headings)
    2. Split on double newlines
    3. Filter out very short segments (< 50 chars)
    4. Merge consecutive very short segments
    """
    if not text or not text.strip():
        return []

    # Split on section boundaries
    section_pattern = re.compile(
        r'\s+(?='
        r'(?:Section|SECTION|Article|ARTICLE)\s+(?:\d+(?:\.\d+)?|[IVXLC]+)\b'
        r'|(?:\d+\.\d+\.?|\d+\.)\s+[A-Z]'
        r'|(?:\([a-z]{1,3}\))\s+[A-Z]'
        r'|(?:[IVXLC]+\.)\s+[A-Z]'
        r')'
    )

    # First pass: split by double newlines
    raw_segments = re.split(r'\n\s*\n', text)

    # Second pass: also split on section headers within segments
    segments = []
    for seg in raw_segments:
        sub_parts = section_pattern.split(seg)
        for part in sub_parts:
            cleaned = part.strip()
            if len(cleaned) >= 50:
                segments.append(cleaned)

    # If too few segments, fall back to paragraph splitting
    if len(segments) < 3 and text.strip():
        segments = [s.strip() for s in text.split('\n') if len(s.strip()) >= 50]

    # Deduplicate while preserving order
    seen = set()
    unique = []
    for s in segments:
        if s not in seen:
            seen.add(s)
            unique.append(s)

    return unique


# ──────────────────────────────────────────────────────────────
# CLAUSE ALIGNMENT (segment ↔ validated metadata)
# ──────────────────────────────────────────────────────────────

_embedding_model = None

def get_embedding_model():
    """Lazy-load the sentence transformer model."""
    global _embedding_model
    if _embedding_model is None:
        logger.info(f"Loading embedding model: {EMBEDDING_MODEL}")
        _embedding_model = SentenceTransformer(EMBEDDING_MODEL)
    return _embedding_model


def compute_cosine_similarity(vec_a, vec_b):
    """Compute cosine similarity between two vectors."""
    dot = np.dot(vec_a, vec_b)
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return float(dot / (norm_a * norm_b))


def align_segments_to_clauses(segments: list, clause_mapping: list,
                              similarity_threshold: float = 0.3) -> list:
    """
    Align text segments to validated clause metadata entries.

    For each clause in clause_mapping, finds the segment with the highest
    cosine similarity to the clause's analysis_summary.

    Returns a list of dicts:
        {
            "clause_idx": int,
            "clause_type": str,
            "analysis_summary": str,
            "matched_segment": str or None,
            "similarity_score": float,
            "matched": bool,
        }
    """
    if not segments or not clause_mapping:
        return [{
            "clause_idx": i,
            "clause_type": c.get("clause_type", "unknown"),
            "analysis_summary": c.get("analysis_summary", ""),
            "matched_segment": None,
            "similarity_score": 0.0,
            "matched": False,
        } for i, c in enumerate(clause_mapping)]

    model = get_embedding_model()

    # Embed segments and clause summaries
    seg_embeddings = model.encode(segments, show_progress_bar=False)
    summaries = [c.get("analysis_summary", "") for c in clause_mapping]
    summary_embeddings = model.encode(summaries, show_progress_bar=False)

    alignments = []
    for i, clause in enumerate(clause_mapping):
        best_score = -1.0
        best_seg_idx = -1

        for j, seg_emb in enumerate(seg_embeddings):
            sim = compute_cosine_similarity(summary_embeddings[i], seg_emb)
            if sim > best_score:
                best_score = sim
                best_seg_idx = j

        matched = best_score >= similarity_threshold
        alignments.append({
            "clause_idx": i,
            "clause_type": clause.get("clause_type", "unknown"),
            "analysis_summary": clause.get("analysis_summary", ""),
            "matched_segment": segments[best_seg_idx] if matched and best_seg_idx >= 0 else None,
            "similarity_score": float(best_score),
            "matched": matched,
        })

    return alignments


# ──────────────────────────────────────────────────────────────
# KEYWORD-BASED CLAUSE CLASSIFICATION
# ──────────────────────────────────────────────────────────────

def detect_relevant_categories(text: str) -> list:
    """
    Keyword-based clause category detection.
    Returns list of matched playbook category names.
    """
    lower_text = text.lower()
    categories = set()
    for keyword, cats in RISK_KEYWORD_MAP.items():
        if keyword in lower_text:
            categories.update(cats)
    return list(categories) if categories else []


# ──────────────────────────────────────────────────────────────
# METRIC COMPUTATION
# ──────────────────────────────────────────────────────────────


def compute_classification_metrics(y_true: list, y_pred: list,
                                    labels: list = None) -> dict:
    """
    Compute classification metrics: Accuracy, Precision, Recall, F1 (macro).

    Args:
        y_true: list of ground truth labels
        y_pred: list of predicted labels
        labels: optional list of label names
    """
    from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix, classification_report
    
    accuracy = accuracy_score(y_true, y_pred)
    report = classification_report(y_true, y_pred, labels=labels, output_dict=True, zero_division=0)
    cm = confusion_matrix(y_true, y_pred, labels=labels).tolist()
    
    precision_macro = report.get('macro avg', {}).get('precision', 0.0)
    recall_macro = report.get('macro avg', {}).get('recall', 0.0)
    f1_macro = report.get('macro avg', {}).get('f1-score', 0.0)
    
    return {
        "accuracy": float(accuracy),
        "precision_macro": float(precision_macro),
        "recall_macro": float(recall_macro),
        "f1_macro": float(f1_macro),
        "classification_report": report,
        "confusion_matrix": cm,
        "labels": labels,
    }

def compute_retrieval_metrics(relevant_ids: list, retrieved_ids: list,
                              k_values: list = None) -> dict:
    """
    Compute retrieval metrics: Recall@K, Precision@K, MRR, nDCG.

    Args:
        relevant_ids: list of relevant item IDs (ground truth)
        retrieved_ids: list of retrieved item IDs in rank order
        k_values: list of K values to compute (default [5, 10])
    """
    if k_values is None:
        k_values = [5, 10]

    relevant_set = set(relevant_ids)
    metrics = {}

    for k in k_values:
        top_k = retrieved_ids[:k]
        # Count each relevant flag at most once (deduplicate)
        unique_hits = len(set(rid for rid in top_k if rid in relevant_set))
        metrics[f"recall@{k}"] = unique_hits / max(len(relevant_set), 1)
        metrics[f"precision@{k}"] = unique_hits / max(k, 1)

    # MRR — reciprocal rank of first relevant result
    rr = 0.0
    for rank, rid in enumerate(retrieved_ids, 1):
        if rid in relevant_set:
            rr = 1.0 / rank
            break
    metrics["mrr"] = rr

    # nDCG — count each relevant ID only on its first occurrence
    dcg = 0.0
    seen_relevant = set()
    for rank, rid in enumerate(retrieved_ids, 1):
        if rid in relevant_set and rid not in seen_relevant:
            seen_relevant.add(rid)
            dcg += 1.0 / math.log2(rank + 1)

    # Ideal DCG: all relevant items ranked at the top
    idcg = 0.0
    for rank in range(1, len(relevant_set) + 1):
        idcg += 1.0 / math.log2(rank + 1)

    metrics["ndcg"] = dcg / idcg if idcg > 0 else 0.0

    return metrics


# ──────────────────────────────────────────────────────────────
# DATABASE CONNECTIONS (Docker-direct)
# ──────────────────────────────────────────────────────────────

def connect_neo4j():
    """Connect to Neo4j. Returns a driver instance."""
    driver = GraphDatabase.driver(NEO4J_URI, auth=basic_auth("neo4j", NEO4J_PASSWORD))
    driver.verify_connectivity()
    logger.info(f"Neo4j connected: {NEO4J_URI}")
    return driver


def connect_chromadb():
    """
    Connect to ChromaDB. Returns (client, legal_clauses, playbook_positions).
    """
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=EMBEDDING_MODEL)

    legal_clauses = client.get_collection(name="legal_clauses", embedding_function=ef)
    playbook_positions = client.get_collection(name="playbook_positions", embedding_function=ef)

    logger.info(
        f"ChromaDB connected: {legal_clauses.count()} clauses, "
        f"{playbook_positions.count()} playbook entries"
    )
    return client, legal_clauses, playbook_positions


# ──────────────────────────────────────────────────────────────
# RESULT PERSISTENCE
# ──────────────────────────────────────────────────────────────

def get_results_dir() -> str:
    """Create and return a timestamped results directory."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    result_dir = os.path.join(RESULTS_DIR, timestamp)
    os.makedirs(result_dir, exist_ok=True)
    return result_dir


def save_results(module_name: str, results: dict, output_dir: str) -> str:
    """Save evaluation results as JSON."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, f"{module_name}.json")
    with open(path, "w") as f:
        json.dump(results, f, indent=2, default=str)
    logger.info(f"Results saved: {path}")
    return path
