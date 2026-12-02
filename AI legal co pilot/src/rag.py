import os
import logging
from neo4j import GraphDatabase, basic_auth, exceptions as neo4j_exceptions
import chromadb
from chromadb.utils import embedding_functions
from sentence_transformers import CrossEncoder

# --- LOGGING ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

# --- CONFIGURATION ---
NEO4J_URI     = "neo4j://127.0.0.1:7687"
NEO4J_AUTH    = basic_auth("neo4j", os.environ.get("NEO4J_PASSWORD", ""))
CHROMA_DB_DIR = '/Users/prekshakreddy/Desktop/capstone_team_33/data/chroma_db'

VECTOR_FETCH_K = 10
VECTOR_TOP_K   = 5
RERANKER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"

RISK_KEYWORD_MAP = {
    # --- Definition of Confidential Information ---
    "confidential":            ["Definition of Confidential Information"],
    "marking":                 ["Definition of Confidential Information"],
    "marked":                  ["Definition of Confidential Information"],
    "oral":                    ["Definition of Confidential Information"],
    "verbal":                  ["Definition of Confidential Information"],
    "derived":                 ["Definition of Confidential Information"],
    "commercially reasonable": ["Definition of Confidential Information"],
    "reasonable efforts":      ["Definition of Confidential Information"],
    "reasonable care":         ["Definition of Confidential Information"],
    "standard of care":        ["Definition of Confidential Information"],
    "best efforts":            ["Definition of Confidential Information"],
    # --- Term of Confidentiality ---
    "term":                    ["Term of Confidentiality (Duration)"],
    "duration":                ["Term of Confidentiality (Duration)"],
    "trade secret":            ["Term of Confidentiality (Duration)"],
    "expire":                  ["Term of Confidentiality (Duration)"],
    "expiry":                  ["Term of Confidentiality (Duration)"],
    "carve-out":               ["Term of Confidentiality (Duration)"],
    "perpetual":               ["Term of Confidentiality (Duration)"],
    # --- Governing Law ---
    "governing law":           ["Governing Law & Jurisdiction"],
    "jurisdiction":            ["Governing Law & Jurisdiction"],
    "delaware":                ["Governing Law & Jurisdiction"],
    "new york":                ["Governing Law & Jurisdiction"],
    "foreign law":             ["Governing Law & Jurisdiction"],
    "venue":                   ["Governing Law & Jurisdiction"],
    # --- Return or Destruction ---
    "return":                  ["Return or Destruction of Information"],
    "destroy":                 ["Return or Destruction of Information"],
    "destruction":             ["Return or Destruction of Information"],
    "certification":           ["Return or Destruction of Information"],
    "certif":                  ["Return or Destruction of Information"],
    "retention":               ["Return or Destruction of Information"],
    # --- Exclusions / Carve-Outs ---
    "exclusion":               ["Exclusions from Confidentiality (Carve-Outs)"],
    "carve":                   ["Exclusions from Confidentiality (Carve-Outs)"],
    "residual":                ["Exclusions from Confidentiality (Carve-Outs)"],
    "unaided memory":          ["Exclusions from Confidentiality (Carve-Outs)"],
    "whistleblower":           ["Exclusions from Confidentiality (Carve-Outs)"],
    "sec":                     ["Exclusions from Confidentiality (Carve-Outs)"],
    "independent develop":     ["Exclusions from Confidentiality (Carve-Outs)"],
    # --- Permitted Use ---
    "use":                     ["Permitted Use (Purpose)"],
    "purpose":                 ["Permitted Use (Purpose)"],
    "solely":                  ["Permitted Use (Purpose)"],
    "competitive":             ["Permitted Use (Purpose)"],
    # --- Affiliates ---
    "affiliate":               ["Handling of Affiliates"],
    "subsidiary":              ["Handling of Affiliates"],
    # --- Unrecognized ---
    "announcement":            ["Policy: Unrecognized Clauses"],
    "public statement":        ["Policy: Unrecognized Clauses"],
    "press release":           ["Policy: Unrecognized Clauses"],
    "publicity":               ["Policy: Unrecognized Clauses"],
    "non-announcement":        ["Policy: Unrecognized Clauses"],
}


