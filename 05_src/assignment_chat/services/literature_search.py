"""
Service 3: PubMed literature search with cross-referencing against the
Service 2 ChromaDB corpus.

Step 1 (done): PubMed query construction + fetch, structured `status`
payload distinguishing results / no_results / error.

Step 2 (this version): Chroma cross-reference. Each article's
title+abstract is embedded with the same all-MiniLM-L6-v2 model used
in semantic_search.py, queried against the lab_papers collection, and
annotated with `related_corpus_paper` if the top match's distance is
below CROSSREF_DISTANCE_THRESHOLD.

Threshold (1.0) set empirically in scripts/test_crossref.py: 4 real
PubMed articles on a topic well-covered in the corpus (dosage
compensation) scored 0.48-0.90 against genuinely related chunks, while
earlier testing showed unrelated/boilerplate text scoring 1.6+. Only
tested against one topic area -- worth recalibrating against a wider
range of queries if it starts feeling too strict/loose in practice.
"""

import re
import time
import xml.etree.ElementTree as ET

import chromadb
import requests
from sentence_transformers import SentenceTransformer

TOOL_NAME = "tadiana-assignment2"
CONTACT_EMAIL = "n.bazzi@mail.utoronto.ca" 

ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
EFETCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
PERSIST_DIRECTORY = "chroma_db"
COLLECTION_NAME = "lab_papers"
CROSSREF_DISTANCE_THRESHOLD = 1.0

# --- Domain phrase list (Option C), verified against live PubMed results
# in scripts/test_pubmed.py. Sorted longest-first so build_pubmed_query()
# claims the most specific phrase before a shorter substring of it does.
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
    "CasDrop",  # perturbation tool, Yongdae Shin lab -- confirmed PubMed-indexed
], key=len, reverse=True)

# Common English filler that survives phrase-stripping and, left in,
# AND-collapses the query to zero results.
LEFTOVER_STOPWORDS = {
    "what", "what's", "whats", "any", "recent", "new", "papers", "paper",
    "and", "the", "is", "are", "was", "were", "how", "does", "do", "did",
    "tell", "me", "about", "on", "in", "of", "for", "with", "work", "works",
    "there", "have", "has", "had", "can", "could", "would", "should",
    "please", "you", "your", "i", "we", "our", "a", "an", "to", "it",
}

# --- Model + Chroma client loaded once at import time, matching the
# pattern already used in semantic_search.py (avoids reloading the
# embedding model on every tool call).
_embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME)
_chroma_client = chromadb.PersistentClient(path=PERSIST_DIRECTORY)
_collection = _chroma_client.get_collection(COLLECTION_NAME)

SERVICE3_TOOL = {
    "type": "function",
    "name": "search_recent_literature",
    "description": (
        "Search PubMed for recent literature (published within the last "
        "2 years) and cross-reference any results against the lab's own "
        "corpus. Use this when the user asks about current or recent "
        "research, new papers, what's happening in the field lately, or "
        "otherwise wants literature beyond the lab's own published work "
        "-- e.g. 'any recent papers on dosage compensation', 'what's new "
        "in chromosome tracing', 'has anyone else worked on CasDrop'. "
        "This is different from search_lab_papers, which only searches "
        "the lab's own corpus. IMPORTANT: pass the query as a full, "
        "specific phrase using the same terminology the user used -- do "
        "not compress or shorten the user's question into a few "
        "keywords. The tool itself extracts and quotes known domain "
        "phrases internally, so the full original question gives it the "
        "best chance of matching them; a compressed query risks dropping "
        "the exact wording those phrases depend on."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "user_query": {
                "type": "string",
                "description": (
                    "The user's literature question, as close to their "
                    "original phrasing as possible. Do not summarize "
                    "or shorten it."
                ),
            }
        },
        "required": ["user_query"],
        "additionalProperties": False,
    },
    "strict": True,
}

