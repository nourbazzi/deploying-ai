"""
Build a persistent ChromaDB vector store from the cleaned markdown papers
in documents/.

Step 1 (done): chunking + text cleanup, citation-strip regex verified safe.
Step 2 (done): embedding chunks with local sentence-transformers, verified.
Step 3 (current): ChromaDB PersistentClient ingestion.
"""

import re
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

DOCUMENTS_DIR = Path(__file__).parent.parent / "documents"
CHUNK_SIZE_WORDS = 500
CHUNK_OVERLAP_WORDS = 50
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# Condensed WormBook chapters are much shorter than the primary corpus
# papers, so the same 500-word chunk size produces too few, overly broad
# chunks per chapter (diluting retrieval precision -- see README). Use a
# smaller chunk size for these files specifically.
WORMBOOK_CHUNK_SIZE = 200
WORMBOOK_CHUNK_OVERLAP = 30

FILENAMES = [
    "sawh2020_molcell.md",
    "sawh2020_starprotocols.md",
    "sawh2022_curropin.md",
    "ntemos2025_biorxiv.md",
    "wormbook_karyotype.md",
    "wormbook_chromatinanalysis.md",
    "wormbook_dosagecomp.md",
    "wormbook_germlinechromatin.md",
    "wormbook_chromatinfactors.md",
    "wormbook_transctrlmaternalRNAs.md",
    "wormbook_embryovariation.md",
]

PAPER_CITATIONS = {
    "sawh2020_molcell.md": "Sawh et al. 2020, Molecular Cell",
    "sawh2020_starprotocols.md": "Sawh & Mango 2020, STAR Protocols",
    "sawh2022_curropin.md": "Sawh & Mango 2022, Current Opinion in Genetics & Development",
    "ntemos2025_biorxiv.md": "Ntemos, Xu, Bazzi et al. 2025, bioRxiv",
    "wormbook_karyotype.md": "Hodgkin 2005, WormBook — Karyotype, ploidy, and gene dosage",
    "wormbook_chromatinanalysis.md": "Askjaer, Ercan & Meister 2014, WormBook — Modern techniques for chromatin and nuclear organization analysis",
    "wormbook_dosagecomp.md": "Meyer 2005, WormBook — X-Chromosome dosage compensation",
    "wormbook_germlinechromatin.md": "Schaner & Kelly 2006, WormBook — Germline chromatin",
    "wormbook_chromatinfactors.md": "Cui & Han 2007, WormBook — Roles of chromatin factors in C. elegans development",
    "wormbook_transctrlmaternalRNAs.md": "Evans & Hunter 2005, WormBook — Translational control of maternal RNAs",
    "wormbook_embryovariation.md": "Schierenberg 2006, WormBook — Embryological variation during nematode development",
}

# --- Text cleanup config -----------------------------------------------

# Ligatures are single Unicode characters that visually represent two
# letters (e.g., "fl" as one glyph). Left alone, they break keyword
# matching and add noise to embeddings.
LIGATURE_MAP = {
    "\ufb01": "fi",
    "\ufb02": "fl",
    "\ufb00": "ff",
    "\ufb03": "ffi",
    "\ufb04": "ffl",
    "\ufb05": "ft",
    "\ufb06": "st",
}

# Curly quotes / dashes from PDF extraction, normalized to plain ASCII.
SMART_CHAR_MAP = {
    "\u2018": "'", "\u2019": "'",   # curly single quotes
    "\u201C": '"', "\u201D": '"',   # curly double quotes
    "\u2013": "-", "\u2014": "-",   # en dash, em dash
}

# PDF font-encoding artifacts: some special characters (°, ~, minus/en-dash)
# didn't survive PDF text extraction and were left as literal glyph-index
# codes instead. Confirmed via manual inspection of sawh2020_starprotocols.md
# and sawh2020_molcell.md (61 and 16 occurrences respectively) that these
# codes are consistent in meaning across both files. Order matters: longer/
# more specific codes first, in case a future added paper introduces an
# overlapping code.
PDF_ENCODING_ARTIFACT_MAP = {
    "/C14": "\u00b0",  # degree symbol
    "/C24": "~",       # approximately
    "/C0": "-",        # minus / en-dash
}

