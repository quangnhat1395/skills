#!/usr/bin/env python3
"""nb_tools.py -- doc cau truc notebook va trich xuat output, khong can thu vien ngoai.

Dung 2 lenh con:

    python3 nb_tools.py outline bai01.ipynb
        -> In dan y (outline) cua notebook: heading trong markdown, tom tat tung cell,
           so dong code, loai output. Dung o BUOC 1 de de xuat table of contents
           MA KHONG phai nap toan bo notebook vao context.

    python3 nb_tools.py extract bai01.ipynb --outdir figures --prefix ch1
        -> Ghi anh trong output (png/jpeg/svg) ra thu muc figures/, in manifest
           anh xa cell -> duong dan file de chen \\includegraphics.

    python3 nb_tools.py cells bai01.ipynb --range 12-25
        -> In noi dung day du cua mot khoang cell (source + output text).
           Dung o BUOC 2, chi nap dung phan dang soan slide.

Moi lenh deu nhan nhieu notebook: nb_tools.py outline *.ipynb
"""

import argparse
import base64
import json
import os
import re
import sys

MAX_TEXT = 1200  # so ky tu toi da in ra cho moi output text


def load(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def cell_source(cell):
    src = cell.get("source", "")
    return "".join(src) if isinstance(src, list) else src


def first_heading(text):
    for line in text.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)", line.strip())
        if m:
            return len(m.group(1)), m.group(2).strip()
    return None


def has_math(text):
    return bool(re.search(r"\$\$?.+?\$\$?|\\\[|\\begin\{(equation|align)", text, re.S))


def output_kinds(cell):
    kinds = []
    for out in cell.get("outputs", []):
        ot = out.get("output_type")
        if ot == "stream":
            kinds.append("stdout")
        elif ot in ("display_data", "execute_result"):
            data = out.get("data", {})
            if any(k.startswith("image/") for k in data):
                kinds.append("image")
            elif "text/html" in data:
                kinds.append("html/table")
            else:
                kinds.append("text")
        elif ot == "error":
            kinds.append("ERROR")
    return kinds


def out_text(cell, limit=MAX_TEXT):
    chunks = []
    for out in cell.get("outputs", []):
        if out.get("output_type") == "stream":
            t = out.get("text", "")
            chunks.append("".join(t) if isinstance(t, list) else t)
        elif out.get("output_type") in ("display_data", "execute_result"):
            data = out.get("data", {})
            if "text/plain" in data:
                t = data["text/plain"]
                chunks.append("".join(t) if isinstance(t, list) else t)
        elif out.get("output_type") == "error":
            chunks.append("ERROR: " + out.get("ename", "") + ": " + out.get("evalue", ""))
    s = "\n".join(chunks).rstrip()
    if len(s) > limit:
        s = s[:limit] + "\n... [cat bot]"
    return s


def cmd_outline(args):
    for path in args.notebooks:
        nb = load(path)
        cells = nb.get("cells", [])
        print("=" * 70)
        print(f"NOTEBOOK: {path}  ({len(cells)} cells)")
        print("=" * 70)
        print("\n--- HEADING TREE (goi y cho \\section / \\subsection) ---")
        found = False
        for i, c in enumerate(cells):
            if c.get("cell_type") == "markdown":
                h = first_heading(cell_source(c))
                if h:
                    found = True
                    lvl, title = h
                    print(f"{'  ' * (lvl - 1)}[cell {i:>3}] h{lvl}: {title}")
        if not found:
            print("(khong co heading markdown -- phai tu chia muc theo noi dung)")

        print("\n--- CHI TIET TUNG CELL ---")
        for i, c in enumerate(cells):
            ct = c.get("cell_type")
            src = cell_source(c)
            nlines = len(src.splitlines())
            if ct == "markdown":
                h = first_heading(src)
                tag = f"h{h[0]}:{h[1]}" if h else src.strip().replace("\n", " ")[:70]
                flags = " [MATH]" if has_math(src) else ""
                print(f"[{i:>3}] MD   ({nlines:>3} dong){flags}  {tag}")
            elif ct == "code":
                head = next((l for l in src.splitlines() if l.strip()), "")[:60]
                kinds = output_kinds(c)
                k = (" -> " + ",".join(kinds)) if kinds else " -> (khong output)"
                warn = "  << DAI, can tach frame" if nlines > 12 else ""
                print(f"[{i:>3}] CODE ({nlines:>3} dong){k}  | {head}{warn}")
        print()


def cmd_cells(args):
    lo, hi = 0, 10 ** 9
    if args.range:
        m = re.match(r"^(\d+)(?:-(\d+))?$", args.range)
        if not m:
            sys.exit("--range phai co dang 12 hoac 12-25")
        lo = int(m.group(1))
        hi = int(m.group(2)) if m.group(2) else lo
    for path in args.notebooks:
        nb = load(path)
        for i, c in enumerate(nb.get("cells", [])):
            if not (lo <= i <= hi):
                continue
            ct = c.get("cell_type")
            print(f"\n===== [cell {i}] {ct.upper()} =====")
            print(cell_source(c).rstrip())
            if ct == "code":
                t = out_text(c)
                if t:
                    print(f"----- output -----\n{t}")
                imgs = [k for k in output_kinds(c) if k == "image"]
                if imgs:
                    print(f"----- ({len(imgs)} anh: chay `extract` de lay file) -----")


EXT = {"image/png": "png", "image/jpeg": "jpg", "image/svg+xml": "svg", "image/gif": "gif"}


def cmd_extract(args):
    os.makedirs(args.outdir, exist_ok=True)
    n = 0
    for path in args.notebooks:
        nb = load(path)
        for i, c in enumerate(nb.get("cells", [])):
            if c.get("cell_type") != "code":
                continue
            k = 0
            for out in c.get("outputs", []):
                data = out.get("data", {}) or {}
                for mime, ext in EXT.items():
                    if mime not in data:
                        continue
                    raw = data[mime]
                    if isinstance(raw, list):
                        raw = "".join(raw)
                    fname = f"{args.prefix}_cell{i:03d}_{k}.{ext}"
                    fpath = os.path.join(args.outdir, fname)
                    mode = "w" if ext == "svg" else "wb"
                    payload = raw if ext == "svg" else base64.b64decode(raw)
                    with open(fpath, mode, **({"encoding": "utf-8"} if ext == "svg" else {})) as f:
                        f.write(payload)
                    print(f"cell {i:>3} -> {fpath}")
                    k += 1
                    n += 1
    print(f"\nDa trich {n} anh vao {args.outdir}/")
    if n:
        print("Chen bang: \\includegraphics[width=.75\\textwidth]{<duong dan>}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    o = sub.add_parser("outline", help="in dan y notebook")
    o.add_argument("notebooks", nargs="+")
    o.set_defaults(func=cmd_outline)

    c = sub.add_parser("cells", help="in noi dung day du cua mot khoang cell")
    c.add_argument("notebooks", nargs="+")
    c.add_argument("--range", help="vd: 12 hoac 12-25")
    c.set_defaults(func=cmd_cells)

    e = sub.add_parser("extract", help="trich anh trong output ra file")
    e.add_argument("notebooks", nargs="+")
    e.add_argument("--outdir", default="figures")
    e.add_argument("--prefix", default="nb")
    e.set_defaults(func=cmd_extract)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
