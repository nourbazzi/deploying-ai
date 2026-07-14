# Tadiana

A Gradio chatbot built for Dr. Ahilya Sawh's C. elegans 3D genome architecture
lab (Department of Biochemistry, University of Toronto). Tadiana is a senior
postdoc persona who helps labmates with gene lookups, questions about the
lab's own published work, and staying current with related literature. Built
for Assignment 2 of "Deploying AI," but designed to keep working for the lab
after the course ends -- not just as a one-off deliverable.

The name is a pun on TADs (topologically associating domains), the lab's core
subject of study.

## How to run

**One-time setup, before the app will work:** the semantic search service
(Service 2) needs its ChromaDB vector store built first. This is not
committed to the repo (keeps the repo small), so it must be generated locally.

From the `assignment_chat/` directory (this matters -- the script writes
`chroma_db/` relative to wherever it's run from, and `app.py` expects to find
it in this exact folder):

**PowerShell (Windows):**
```powershell
cd 05_src\assignment_chat
uv run scripts\build_vectordb.py
```

**bash (macOS/Linux):**
```bash
cd 05_src/assignment_chat
uv run scripts/build_vectordb.py
```

This reads the source documents from `../documents`, cleans and chunks them,
embeds everything locally, and writes a persistent ChromaDB collection to
`./chroma_db`. It prints per-document chunk counts and a total as it runs --
expect roughly 165 chunks total across the 11-document corpus. This only
needs to be run once (or again if the source documents change).

**Then, launch the app itself:**

**PowerShell (Windows):**
```powershell
uv run app.py
```

**bash (macOS/Linux):**
```bash
uv run app.py
```

Gradio will print a local URL (typically `http://127.0.0.1:7860`) -- open
that in a browser to chat with Tadiana.

**Environment:** this expects the course's standard `.env`/`.secrets` setup
(providing `API_GATEWAY_KEY` and `USE_GATEWAY=TRUE`), loaded from one level
above `assignment_chat/` -- i.e. `05_src/.env` and `05_src/.secrets` -- same
location the course notebooks already use. No additional packages need
installing beyond the course's standard environment.

## Services

### Service 1 -- Gene lookup
Looks up C. elegans genes via the Ensembl REST API. Defaults to C. elegans
when a species isn't specified, since that's virtually always what's meant
in this lab's context.

### Service 2 -- Semantic search over the lab's corpus
Semantic search over a ChromaDB vector store built from 11 lab documents (4
papers + 7 WormBook chapters), covering chromosome conformation, TADs,
compartments, FISH protocols, and CeSCALE.

**Embedding process:** each document is cleaned (see "Corpus cleanup" below),
split into overlapping chunks, and embedded with `all-MiniLM-L6-v2`
(sentence-transformers, run locally). Regular corpus documents use a chunk
size of 500 words; WormBook chapters use a smaller 200-word chunk size, since
they're much shorter and a 500-word chunk size diluted retrieval quality
(verified empirically). Embeddings are generated **locally**, not through the
course's OpenAI embeddings gateway -- a deliberate choice, so the index can
be rebuilt by any labmate after the course's infrastructure disappears,
without needing course credentials.

**Corpus cleanup:** the raw PDF-to-markdown conversion introduced three
categories of artifacts that were contaminating retrieval, all found and
fixed with before/after verification against real ChromaDB query results:
1. **bioRxiv footer boilerplate** -- replaced a brittle exact-string match
   with a regex (`BIORXIV_FOOTER_PATTERN`) matching the full repeating
   footer block (license + peer-review + copyright + DOI, with the date/DOI
   wildcarded).
2. **Hi-C figure/table numeric artifacts** -- manually removed from the
   affected source file, since these were too instance-specific to trust to
   an automated pattern.
3. **PDF font-encoding artifacts** -- some source PDFs encoded special
   characters as literal codes (`/C14`, `/C24`, `/C0`) instead of the actual
   character; mapped these back to their real characters (`/C14`->degree
   sign, `/C24`->tilde, `/C0`->hyphen) via a lookup table applied during
   cleaning.

Re-ingesting after these fixes dropped the total chunk count from ~203 to
165 -- expected, since less noise text needed its own chunk slots. All three
fixes were verified live against the rebuilt collection before moving on.

