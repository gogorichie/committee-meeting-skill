#!/usr/bin/env python3
"""Check a minutes DOCX against references/format.md.

Usage: python3 validate_docx.py minutes.docx [--date "May 5, 2026"] [--draft]

Checks page size, orientation, margins, effective fonts, sizes, spacing,
title and heading styles, and the footer's date, page number and draft label.
It reads style inheritance, so a font set only in a style still counts.
It does not limit page count: material business may run past two pages.
It cannot see clipping or awkward breaks; render the pages for that.
Exits 1 and prints one line per problem when the file does not match.
Needs python-docx (pip install python-docx).
"""
import argparse
import re
import sys

from docx import Document
from docx.oxml.ns import qn

FONTS = {"Calibri", "Carlito"}
BLACK = {None, "auto", "000000"}
PAGE = (8.5, 11.0)
MARGINS = {"top": 0.65, "bottom": 0.65, "left": 0.75, "right": 0.75}
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
DATE_RE = re.compile(rf"\b(({MONTHS})\s+\d{{1,2}},\s+\d{{4}}|\d{{4}}-\d{{2}}-\d{{2}}|\d{{1,2}}/\d{{1,2}}/\d{{4}})\b")


class Styles:
    """Resolve effective run and paragraph properties through style inheritance."""

    def __init__(self, doc):
        root = doc.styles.element
        self.r_default = root.find(f"{qn('w:docDefaults')}/{qn('w:rPrDefault')}/{qn('w:rPr')}")
        self.p_default = root.find(f"{qn('w:docDefaults')}/{qn('w:pPrDefault')}/{qn('w:pPr')}")
        self.theme = {}
        for rel in doc.part.rels.values():
            if rel.reltype.endswith("/theme"):
                xml = rel.target_part.blob.decode("utf-8", "ignore")
                for kind in ("major", "minor"):
                    m = re.search(rf"<a:{kind}Font>\s*<a:latin typeface=\"([^\"]*)\"", xml)
                    if m:
                        self.theme[kind] = m.group(1)

    @staticmethod
    def chain(style):
        while style is not None:
            yield style.element
            style = style.base_style

    def run_sources(self, par, run=None):
        srcs = []
        if run is not None:
            srcs.append(run._r.rPr)
            if run.style is not None and run.style.style_id != "DefaultParagraphFont":
                srcs += [s.rPr for s in self.chain(run.style)]
        srcs += [s.rPr for s in self.chain(par.style)]
        srcs.append(self.r_default)
        return [s for s in srcs if s is not None]

    def par_sources(self, par):
        srcs = [par._p.pPr] + [s.pPr for s in self.chain(par.style)] + [self.p_default]
        return [s for s in srcs if s is not None]

    @staticmethod
    def attr(srcs, tag, *names):
        for s in srcs:
            el = s.find(qn(tag))
            if el is not None:
                for n in names:
                    if el.get(qn(n)) is not None:
                        return n, el.get(qn(n))
        return None, None

    @staticmethod
    def element(srcs, tag):
        for s in srcs:
            el = s.find(qn(tag))
            if el is not None:
                return el
        return None

    def font(self, srcs):
        name, val = self.attr(srcs, "w:rFonts", "w:ascii", "w:asciiTheme")
        if name == "w:asciiTheme":
            return self.theme.get("major" if val.startswith("major") else "minor", f"theme {val}")
        return val

    def size(self, srcs):
        _, val = self.attr(srcs, "w:sz", "w:val")
        return int(val) / 2 if val else 10.0  # Word's built-in default is 10 pt

    def on(self, srcs, tag):
        el = self.element(srcs, tag)
        return el is not None and el.get(qn("w:val"), "true") not in ("false", "0", "off")

    def color(self, srcs):
        return self.attr(srcs, "w:color", "w:val")[1]

    def underline(self, srcs):
        val = self.attr(srcs, "w:u", "w:val")[1]
        return val not in (None, "none")

    def spacing(self, psrcs, side):
        val = self.attr(psrcs, "w:spacing", f"w:{side}")[1]
        return int(val) / 20 if val else 0.0

    def single(self, psrcs):
        _, line = self.attr(psrcs, "w:spacing", "w:line")
        _, rule = self.attr(psrcs, "w:spacing", "w:lineRule")
        return line is None or (int(line) == 240 and rule in (None, "auto"))


def fmt(n):
    return f"{n:g}"


