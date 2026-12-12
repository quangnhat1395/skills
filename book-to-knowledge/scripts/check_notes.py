#!/usr/bin/env python3
"""Check a batch of new Obsidian notes before they go into a vault.

Usage:
    python check_notes.py NOTES_DIR [--vault VAULT_DIR] [--names-file NAMES.txt]

NOTES_DIR    folder holding the new notes (searched recursively; .md, .canvas, .base)
--vault      the user's existing vault: its file names count as valid link targets,
             and a new note with the same name as an existing one is reported
--names-file alternative to --vault when the vault is not reachable from here:
             a text file with one existing file name (or relative path) per line

Reports ERROR (must fix) and WARN (look at it). Exit code 1 if any ERROR.

Checks
  ERROR  frontmatter YAML does not parse
  ERROR  knowledge note (has `loai`) is missing tags/loai/sach/chuong/trang
  ERROR  wikilink to a note that exists neither in the batch nor in the vault
  ERROR  wikilink written in YAML without quotes
  ERROR  file name contains a character Obsidian forbids in links
  ERROR  new note has the same name as a different existing note in the vault
  WARN   note nobody links to (orphan)
  WARN   knowledge note with fewer than 2 outgoing links
  WARN   odd number of $ (broken math), or \\( \\[ math delimiters
  WARN   link to an attachment (pdf/png/canvas…) not found
  WARN   first heading differs from the file name
  WARN   `loai` value outside the agreed list
"""
import argparse
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

FORBIDDEN = set('*"\\/<>:|?#^[]')
LOAI = {"khai-niem", "dinh-nghia", "dinh-ly", "cong-thuc", "mo-hinh", "phuong-phap",
        "luan-diem", "nguyen-ly", "vi-du-kinh-dien"}
REQUIRED = ["tags", "loai", "sach", "chuong", "trang"]
LINK_RE = re.compile(r"(!?)\[\[([^\[\]]+?)\]\]")
NOTE_EXTS = {".md"}
ATTACH_EXTS = {".pdf", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".canvas", ".base",
               ".mp3", ".mp4", ".csv", ".xlsx", ".docx"}


def key(s):
    """Obsidian matches names case-insensitively; macOS stores names as NFD."""
    return unicodedata.normalize("NFC", s).casefold().strip()


def split_frontmatter(text):
    if text.startswith("---"):
        m = re.match(r"---\s*\n(.*?)\n---\s*(\n|$)", text, re.S)
        if m:
            return m.group(1), text[m.end():]
    return None, text


def strip_code(body):
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    body = re.sub(r"`[^`\n]*`", "", body)
    return body


