# Cấu trúc course.json và bộ sinh bài

Ví dụ đầy đủ, đã kiểm thử: `example-course-linear-algebra-ch5.json` (6 unit, 15 bài, 70 câu) và `example-generators-linear-algebra.js` (14 bộ sinh). Mở hai file này khi viết lộ trình đầu tiên.

## course.json

```json
{
  "meta": {
    "title": "Trị riêng & vectơ riêng",
    "subtitle": "Lộ trình tự luyện · Chương 5 · <i>Tên sách</i>",
    "key": "lotrinh-<slug>-ch5-v1",
    "brand": "#2448d8",
    "credit": "Nội dung tóm lược từ <i>Tên sách</i> (tác giả, giấy phép …); hình minh họa lấy từ sách.",
    "search": "(tùy chọn) mô tả một câu cho thẻ meta",
    "figLabel": "(tùy chọn) nhãn sau chú thích hình, mặc định \"Hình từ sách\""
  },
  "units": [
    {
      "title": "Trị riêng và vectơ riêng", "sub": "Mục 5.1 · tr. 238–252", "color": "#2448d8",
      "lessons": [
        {
          "title": "Vectơ riêng là gì?",
          "notes": ["Vectơ riêng", "Trị riêng"],
          "cards": [
            {"h": "Tiêu đề thẻ", "b": "HTML + KaTeX: $Av=\\lambda v$ …", "img": "ila-p239-1.png",
             "cap": "$v$ là vectơ riêng, còn $w$ không phải.", "src": "tr. 239"}
          ],
          "example": {"h": "Kiểm tra một vectơ", "q": "Đề …", "steps": ["Bước 1 …", "Bước 2 …"]},
          "items": [ … ]
        }
      ]
    }
  ]
}
```

- `meta.key` là khóa localStorage lưu tiến độ — **mỗi lộ trình một khóa riêng**; đổi hậu tố `-v2` khi đổi cấu trúc bài (thêm/bớt bài) để tiến độ cũ không lệch.
- `notes`: tên các note nguồn trong vault (để truy vết; engine không hiển thị).
- Thẻ (`cards`): 1–3 thẻ mỗi bài, mỗi thẻ một ý, ≤ 80 từ. `b` là HTML nhỏ (`<b>`, `<i>`, `<br>`, danh sách) cộng KaTeX `$…$`/`$$…$$`. Thẻ có `img` **bắt buộc có `cap`** — chú thích dịch từ sách (lấy từ dòng `*…* — Hình từ sách, tr. N` dưới ảnh trong note); engine hiện `cap — <figLabel>, <src>` (mặc định `figLabel` = "Hình từ sách"; nguồn là slide bài giảng thì đặt `"figLabel": "Hình từ bài giảng"`, `src` = `"slide 9"`).
- **KaTeX chỉ cho ký hiệu**: trong `$…$`/`$$…$$` (kể cả `\text{…}`) không có chữ có dấu — phông KaTeX không có chữ Việt. Chữ đặt ngoài công thức: `Mọi $M$ là $P$`; công thức kiểu $\forall x\,(H(x)\to C(x))$ thì giải nghĩa $H$, $C$ bằng chữ thường bên cạnh. `check_path.py` báo ERROR nếu vi phạm (cả trong câu do bộ sinh tạo).
- `example`: một ví dụ giải từng bước, người học bấm để mở từng bước. Ví dụ không có trong sách thì ghi "(ngoài sách)" trong `h`.
- Màu unit: dùng bảng 6 màu của ví dụ, xoay vòng.

## Các loại câu (`items`)

| `t` | Trường | Ghi chú |
|---|---|---|
| `mcq` | `q`, `o` (3–4 phương án), `a` (chỉ số đúng), `e` | Engine tự xáo phương án. Phương án không trùng nhau. |
| `tf` | `q`, `a` (true/false), `e` | Dùng cho các "Dễ nhầm" của note. |
| `match` | `q`, `p` ([[trái, phải], …] 3–5 cặp), `e` | **Mọi ô trái và mọi ô phải phải khác nhau**, nếu không sẽ có hai cách ghép đúng. Engine tô màu từng cặp đã ghép đúng (cùng màu + số thứ tự). |
| `order` | `q`, `s` (các bước theo đúng thứ tự, 3–6 bước), `e` | Lấy từ mục "Các bước" của note phương pháp. |
| `gen` | `g` (tên bộ sinh trong GEN) | Mỗi lần gặp sinh một đề mới với số liệu ngẫu nhiên. |

