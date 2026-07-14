"""
Dry-run test for the new BIORXIV_FOOTER_PATTERN regex, before wiring
it into clean_chunk_text() in build_vectordb.py.

Tests against a real snippet copied from ntemos2025_biorxiv.md, to
confirm:
  1. Both footer occurrences are fully removed.
  2. Real content immediately adjacent to the footer (e.g. the
     "## 1 Introduction" header) survives untouched.

Run: uv run python scripts/test_footer_regex.py
"""

import re

BIORXIV_FOOTER_PATTERN = re.compile(
    r"#{1,6}\s*\.CC-BY 4\.0 International licenseavailable under a\s*"
    r"\(which was not certified by peer review\) is the author/funder,?\s*"
    r"who has granted bioRxiv a license to display the preprint in perpetuity\.\s*"
    r"It is made The copyright holder for this preprint"
    r"this version posted \w+ \d{1,2},\s*\d{4}\.\s*;\s*"
    r"https://doi\.org/\S+?doi:\s*bioRxiv preprint",
    re.IGNORECASE,
)

# Real snippet copied from ntemos2025_biorxiv.md (raw, pre-cleaning),
# containing two footer occurrences and the content around them.
SAMPLE_TEXT = """transcriptome during embryogenesis. Keywords: 3D genome, Single-molecule analysis, Lineage, Transcription, Embryogenesis

## .CC-BY 4.0 International licenseavailable under a

(which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made The copyright holder for this preprintthis version posted October 23, 2025. ; https://doi.org/10.1101/2025.10.22.684035doi: bioRxiv preprint

## 1 Introduction

Animal development is controlled by gene regulation at the epigenetic, transcriptional, and post-transcriptional levels, all intricately orchestrated in space and time. Chromatin factors and epigenetic mechanisms stabilize gene expression programs and canalize cell type identities1. One recently appreciated mode of epigenetic regulation arises from the physical arrangement of chromosomal DNA in the nucleus, which can provide a tunable layer of gene regulation during development2.

## .CC-BY 4.0 International licenseavailable under a

(which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made The copyright holder for this preprintthis version posted October 23, 2025. ; https://doi.org/10.1101/2025.10.22.684035doi: bioRxiv preprint

timepoints and observing the cell divisions is required29–33. The output of these methods often requires manual curation"""


if __name__ == "__main__":
    matches = BIORXIV_FOOTER_PATTERN.findall(SAMPLE_TEXT)
    print(f"Number of footer occurrences matched: {len(matches)}\n")

    cleaned = BIORXIV_FOOTER_PATTERN.sub("", SAMPLE_TEXT)

    print("=" * 70)
    print("CLEANED OUTPUT:")
    print("=" * 70)
    print(cleaned)
    print()

    # Sanity checks: things that MUST still be present after cleaning.
    checks = {
        "'## 1 Introduction' header survives": "## 1 Introduction" in cleaned,
        "'Keywords: 3D genome' survives": "Keywords: 3D genome" in cleaned,
        "'timepoints and observing' survives": "timepoints and observing" in cleaned,
        "No 'CC-BY' text remains": "CC-BY" not in cleaned,
        "No 'copyright holder' text remains": "copyright holder" not in cleaned,
        "No 'granted bioRxiv' text remains": "granted bioRxiv" not in cleaned,
    }

    print("=" * 70)
    print("SANITY CHECKS:")
    print("=" * 70)
    all_passed = True
    for description, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {description}")
        if not passed:
            all_passed = False

    print()
    print("ALL CHECKS PASSED" if all_passed else "SOME CHECKS FAILED — inspect output above")