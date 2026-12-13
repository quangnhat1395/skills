#!/usr/bin/env python3
"""Kiểm tra một lộ trình trước khi giao.

    python check_path.py --course course.json [--html out.html] [--shots DIR] [--runs 300]

1. Kiểm tra tĩnh course.json (không cần trình duyệt): mỗi câu có giải thích,
   đáp án trắc nghiệm hợp lệ, phương án không trùng, vế phải của bài ghép không
   trùng (tránh hai đáp án đúng), bài sắp xếp ≥ 3 bước, ảnh có chú thích…
2. Nếu có --html và Playwright: chạy mỗi bộ sinh bài --runs lần (bắt lỗi, kiểm
   tra chỉ số đáp án, và `check(_ans)` phải đúng), tự làm hết mọi bài (không lỗi
   JavaScript, không cảnh báo KaTeX), chụp màn hình trang chủ / thẻ lý thuyết /
   bài luyện vào --shots.
Công thức ($…$, $$…$$) chứa chữ có dấu (tiếng Việt…) là ERROR: phông KaTeX không có
các ký tự này nên trình duyệt báo "LaTeX-incompatible input" — viết chữ ra ngoài công thức.
Thoát với mã 1 nếu có ERROR.
"""
import argparse, json, os, re, sys

MATH = re.compile(r"\$\$(.+?)\$\$|\$(.+?)\$", re.S)
NONASCII = re.compile(r"[^\x00-\x7f]")
SAFE = set("∴∀∃¬→↔⇒⇔≤≥≠±×·∞∈∉⊂⊃∩∪∧∨αβγδεθλμπσφωΔΣΠΩ…−–")  # ký tự KaTeX có phông

def bad_math(text):
    """Các đoạn công thức có chữ mà phông KaTeX không có (chữ Việt có dấu…)."""
    out = []
    for m in MATH.finditer(text if isinstance(text, str) else ""):
        chars = {c for c in NONASCII.findall(m.group(0)) if c not in SAFE}
        if chars: out.append("%s (ký tự %s)" % (m.group(0)[:70], "".join(sorted(chars))[:12]))
    return out

