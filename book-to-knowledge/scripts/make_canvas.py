#!/usr/bin/env python3
"""Build an Obsidian Canvas concept map from knowledge notes.

Usage:
    python make_canvas.py NOTES_DIR --out MAP.canvas [--tag sach/slug] [--chapter 3]
                          [--vault-path SUBFOLDER]

NOTES_DIR     folder with the knowledge notes (.md with frontmatter)
--tag         keep only notes whose `tags` contain this tag
--chapter     keep only notes whose `chuong` equals this number
--vault-path  where NOTES_DIR itself sits inside the vault, relative to the vault root.
              Canvas file nodes need vault-relative paths. Leave empty (default) when
              NOTES_DIR mirrors the vault root, e.g. a staging folder that holds
              "Kiến thức/" and "Sách/" exactly as they will appear in the vault.

Layout: prerequisite links (the "- Cần biết trước:" line of a note) put a note one
row below its prerequisites, so the map reads top-down as a learning path. Other links
between notes on the map are drawn as plain lines. Node colour follows `loai`.
"""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

COLOR = {"khai-niem": "5", "dinh-nghia": "5", "dinh-ly": "6", "cong-thuc": "4",
         "mo-hinh": "2", "phuong-phap": "3", "luan-diem": "1", "nguyen-ly": "2",
         "vi-du-kinh-dien": "3"}
LINK_RE = re.compile(r"\[\[([^\[\]]+?)\]\]")
W, H, GX, GY = 320, 180, 60, 140


def nid(s):
    return hashlib.md5(s.encode("utf-8")).hexdigest()[:16]


def frontmatter(text):
    m = re.match(r"---\s*\n(.*?)\n---\s*(\n|$)", text, re.S)
    if not m:
        return {}, text
    raw, body = m.group(1), text[m.end():]
    if yaml:
        try:
            return (yaml.safe_load(raw) or {}), body
        except yaml.YAMLError:
            return {}, body
    fm = {k: v.strip() for k, v in re.findall(r"(?m)^([\w\-]+):\s*(.*)$", raw)}
    fm["tags"] = re.findall(r"(?m)^\s*-\s*(\S+)", raw)
    return fm, body


def targets(s):
    out = []
    for raw in LINK_RE.findall(s):
        t = raw.split("|")[0].rstrip("\\").split("#")[0].strip()
        if t:
            out.append(Path(t).name.removesuffix(".md"))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("notes_dir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag")
    ap.add_argument("--chapter", type=int)
    ap.add_argument("--vault-path", default="")
    a = ap.parse_args()

    root = Path(a.notes_dir)
    notes = {}
    for p in sorted(root.rglob("*.md")):
        fm, body = frontmatter(p.read_text(encoding="utf-8", errors="replace"))
        if "loai" not in fm:
            continue
        tags = fm.get("tags") or []
        tags = [tags] if isinstance(tags, str) else tags
        if a.tag and a.tag not in tags:
            continue
        if a.chapter is not None and str(fm.get("chuong")) != str(a.chapter):
            continue
        prereq_line = re.search(r"(?m)^\s*-\s*Cần biết trước\s*:(.*)$", body)
        notes[p.stem] = {
            "path": p.relative_to(root),
            "loai": fm.get("loai"),
            "prereq": targets(prereq_line.group(1)) if prereq_line else [],
            "links": targets(body),
        }
    if not notes:
        raise SystemExit("No matching knowledge notes (check --tag / --chapter).")

    # level = longest prerequisite chain inside the map (cycle-safe)
    level, visiting = {}, set()

    def lvl(n):
        if n in level:
            return level[n]
        if n in visiting:
            return 0
        visiting.add(n)
        ps = [q for q in notes[n]["prereq"] if q in notes and q != n]
        level[n] = 1 + max((lvl(q) for q in ps), default=-1)
        visiting.discard(n)
        return level[n]

    for n in notes:
        lvl(n)

    rows = defaultdict(list)
    for n in notes:
        rows[level[n]].append(n)
    # keep rows from getting too wide: wrap at 6 per row
    layout, y = {}, 0
    for L in sorted(rows):
        names = sorted(rows[L])
        for start in range(0, len(names), 6):
            chunk = names[start:start + 6]
            width = len(chunk) * W + (len(chunk) - 1) * GX
            for i, n in enumerate(chunk):
                layout[n] = (-width // 2 + i * (W + GX), y)
            y += H + GY

    vp = a.vault_path.strip("/")
    nodes = []
    for n, (x, yy) in layout.items():
        path = str(notes[n]["path"]).replace("\\", "/")
        node = {"id": nid(n), "type": "file", "file": f"{vp}/{path}" if vp else path,
                "x": x, "y": yy, "width": W, "height": H}
        if notes[n]["loai"] in COLOR:
            node["color"] = COLOR[notes[n]["loai"]]
        nodes.append(node)

    edges, seen = [], set()
    for n, info in notes.items():
        for q in info["prereq"]:
            if q in notes and q != n and (q, n) not in seen:
                seen.add((q, n))
                seen.add((n, q))
                edges.append({"id": nid(f"p:{q}>{n}"), "fromNode": nid(q), "toNode": nid(n),
                              "fromSide": "bottom", "toSide": "top", "toEnd": "arrow"})
    for n, info in notes.items():
        for q in info["links"]:
            if q in notes and q != n and (n, q) not in seen:
                seen.add((n, q))
                seen.add((q, n))
                edges.append({"id": nid(f"r:{n}-{q}"), "fromNode": nid(n), "toNode": nid(q),
                              "toEnd": "none"})

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False, indent="\t"),
                   encoding="utf-8")
    n_pre = sum(1 for e in edges if e.get("toEnd") == "arrow")
    print(f"{out}: {len(nodes)} nodes, {n_pre} prerequisite arrows, "
          f"{len(edges) - n_pre} other links, {len(rows)} levels")


if __name__ == "__main__":
    main()