def safe_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


class RAGRetriever:
    """
    Handles all retrieval operations for the Legal AI Co-Pilot.

    Four retrieval streams:
        1. retrieve_vector_context()       — ChromaDB semantic search over historical clauses
        2. retrieve_graph_context()        — Neo4j structured red-flag lookup
        3. retrieve_remediation_context()  — Neo4j approved replacement language (exact-match)
        4. retrieve_semantic_playbook_context() — ChromaDB semantic search over playbook positions
    """

    def __init__(self):
        # ── Neo4j ─────────────────────────────────────────────────────────────
        try:
            self.graph_driver = GraphDatabase.driver(NEO4J_URI, auth=NEO4J_AUTH)
            self.graph_driver.verify_connectivity()
            logger.info("Neo4j connected successfully")
        except neo4j_exceptions.AuthError:
            raise ConnectionError("Neo4j authentication failed. Check NEO4J_AUTH.")
        except neo4j_exceptions.ServiceUnavailable:
            raise ConnectionError("Neo4j is not reachable. Start the database in Neo4j Desktop.")
        except Exception as e:
            raise ConnectionError(f"Neo4j connection error: {e}")

        # ── ChromaDB — two collections ─────────────────────────────────────────
        try:
            self.chroma_client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
            self.embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name="all-MiniLM-L6-v2"
            )

            self.vector_collection = self.chroma_client.get_collection(
                name="legal_clauses",
                embedding_function=self.embedding_func
            )
            self.playbook_collection = self.chroma_client.get_collection(
                name="playbook_positions",
                embedding_function=self.embedding_func
            )

            clause_count   = self.vector_collection.count()
            playbook_count = self.playbook_collection.count()

            if clause_count == 0:
                raise ValueError("legal_clauses is empty. Run build_vector_db.py first.")
            if playbook_count == 0:
                logger.warning(
                    "playbook_positions collection is empty. "
                    "Semantic playbook search will be disabled. "
                    "Run the updated build_vector_db.py to populate it."
                )

            logger.info(f"ChromaDB: {clause_count} contract clauses | {playbook_count} playbook entries")

        except Exception as e:
            raise ConnectionError(f"ChromaDB connection error: {e}")

        # ── Cross-encoder reranker ─────────────────────────────────────────────
        try:
            print("Loading reranker model...")
            self.reranker = CrossEncoder(RERANKER_MODEL)
            logger.info(f"Reranker loaded: {RERANKER_MODEL}")
        except Exception as e:
            logger.warning(f"Reranker failed to load: {e}. Falling back to vector-only ranking.")
            self.reranker = None

    def close(self):
        try:
            if self.graph_driver:
                self.graph_driver.close()
                logger.info("Neo4j connection closed.")
        except Exception as e:
            logger.warning(f"Error closing Neo4j driver: {e}")

    # ─────────────────────────────────────────────────────────────────────────
    # INTERNAL HELPER — keyword map → clause category names
    # ─────────────────────────────────────────────────────────────────────────
    def _detect_relevant_categories(self, question: str):
        lower_q = question.lower()
        categories = set()
        for keyword, cats in RISK_KEYWORD_MAP.items():
            if keyword in lower_q:
                categories.update(cats)
        return list(categories) if categories else None

    # ─────────────────────────────────────────────────────────────────────────
    # RETRIEVAL 1: ChromaDB — historical contract clauses + reranking
    # ─────────────────────────────────────────────────────────────────────────
    def retrieve_vector_context(
        self, query: str, fetch_k: int = VECTOR_FETCH_K, top_k: int = VECTOR_TOP_K
    ) -> str:
        """
        Semantic search over historical NDA clauses stored in ChromaDB.
        Results are reranked with a cross-encoder when available.

        Returns a formatted string of the top-k most relevant clauses.
        """
        try:
            results = self.vector_collection.query(
                query_texts=[query],
                n_results=min(fetch_k, self.vector_collection.count()),
                include=["documents", "metadatas", "distances"]
            )

            if not results['documents'] or not results['documents'][0]:
                return "No relevant clauses found in the vector database."

            docs  = results['documents'][0]
            metas = results['metadatas'][0]

            if self.reranker and len(docs) > 1:
                try:
                    pairs  = [[query, doc] for doc in docs]
                    scores = self.reranker.predict(pairs)
                    ranked = sorted(
                        zip(scores, docs, metas), key=lambda x: x[0], reverse=True
                    )[:top_k]
                    logger.info(f"Reranked {len(docs)} -> top {len(ranked)} results")
                except Exception as e:
                    logger.warning(f"Reranking failed: {e}")
                    ranked = list(zip([0.0] * len(docs), docs, metas))[:top_k]
            else:
                ranked = list(zip([0.0] * len(docs), docs, metas))[:top_k]

            context_str = ""
            for _score, doc, meta in ranked:
                deal_value = safe_float(meta.get('deal_value', 0))
                analysis   = meta.get('analysis_summary', 'No analysis available.')
                context_str += (
                    f"- Contract ID: {meta.get('contract_id', 'Unknown')}\n"
                    f"  Parties: {meta.get('party_a', '?')} & {meta.get('party_b', '?')}\n"
                    f"  Deal Value: ${deal_value:,.0f}\n"
                    f"  Risk Level: {meta.get('risk_level', '?')}\n"
                    f"  Playbook Match: {meta.get('match_id', '?')}\n"
                    f"  What went wrong: {analysis}\n\n"
                )

            return context_str if context_str else "No sufficiently relevant clauses found."

        except Exception as e:
            logger.error(f"Vector search error: {e}")
            return "Vector search temporarily unavailable."

    # ─────────────────────────────────────────────────────────────────────────
    # RETRIEVAL 2: Neo4j — red flags from the playbook (structured)
    # ─────────────────────────────────────────────────────────────────────────
    def retrieve_graph_context(self, question: str) -> str:
        """
        Fetches red flags from the Neo4j knowledge graph.
        Narrows by clause category when keywords are detected in the question;
        otherwise returns the top-15 highest-severity flags across all categories.

        Returns a formatted string of matching red flags.
        """
        try:
            categories = self._detect_relevant_categories(question)

            if categories:
                cypher_query = """
                MATCH (c:ClauseCategory)-[:HAS_RISK]->(r:RedFlag)
                WHERE c.name IN $categories
                RETURN c.name AS Category, r.id AS RiskID,
                       r.name AS RiskName, r.severity AS Severity,
                       r.description AS Description
                ORDER BY r.severity DESC
                """
                params = {"categories": categories}
            else:
                cypher_query = """
                MATCH (c:ClauseCategory)-[:HAS_RISK]->(r:RedFlag)
                RETURN c.name AS Category, r.id AS RiskID,
                       r.name AS RiskName, r.severity AS Severity,
                       r.description AS Description
                ORDER BY r.severity DESC
                LIMIT 15
                """
                params = {}

            context_str = "COMPANY PLAYBOOK RED FLAGS:\n"
            with self.graph_driver.session() as session:
                result  = session.run(cypher_query, **params)
                records = list(result)
                if not records:
                    return "No matching playbook rules found in graph."
                for record in records:
                    severity = (record['Severity'] or 'unknown').upper()
                    context_str += (
                        f"- [{severity}] {record['Category']}: "
                        f"{record['RiskName']} (ID: {record['RiskID']})\n"
                        f"  -> {record['Description']}\n"
                    )

            return context_str

        except neo4j_exceptions.ServiceUnavailable:
            return "Graph database temporarily unavailable."
        except Exception as e:
            logger.error(f"Graph query error: {e}")
            return "Graph context temporarily unavailable."

    # ─────────────────────────────────────────────────────────────────────────
    # RETRIEVAL 3: Neo4j — standard & fallback replacement text (exact lookup)
    # ─────────────────────────────────────────────────────────────────────────
    def retrieve_remediation_context(self, question: str) -> str:
        """
        Fetches pre-approved standard and fallback clause language from Neo4j
        using an exact keyword-based category match.

        Returns a formatted string grouped by clause category.
        """
        categories = self._detect_relevant_categories(question)

        if categories:
            cypher_query = """
            MATCH (c:ClauseCategory)-[:HAS_STANDARD]->(s:StandardPosition)
            WHERE c.name IN $categories
            RETURN c.name AS Category, s.id AS PositionID,
                   s.text AS PositionText, s.position_type AS PositionType
            ORDER BY c.name, s.position_type
            """
            params = {"categories": categories}
        else:
            cypher_query = """
            MATCH (c:ClauseCategory)-[:HAS_STANDARD]->(s:StandardPosition)
            RETURN c.name AS Category, s.id AS PositionID,
                   s.text AS PositionText, s.position_type AS PositionType
            ORDER BY c.name, s.position_type
            LIMIT 20
            """
            params = {}

        remediation_str = "PLAYBOOK APPROVED LANGUAGE (graph exact-match):\n"
        try:
            with self.graph_driver.session() as session:
                records = list(session.run(cypher_query, **params))

            if not records:
                return (
                    "PLAYBOOK APPROVED LANGUAGE (graph exact-match):\n"
                    "No pre-approved positions found for the detected categories.\n"
                )

            current_cat = None
            for record in records:
                cat   = record['Category']
                p_id  = record['PositionID']  or "N/A"
                p_txt = record['PositionText'] or "(text not stored)"
                p_typ = (record['PositionType'] or "standard_position").replace("_", " ").title()

                if cat != current_cat:
                    remediation_str += f"\n### {cat}\n"
                    current_cat = cat

                remediation_str += f"  [{p_typ}]  ID: {p_id}\n  Text: \"{p_txt}\"\n\n"

            return remediation_str

        except neo4j_exceptions.ServiceUnavailable:
            return "PLAYBOOK APPROVED LANGUAGE:\nDatabase temporarily unavailable.\n"
        except Exception as e:
            logger.error(f"Remediation query error: {e}")
            return f"PLAYBOOK APPROVED LANGUAGE:\nQuery error: {e}\n"

    # ─────────────────────────────────────────────────────────────────────────
    # RETRIEVAL 4: ChromaDB — semantic playbook search
    # ─────────────────────────────────────────────────────────────────────────
    def retrieve_semantic_playbook_context(self, query: str, top_k: int = 3) -> str:
        """
        Semantic search over the playbook_positions ChromaDB collection.
        Used as a supplement to the exact-match graph lookup (Retrieval 3)
        when keywords don't perfectly match but the intent is similar.

        Returns a formatted string of the top-k most relevant playbook entries.
        """
        try:
            total = self.playbook_collection.count()
            if total == 0:
                return (
                    "PLAYBOOK APPROVED LANGUAGE (semantic search):\n"
                    "playbook_positions collection is empty — run updated build_vector_db.py.\n"
                )

            results = self.playbook_collection.query(
                query_texts=[query],
                n_results=min(top_k, total),
                include=["documents", "metadatas", "distances"]
            )

            if not results['documents'] or not results['documents'][0]:
                return "PLAYBOOK APPROVED LANGUAGE (semantic):\nNo relevant entries found.\n"

            docs  = results['documents'][0]
            metas = results['metadatas'][0]

            context_str = "PLAYBOOK APPROVED LANGUAGE (semantic search):\n"
            for doc, meta in zip(docs, metas):
                p_type  = (meta.get('position_type') or 'unknown').replace("_", " ").title()
                p_id    = meta.get('position_id', 'N/A')
                c_name  = meta.get('clause_name', 'Unknown')
                p_txt   = meta.get('text', doc)
                sev     = meta.get('severity', '')
                sev_str = f" | Severity: {sev.upper()}" if sev else ""

                context_str += (
                    f"- [{p_type}{sev_str}]  {c_name}  (ID: {p_id})\n"
                    f"  Text: \"{p_txt}\"\n\n"
                )

            return context_str

        except Exception as e:
            logger.error(f"Semantic playbook search error: {e}")
            return "PLAYBOOK APPROVED LANGUAGE (semantic):\nSearch temporarily unavailable.\n"

    # ─────────────────────────────────────────────────────────────────────────
    # CONVENIENCE: run all four retrievals at once
    # ─────────────────────────────────────────────────────────────────────────
    def retrieve_all(self, question: str) -> dict:
        """
        Runs all four retrieval streams and returns them in a dict keyed by
        stream name. Use this to feed all context into the LLM prompt.

        Returns:
            {
                "vector":           str,   # historical clause precedents
                "graph":            str,   # playbook red flags
                "remediation":      str,   # approved language (exact-match)
                "semantic_playbook": str,  # approved language (semantic)
            }
        """
        return {
            "vector":            self.retrieve_vector_context(question),
            "graph":             self.retrieve_graph_context(question),
            "remediation":       self.retrieve_remediation_context(question),
            "semantic_playbook": self.retrieve_semantic_playbook_context(question),
        }