def strings(x, path=""):
    if isinstance(x, str): yield path, x
    elif isinstance(x, dict):
        for k, v in x.items(): yield from strings(v, path + "." + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from strings(v, path + "[%d]" % i)

def static(course):
    errs, warns = [], []
    gens_used = set()
    for path, text in strings(course.get("units", []), "units"):
        for b in bad_math(text): errs.append("%s: chữ có dấu trong công thức %s — đưa chữ ra ngoài $…$" % (path, b))
    for ui, u in enumerate(course.get("units", [])):
        for li, l in enumerate(u.get("lessons", [])):
            where = "Unit %d bài %d (%s)" % (ui + 1, li + 1, l.get("title"))
            if not l.get("cards"): warns.append(where + ": không có thẻ lý thuyết")
            ex = l.get("example")
            if not ex or not ex.get("steps"): warns.append(where + ": không có ví dụ từng bước")
            for c in l.get("cards", []):
                if c.get("img") and not c.get("cap"): warns.append(where + ": ảnh %s chưa có 'cap' (sẽ lấy từ --captions nếu có)" % c["img"])
            items = l.get("items", [])
            if len(items) < 4: warns.append(where + ": chỉ có %d câu luyện tập" % len(items))
            for k, it in enumerate(items):
                w = "%s câu %d" % (where, k + 1); t = it.get("t")
                if t == "gen": gens_used.add(it.get("g")); continue
                if t not in ("mcq", "tf", "match", "order"): errs.append(w + ": loại câu lạ %r" % t); continue
                if not it.get("e"): warns.append(w + ": thiếu giải thích 'e'")
                if t == "mcq":
                    o = it.get("o", [])
                    if not (isinstance(it.get("a"), int) and 0 <= it["a"] < len(o)): errs.append(w + ": chỉ số đáp án 'a' sai")
                    if len(set(o)) != len(o): errs.append(w + ": phương án trùng nhau")
                    if len(o) < 3: warns.append(w + ": ít hơn 3 phương án")
                if t == "tf" and not isinstance(it.get("a"), bool): errs.append(w + ": 'a' phải là true/false")
                if t == "match":
                    p = it.get("p", [])
                    if len(p) < 3: warns.append(w + ": bài ghép ít hơn 3 cặp")
                    if len({x[0] for x in p}) != len(p) or len({x[1] for x in p}) != len(p): errs.append(w + ": bài ghép có ô trùng nhau (sẽ có hai đáp án đúng)")
                if t == "order" and len(it.get("s", [])) < 3: errs.append(w + ": bài sắp xếp cần ≥ 3 bước")
    return errs, warns, gens_used

def browser(html, shots, runs, gens_used):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("(bỏ qua kiểm tra trình duyệt: chưa có playwright)"); return []
    errs = []
    url = "file://" + os.path.abspath(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 420, "height": 860})
        js_err = []
        pg.on("pageerror", lambda e: js_err.append(str(e)))
        katex_warn = set()
        pg.on("console", lambda m: katex_warn.add(m.text[:160]) if m.type in ("warning", "error") and ("LaTeX" in m.text or "character metrics" in m.text or "KaTeX" in m.text) else None)
        pg.goto(url); pg.wait_for_timeout(600)
        have = set(pg.evaluate("() => Object.keys(window.__GEN || {})"))
        for g in sorted(gens_used - have): errs.append("course dùng bộ sinh %r nhưng GEN không có" % g)
        res = pg.evaluate("""(runs) => { const out = {}; for (const [k, g] of Object.entries(window.__GEN || {})) { let bad = [], n = 0;
          for (let i = 0; i < runs; i++) { let it; try { it = g(); n++; } catch (e) { bad.push('lỗi: ' + e); continue; }
            if (it.t === 'mcq' && !(it.a >= 0 && it.a < it.o.length && new Set(it.o).size === it.o.length)) bad.push('mcq sai chỉ số/trùng phương án');
            if (it.t === 'tf' && typeof it.a !== 'boolean') bad.push('tf thiếu a');
            if (it.t === 'num') { if (!it.check) bad.push('num thiếu check'); else if (it._ans && !it.check(it._ans)) bad.push('check(_ans) = false'); if (!it._ans) bad.push('num thiếu _ans'); }
            if (!it.e) bad.push('thiếu giải thích e');
            const txt = [it.q, it.e, it.hint, ...(it.o || []), ...(it.f || [])].filter(x => typeof x === 'string').join(' ');
            for (const m of txt.matchAll(/\\$\\$([\\s\\S]+?)\\$\\$|\\$([\\s\\S]+?)\\$/g)) if (/[\\u00C0-\\u024F\\u1E00-\\u1EFF]/.test(m[0])) { bad.push('chữ có dấu trong công thức: ' + m[0].slice(0, 50)); break; } }
          out[k] = [n, [...new Set(bad)]]; } return out; }""", runs)
        for k, (n, bad) in res.items():
            print("  bộ sinh %-14s %d lần%s" % (k, n, "" if not bad else "  ⚠ " + "; ".join(bad)))
            errs += ["bộ sinh %s: %s" % (k, x) for x in bad if "thiếu _ans" not in x]
        if shots:
            os.makedirs(shots, exist_ok=True); pg.screenshot(path=os.path.join(shots, "home.png"))
        n_les = pg.evaluate("() => document.querySelectorAll('[data-l]').length")
        for idx in range(n_les):
            pg.evaluate("(i) => { const n = document.querySelectorAll('[data-l]')[i]; n.disabled = false; n.click(); }", idx)
            pg.wait_for_timeout(80)
            for step in range(80):
                if shots and idx == 0 and step == 0: pg.screenshot(path=os.path.join(shots, "card.png"))
                go = pg.inner_text("#go")
                if go == "Về lộ trình": pg.click("#go"); break
                if go == "Kiểm tra" and pg.query_selector(".kind") and pg.inner_text(".kind") == "Luyện tập":
                    if pg.query_selector(".mcols"):
                        for k in pg.eval_on_selector_all("[data-s='L']", "e=>e.map(x=>x.dataset.k)"):
                            pg.click("[data-s='L'][data-k='%s']" % k); pg.click("[data-s='R'][data-k='%s']" % k)
                    elif pg.query_selector(".bank .chip"):
                        while pg.query_selector(".bank .chip"): pg.click(".bank .chip >> nth=0")
                    elif pg.query_selector("#f0"):
                        for f in pg.query_selector_all(".fields input"): f.fill("1")
                    elif pg.query_selector(".opt"):
                        pg.click(".opt >> nth=0")
                    if shots and idx == 0 and not os.path.exists(os.path.join(shots, "practice.png")): pg.screenshot(path=os.path.join(shots, "practice.png"))
                if pg.is_disabled("#go"): errs.append("bài %d: kẹt ở nút %r" % (idx + 1, go)); break
                pg.click("#go"); pg.wait_for_timeout(40)
        errs += ["lỗi JavaScript: " + e for e in js_err]
        errs += ["cảnh báo KaTeX khi hiển thị: " + w for w in sorted(katex_warn)]
        b.close()
    return errs

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--course", required=True); ap.add_argument("--html"); ap.add_argument("--shots"); ap.add_argument("--runs", type=int, default=300)
    a = ap.parse_args()
    course = json.load(open(a.course, encoding="utf-8"))
    errs, warns, gens = static(course)
    if a.html: errs += browser(a.html, a.shots, a.runs, gens)
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print("%d ERROR, %d WARN" % (len(errs), len(warns)))
    sys.exit(1 if errs else 0)

if __name__ == "__main__":
    main()