# Matches the full bioRxiv-preprint footer block, which repeats on every
# page: the "## .CC-BY 4.0 ..." header fragment immediately followed by
# the peer-review/copyright/DOI sentence. Date and DOI vary per paper,
# so those are wildcarded rather than hardcoded.
BIORXIV_FOOTER_PATTERN = re.compile(
    r"#{1,6}\s*\.CC-BY 4\.0 International licenseavailable under a\s*"
    r"\(which was not certified by peer review\) is the author/funder,?\s*"
    r"who has granted bioRxiv a license to display the preprint in perpetuity\.\s*"
    r"It is made The copyright holder for this preprint"
    r"this version posted \w+ \d{1,2},\s*\d{4}\.\s*;\s*"
    r"https://doi\.org/\S+?doi:\s*bioRxiv preprint",
    re.IGNORECASE,
)

# Citation superscripts: lowercase letter directly followed by 1-3 digits
# (optionally chained with more digits via comma/dash), immediately
# before punctuation or whitespace. E.g. "identity1." or "detection12-18."
# Deliberately does NOT match uppercase+digit (P0, P4) or hyphenated
# gene names (cec-4), since those have different shapes.
CITATION_SUPERSCRIPT_PATTERN = re.compile(
    r"(?<=[a-z])\d{1,3}(?:[,\u2013-]\d{1,3})*(?=[\s.,;)])"
)

# Hyphenated words broken across a line-wrap during PDF extraction, e.g.
# "chromo-\nsomes" or (after whitespace collapse) "chromo- somes". The
# signature is a hyphen immediately followed by whitespace between two
# lowercase letters — genuine hyphenated compounds (e.g. "cell-type")
# never have a space right after the hyphen, so this is safe to merge.
LINE_BREAK_HYPHEN_PATTERN = re.compile(r"(?<=[a-z])-\s+(?=[a-z])")


def preview_citation_strips(text: str, n: int = 30) -> list[str]:
    """Dry-run helper: show what the citation regex WOULD remove, without
    modifying anything. Inspect this output before trusting the regex."""
    matches = CITATION_SUPERSCRIPT_PATTERN.findall(text)
    print(f"  Found {len(matches)} potential citation matches. First {n}:")
    for m in matches[:n]:
        print(f"    {m!r}")
    return matches


def clean_chunk_text(text: str, strip_citations: bool = False) -> str:
    """
    Normalize text before chunking:
    - Replace ligature characters with plain-ASCII equivalents.
    - Replace curly quotes/dashes with plain ASCII equivalents.
    - Strip the repeated bioRxiv CC-BY footer line.
    - Strip markdown '##' header markers (short lines got individually
      tagged as headers by clean_markdown.py; we want the words, not
      the markup, since we're chunking by fixed size, not by section).
    - Optionally strip citation superscripts (only once the dry-run
      preview has been checked and confirmed safe).
    """
    for ligature, replacement in LIGATURE_MAP.items():
        text = text.replace(ligature, replacement)

    for smart_char, plain_char in SMART_CHAR_MAP.items():
        text = text.replace(smart_char, plain_char)

    for artifact, replacement in PDF_ENCODING_ARTIFACT_MAP.items():
        text = text.replace(artifact, replacement)

    text = BIORXIV_FOOTER_PATTERN.sub("", text)

    text = re.sub(r"#{1,6}\s*", "", text)

    if strip_citations:
        text = CITATION_SUPERSCRIPT_PATTERN.sub("", text)

    # Merge words broken across a line-wrap (must happen before the
    # general whitespace collapse below, while the hyphen+whitespace
    # signature is still intact).
    text = LINE_BREAK_HYPHEN_PATTERN.sub("", text)

    # Collapse any run of whitespace (including stray non-breaking
    # spaces) down to a single space.
    text = re.sub(r"\s+", " ", text).strip()

    return text


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE_WORDS,
               overlap: int = CHUNK_OVERLAP_WORDS) -> list[str]:
    """
    Split text into overlapping fixed-size chunks, measured in words.

    Word-based (not character-based) because word counts track roughly
    with token counts, and splitting on word boundaries avoids cutting
    a word in half.

    Overlap means the last `overlap` words of chunk N are repeated as
    the first `overlap` words of chunk N+1, so boundary content still
    appears whole in at least one chunk.
    """
    words = text.split()
    if len(words) <= chunk_size:
        return [text]

    chunks = []
    start = 0
    step = chunk_size - overlap

    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]
        chunks.append(" ".join(chunk_words))
        start += step

    return chunks


