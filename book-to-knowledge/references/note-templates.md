# Mẫu note và quy ước

## Mục lục
1. Quy ước đặt tên
2. Thuộc tính (frontmatter)
3. Mẫu note nguyên tử
4. Mẫu MOC chương
5. Mẫu note sách
6. Cú pháp Obsidian cần nhớ

## 1. Quy ước đặt tên

Tên file (không có `.md`) chính là tên dùng trong `[[...]]`, nên tên phải:

- **Là danh từ/cụm danh từ tiếng Việt chuẩn** cho khái niệm: `Phương sai`, `Định lý giới hạn trung tâm`, `Mô hình CAPM`. Với sách phi hư cấu, luận điểm có thể đặt tên bằng một **câu khẳng định ngắn**: `Thói quen nhỏ cộng dồn theo lãi kép`.
- **Viết hoa chữ đầu**, phần sau viết thường trừ tên riêng/viết tắt (`Kiểm định t`, `Hồi quy OLS`).
- **Không chứa** các ký tự `* " \ / < > : | ? # ^ [ ]`. Thay `:` bằng ` - `, thay `/` bằng ` và ` hoặc `-`.
- **Duy nhất trong cả vault**. Nếu hai nghĩa trùng chữ, phân biệt bằng ngoặc: `Mô men (xác suất)`, `Mô men (cơ học)`.
- Thuật ngữ gốc, ký hiệu, tên gọi khác → đưa vào `aliases`, không đưa vào tên file.

Lưu ý: Obsidian **chỉ** tìm liên kết theo tên file. `[[Variance]]` sẽ không trỏ tới note `Phương sai` dù có alias `Variance`. Muốn hiển thị chữ khác thì viết `[[Phương sai|variance]]`.

## 2. Thuộc tính (frontmatter)

| Thuộc tính | Kiểu | Ý nghĩa |
|---|---|---|
| `tags` | danh sách | luôn có `kien-thuc/<loai>` và `sach/<slug>` |
| `aliases` | danh sách | thuật ngữ gốc, ký hiệu, tên gọi khác |
| `thuat_ngu_goc` | văn bản | thuật ngữ gốc chính (ví dụ `Variance`) |
| `loai` | văn bản | một trong các loại ở dưới |
| `sach` | văn bản | `"[[<Tên sách>]]"` — có ngoặc kép |
| `moc` | văn bản | `"[[MOC - Chương 03 - …]]"` — có ngoặc kép |
| `chuong` | số | số chương (để lọc trong Bases, Canvas) |
| `trang` | văn bản | trang in, ví dụ `"45-47"` |
| `ngay_tao` | ngày | `YYYY-MM-DD` |

Giá trị `loai` (cũng dùng làm tag `kien-thuc/<loai>`):
`khai-niem`, `dinh-nghia`, `dinh-ly` (gồm mệnh đề, hệ quả, bổ đề), `cong-thuc`, `mo-hinh`, `phuong-phap` (thuật toán, quy trình, kỹ thuật), `luan-diem` (claim/ý tưởng của tác giả), `nguyen-ly` (nguyên tắc, quy luật thực nghiệm), `vi-du-kinh-dien` (chỉ cho ví dụ nổi tiếng đáng thành note riêng).

Tag không có dấu, viết thường, nối bằng `-`, vì tag có khoảng trắng sẽ bị cắt.

## 3. Mẫu note nguyên tử

```markdown
---
tags:
  - kien-thuc/dinh-nghia
  - sach/xstk-ross
aliases:
  - Variance
  - Var(X)
thuat_ngu_goc: Variance
loai: dinh-nghia
sach: "[[A First Course in Probability]]"
moc: "[[MOC - Chương 04 - Biến ngẫu nhiên]]"
chuong: 4
trang: "135-137"
ngay_tao: 2026-12-12
---

# Phương sai

> [!abstract] Ý chính
> Phương sai đo mức độ các giá trị của biến ngẫu nhiên phân tán quanh [[Kỳ vọng]] của nó: càng lớn thì càng phân tán.

## Nội dung

Với biến ngẫu nhiên $X$ có kỳ vọng $\mu = E[X]$,

$$
\operatorname{Var}(X) = E\big[(X-\mu)^2\big] = E[X^2] - \mu^2
$$

trong đó $E[X^2]$ là [[Mô men (xác suất)|mô men bậc hai]]. Đơn vị của phương sai là bình phương đơn vị của $X$, nên thường dùng [[Độ lệch chuẩn]] để diễn giải.

> [!example] Ví dụ
> Tung một xúc xắc cân đối: $E[X] = 3{,}5$, $E[X^2] = 91/6$, nên $\operatorname{Var}(X) = 35/12 \approx 2{,}92$.

> [!warning] Dễ nhầm
> $\operatorname{Var}(X+Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$ chỉ đúng khi $X, Y$ [[Biến ngẫu nhiên độc lập|độc lập]] (tổng quát: cộng thêm $2\operatorname{Cov}(X,Y)$).

## Liên kết
- Cần biết trước: [[Kỳ vọng]], [[Biến ngẫu nhiên]]
- Dẫn tới: [[Độ lệch chuẩn]], [[Hiệp phương sai]], [[Bất đẳng thức Chebyshev]]
- Phân biệt với: [[Phương sai mẫu]]

## Nguồn
- [[A First Course in Probability]], Ch. 4, tr. 135–137 — [[ross-probability.pdf#page=149|mở trang]]
```

