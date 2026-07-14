"""
Dry-run test for PDF_ENCODING_ARTIFACT_MAP, before wiring into
clean_chunk_text() in build_vectordb.py.
"""

PDF_ENCODING_ARTIFACT_MAP = {
    "/C14": "\u00b0",
    "/C24": "~",
    "/C0": "-",
}

SAMPLES = [
    "the end of a 2/C14C extension step",
    "m 60/C14C\u2013100/C14C( 7 8/C14C",
    "a pool, where up to /C241f m o lo f each olig",
    "store at /C020/C14C",
    "he vertex of TAD (n /C0 1)-TAD(n)-TAD(n + 1",
    "difference ( cec-4 /C0 wild-type [WT]) of",
    "this idea, chrI is /C2415 Mb, and showed less",
    "Transfer /C2450 adult C. elegans in",
]

if __name__ == "__main__":
    for sample in SAMPLES:
        cleaned = sample
        for code, replacement in PDF_ENCODING_ARTIFACT_MAP.items():
            cleaned = cleaned.replace(code, replacement)
        print(f"BEFORE: {sample!r}")
        print(f"AFTER:  {cleaned!r}")
        print()
        