def embed_chunks(chunks: list[str], model: SentenceTransformer) -> list:
    """
    Embed a list of text chunks into vectors using the given model.

    Returns a list of numpy arrays, one per chunk, in the same order.
    `model.encode()` takes a list directly and batches internally,
    which is faster than calling it once per chunk in a loop.
    """
    return model.encode(chunks, show_progress_bar=True)


def build_metadata(filename: str, chunk_index: int) -> dict:
    """Metadata attached to each chunk in ChromaDB, used for
    attribution and traceability in search results."""
    return {
        "source_file": filename,
        "chunk_index": chunk_index,
        "citation": PAPER_CITATIONS.get(filename, filename),
    }


def build_vector_db(persist_directory: str = "chroma_db",
                     collection_name: str = "lab_papers") -> None:
    """
    Full pipeline: clean, chunk, embed, and store all papers/chapters in a
    persistent ChromaDB collection.
    """
    client = chromadb.PersistentClient(path=persist_directory)

    existing = [c.name for c in client.list_collections()]
    if collection_name in existing:
        client.delete_collection(collection_name)
    collection = client.create_collection(collection_name)

    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    for filename in FILENAMES:
        filepath = DOCUMENTS_DIR / filename
        if not filepath.exists():
            print(f"MISSING: {filename}, skipping")
            continue

        text = clean_chunk_text(filepath.read_text(encoding="utf-8"), strip_citations=True)

        # Use finer chunking for condensed WormBook chapters, since they're
        # much shorter than the primary corpus papers.
        if filename.startswith("wormbook_"):
            chunks = chunk_text(text, chunk_size=WORMBOOK_CHUNK_SIZE, overlap=WORMBOOK_CHUNK_OVERLAP)
        else:
            chunks = chunk_text(text)

        embeddings = embed_chunks(chunks, model)

        ids = [f"{filename}_{i}" for i in range(len(chunks))]
        metadatas = [build_metadata(filename, i) for i in range(len(chunks))]

        collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas,
        )

        print(f"Added {len(chunks)} chunks from {filename}")

    print(f"\nTotal chunks in collection: {collection.count()}")


if __name__ == "__main__":
    # --- Dry run: citation-superscript regex on the bioRxiv paper ---
    print("=== Citation-strip dry run (ntemos2025_biorxiv.md) ===")
    raw_text = (DOCUMENTS_DIR / "ntemos2025_biorxiv.md").read_text(encoding="utf-8")
    preview_citation_strips(raw_text)
    print()

    # --- Verify citation stripping actually happened ---
    print("=== Verifying citation strip took effect ===")
    cleaned = clean_chunk_text(raw_text, strip_citations=True)
    remaining = CITATION_SUPERSCRIPT_PATTERN.findall(cleaned)
    print(f"  Citation-like patterns remaining after cleanup: {len(remaining)}")
    if remaining:
        print(f"  First few: {remaining[:10]}")
    print()

    # --- Chunking test across all 4 papers ---
    print("=== Chunking test (all 4 papers) ===")
    for filename in FILENAMES:
        filepath = DOCUMENTS_DIR / filename
        if not filepath.exists():
            print(f"MISSING: {filename}")
            continue

        text = clean_chunk_text(filepath.read_text(encoding="utf-8"), strip_citations=True)
        chunks = chunk_text(text)

        print(f"{filename}")
        print(f"  Total words: {len(text.split())}")
        print(f"  Number of chunks: {len(chunks)}")
        print(f"  First chunk preview: {chunks[0][:150]!r}")
        print()

    # --- Build the full persistent ChromaDB collection ---
    print("=== Building ChromaDB collection ===")
    build_vector_db()