#!/usr/bin/env python3
"""Extract text from a book (PDF, EPUB, DOCX, MD/TXT) with location markers.

Usage:
    python extract_book.py BOOK_FILE --out OUTDIR [--first N --last M]

Writes:
    OUTDIR/pages.jsonl   one JSON object per page/section: {"loc": int, "text": str}
                         loc = PDF page number (1-based) for PDFs, section index otherwise
    OUTDIR/toc.json      embedded table of contents if any: [{"level", "title", "loc"}]
    OUTDIR/book.md       all text concatenated with "<!-- loc N -->" markers (easy to grep)

PDF backends tried in order: PyMuPDF (fitz), pdfplumber, pdftotext (poppler).
Only the standard library is needed for EPUB, DOCX, MD and TXT.
DOCX equations (Word OMML) are not extracted: rebuild formulas from the source text.
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET


# ---------------------------------------------------------------- PDF
def pdf_pages(path, first, last):
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(path)
        n = doc.page_count
        toc = [{"level": l, "title": t, "loc": p} for l, t, p in doc.get_toc()]
        lo, hi = first or 1, min(last or n, n)
        pages = [(i, doc[i - 1].get_text("text")) for i in range(lo, hi + 1)]
        return pages, toc, "pymupdf"
    except ImportError:
        pass
    try:
        import pdfplumber
        toc = []
        with pdfplumber.open(path) as pdf:
            n = len(pdf.pages)
            lo, hi = first or 1, min(last or n, n)
            pages = [(i, pdf.pages[i - 1].extract_text() or "") for i in range(lo, hi + 1)]
        toc = pypdf_outline(path)
        return pages, toc, "pdfplumber"
    except ImportError:
        pass
    if shutil.which("pdftotext"):
        args = ["pdftotext", "-layout"]
        if first:
            args += ["-f", str(first)]
        if last:
            args += ["-l", str(last)]
        out = subprocess.run(args + [str(path), "-"], capture_output=True, text=True).stdout
        chunks = out.split("\f")
        start = first or 1
        pages = [(start + i, c) for i, c in enumerate(chunks) if i < len(chunks) - 1 or c.strip()]
        return pages, pypdf_outline(path), "pdftotext"
    sys.exit("No PDF backend found. Install one: pip install pymupdf  (or pdfplumber)")


def pypdf_outline(path):
    """Best-effort outline via pypdf, if installed."""
    try:
        from pypdf import PdfReader
    except ImportError:
        return []
    try:
        r = PdfReader(str(path))
        res = []

        def walk(items, level):
            for it in items:
                if isinstance(it, list):
                    walk(it, level + 1)
                else:
                    try:
                        res.append({"level": level, "title": it.title,
                                    "loc": r.get_destination_page_number(it) + 1})
                    except Exception:
                        pass
        walk(r.outline, 1)
        return res
    except Exception:
        return []


# ---------------------------------------------------------------- HTML → text (EPUB)
class _Text(HTMLParser):
    BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
             "section", "blockquote", "pre", "table"}

    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0
        self.headings, self._h = [], None

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "title"):
            self.skip += 1
        if tag in self.BLOCK:
            self.parts.append("\n")
        if re.fullmatch(r"h[1-6]", tag):
            self._h = (int(tag[1]), [])
            self.parts.append("#" * int(tag[1]) + " ")
        if tag == "img":
            alt = dict(attrs).get("alt")
            if alt:
                self.parts.append(f"[hình: {alt}]")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "title"):
            self.skip -= 1
        if self._h and tag == f"h{self._h[0]}":
            self.headings.append((self._h[0], "".join(self._h[1]).strip()))
            self._h = None
        if tag in self.BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)
            if self._h:
                self._h[1].append(data)

    def text(self):
        t = html.unescape("".join(self.parts))
        return re.sub(r"\n\s*\n+", "\n\n", t).strip()


def epub_pages(path):
    z = zipfile.ZipFile(path)
    container = ET.fromstring(z.read("META-INF/container.xml"))
    ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
    opf_path = container.find(".//c:rootfile", ns).get("full-path")
    opf = ET.fromstring(z.read(opf_path))
    base = str(Path(opf_path).parent)
    base = "" if base == "." else base + "/"
    o = {"o": "http://www.idpf.org/2007/opf"}
    manifest = {i.get("id"): i.get("href") for i in opf.findall(".//o:manifest/o:item", o)}
    spine = [manifest[r.get("idref")] for r in opf.findall(".//o:spine/o:itemref", o)
             if r.get("idref") in manifest]
    pages, toc = [], []
    for idx, href in enumerate(spine, 1):
        try:
            raw = z.read(base + href.split("#")[0]).decode("utf-8", "replace")
        except KeyError:
            continue
        p = _Text()
        p.feed(raw)
        txt = p.text()
        if txt:
            pages.append((idx, txt))
            for lvl, title in p.headings:
                if title and lvl <= 3:
                    toc.append({"level": lvl, "title": title, "loc": idx})
    return pages, toc, "epub"


# ---------------------------------------------------------------- DOCX
def docx_pages(path):
    W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    root = ET.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
    sections, toc, cur, idx = [], [], [], 1
    for para in root.iter(W + "p"):
        style = para.find(f"{W}pPr/{W}pStyle")
        sname = style.get(W + "val") if style is not None else ""
        text = "".join(t.text or "" for t in para.iter(W + "t"))
        m = re.match(r"(?i)heading\s*(\d)|Heading(\d)|Title", sname or "")
        if m and text.strip():
            level = int(m.group(1) or m.group(2) or 1)
            if level == 1 and cur:
                sections.append((idx, "\n".join(cur)))
                idx, cur = idx + 1, []
            toc.append({"level": level, "title": text.strip(), "loc": idx})
            text = "#" * level + " " + text
        cur.append(text)
    if cur:
        sections.append((idx, "\n".join(cur)))
    return sections, toc, "docx"


# ---------------------------------------------------------------- MD / TXT
def text_pages(path):
    raw = Path(path).read_text(encoding="utf-8", errors="replace")
    parts = re.split(r"(?m)^(?=# )", raw)
    pages, toc = [], []
    for i, part in enumerate([p for p in parts if p.strip()], 1):
        pages.append((i, part))
        m = re.match(r"# (.+)", part)
        if m:
            toc.append({"level": 1, "title": m.group(1).strip(), "loc": i})
    return pages, toc, "text"


# ---------------------------------------------------------------- printed page numbers
def guess_offset(pages):
    """Most common (pdf_page - printed_page) from numbers in running heads/feet."""
    from collections import Counter
    diffs = Counter()
    for loc, t in pages:
        lines = [l.strip() for l in t.splitlines() if l.strip()]
        if not lines:
            continue
        cands = set()
        for line in (lines[0], lines[-1]):
            for m in (re.match(r"^(?P<n>\d{1,4})(?:\s|$)", line),
                      re.search(r"(?:^|\s)(?P<n>\d{1,4})$", line)):
                if m:
                    cands.add(int(m.group("n")))
        for n in cands:
            if 0 < n <= loc:
                diffs[loc - n] += 1
    if not diffs:
        return None
    best, count = diffs.most_common(1)[0]
    return best if count >= 2 and count >= 0.3 * sum(diffs.values()) else None


# ---------------------------------------------------------------- main
def clean(t):
    t = t.replace("­", "")                  # soft hyphen
    t = re.sub(r"(\w)-\n(\w)", r"\1\2", t)        # re-join hyphenated line breaks
    t = re.sub(r"[ \t]+\n", "\n", t)
    return t.strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("book")
    ap.add_argument("--out", required=True)
    ap.add_argument("--first", type=int, help="first PDF page (1-based)")
    ap.add_argument("--last", type=int, help="last PDF page")
    a = ap.parse_args()

    src = Path(a.book)
    ext = src.suffix.lower()
    if ext == ".pdf":
        pages, toc, backend = pdf_pages(src, a.first, a.last)
    elif ext == ".epub":
        pages, toc, backend = epub_pages(src)
    elif ext == ".docx":
        pages, toc, backend = docx_pages(src)
    elif ext in (".md", ".txt", ".markdown"):
        pages, toc, backend = text_pages(src)
    else:
        sys.exit(f"Unsupported format: {ext}")

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pages = [(loc, clean(t)) for loc, t in pages]
    with open(out / "pages.jsonl", "w", encoding="utf-8") as f:
        for loc, t in pages:
            f.write(json.dumps({"loc": loc, "text": t}, ensure_ascii=False) + "\n")
    (out / "toc.json").write_text(json.dumps(toc, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(out / "book.md", "w", encoding="utf-8") as f:
        for loc, t in pages:
            f.write(f"\n\n<!-- loc {loc} -->\n{t}")

    offset = guess_offset(pages) if ext == ".pdf" else None
    empty = [loc for loc, t in pages if len(re.sub(r"\W", "", t)) < 20]
    chars = sum(len(t) for _, t in pages)
    unit = "pages" if ext == ".pdf" else "sections"
    print(f"backend: {backend}")
    print(f"{unit}: {len(pages)}  characters: {chars:,}  (~{chars // 4:,} tokens)")
    print(f"toc entries: {len(toc)}")
    for e in toc[:40]:
        if e["level"] <= 2:
            print(f"  {'  ' * (e['level'] - 1)}{e['title']}  → loc {e['loc']}")
    if ext != ".pdf":
        pass
    elif offset is not None:
        print(f"page offset guess: printed page p is PDF page p + {offset} "
              f"(check a few pages before relying on it)")
    else:
        print("page offset: could not detect printed page numbers — check manually")
    if pages and len(empty) / len(pages) > 0.6:
        print(f"WARNING: {len(empty)}/{len(pages)} {unit} have almost no text — "
              "probably a scanned PDF; run OCR (e.g. ocrmypdf) first.")
    elif empty:
        print(f"note: near-empty {unit}: {empty[:20]}{' …' if len(empty) > 20 else ''}")
    print(f"written: {out/'pages.jsonl'}, {out/'toc.json'}, {out/'book.md'}")


if __name__ == "__main__":
    main()