# --- SMOKE TEST ---
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="RAG Retrieval smoke test — run all four retrieval streams against a clause."
    )
    parser.add_argument(
        "--clause",
        type=str,
        default=None,
        help="Clause text to test (wrap in quotes). If omitted, you will be prompted to paste it interactively.",
    )
    parser.add_argument(
        "--streams",
        nargs="+",
        choices=["vector", "graph", "remediation", "semantic_playbook"],
        default=None,
        help="Which retrieval streams to run (default: all four).",
    )
    parser.add_argument(
        "--preview",
        type=int,
        default=800,
        metavar="CHARS",
        help="Max characters to print per stream (default: 800). Use 0 for full output.",
    )
    args = parser.parse_args()

    # ── Get the clause text ───────────────────────────────────────────────────
    if args.clause:
        clause_text = args.clause.strip()
    else:
        print("\n" + "=" * 60)
        print("  RAG RETRIEVAL SMOKE TEST")
        print("=" * 60)
        print("Paste your NDA clause below.")
        print("Press Enter twice when done.\n")
        lines = []
        while True:
            try:
                line = input()
            except KeyboardInterrupt:
                print("\nAborted.")
                raise SystemExit(0)
            if line.strip() == "" and lines:
                break
            lines.append(line)
        clause_text = "\n".join(lines).strip()

    if not clause_text:
        print("No clause provided. Exiting.")
        raise SystemExit(1)

    print(f"\nClause received ({len(clause_text)} chars). Initialising retriever...\n")

    retriever = RAGRetriever()
    try:
        streams_to_run = args.streams or ["vector", "graph", "remediation", "semantic_playbook"]
        preview_len    = args.preview  # 0 = unlimited

        all_contexts = retriever.retrieve_all(clause_text)

        for name in streams_to_run:
            ctx = all_contexts[name]
            print(f"\n{'=' * 60}")
            print(f"  STREAM: {name.upper()}")
            print(f"{'=' * 60}")
            if preview_len and len(ctx) > preview_len:
                print(ctx[:preview_len])
                print(f"  ... [{len(ctx) - preview_len} chars truncated — use --preview 0 for full output]")
            else:
                print(ctx)

        print("\n" + "=" * 60)
        print("  SMOKE TEST COMPLETE")
        print("=" * 60)
    finally:
        retriever.close()