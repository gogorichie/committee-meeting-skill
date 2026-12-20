#!/usr/bin/env python3
"""Build a good and a broken fictional minutes DOCX and check validate_docx.py on both.

Run the tests:            python3 tests/test_validate_docx.py
Write samples to render:  python3 tests/test_validate_docx.py --write output/samples
"""
import sys
import tempfile
import unittest
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills/committee-meeting-skill/scripts"))
import validate_docx  # noqa: E402

DATE = "May 5, 2026"
TOPICS = [
    ("Garden beds", "Members reviewed the spring planting plan. No decision was made. Jo Bell will share a seed list by May 12."),
    ("Tool shed", "Sam Ortiz moved, and Lee Hill seconded, to recommend a new shed lock at $85. The motion passed with five in favor and none opposed. The chair will send the recommendation to the board."),
]


def set_font(style, size, bold=None):
    style.font.name = "Calibri"
    style.element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    style.font.size = Pt(size)
    style.font.color.rgb = RGBColor(0, 0, 0)
    if bold is not None:
        style.font.bold = bold


def add_page_field(paragraph):
    run = paragraph.add_run()
    for kind, text in (("begin", None), (None, " PAGE "), ("end", None)):
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        else:
            el = OxmlElement("w:instrText")
            el.text = text
        run._r.append(el)
    return run


def build_good(path, pages=1):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    sec.top_margin = sec.bottom_margin = Inches(0.65)
    sec.left_margin = sec.right_margin = Inches(0.75)

    normal = doc.styles["Normal"]
    set_font(normal, 11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.0
    title = doc.styles["Title"]
    set_font(title, 20)
    title.element.pPr.remove(title.element.pPr.find(qn("w:pBdr")))
    for side in ("ascii", "hAnsi", "eastAsia", "cs"):
        title.element.rPr.rFonts.attrib.pop(qn(f"w:{side}Theme"), None)
    heading = doc.styles["Heading 1"]
    set_font(heading, 12, bold=True)
    for side in ("ascii", "hAnsi", "eastAsia", "cs"):
        heading.element.rPr.rFonts.attrib.pop(qn(f"w:{side}Theme"), None)
    heading.paragraph_format.space_before = Pt(8)
    heading.paragraph_format.space_after = Pt(4)
    footer_style = doc.styles["Footer"]
    set_font(footer_style, 9)

    doc.add_paragraph("Maple Street Garden Club Meeting Minutes", style="Title")
    doc.add_paragraph(f"Maple Street Garden Club · {DATE} · Draft for review")
    for page in range(pages):
        doc.add_paragraph("Old business" if page == 0 else f"Continued business {page}", style="Heading 1")
        for label, text in TOPICS * (6 if pages > 1 else 1):
            p = doc.add_paragraph()
            p.add_run(f"{label}. ").bold = True
            p.add_run(text)

    foot = sec.footer.paragraphs[0]
    foot.style = footer_style
    foot.add_run(f"Draft for review · {DATE} · Page ")
    add_page_field(foot)
    doc.save(path)


def build_broken(path):
    """Breaks each rule a careless python-docx file tends to break."""
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Inches(11.69), Inches(8.27)  # A4, landscape
    p = doc.add_paragraph("Maple Street Garden Club Meeting Minutes")  # plain paragraph, not Title
    p.runs[0].font.size = Pt(16)
    p.runs[0].underline = True
    doc.add_paragraph(f"Maple Street Garden Club · {DATE} · Draft for review")
    doc.add_paragraph("Old business", style="Heading 1")  # inherited 14 pt blue theme heading
    body = doc.add_paragraph("Garden beds. Members reviewed the plan.")
    body.runs[0].font.name = "Arial"
    body.paragraph_format.line_spacing = 1.5
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    sec.footer.paragraphs[0].text = "Maple Street Garden Club"  # no date, page or draft label
    doc.save(path)


class ValidateDocx(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def test_good_sample_passes(self):
        build_good(self.tmp / "good.docx")
        self.assertEqual(validate_docx.check(self.tmp / "good.docx", DATE), [])

    def test_long_sample_passes(self):
        build_good(self.tmp / "long.docx", pages=4)
        self.assertEqual(validate_docx.check(self.tmp / "long.docx", DATE), [])

    def test_wrong_date_fails(self):
        build_good(self.tmp / "good.docx")
        errors = validate_docx.check(self.tmp / "good.docx", "May 6, 2026")
        self.assertEqual(len(errors), 1)
        self.assertIn('meeting date "May 6, 2026" not found', errors[0])

    def test_broken_sample_reports_each_problem(self):
        build_broken(self.tmp / "broken.docx")
        report = "\n".join(validate_docx.check(self.tmp / "broken.docx"))
        for expected in [
            "page is 11.69 x 8.27 in; use Letter",
            "page is landscape",
            "top margin is 1.00 in; use 0.65 in",
            "left margin is 1.25 in; use 0.75 in",
            "uses style 'Normal'; use Word's Title style",
            "title: size is 16 pt; use 20 pt",
            "title is underlined",
            "font is Cambria; use Calibri",  # theme body font from the default template
            "size is 14 pt; use 12 pt",
            "color is #365F91; use black",
            "font is Arial",
            "line spacing is not single",
            "no page number field",
            "no meeting date",
            "no draft label",
            "text is 11 pt; use 9 pt",
            "page break right after another",
            "ends with a page break",
        ]:
            self.assertIn(expected, report)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--write"]:
        out = Path(sys.argv[2] if len(sys.argv) > 2 else "output/samples")
        out.mkdir(parents=True, exist_ok=True)
        build_good(out / "good.docx")
        build_good(out / "long.docx", pages=4)
        build_broken(out / "broken.docx")
        print(f"Wrote good.docx, long.docx and broken.docx to {out}")
    else:
        unittest.main()