Mọi câu có `e`: giải thích ngắn vì sao đúng (được dùng `<b>`, `<i>`, KaTeX) (hiện sau khi trả lời, cả khi đúng lẫn sai). Câu sai được đưa lại cuối bài và vào kho "Ôn lỗi sai".

## Bộ sinh bài (generators.js)

File định nghĩa một hằng `GEN`; mỗi khóa là một hàm không đối số trả về một câu:

```js
const GEN = {
  eigvals2() {
    const [l1, l2] = twoEig(), A = conj(pick(UNI), [[l1, 0], [0, l2]]);
    return { t: 'num', q: `Tìm hai trị riêng của $A=${pm(A)}$.`,
      f: ['$\\lambda_1$', '$\\lambda_2$'], hint: 'Thứ tự tùy ý.', _ans: [l1, l2],
      check: v => (near(v[0], l1) && near(v[1], l2)) || (near(v[0], l2) && near(v[1], l1)),
      e: `…` };
  },
};
```

- Có thể trả về `mcq`/`tf` (như trên) hoặc `num`: `f` = nhãn các ô nhập, `check(v)` nhận mảng số đã parse, `_ans` = một đáp án đúng (để check_path.py kiểm `check(_ans)`), `hint` tùy chọn.
- **Đáp án phải do code tính**, không gõ tay. Thiết kế ngược để số đẹp: chọn đáp án trước (trị riêng nguyên, ma trận khả nghịch có định thức ±1…) rồi dựng đề.
- Hàm tiện ích có sẵn (assets/helpers.js): `rnd(a,b)` số nguyên trong [a,b], `pick(arr)`, `shuffle(arr)`, `esc(s)`, `fmt(x)` in số gọn, `pm(M)` ma trận → `\begin{pmatrix}`, `vec(v)` vectơ cột, `num(s)` parse ô nhập (chấp nhận `3/4`, `0,75`, `√2`, `sqrt(2)`, `pi`), `near(a,b,tol)`.
- Hàm riêng của môn (nhân ma trận, nghịch đảo…) viết ở đầu generators.js, trước `const GEN`.
- Ô nhập chỉ nhận **số**. Đáp án là biểu thức/vectơ thì tách thành các thành phần số, hoặc chuyển sang `mcq`.
- Môn không cần tính toán (lịch sử tư tưởng, khái niệm thuần) có thể không có generators.js; build_path.py tự dùng `const GEN = {};`.

## Quy tắc soạn từ note

| Phần của note (book-to-knowledge) | Dùng làm |
|---|---|
| callout `[!abstract]` (ý chính) + công thức | thẻ lý thuyết |
| `## Hình minh họa` (ảnh + chú thích dịch) | `img` + `cap` của thẻ |
| callout `[!example]` | `example` từng bước (thêm/tách bước nếu sách giải gộp) |
| callout `[!warning]` (dễ nhầm) | câu `tf` hoặc phương án nhiễu của `mcq` |
| `## Các bước` | câu `order` |
| `thuat_ngu_goc` / aliases | câu `match` thuật ngữ Anh–Việt |
| dòng "Phân biệt/So sánh" | `match` hoặc `mcq` phân biệt hai khái niệm |
| công thức / phương pháp tính | bộ sinh `gen` |
| "Cần biết trước" | thứ tự bài; bài sau chỉ dùng kiến thức bài trước |

Mỗi bài 5–8 câu, trộn loại: khoảng 1/3 nhận biết (tf, match), 1/3 hiểu (mcq), 1/3 vận dụng (gen, order). Câu đầu của bài nên dễ.
