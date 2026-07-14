"""
Standalone test script for Service 3 (PubMed E-utilities) query construction.

Combines:
  - KNOWN_PHRASES: domain vocabulary curated from extract_phrases.py output
    + manual additions, used to auto-quote multi-word phrases with
    [Title/Abstract] so PubMed's Automatic Term Mapping doesn't AND-collapse
    them into zero-result queries (see earlier diagnostic history).
  - build_pubmed_query(): wraps known phrases in quotes, passes remaining
    words through as free text.
  - Live ESearch calls to confirm the built queries actually return hits,
    including a specific check for "CasDrop" (lab-specific tool name,
    unverified whether it's PubMed-indexed).

Run: uv run python scripts/test_pubmed.py
"""

import re
import time
import requests

TOOL_NAME = "tadiana-assignment2"
CONTACT_EMAIL = "n.bazzi@mail.utoronto.ca" 

ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
EFETCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

# --- Domain phrase list (Option C: derived from corpus + manual curation) ---
# Sorted longest-first so build_pubmed_query() claims the most specific
# phrase before a shorter substring of it gets matched instead
# (e.g. "c. elegans embryos" must be checked before "c. elegans").
KNOWN_PHRASES = sorted([
    "multiplexed error-robust FISH",
    "topologically associating domains",
    "early embryonic chromosomes",
    "zygotic genome activation",
    "multiplexed DNA FISH",
    "c. elegans embryos",
    "transcriptional repression",
    "transcriptional activation",
    "A and B compartments",
    "cell fate decisions",
    "chromosome conformation",
    "cell differentiation",
    "histone modifications",
    "genome organization",
    "chromatin regulation",
    "chromosome tracing",
    "dosage compensation",
    "chromatin factors",
    "distance matrix",
    "c. elegans",
    "germ line",
    "cell lineage",
    "MERFISH",
    "RNA FISH",
    "TADs",
    "condensin",
    "cohesin",
    "CTCF",
    "RNAi",
    "single-cell",
    "single-molecule",
    "transcription",
    "CasDrop",
], key=len, reverse=True)


LEFTOVER_STOPWORDS = {
    "what", "what's", "whats", "any", "recent", "new", "papers", "paper",
    "and", "the", "is", "are", "was", "were", "how", "does", "do", "did",
    "tell", "me", "about", "on", "in", "of", "for", "with", "work", "works",
    "there", "have", "has", "had", "can", "could", "would", "should",
    "please", "you", "your", "i", "we", "our", "a", "an", "to", "it",
}


def build_pubmed_query(user_query: str, known_phrases: list[str] = KNOWN_PHRASES) -> str:
    """
    Wrap known multi-word domain phrases in [Title/Abstract] quoting,
    pass remaining words through as free text (minus common stopwords,
    which otherwise AND-collapse the query to zero results).
    """
    remaining = user_query
    quoted_parts = []

    for phrase in known_phrases:
        pattern = re.compile(re.escape(phrase), re.IGNORECASE)
        if pattern.search(remaining):
            quoted_parts.append(f'"{phrase}"[Title/Abstract]')
            remaining = pattern.sub("", remaining)

    leftover_words = [
        w.strip("?.,!'\"")
        for w in remaining.split()
        if len(w) > 2 and w.strip("?.,!'\"").lower() not in LEFTOVER_STOPWORDS
    ]
    leftover_words = [w for w in leftover_words if w]  # drop anything stripped to empty

    all_parts = quoted_parts + leftover_words
    return " AND ".join(all_parts) if all_parts else user_query


def pubmed_esearch(query: str, retmax: int = 5) -> list[str]:
    """Return a list of PMIDs matching the query, most recent first."""
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": retmax,
        "retmode": "json",
        "sort": "date",
        "tool": TOOL_NAME,
        "email": CONTACT_EMAIL,
    }
    resp = requests.get(ESEARCH_URL, params=params, timeout=10)
    resp.raise_for_status()
    time.sleep(0.4)  # stay under NCBI's 3 req/sec limit
    return resp.json()["esearchresult"]["idlist"]


if __name__ == "__main__":
    # --- Sanity check: print the sorted phrase list once ---
    print("=== KNOWN_PHRASES (sorted longest-first) ===")
    for phrase in KNOWN_PHRASES:
        print(f"  {len(phrase):3d}  {phrase}")
    print()

    # --- Dry run: build_pubmed_query() against sample user questions ---
    print("=== build_pubmed_query() dry run ===")
    sample_questions = [
        "What's new on topologically associating domains in C. elegans embryos?",
        "Any recent papers on dosage compensation and condensin?",
        "What is CasDrop and how does it work?",
        "Tell me about zygotic genome activation and cell fate decisions",
    ]
    for q in sample_questions:
        built = build_pubmed_query(q)
        print(f"  USER:  {q!r}")
        print(f"  QUERY: {built!r}")
        print()

    # --- Live check: does each built query actually return PubMed hits? ---
    print("=== Live ESearch check ===")
    for q in sample_questions:
        built = build_pubmed_query(q)
        pmids = pubmed_esearch(built, retmax=3)
        print(f"  QUERY: {built!r}")
        print(f"  -> {len(pmids)} hits: {pmids}")
        print()

    # --- Specific check: is "CasDrop" indexed in PubMed at all? ---
    print("=== CasDrop indexing check ===")
    casdrop_pmids = pubmed_esearch('"CasDrop"[Title/Abstract]', retmax=5)
    print(f"  'CasDrop'[Title/Abstract] -> {len(casdrop_pmids)} hits: {casdrop_pmids}")
    if not casdrop_pmids:
        print("  NOTE: CasDrop returned zero hits -- either not yet PubMed-indexed,")
        print("  or the term is spelled/formatted differently in the literature.")


# --- Diagnose the zero-hit TADs + embryos combination ---
print("=== TADs / embryos independent check ===")
tads_pmids = pubmed_esearch('"topologically associating domains"[Title/Abstract]', retmax=5)
print(f"  TADs alone -> {len(tads_pmids)} hits: {tads_pmids}")
embryos_pmids = pubmed_esearch('"c. elegans embryos"[Title/Abstract]', retmax=5)
print(f"  embryos alone -> {len(embryos_pmids)} hits: {embryos_pmids}")