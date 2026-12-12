#!/usr/bin/env python3
"""Ghép một lộ trình học thành MỘT file HTML tự chứa.

    python build_path.py --course course.json [--gen generators.js] \
        [--images DIR] [--captions captions.json] --out "Lộ trình ....html"

- course.json: nội dung (xem references/course-schema.md).
- generators.js: định nghĩa `const GEN = {...}` (bộ sinh bài tự chấm), tùy chọn.
- --images: thư mục chứa các file ảnh mà thẻ lý thuyết nhắc tới (trường "img").
- --captions: JSON {tên-ảnh: chú thích}; trường "cap" trong thẻ được ưu tiên hơn.
- KaTeX được nhúng thẳng (chạy offline). Tìm theo thứ tự: --katex-dir, thư mục
  cache ~/.cache/knowledge-to-path/node_modules/katex/dist, rồi thử `npm install`.
  Nếu vẫn không có, dùng --cdn để nạp KaTeX từ cdnjs (cần mạng khi mở file).
"""
import argparse, base64, json, mimetypes, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
KATEX_VER = "0.16.11"
CACHE = os.path.expanduser("~/.cache/knowledge-to-path")


def find_katex(explicit):
    for d in [explicit, os.path.join(CACHE, "node_modules", "katex", "dist")]:
        if d and os.path.exists(os.path.join(d, "katex.min.js")):
            return d
    try:
        os.makedirs(CACHE, exist_ok=True)
        subprocess.run(["npm", "install", "--silent", "--prefix", CACHE, "katex@" + KATEX_VER],
                       check=True, capture_output=True, timeout=180)
        d = os.path.join(CACHE, "node_modules", "katex", "dist")
        if os.path.exists(os.path.join(d, "katex.min.js")):
            return d
    except Exception as e:  # noqa
        print("npm install katex thất bại:", e, file=sys.stderr)
    return None


def katex_inline(d):
    css = open(os.path.join(d, "katex.min.css"), encoding="utf-8").read()

    def font(m):
        data = base64.b64encode(open(os.path.join(d, "fonts", m.group(1) + ".woff2"), "rb").read()).decode()
        return 'url(data:font/woff2;base64,%s) format("woff2")' % data

    css = re.sub(r'url\(fonts/([A-Za-z0-9_\-]+)\.woff2\) format\("woff2"\)(,url\(fonts/[^)]+\) format\("[a-z]+"\))*', font, css)
    js = open(os.path.join(d, "katex.min.js"), encoding="utf-8").read()
    ar = open(os.path.join(d, "contrib", "auto-render.min.js"), encoding="utf-8").read()
    return css, js, ar


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--course", required=True)
    ap.add_argument("--gen")
    ap.add_argument("--images")
    ap.add_argument("--captions")
    ap.add_argument("--out", required=True)
    ap.add_argument("--katex-dir")
    ap.add_argument("--cdn", action="store_true", help="nạp KaTeX từ cdnjs thay vì nhúng")
    a = ap.parse_args()

    course = json.load(open(a.course, encoding="utf-8"))
    meta = course.setdefault("meta", {})
    caps = json.load(open(a.captions, encoding="utf-8")) if a.captions else {}
    imgs, used_caps, missing = {}, {}, []
    for u in course["units"]:
        for l in u["lessons"]:
            for c in l.get("cards", []):
                f = c.get("img")
                if not f:
                    continue
                p = os.path.join(a.images or ".", f)
                if not os.path.exists(p):
                    missing.append(f); c.pop("img"); continue
                mime = mimetypes.guess_type(p)[0] or "image/png"
                imgs[f] = "data:%s;base64,%s" % (mime, base64.b64encode(open(p, "rb").read()).decode())
                cap = c.get("cap") or caps.get(f)
                if cap:
                    used_caps[f] = cap
                else:
                    print("CẢNH BÁO: ảnh thiếu chú thích:", f, file=sys.stderr)
    if missing:
        print("CẢNH BÁO: không tìm thấy ảnh (đã bỏ khỏi thẻ):", ", ".join(missing), file=sys.stderr)

    tpl = open(os.path.join(ASSETS, "template.html"), encoding="utf-8").read()
    if a.cdn:
        base = "https://cdnjs.cloudflare.com/ajax/libs/KaTeX/%s/" % KATEX_VER
        tpl = tpl.replace("<style>/*KATEX_CSS*/</style>", '<link rel="stylesheet" href="%skatex.min.css">' % base)
        tpl = tpl.replace("<script>/*KATEX_JS*/</script>", '<script src="%skatex.min.js"></script>' % base)
        tpl = tpl.replace("<script>/*AUTORENDER_JS*/</script>", '<script src="%scontrib/auto-render.min.js"></script>' % base)
    else:
        d = find_katex(a.katex_dir)
        if not d:
            sys.exit("Không có KaTeX: cài npm hoặc chạy lại với --cdn")
        css, js, ar = katex_inline(d)
        tpl = tpl.replace("/*KATEX_CSS*/", css).replace("/*KATEX_JS*/", js).replace("/*AUTORENDER_JS*/", ar)

    def j(x):
        return json.dumps(x, ensure_ascii=False).replace("</", "<\\/")

    title = meta.get("title", "Lộ trình học")
    search = meta.get("search") or ("Ứng dụng tự luyện kiểu Duolingo: %s. Người học đi theo bản đồ bài học, đọc thẻ lý thuyết, "
                                    "xem ví dụ giải từng bước rồi làm bài tập trắc nghiệm, ghép cặp, sắp xếp và điền số tự chấm, "
                                    "có XP, chuỗi ngày học, tim và ôn lỗi sai." % title)
    gen = open(a.gen, encoding="utf-8").read() if a.gen else "const GEN = {};"
    rep = {"{{TITLE}}": title.replace("&", "&amp;").replace("<", "&lt;"), "{{SEARCH}}": search.replace('"', "&quot;"),
           "/*COURSE_JSON*/": j(course), "/*IMG_JSON*/": j(imgs), "/*CAP_JSON*/": j(used_caps),
           "/*HELPERS_JS*/": open(os.path.join(ASSETS, "helpers.js"), encoding="utf-8").read(),
           "/*GEN_JS*/": gen.replace("</script", "<\\/script"),
           "/*ENGINE_JS*/": open(os.path.join(ASSETS, "engine.js"), encoding="utf-8").read()}
    for k, v in rep.items():
        tpl = tpl.replace(k, v)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(tpl)
    n_items = sum(len(l.get("items", [])) for u in course["units"] for l in u["lessons"])
    n_les = sum(len(u["lessons"]) for u in course["units"])
    print("Đã ghi %s — %d KB, %d unit, %d bài, %d câu, %d ảnh" % (a.out, len(tpl) // 1024, len(course["units"]), n_les, n_items, len(imgs)))


if __name__ == "__main__":
    main()
