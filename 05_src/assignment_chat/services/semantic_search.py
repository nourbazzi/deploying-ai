"""
Service 2: Semantic search over the lab's paper corpus using ChromaDB.
Follows the same function-calling pattern as services/gene_lookup.py —
a TOOL schema dict + a plain Python function that executes it.
"""

import chromadb
from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
PERSIST_DIRECTORY = "chroma_db"
COLLECTION_NAME = "lab_papers"

# Loaded once at import time, not per-call — loading the model and
# opening the ChromaDB connection on every single tool call would be
# slow. Both are safe to reuse across calls within one app session.
_model = SentenceTransformer(EMBEDDING_MODEL_NAME)
_client = chromadb.PersistentClient(path=PERSIST_DIRECTORY)
_collection = _client.get_collection(COLLECTION_NAME)


SEMANTIC_SEARCH_TOOL = {
    "type": "function",
    "name": "search_lab_papers",
    "description": (
        "Search the lab's corpus of C. elegans chromosome architecture "
        "papers using semantic search. Use this when the user asks a "
        "research question that could be answered by the lab's own "
        "published papers or preprint, e.g. about chromosome "
        "conformation, TADs, compartments, FISH protocols, or CeSCALE. "
        "IMPORTANT: pass the query as a full, specific phrase using the "
        "same terminology the user used -- do not compress or shorten "
        "the user's question into a few keywords, since retrieval "
        "quality is sensitive to exact phrasing. If the user asks "
        "'what's the general approach for multiplexed DNA FISH in "
        "C. elegans embryos', pass that full phrase, not just "
        "'DNA FISH C. elegans embryos'."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": (
                    "The user's research question, as close to their "
                    "original phrasing as possible. Do not summarize "
                    "or shorten it."
                ),
            }
        },
        "required": ["query"],
        "additionalProperties": False,
    },
    "strict": True,
}


def search_lab_papers(query: str, top_n: int = 2, max_chars_per_chunk: int = 500) -> str:
    """
    Embed the query and retrieve the top_n most relevant chunks from
    the lab paper corpus. Returns a formatted string (not raw JSON),
    since this becomes the function_call_output the model reads to
    compose its final answer.

    top_n defaults to 2 (down from 3) and each chunk is truncated to
    max_chars_per_chunk -- less raw material for the model to synthesize
    seems to help it hold onto persona/voice instructions better,
    based on observed testing (see README).
    """
    query_embedding = _model.encode(query)

    results = _collection.query(
        query_embeddings=[query_embedding],
        n_results=top_n,
    )

    if not results["ids"][0]:
        return "No relevant results found in the lab paper corpus."

    formatted = []
    for i in range(len(results["ids"][0])):
        citation = results["metadatas"][0][i]["citation"]
        text = results["documents"][0][i][:max_chars_per_chunk]
        formatted.append(f"[Source: {citation}]\n{text}")

    return "\n\n---\n\n".join(formatted)