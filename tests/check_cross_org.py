#!/usr/bin/env python3
"""Flag names and details that leaked from one fictional organization into another's draft.

Usage: python3 tests/check_cross_org.py DRAFT_DIR

Name each draft after its scenario, such as DRAFT_DIR/hoa-board.md or hoa-board.docx.
Each tests/expected/<scenario>.md lists its own terms under "## Unique terms".
A draft fails when it contains a term that belongs to a different scenario.
"""
import re
import sys
from pathlib import Path

EXPECTED = Path(__file__).resolve().parent / "expected"


def unique_terms():
    terms = {}
    for path in sorted(EXPECTED.glob("*.md")):
        section = path.read_text(encoding="utf-8").split("## Unique terms", 1)
        if len(section) == 2:
            terms[path.stem] = re.findall(r"^- (.+?)\s*$", section[1], re.M)
    return terms


def draft_text(path):
    if path.suffix == ".docx":
        from docx import Document

        doc = Document(path)
        parts = [p.text for p in doc.paragraphs]
        for sec in doc.sections:
            parts += [p.text for p in sec.header.paragraphs + sec.footer.paragraphs]
        return "\n".join(parts)
    return path.read_text(encoding="utf-8")


def leaks(draft_dir):
    terms = unique_terms()
    found = []
    drafts = [p for p in sorted(Path(draft_dir).iterdir()) if p.stem in terms and p.suffix in (".md", ".txt", ".docx")]
    for draft in drafts:
        text = draft_text(draft).lower()
        for other, words in terms.items():
            if other != draft.stem:
                found += [f"{draft.name}: contains '{w}' from {other}" for w in words if w.lower() in text]
    return drafts, found


def main(draft_dir):
    drafts, found = leaks(draft_dir)
    if not drafts:
        print(f"{draft_dir}: no drafts named after a scenario in tests/expected/")
        return 1
    for line in found:
        print(line)
    if not found:
        print(f"OK: no cross-organization terms in {len(drafts)} drafts.")
    return 1 if found else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