def check(path, date=None, draft=None):
    doc = Document(path)
    st = Styles(doc)
    errors = []

    for i, sec in enumerate(doc.sections, 1):
        where = f"section {i}"
        w, h = sec.page_width.inches, sec.page_height.inches
        if (round(w, 2), round(h, 2)) != PAGE:
            errors.append(f"{where}: page is {w:.2f} x {h:.2f} in; use Letter, 8.5 x 11 in.")
        if w > h:
            errors.append(f"{where}: page is landscape; use portrait.")
        for side, want in MARGINS.items():
            got = getattr(sec, f"{side}_margin").inches
            if abs(got - want) > 0.01:
                errors.append(f"{where}: {side} margin is {got:.2f} in; use {want} in.")

    pars = [p for p in doc.paragraphs if p.text.strip()]
    if not pars:
        return ["document: no text found."]
    if draft is None:
        draft = any("draft" in p.text.lower() for p in pars[:3])

    title = pars[0]
    where = f'title "{title.text[:40]}"'
    if title.style.name != "Title":
        errors.append(f"{where}: uses style '{title.style.name}'; use Word's Title style.")
    if st.element(st.par_sources(title), "w:pBdr") is not None:
        errors.append(f"{where}: has a border line; remove the inherited Title border.")

    for n, par in enumerate(pars, 1):
        is_title = par is title
        is_heading = par.style.name.startswith("Heading")
        where = "title" if is_title else f'paragraph {n} "{par.text[:40]}"'
        psrcs = st.par_sources(par)
        if is_heading:
            want_before, want_after = 8, 4
        elif is_title:
            want_before = want_after = None
        else:
            want_before, want_after = None, 6
        if not st.single(psrcs):
            errors.append(f"{where}: line spacing is not single.")
        if want_after is not None and st.spacing(psrcs, "after") != want_after:
            errors.append(f"{where}: {fmt(st.spacing(psrcs, 'after'))} pt after; use {want_after} pt.")
        if want_before is not None and st.spacing(psrcs, "before") != want_before:
            errors.append(f"{where}: {fmt(st.spacing(psrcs, 'before'))} pt before; use {want_before} pt.")

        want_size = 20 if is_title else 12 if is_heading else 11
        seen = set()
        for run in par.runs:
            if not run.text.strip():
                continue
            rs = st.run_sources(par, run)
            font, size = st.font(rs), st.size(rs)
            problems = []
            if font not in FONTS:
                problems.append(f"font is {font}; use Calibri (or Carlito)")
            if size != want_size:
                problems.append(f"size is {fmt(size)} pt; use {want_size} pt")
            if (is_title or is_heading) and st.color(rs) not in BLACK:
                problems.append(f"color is #{st.color(rs)}; use black")
            if is_title and st.underline(rs):
                problems.append("title is underlined; remove the underline")
            if is_heading and not st.on(rs, "w:b"):
                problems.append("heading is not bold")
            for p in problems:
                if p not in seen:
                    seen.add(p)
                    errors.append(f"{where}: {p}.")

    for i, sec in enumerate(doc.sections, 1):
        footer = sec.footer
        where = f"section {i} footer"
        if i > 1 and footer.is_linked_to_previous:
            continue
        xml = footer._element.xml
        text = " ".join(p.text for p in footer.paragraphs)
        if not re.search(r'w:instr="\s*PAGE\b|<w:instrText[^>]*>\s*PAGE\b', xml):
            errors.append(f"{where}: no page number field; insert a PAGE field.")
        if date and date not in text:
            errors.append(f'{where}: meeting date "{date}" not found; footer reads "{text.strip()}".')
        elif not date and not DATE_RE.search(text):
            errors.append(f'{where}: no meeting date; footer reads "{text.strip()}".')
        if draft and "draft" not in text.lower():
            errors.append(f"{where}: the document is a draft but the footer has no draft label.")
        if not draft and "draft" in text.lower():
            errors.append(f"{where}: footer says draft but the document is not marked as a draft.")
        for p in footer.paragraphs:
            for run in p.runs:
                if run.text.strip() and st.size(st.run_sources(p, run)) != 9:
                    errors.append(f"{where}: text is {fmt(st.size(st.run_sources(p, run)))} pt; use 9 pt.")
                    break

    # Page breaks with nothing between them, or at the very end, leave blank pages.
    body = doc.element.body
    last_break = None
    for k, p in enumerate(body.iter(qn("w:p"))):
        has_text = any(t.text and t.text.strip() for t in p.iter(qn("w:t")))
        breaks = [b for b in p.iter(qn("w:br")) if b.get(qn("w:type")) == "page"]
        if breaks and last_break is not None and not has_text:
            errors.append(f"body paragraph {k + 1}: page break right after another; this makes a blank page.")
        if has_text:
            last_break = None
        if breaks:
            last_break = k
    if last_break is not None:
        errors.append("document end: ends with a page break; this makes a blank last page.")

    return errors


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("docx")
    ap.add_argument("--date", help="meeting date exactly as the footer should show it")
    ap.add_argument("--draft", action="store_true", default=None, help="require a draft label (detected from the top of the document if left out)")
    args = ap.parse_args(argv)
    errors = check(args.docx, args.date, args.draft)
    for e in errors:
        print(f"{args.docx}: {e}")
    if not errors:
        print(f"{args.docx}: OK, matches references/format.md. Pages still need a visual check.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
