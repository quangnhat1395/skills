#!/usr/bin/env python3
"""Kiểm tra cấu trúc lecture note (chạy trước khi biên dịch và trước vòng rà soát).

Cách dùng:  python3 check_notes.py <thư-mục-dự-án>

Kiểm tra:
  1. Mỗi \\section trong chương có đủ 4 phần theo đúng thứ tự:
     \\TomTatLyThuyet → \\PhanViDu → \\PhanBaiTapMau → \\PhanBaiTapTuLuyen
  2. Mỗi \\section có dòng \\muctieu{CLO}{dạng đề thi}.
  3. Mỗi \\baitap{nhãn} có đúng một \\dapan{nhãn} trong cùng chương, và ngược lại.
  4. Mỗi môi trường baitapmau có loigiai.
  5. Nhãn trùng lặp; \\ref/\\cref tới nhãn không tồn tại.
  6. \\cite tới khóa không có trong references.bib; mục bib không được trích dẫn.
  7. annotate-equations: tên nút \\eqnmark/\\eqnmarkbox không trùng trong cùng file
     (tikzmark yêu cầu tên nút duy nhất toàn tài liệu).
In báo cáo; mã thoát 1 nếu có LỖI, 0 nếu chỉ có CẢNH BÁO hoặc sạch.
"""
import re
import sys
from pathlib import Path

PARTS = [r"\TomTatLyThuyet", r"\PhanViDu", r"\PhanBaiTapMau", r"\PhanBaiTapTuLuyen"]


def strip_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in text.splitlines())


def main(root: Path) -> int:
    errors, warns = [], []
    chapters = sorted((root / "chapters").glob("*.tex"))
    if not chapters:
        print(f"LỖI: không thấy chapters/*.tex trong {root}")
        return 1

    all_labels, all_refs, all_cites, all_nodes = {}, [], set(), {}
    for ch in chapters:
        t = strip_comments(ch.read_text(encoding="utf-8"))
        name = ch.name

        # 1–2. cấu trúc từng section
        secs = re.split(r"\\section\{", t)[1:]
        for s in secs:
            title = s.split("}", 1)[0][:50]
            body = s.split(r"\begin{dapanchuong}")[0]
            pos = [body.find(p) for p in PARTS]
            missing = [PARTS[i] for i, p in enumerate(pos) if p < 0]
            if missing:
                errors.append(f"{name} › “{title}”: thiếu {', '.join(missing)}")
            else:
                if pos != sorted(pos):
                    errors.append(f"{name} › “{title}”: 4 phần sai thứ tự")
            if r"\muctieu{" not in body:
                warns.append(f"{name} › “{title}”: chưa có \\muctieu{{CLO}}{{dạng đề}}")
            if body.count(r"\begin{vidu}") == 0:
                warns.append(f"{name} › “{title}”: không có ví dụ nào")

        # 3. bài tập ↔ đáp án
        bts = re.findall(r"\\baitap(?:\[\d\])?\{([^}]+)\}", t)
        das = re.findall(r"\\dapan\{([^}]+)\}", t)
        for b in bts:
            n = das.count(b)
            if n == 0:
                errors.append(f"{name}: bài {b} chưa có đáp án")
            elif n > 1:
                errors.append(f"{name}: bài {b} có {n} đáp án")
        for d in das:
            if d not in bts:
                errors.append(f"{name}: đáp án {d} không ứng với bài tập nào")
        if bts and r"\begin{dapanchuong}" not in t:
            errors.append(f"{name}: có bài tự luyện nhưng thiếu môi trường dapanchuong")

        # 4. bài tập mẫu có lời giải
        for m in re.finditer(r"\\begin\{baitapmau\}(.*?)\\end\{baitapmau\}", t, re.S):
            if r"\begin{loigiai}" not in m.group(1):
                errors.append(f"{name}: một bài tập mẫu thiếu lời giải (gần: {m.group(1)[:40].strip()!r})")

        # 5. nhãn
        labs = re.findall(r"\\label\{([^}]+)\}", t) + [l for l in re.findall(r"label=([^,\]\s]+)", t) if "\\" not in l and not l.startswith("(")] + bts
        for l in labs:
            all_labels.setdefault(l, []).append(name)
        all_refs += [(r, name) for g in re.findall(r"\\[cC]?ref\{([^}]+)\}", t) for r in g.split(",")]
        all_refs += [(r, name) for r in re.findall(r"\\dapan\{([^}]+)\}", t)]
        for g in re.findall(r"\\cite[pt]?\*?(?:\[[^\]]*\])*\{([^}]+)\}", t):
            all_cites.update(k.strip() for k in g.split(","))

        # 7. nút annotate-equations
        for node in re.findall(r"\\eqnmark(?:box)?(?:\[[^\]]*\])?\{([^}]+)\}", t):
            all_nodes.setdefault(node, []).append(name)

    for l, where in all_labels.items():
        if len(where) > 1:
            errors.append(f"nhãn trùng: {l} ({', '.join(where)})")
    for r, where in all_refs:
        r = r.strip()
        if r and r not in all_labels:
            errors.append(f"{where}: tham chiếu tới nhãn không tồn tại: {r}")
    for node, where in all_nodes.items():
        if len(where) > 1:
            errors.append(f"nút annotate trùng tên '{node}' ({', '.join(where)}) — đặt tên kiểu c1-ten")

    # 6. bib
    for fm in (root / "frontmatter").glob("*.tex"):
        for g in re.findall(r"\\cite[pt]?\*?(?:\[[^\]]*\])*\{([^}]+)\}", strip_comments(fm.read_text(encoding="utf-8"))):
            all_cites.update(k.strip() for k in g.split(","))
    bib = root / "references.bib"
    keys = set(re.findall(r"@\w+\{([^,\s]+),", bib.read_text(encoding="utf-8"))) if bib.exists() else set()
    for c in sorted(all_cites - keys):
        errors.append(f"\\cite tới khóa không có trong references.bib: {c}")
    for k in sorted(keys - all_cites):
        warns.append(f"tài liệu trong bib nhưng chưa được trích dẫn: {k}")
    for m in re.finditer(r"@\w+\{([^,\s]+),(.*?)\n\}", bib.read_text(encoding="utf-8") if bib.exists() else "", re.S):
        if "note" not in m.group(2):
            warns.append(f"bib {m.group(1)}: thiếu trường note (đánh giá vai trò tài liệu)")

    n_bt = sum(len(re.findall(r"\\baitap(?:\[\d\])?\{", c.read_text(encoding="utf-8"))) for c in chapters)
    print(f"Đã kiểm tra {len(chapters)} chương, {n_bt} bài tự luyện.")
    for e in errors:
        print("LỖI     ", e)
    for w in warns:
        print("CẢNH BÁO", w)
    if not errors and not warns:
        print("Sạch: không có lỗi cấu trúc.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
