#!/usr/bin/env python3
"""Đọc các note nguyên tử (định dạng của skill book-to-knowledge) thành một JSON gọn
để lập lộ trình.

    python read_vault.py <thư-mục-note> [--tag sach/ila] [--chapters 5,6] [--out notes.json]

Mỗi note → {name, loai, chuong, trang, thuat_ngu_goc, aliases, y_chinh, prereq,
dan_toi, phan_biet, warnings, steps, examples, figures:[{file, cap, page}]}.
Kết quả được sắp theo chương, rồi theo thứ tự tiên quyết (dòng "Cần biết trước").
Chạy được ở bất kỳ máy nào có Python 3, không cần thư viện ngoài.
"""
import argparse, json, os, re, sys

def frontmatter(s):
    m = re.match(r"---\n(.*?)\n---\n", s, re.S)
    if not m: return {}, s
    fm, key = {}, None
    for line in m.group(1).splitlines():
        if re.match(r"^\s+-\s", line) and key:
            fm.setdefault(key, []).append(line.split("-", 1)[1].strip().strip('"'))
        elif ":" in line and not line.startswith(" "):
            key, v = line.split(":", 1); key = key.strip(); v = v.strip().strip('"')
            fm[key] = v if v else []
    return fm, s[m.end():]

LINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
links = lambda s: [x.strip() for x in LINK.findall(s or "")]

def callouts(body, kind):
    out = []
    for m in re.finditer(r"^> \[!%s\][^\n]*\n((?:>.*\n?)*)" % kind, body, re.M):
        out.append(" ".join(l[1:].strip() for l in m.group(1).splitlines()).strip())
    return out

def section(body, title):
    m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(title), body, re.M | re.S)
    return m.group(1).strip() if m else ""

def parse(path):
    s = open(path, encoding="utf-8").read(); fm, body = frontmatter(s)
    name = os.path.splitext(os.path.basename(path))[0]
    lk = section(body, "Liên kết")
    line = lambda pre: next((l for l in lk.splitlines() if l.strip().startswith("- " + pre)), "")
    steps = [re.sub(r"^\d+\.\s*", "", l).strip() for l in section(body, "Các bước").splitlines() if re.match(r"^\d+\.", l.strip())]
    figs = []
    for m in re.finditer(r"!\[\[([^\]|]+\.(?:png|jpg|jpeg|webp|gif))(?:\|[^\]]*)?\]\]\n\*(.*?)\*(?: — [^\n]*?tr\. (\d+))?", body):
        figs.append({"file": m.group(1), "cap": m.group(2), "page": m.group(3)})
    ab = callouts(body, "abstract")
    return {"name": name, "loai": fm.get("loai"), "chuong": int(fm["chuong"]) if str(fm.get("chuong", "")).isdigit() else None,
            "trang": fm.get("trang"), "tags": fm.get("tags", []), "thuat_ngu_goc": fm.get("thuat_ngu_goc"), "aliases": fm.get("aliases", []),
            "y_chinh": ab[0] if ab else "", "prereq": links(line("Cần biết trước")), "dan_toi": links(line("Dẫn tới")),
            "phan_biet": links(line("Phân biệt") or line("So sánh")), "warnings": callouts(body, "warning"),
            "steps": steps, "examples": callouts(body, "example"), "figures": figs}

def topo(notes):
    names = {n["name"] for n in notes}; done, out = set(), []
    def visit(n, stack=()):
        if n["name"] in done or n["name"] in stack: return
        for p in n["prereq"]:
            q = next((x for x in notes if x["name"] == p), None)
            if q and q["chuong"] == n["chuong"]: visit(q, stack + (n["name"],))
        done.add(n["name"]); out.append(n)
    for n in sorted(notes, key=lambda x: (x["chuong"] or 0, x["trang"] or "")): visit(n)
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("folder"); ap.add_argument("--tag"); ap.add_argument("--chapters"); ap.add_argument("--out")
    a = ap.parse_args()
    notes = []
    for fn in sorted(os.listdir(a.folder)):
        if not fn.endswith(".md"): continue
        n = parse(os.path.join(a.folder, fn))
        if a.tag and a.tag not in n["tags"]: continue
        if a.chapters and n["chuong"] not in {int(x) for x in a.chapters.split(",")}: continue
        notes.append(n)
    notes = topo(notes)
    js = json.dumps(notes, ensure_ascii=False, indent=1)
    if a.out: open(a.out, "w", encoding="utf-8").write(js)
    else: print(js)
    by = {}
    for n in notes: by.setdefault(n["chuong"], 0); by[n["chuong"]] += 1
    print("%d note: %s" % (len(notes), ", ".join("ch.%s: %d" % k for k in sorted(by.items(), key=lambda x: x[0] or 0))), file=sys.stderr)

if __name__ == "__main__":
    main()
