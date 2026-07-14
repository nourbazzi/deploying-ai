"""
Standalone test: cross-reference real PubMed hits against the existing
Service 2 ChromaDB collection, to see actual distance values before
picking a "this relates to a corpus paper" threshold.

Uses the 5 real articles already confirmed to come back for the
"dosage compensation and condensin" query in literature_search.py,
so we're testing against real data, not synthetic examples.

Run: uv run python scripts/test_crossref.py
"""

import chromadb
from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
PERSIST_DIRECTORY = "chroma_db"
COLLECTION_NAME = "lab_papers"

# Real articles returned by search_recent_literature() for
# "Any recent papers on dosage compensation and condensin?"
# (titles only for now -- abstracts would give richer embeddings,
# but titles alone are enough to see the shape of the distances first)
TEST_ARTICLES = [
    {
        "pmid": "41897322",
        "title": "Establishment and Maintenance of Repressed Chromatin States on Dosage-Compensated Sex Chromosomes",
    },
    {
        "pmid": "41841690",
        "title": "Condensin IDC has a functional ATPase that is required for X-Chromosome dosage compensation in C. elegans",
    },
    {
        "pmid": "41529373",
        "title": "Chromosome organization by Structural Maintenance of Chromosomes complexes in C. elegans",
    },
    {
        "pmid": "41137462",
        "title": "Parallel Evolution of X Chromosome-Specific Structural Maintenance of Chromosomes Complexes in Two Nematode Lineages",
    },
]


def query_collection_for_article(title: str, collection, model, top_n: int = 3):
    embedding = model.encode(title)
    results = collection.query(query_embeddings=[embedding], n_results=top_n)
    return results


if __name__ == "__main__":
    client = chromadb.PersistentClient(path=PERSIST_DIRECTORY)
    collection = client.get_collection(COLLECTION_NAME)
    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    for article in TEST_ARTICLES:
        print(f"PMID {article['pmid']}: {article['title']}")
        results = query_collection_for_article(article["title"], collection, model)

        for i in range(len(results["ids"][0])):
            citation = results["metadatas"][0][i]["citation"]
            distance = results["distances"][0][i]
            preview = results["documents"][0][i][:120]
            print(f"  [{i+1}] {citation} (distance={distance:.3f})")
            print(f"      {preview!r}")
        print()