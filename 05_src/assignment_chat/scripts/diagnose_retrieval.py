"""
Diagnostic: check whether a specific expected source shows up in retrieval
results when top_n is expanded, to distinguish "ranked too low" from
"genuinely missing/broken" retrieval problems.
"""

from test_query import query_collection

QUERY = "How does the DPY-27 condensin complex work?"
TOP_N = 10
EXPECTED_SOURCE_SUBSTRING = "dosage compensation"

results = query_collection(QUERY, top_n=TOP_N)

print(f"Query: {QUERY!r}")
print(f"Checking top {TOP_N} results for a source containing {EXPECTED_SOURCE_SUBSTRING!r}\n")

found = False
for i in range(len(results["ids"][0])):
    citation = results["metadatas"][0][i]["citation"]
    distance = results["distances"][0][i]
    preview = results["documents"][0][i][:150]
    marker = " <-- MATCH" if EXPECTED_SOURCE_SUBSTRING.lower() in citation.lower() else ""
    print(f"  [{i+1}] {citation} (distance={distance:.3f}){marker}")
    print(f"      {preview!r}")
    if marker:
        found = True

print()
if found:
    print("Expected source WAS found in expanded results -- ranking/dilution issue, not missing content.")
else:
    print("Expected source NOT found even at top_n=10 -- worth checking embedding/ingestion for that file.")