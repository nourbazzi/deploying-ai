"""
scripts/pdf_to_markdown.py

Converts a research paper PDF into Markdown, using pypdf (already installed
in the course environment, and the same library you used in Assignment 1)
plus simple heuristics to detect section headers -- instead of the
`unstructured` library, which pulls in a heavy chain of dependencies
(torch, onnx, image-format libraries) for something we're only using on
plain text-based academic PDFs.

Heuristic for "is this line a header?":
  - Short (fewer than ~70 characters)
  - Doesn't end in sentence-ending punctuation (. , ; :)
  - Isn't just a number (page numbers, figure numbers)
This isn't perfect -- it can occasionally misclassify a short sentence as a
header, or miss a long header -- but it's good enough as a starting point,
and you're already asked to review the output by hand in Step 6.

USAGE (from the assignment_chat/ folder):
    python scripts/pdf_to_markdown.py documents/raw/paper1.pdf documents/paper1.md
"""

import sys
import re
from pathlib import Path
from pypdf import PdfReader

MAX_HEADER_LENGTH = 70
SENTENCE_ENDINGS = (".", ",", ";", ":")


def _looks_like_header(line: str) -> bool:
    """Heuristic check for whether a line of text is likely a section header."""
    line = line.strip()
    if not line:
        return False
    if len(line) > MAX_HEADER_LENGTH:
        return False
    if line.endswith(SENTENCE_ENDINGS):
        return False
    # Pure page numbers ("12", "Page 3") aren't real headers.
    if re.fullmatch(r"(page\s*)?\d+", line, flags=re.IGNORECASE):
        return False
    return True


def pdf_to_markdown(pdf_path: str) -> str:
    """
    Extracts text page by page and reassembles it as Markdown, converting
    header-like lines into "## " headers and merging the rest into paragraphs.
    """
    reader = PdfReader(pdf_path)

    md_lines = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        raw_lines = [ln.strip() for ln in page_text.split("\n") if ln.strip()]

        paragraph_buffer = []

        def flush_paragraph():
            if paragraph_buffer:
                md_lines.append(" ".join(paragraph_buffer))
                md_lines.append("")
                paragraph_buffer.clear()

        for line in raw_lines:
            if _looks_like_header(line):
                flush_paragraph()
                md_lines.append(f"## {line}")
                md_lines.append("")
            else:
                paragraph_buffer.append(line)

        flush_paragraph()

    return "\n".join(md_lines)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python pdf_to_markdown.py <input.pdf> <output.md>")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    print(f"Converting {input_path} -> {output_path} ...")
    markdown_text = pdf_to_markdown(input_path)

    Path(output_path).write_text(markdown_text, encoding="utf-8")
    print(f"Done. Wrote {len(markdown_text)} characters to {output_path}")