Ghi chú về mẫu:

- Callout `[!abstract] Ý chính` luôn có, 1–3 câu, đọc riêng vẫn hiểu. Đây là phần người dùng thấy khi rê chuột xem trước liên kết.
- `## Nội dung` là phần chính; độ dài tùy loại (một định lý cần nêu đủ giả thiết; một luận điểm cần lý lẽ và bằng chứng tác giả đưa ra).
- Callout `[!example]`, `[!warning]`, `[!tip]`, `[!question]` chỉ thêm khi có thứ đáng nói, không nhồi cho đủ mẫu.
- Liên kết tới PDF chỉ thêm khi file sách thực sự được chép vào vault; số sau `#page=` là **trang PDF**, chữ hiển thị là **trang in**.
- Ngày tạo: dùng ngày hôm nay.

### Biến thể theo loại

- **dinh-ly**: `## Phát biểu` (đủ giả thiết, ghi rõ điều kiện) → `## Ý nghĩa / trực giác` → `## Phác thảo chứng minh` (tùy chọn, vài dòng ý chính, không chép nguyên chứng minh) → `## Liên kết`.
- **cong-thuc**: công thức trong `$$` → bảng giải thích ký hiệu → điều kiện áp dụng → ví dụ số ngắn.
- **mo-hinh**: `## Giả định` → `## Phương trình` → `## Diễn giải` → `## Hạn chế`.
- **phuong-phap**: `## Khi nào dùng` → `## Các bước` (danh sách đánh số) → `## Lưu ý`.
- **luan-diem**: tên note là câu khẳng định; `## Lập luận` → `## Bằng chứng tác giả đưa ra` → `## Phản biện / giới hạn` (nếu sách hoặc kiến thức chung có) → `## Áp dụng`.

## 4. Mẫu MOC chương

```markdown
---
tags:
  - moc
  - sach/xstk-ross
sach: "[[A First Course in Probability]]"
chuong: 4
trang: "117-186"
---

# Chương 4 - Biến ngẫu nhiên

Chương này chuyển từ xác suất của biến cố sang [[Biến ngẫu nhiên]]: một con số gắn với kết quả ngẫu nhiên. Hai đại lượng tóm tắt trung tâm là [[Kỳ vọng]] và [[Phương sai]]; phần sau giới thiệu các phân phối rời rạc thường gặp.

## Nền tảng
- [[Biến ngẫu nhiên]] — ánh xạ từ kết quả sang số thực
- [[Hàm khối xác suất]] — …

## Đặc trưng số
- [[Kỳ vọng]] — …
- [[Phương sai]] — …

## Các phân phối rời rạc
- [[Phân phối nhị thức]] — …
- [[Phân phối Poisson]] — …

## Bản đồ
![[Bản đồ - Chương 04.canvas]]

← [[MOC - Chương 03 - Xác suất có điều kiện|Chương 3]] · [[A First Course in Probability|Mục lục sách]] · [[MOC - Chương 05 - Biến ngẫu nhiên liên tục|Chương 5]] →
```

Mỗi dòng: liên kết + một cụm mô tả ngắn. Xếp theo thứ tự nên học, không theo thứ tự chữ cái. Dòng nhúng Canvas chỉ thêm khi đã tạo Canvas cho chương.

## 5. Mẫu note sách

```markdown
---
tags:
  - sach
  - sach/xstk-ross
tac_gia:
  - Sheldon Ross
nam: 2019
nha_xb: Pearson
ngon_ngu_goc: Tiếng Anh
file: "[[ross-probability.pdf]]"
ngay_doc: 2026-12-12
---

# A First Course in Probability

> [!abstract] Quyển sách nói gì
> 3–5 câu: mục tiêu, đối tượng, mạch lớn của sách.

## Ý tưởng lớn
- 5–10 gạch đầu dòng, mỗi dòng nối tới note quan trọng nhất của ý đó.

## Các chương
1. [[MOC - Chương 01 - Phép đếm|Phép đếm]]
2. …

## Tra cứu
![[xstk-ross.base]]
```

Tên note sách = tên sách (bỏ ký tự cấm, bỏ phụ đề nếu quá dài). Dòng nhúng `.base` chỉ thêm khi có tạo file Bases.

## 6. Cú pháp Obsidian cần nhớ

- Wikilink trong YAML **phải có ngoặc kép**: `sach: "[[Tên sách]]"`. Không có ngoặc kép, YAML đọc thành danh sách lồng nhau.
- Trong bảng Markdown, dấu `|` của alias phải thoát: `[[Phương sai\|variance]]`.
- Công thức: `$...$` (cùng dòng), `$$...$$` (khối, đặt trên dòng riêng). MathJax trong Obsidian không biết macro riêng của sách → viết bằng lệnh chuẩn (`\operatorname{Var}`, `\mathbb{E}`…).
- Dấu đô-la tiền tệ: `\$100`, nếu không Obsidian sẽ hiểu là bắt đầu công thức.
- Callout: `> [!loai] Tiêu đề`; thêm `-` sau `]` để gập mặc định: `> [!example]- Ví dụ`.
- Nhúng: `![[Note]]`, `![[file.pdf#page=12]]`, `![[ban-do.canvas]]`.
- Tiêu đề `# …` đầu note trùng tên file, để đọc riêng file vẫn rõ.