### Service 3 -- Recent literature search + cross-referencing
Searches PubMed (via NCBI E-utilities, unauthenticated) for literature from
the last 2 years, then cross-references each result against Service 2's
corpus to surface how new findings connect to the lab's own prior work.

**Design decisions:**
- **Single combined tool**, not two sequential tool calls (search PubMed,
  then separately cross-reference) -- matches the pattern of Services 1/2,
  and avoids relying on the model to reliably chain two tool calls together.
- **Query construction ("Option C")**: rather than hardcoding search terms or
  making a second LLM call to construct the query, domain phrases were
  extracted from the corpus itself via frequency-based n-gram extraction,
  then manually curated into a fixed phrase list. User questions are matched
  against this list; matched phrases get PubMed's `[Title/Abstract]` field
  tag and quoting, since testing showed PubMed's free-text search silently
  AND-collapses queries with too many unquoted terms to zero results.
  Leftover words are filtered against a stopword list for the same reason.
- **Cross-referencing**: each PubMed result's title+abstract is embedded with
  the same `all-MiniLM-L6-v2` model used for the corpus, then queried against
  the Service 2 ChromaDB collection. A distance threshold of `< 1.0` is
  treated as "related enough to mention." This was calibrated against one
  real test batch and may need adjustment as it's used more broadly.
- **Explicit status field** (`"results"` / `"no_results"` / `"error"`) in the
  return payload, rather than an ambiguous empty list -- intended to stop the
  model from either crashing or hallucinating a plausible-sounding non-answer
  when nothing is found.
- PubMed occasionally returns `"[Not Available]"` as a literal article title
  for some records (confirmed via raw XML inspection -- genuinely PubMed's
  own data quirk, not a parsing bug on our end); these are filtered out, which
  means `status: "results"` can still come back with an empty `articles` list.

## Known limitations

- **Persona voice degrades under multi-item synthesis.** Tadiana is
  instructed throughout to sound like a specific person talking to a
  labmate, not a neutral summary of retrieved text -- and this holds up
  well for single-fact lookups (`lookup_gene`, and `search_lab_papers` when
  it returns 1-2 chunks). It's noticeably weaker for `search_recent_literature`,
  which can return several full abstracts at once: even after adding hard
  formatting rules (no bullet points/numbered lists, cap at 2 articles, always
  include a PubMed link and any related corpus paper) that were reliably
  followed, the actual sentence-level phrasing still slips into
  academic-summary register ("the authors discuss...", "is titled...") rather
  than Tadiana's own voice. Structural rules (format, count, required content)
  proved much more reliable to enforce via the system prompt than tone/voice
  rules, which seem to lose out to the model's strong prior toward
  academic-summary phrasing once it's synthesizing more than one dense source
  at a time.
- **Occasional persona-rule violations under load.** In testing, one
  `search_recent_literature` response ended with a follow-up offer ("let me
  know!"), despite an explicit system-prompt rule against this. Same
  underlying pattern as above -- rules compete for adherence, and structural/
  factual rules seem to win out over softer tone rules when the model is
  juggling more content at once.
- **Broad queries can pull in irrelevant results.** Because Service 3's query
  construction only quotes phrases it recognizes from the curated domain list,
  a question that doesn't happen to contain one of those phrases (e.g. "any
  new papers on genome organization?") can fall back to a single generic
  search term with no domain anchor, occasionally surfacing genuinely
  unrelated PubMed hits (e.g. a mitochondrial genome paper about parasitic
  protists, matched purely on the literal phrase "genome organization"). The
  model has so far been reasonably good at silently filtering these out
  itself when picking which results to mention, but the underlying query
  isn't as targeted as it could be for broad/generic questions.
- **PubMed's `sort=date` sorts by Entrez date** (when the record was added/
  updated in PubMed), not necessarily true publication date -- results may
  not appear in strict chronological order by publication date. This is an
  NCBI API behavior, not a bug in this code.

## Infrastructure note
Development was done on Windows with the project folder synced via OneDrive,
which caused `.venv` hardlink/file-lock conflicts with `uv`. Fixed by
relocating the actual virtual environment outside the OneDrive-synced folder
and creating a directory junction (`.venv` -> the real location), so every
tool resolves `.venv` normally while OneDrive never sees real venv file
contents to lock.