def parse_target(raw):
    target = raw.split("|")[0].rstrip("\\")      # [[A\|b]] inside tables
    target = target.split("#")[0].strip()
    return target


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("notes_dir")
    ap.add_argument("--vault")
    ap.add_argument("--names-file")
    a = ap.parse_args()

    batch_dir = Path(a.notes_dir).resolve()
    batch = [p for p in batch_dir.rglob("*") if p.is_file() and not p.name.startswith(".")]
    batch_resolved = {p.resolve() for p in batch}

    # existing vault names (excluding files that are part of this batch)
    vault_notes, vault_files = {}, {}
    if a.vault:
        vroot = Path(a.vault).resolve()
        for p in vroot.rglob("*"):
            if not p.is_file() or p.resolve() in batch_resolved:
                continue
            if any(part.startswith(".") for part in p.relative_to(vroot).parts):
                continue
            if p.suffix.lower() in NOTE_EXTS:
                vault_notes[key(p.stem)] = str(p.relative_to(vroot))
            vault_files[key(p.name)] = str(p.relative_to(vroot))
    if a.names_file:
        for line in Path(a.names_file).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            name = Path(line).name
            if name.lower().endswith(".md"):
                vault_notes[key(name[:-3])] = line
            else:
                vault_notes.setdefault(key(name), line)  # bare names are treated as notes
            vault_files[key(name)] = line

    notes = [p for p in batch if p.suffix.lower() == ".md"]
    batch_notes = {key(p.stem): p for p in notes}
    batch_files = {key(p.name): p for p in batch}

    errors, warns = defaultdict(list), defaultdict(list)
    inbound = defaultdict(set)
    outbound = {}
    is_knowledge = {}
    missing_attach = defaultdict(set)

    for p in notes:
        rel = str(p.relative_to(batch_dir))
        text = p.read_text(encoding="utf-8", errors="replace")
        fm_raw, body = split_frontmatter(text)
        fm = {}

        bad = sorted(set(p.stem) & FORBIDDEN)
        if bad:
            errors[rel].append(f"tên file chứa ký tự cấm {''.join(bad)}")

        if fm_raw is not None:
            for ln in fm_raw.splitlines():
                m = re.match(r"\s*(?:-\s*|[\w\-]+:\s*)(\[\[.*)$", ln)
                if m and not m.group(1).startswith(("'", '"')):
                    errors[rel].append(f"wikilink trong YAML thiếu ngoặc kép: {ln.strip()}")
            if yaml:
                try:
                    fm = yaml.safe_load(fm_raw) or {}
                    if not isinstance(fm, dict):
                        errors[rel].append("frontmatter không phải dạng key: value")
                        fm = {}
                except yaml.YAMLError as e:
                    errors[rel].append(f"YAML lỗi: {str(e).splitlines()[0]}")
            else:
                fm = {m.group(1): m.group(2) for m in re.finditer(r"(?m)^([\w\-]+):\s*(.*)$", fm_raw)}

        knowledge = "loai" in fm
        is_knowledge[key(p.stem)] = knowledge
        if knowledge:
            missing = [k for k in REQUIRED if fm.get(k) in (None, "", [])]
            if missing:
                errors[rel].append(f"thiếu thuộc tính: {', '.join(missing)}")
            if fm.get("loai") not in LOAI:
                warns[rel].append(f"loai = {fm.get('loai')!r} ngoài danh sách {sorted(LOAI)}")

        if key(p.stem) in vault_notes:
            errors[rel].append(f"trùng tên với note đã có trong vault: {vault_notes[key(p.stem)]}")

        # links (frontmatter + body, code removed)
        outs = set()
        scan = (fm_raw or "") + "\n" + strip_code(body)
        for m in LINK_RE.finditer(scan):
            target = parse_target(m.group(2))
            if not target:
                continue  # same-note heading link
            name = Path(target).name
            suffix = Path(name).suffix.lower()
            if suffix in ATTACH_EXTS:
                if key(name) not in batch_files and key(name) not in vault_files:
                    missing_attach[name].add(rel)
                continue
            if suffix == ".md":
                name = name[:-3]
            k = key(name)
            if k in batch_notes:
                if k != key(p.stem):
                    inbound[k].add(key(p.stem))
                    outs.add(k)
            elif k in vault_notes:
                outs.add(k)
            else:
                errors[rel].append(f"liên kết hỏng: [[{target}]]")
        outbound[key(p.stem)] = outs

        clean_body = strip_code(body).replace("\\$", "")
        if clean_body.count("$") % 2:
            warns[rel].append("số dấu $ lẻ — công thức có thể bị vỡ (tiền tệ phải viết \\$)")
        if re.search(r"\\\(|\\\[", clean_body):
            warns[rel].append("dùng \\( \\) hoặc \\[ \\] — Obsidian cần $...$ / $$...$$")

        h = re.search(r"(?m)^#\s+(.+)$", body)
        if h and key(h.group(1)) != key(p.stem):
            warns[rel].append(f"tiêu đề '# {h.group(1).strip()}' khác tên file")

    # links from vault notes are not scanned; orphan check is within the batch
    for p in notes:
        k, rel = key(p.stem), str(p.relative_to(batch_dir))
        if is_knowledge.get(k):
            if not inbound[k]:
                warns[rel].append("note mồ côi — chưa note nào trong lô liên kết tới")
            if len(outbound[k]) < 2:
                warns[rel].append(f"chỉ có {len(outbound[k])} liên kết ra (nên ≥ 2)")

    for name, rels in sorted(missing_attach.items()):
        print(f"\nWARN  tệp đính kèm không tìm thấy: {name} (được {len(rels)} note liên kết) "
              "— chép tệp vào vault, hoặc bỏ các liên kết này")
    n_err = sum(len(v) for v in errors.values())
    n_warn = sum(len(v) for v in warns.values())
    for rel in sorted(set(errors) | set(warns)):
        print(f"\n{rel}")
        for e in errors.get(rel, []):
            print(f"  ERROR {e}")
        for w in warns.get(rel, []):
            print(f"  WARN  {w}")

    n_k = sum(1 for v in is_knowledge.values() if v)
    n_links = sum(len(v) for v in outbound.values())
    print(f"\n{len(notes)} note ({n_k} note kiến thức), {n_links} liên kết giữa các note; "
          f"{n_err} ERROR, {n_warn + len(missing_attach)} WARN"
          + ("" if (a.vault or a.names_file) else " — chưa đối chiếu với vault (--vault)"))
    if not yaml:
        print("note: PyYAML not installed; YAML checked only roughly (pip install pyyaml)")
    sys.exit(1 if n_err else 0)


if __name__ == "__main__":
    main()
