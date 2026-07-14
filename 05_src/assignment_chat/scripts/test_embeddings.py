"""
Standalone sanity check for sentence-transformers, before wiring it
into the full build_vectordb.py pipeline. Run this alone first so any
install/download issues are easy to isolate.
"""

from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

print(f"Loading model: {MODEL_NAME}")
print("(First run downloads the model, ~90MB — may take a minute.)")

model = SentenceTransformer(MODEL_NAME)

test_sentence = "Chromosome conformation changes during C. elegans embryogenesis."
embedding = model.encode(test_sentence)

print(f"\nSentence: {test_sentence!r}")
print(f"Embedding shape: {embedding.shape}")
print(f"First 5 values: {embedding[:5]}")