def build_pubmed_query(user_query: str, known_phrases: list[str] = KNOWN_PHRASES) -> str:
    """
    Wrap known multi-word domain phrases in [Title/Abstract] quoting,
    pass remaining words through as free text (minus stopwords).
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
    leftover_words = [w for w in leftover_words if w]

    all_parts = quoted_parts + leftover_words
    return " AND ".join(all_parts) if all_parts else user_query


from datetime import date, timedelta

LOOKBACK_YEARS = 2


def pubmed_esearch(query: str, retmax: int = 5) -> list[str]:
    """
    Return a list of PMIDs matching the query, most recent first,
    restricted to publications from the last LOOKBACK_YEARS years.
    """
    today = date.today()
    mindate = (today - timedelta(days=365 * LOOKBACK_YEARS)).strftime("%Y/%m/%d")
    maxdate = today.strftime("%Y/%m/%d")

    params = {
        "db": "pubmed",
        "term": query,
        "retmax": retmax,
        "retmode": "json",
        "sort": "date",
        "datetype": "pdat",
        "mindate": mindate,
        "maxdate": maxdate,
        "tool": TOOL_NAME,
        "email": CONTACT_EMAIL,
    }
    resp = requests.get(ESEARCH_URL, params=params, timeout=10)
    resp.raise_for_status()
    time.sleep(0.4)
    return resp.json()["esearchresult"]["idlist"]


def pubmed_efetch(pmids: list[str]) -> str:
    """Return raw XML (title + abstract) for the given PMIDs."""
    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "rettype": "abstract",
        "retmode": "xml",
        "tool": TOOL_NAME,
        "email": CONTACT_EMAIL,
    }
    resp = requests.get(EFETCH_URL, params=params, timeout=10)
    resp.raise_for_status()
    time.sleep(0.4)
    return resp.text


def parse_articles(xml_text: str) -> list[dict]:
    """Pull PMID, title, abstract, and publication date out of EFetch XML.
    Skips records where PubMed itself has no real title (returns the
    literal placeholder "[Not Available]") -- rare, but confirmed to
    happen on some records, usually very recently indexed ones."""
    root = ET.fromstring(xml_text)
    articles = []
    for article in root.findall(".//PubmedArticle"):
        pmid = article.findtext(".//PMID")
        title = article.findtext(".//ArticleTitle")

        if not title or title.strip().rstrip(".") == "[Not Available]":
            continue

        abstract_parts = article.findall(".//AbstractText")
        abstract = " ".join(a.text for a in abstract_parts if a.text)

        pub_date_el = article.find(".//Journal/JournalIssue/PubDate")
        pub_date = "unknown"
        if pub_date_el is not None:
            year = pub_date_el.findtext("Year", default="")
            month = pub_date_el.findtext("Month", default="")
            medline_date = pub_date_el.findtext("MedlineDate", default="")
            if year or month:
                pub_date = " ".join(p for p in (month, year) if p) or "unknown"
            elif medline_date:
                pub_date = medline_date

        articles.append({
            "pmid": pmid,
            "title": title,
            "abstract": abstract,
            "published": pub_date,
        })
    return articles


def crossref_against_corpus(article: dict) -> dict:
    """
    Embed an article's title+abstract, query the lab_papers Chroma
    collection, and attach `related_corpus_paper` (citation string) if
    the closest match is under CROSSREF_DISTANCE_THRESHOLD. Otherwise
    the field is None -- an explicit "checked, no match" signal, not
    an absence of the key.
    """
    text_to_embed = f"{article['title']} {article['abstract']}".strip()
    embedding = _embedding_model.encode(text_to_embed)

    results = _collection.query(query_embeddings=[embedding], n_results=1)

    if not results["ids"][0]:
        article["related_corpus_paper"] = None
        return article

    top_distance = results["distances"][0][0]
    top_citation = results["metadatas"][0][0]["citation"]

    if top_distance < CROSSREF_DISTANCE_THRESHOLD:
        article["related_corpus_paper"] = top_citation
    else:
        article["related_corpus_paper"] = None

    return article


def search_recent_literature(user_query: str, retmax: int = 5) -> dict:
    """
    Full Service 3 pipeline: build a PubMed query, fetch matching
    articles, cross-reference each against the lab's own corpus.

    Returns one of three shapes, distinguished by `status`:
      - "results":    hits found; each article has `related_corpus_paper`
                       set to a citation string or None
      - "no_results": query succeeded, PubMed genuinely had nothing
      - "error":      the PubMed API call itself failed
    """
    built_query = build_pubmed_query(user_query)

    try:
        pmids = pubmed_esearch(built_query, retmax=retmax)
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "query_used": built_query,
            "articles": [],
            "error_message": str(e),
        }

    if not pmids:
        return {
            "status": "no_results",
            "query_used": built_query,
            "articles": [],
        }

    try:
        raw_xml = pubmed_efetch(pmids)
        articles = parse_articles(raw_xml)
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "query_used": built_query,
            "articles": [],
            "error_message": str(e),
        }

    articles = [crossref_against_corpus(a) for a in articles]

    return {
        "status": "results",
        "query_used": built_query,
        "articles": articles,
    }


if __name__ == "__main__":
    test_cases = [
        "Any recent papers on dosage compensation and condensin?",
        "What's new on topologically associating domains in C. elegans embryos",  
        "What is CasDrop?", # known zero-hit combo
    ]
    for q in test_cases:
        result = search_recent_literature(q)
        print(f"QUERY: {q!r}")
        print(f"  status: {result['status']}")
        print(f"  query_used: {result['query_used']!r}")
        print(f"  articles found: {len(result['articles'])}")
        for a in result["articles"]:
            related = a["related_corpus_paper"] or "(no corpus match)"
            print(f"    - {a['title']}")
            print(f"      related_corpus_paper: {related}")
            print(f"      published: {a.get('published', 'MISSING KEY')}")
        print()