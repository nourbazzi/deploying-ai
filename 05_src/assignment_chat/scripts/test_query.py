"""
Standalone test: query the persisted ChromaDB collection built by
build_vectordb.py, without touching the ingestion pipeline.
"""

import chromadb
from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
PERSIST_DIRECTORY = "chroma_db"
COLLECTION_NAME = "lab_papers"


def query_collection(query: str, top_n: int = 3):
    """
    Embed the query with the same model used to embed the documents
    (critical: query and document embeddings must come from the same
    model, or "closeness" in vector space is meaningless), then ask
    ChromaDB for the top_n nearest chunks.
    """
    client = chromadb.PersistentClient(path=PERSIST_DIRECTORY)
    collection = client.get_collection(COLLECTION_NAME)
    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    query_embedding = model.encode(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_n,
    )

    return results


if __name__ == "__main__":
    test_queries = [
        "How does chromosome conformation change during embryo development?",
        "What is the CeSCALE algorithm?",
        "How is DNA FISH performed in C. elegans embryos?",
        "What's the general approach for multiplexed DNA FISH in C. elegans embryos?",
        "What is X-chromosome dosage compensation in C. elegans?",
        "How does the DPY-27 condensin complex work?",
        "peer review author funder",
        "cc-by international license",
    ]

    for query in test_queries:
        print(f"Query: {query!r}")
        results = query_collection(query, top_n=3)

        for i in range(len(results["ids"][0])):
            citation = results["metadatas"][0][i]["citation"]
            distance = results["distances"][0][i]
            preview = results["documents"][0][i][:150]
            print(f"  [{i+1}] {citation} (distance={distance:.3f})")
            print(f"      {preview!r}")
        print()