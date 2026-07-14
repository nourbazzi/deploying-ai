"""
Standalone test: confirm the new PubDate parsing in parse_articles()
handles real PubMed XML cleanly, before folding the date-lookback
filter and date-surfacing into the real literature_search.py.

Run: uv run python scripts/test_date_parsing.py
"""

import time
import xml.etree.ElementTree as ET

import requests

TOOL_NAME = "tadiana-assignment2"
CONTACT_EMAIL = "your_email@mail.utoronto.ca"  # TODO: replace with your real address

ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
EFETCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"


def pubmed_esearch(query: str, retmax: int = 5) -> list[str]:
    params = {
        "db": "pubmed", "term": query, "retmax": retmax, "retmode": "json",
        "sort": "date", "tool": TOOL_NAME, "email": CONTACT_EMAIL,
    }
    resp = requests.get(ESEARCH_URL, params=params, timeout=10)
    resp.raise_for_status()
    time.sleep(0.4)
    return resp.json()["esearchresult"]["idlist"]


def pubmed_efetch(pmids: list[str]) -> str:
    params = {
        "db": "pubmed", "id": ",".join(pmids), "rettype": "abstract",
        "retmode": "xml", "tool": TOOL_NAME, "email": CONTACT_EMAIL,
    }
    resp = requests.get(EFETCH_URL, params=params, timeout=10)
    resp.raise_for_status()
    time.sleep(0.4)
    return resp.text


def parse_articles(xml_text: str) -> list[dict]:
    """Pull PMID, title, abstract, and publication date out of EFetch XML."""
    root = ET.fromstring(xml_text)
    articles = []
    for article in root.findall(".//PubmedArticle"):
        pmid = article.findtext(".//PMID")
        title = article.findtext(".//ArticleTitle")
        abstract_parts = article.findall(".//AbstractText")
        abstract = " ".join(a.text for a in abstract_parts if a.text)

        pub_date_el = article.find(".//Journal/JournalIssue/PubDate")
        pub_date = "unknown"
        raw_fields = {}
        if pub_date_el is not None:
            year = pub_date_el.findtext("Year", default="")
            month = pub_date_el.findtext("Month", default="")
            medline_date = pub_date_el.findtext("MedlineDate", default="")
            raw_fields = {"Year": year, "Month": month, "MedlineDate": medline_date}
            if year or month:
                pub_date = " ".join(p for p in (month, year) if p) or "unknown"
            elif medline_date:
                pub_date = medline_date

        articles.append({
            "pmid": pmid,
            "title": title,
            "published": pub_date,
            "_raw_date_fields": raw_fields,  # debug only, not for production use
        })
    return articles


if __name__ == "__main__":
    # Mix of queries likely to surface different journals/date formats.
    test_queries = [
        '"dosage compensation"[Title/Abstract] AND "condensin"[Title/Abstract]',
        '"topologically associating domains"[Title/Abstract]',
        '"CasDrop"[Title/Abstract]',
        '"chromosome tracing"[Title/Abstract]',
    ]

    unknown_count = 0
    total_count = 0

    for q in test_queries:
        pmids = pubmed_esearch(q, retmax=5)
        if not pmids:
            print(f"QUERY: {q!r} -> no hits, skipping")
            continue

        raw_xml = pubmed_efetch(pmids)
        articles = parse_articles(raw_xml)

        print(f"QUERY: {q!r}")
        for a in articles:
            total_count += 1
            if a["published"] == "unknown":
                unknown_count += 1
            print(f"  PMID {a['pmid']}: published={a['published']!r}  raw={a['_raw_date_fields']}")
        print()

    print(f"Total articles checked: {total_count}")
    print(f"Unresolved ('unknown') dates: {unknown_count}")