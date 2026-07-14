"""
Standalone script: extract candidate domain phrases (2-4 word n-grams)
from the Service 2 corpus, by frequency, as a source for Service 3's
PubMed query-construction phrase list.

Baby step: just print candidates and counts, no file output yet.

Run: uv run python scripts/extract_phrases.py
"""

import re
from collections import Counter
from pathlib import Path

DOCUMENTS_DIR = Path(__file__).parent.parent / "documents"

# Minimal stopword set -- just enough to filter obviously non-domain glue words.
# Deliberately NOT importing nltk; course env restricts new installs.
STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "in", "on", "to", "is", "are",
    "was", "were", "be", "been", "being", "this", "that", "these", "those",
    "with", "for", "as", "by", "at", "from", "we", "our", "it", "its",
    "which", "not", "but", "also", "has", "have", "had", "can", "may",
    "figure", "table", "et", "al", "doi", "https", "http",
}

import sys
sys.path.insert(0, str(Path(__file__).parent))  # allow importing sibling script
from build_vectordb import clean_chunk_text


def load_corpus_text() -> str:
    """Concatenate all cleaned markdown docs into one text blob."""
    text_parts = []
    for md_file in sorted(DOCUMENTS_DIR.glob("*.md")):
        raw = md_file.read_text(encoding="utf-8")
        cleaned = clean_chunk_text(raw, strip_citations=True)
        text_parts.append(cleaned)
    return "\n".join(text_parts)


def tokenize(text: str) -> list[str]:
    """Lowercase word tokens, keep internal hyphens (e.g. 'x-signal')."""
    text = text.lower()
    return re.findall(r"[a-z][a-z0-9\-]*[a-z0-9]|\b[a-z]\b", text)


def extract_ngrams(tokens: list[str], n: int) -> Counter:
    """Count n-grams, skipping any that start/end on a stopword."""
    counts = Counter()
    for i in range(len(tokens) - n + 1):
        gram = tokens[i:i + n]
        if gram[0] in STOPWORDS or gram[-1] in STOPWORDS:
            continue
        if any(len(w) <= 1 for w in gram):
            continue
        counts[" ".join(gram)] += 1
    return counts


if __name__ == "__main__":
    corpus_text = load_corpus_text()
    print(f"Loaded corpus: {len(corpus_text)} chars\n")

    tokens = tokenize(corpus_text)
    print(f"Total tokens: {len(tokens)}\n")

    for n in (2, 3, 4):
        counts = extract_ngrams(tokens, n)
        top = counts.most_common(20)
        print(f"--- Top {n}-grams (min count 3) ---")
        for phrase, count in top:
            if count >= 3:
                print(f"  {count:3d}  {phrase}")
        print()