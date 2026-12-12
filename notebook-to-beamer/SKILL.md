---
name: notebook-to-beamer
description: Chuyển notebook Jupyter (.ipynb) thành slide bài giảng LaTeX Beamer theo mẫu UEL — Khoa Toán Kinh tế, cấu trúc định nghĩa → ví dụ → bài tập, chú giải công thức bằng gói annotate-equations và chú giải code bằng thẻ số. Converts Jupyter notebooks into LaTeX Beamer lecture slides using the UEL template. Hãy dùng skill này bất cứ khi nào người dùng nhắc tới việc chuyển notebook/ipynb thành slide, soạn slide bài giảng từ notebook, "làm slide chương X" cho môn Lập trình cơ bản hoặc Giới thiệu học máy, tạo file Chuong*.tex, hay muốn slide beamer có logo UEL — kể cả khi họ chỉ đưa file .ipynb kèm câu "làm slide giúp mình" mà không nói rõ định dạng.
---

# Notebook → slide Beamer (mẫu UEL)

Skill này biến một notebook giảng dạy thành **một file `.tex` cho một chương**, dùng đúng
preamble mà Khoa đang dùng, và tổ chức nội dung theo mạch sư phạm **định nghĩa → ví dụ →
bài tập**.

Điều quan trọng nhất cần hiểu: đây **không phải** việc chuyển đổi cơ học từng cell.
Notebook là môi trường tuyến tính để chạy thử; slide là công cụ để giảng. Một notebook 60
cell thường ra khoảng 20–30 slide, và nhiều cell (thiết lập môi trường, thử nghiệm dở dang,
in kiểm tra) sẽ bị bỏ hẳn. Nhiệm vụ là **biên tập lại**, không phải sao chép.

## Tài nguyên trong skill

| Đường dẫn | Dùng khi nào |
|---|---|
| `scripts/nb_tools.py` | luôn dùng — đọc notebook mà không nạp cả file vào ngữ cảnh |
| `assets/template_chuong.tex` | luôn dùng — khung file đầu ra |
| `assets/UEL.png` | copy sang cùng thư mục file `.tex` nếu người dùng chưa có |
| `references/mau-frame.md` | trước khi viết frame — thư viện mẫu 10 loại frame |
| `references/chu-giai.md` | khi cần chú giải công thức (annotate-equations) hoặc code (thẻ số) |

> **Quy tắc bất di bất dịch:** `annotate-equations` **chỉ** dùng cho công thức toán. Code
> chú giải bằng thẻ số `\cnum{n}` + danh sách `chugiai` — không `\tikzmarknode`, không
> `\annotate` bên trong `lstlisting`.

---

## BƯỚC 0 — Kiểm kê

```bash
python3 scripts/nb_tools.py outline duong/dan/notebook.ipynb
```

Lệnh này in cây heading và tóm tắt từng cell (số dòng, loại output, cảnh báo cell code dài).
Đọc kết quả này trước, **đừng `cat` cả notebook** — file `.ipynb` chứa base64 của ảnh và sẽ
làm nghẽn ngữ cảnh.

Nếu người dùng đưa nhiều notebook, hỏi rõ: mỗi notebook là một chương, hay gộp nhiều
notebook thành một chương? Đừng tự đoán.

---

## BƯỚC 1 — Đề xuất mục lục và DỪNG LẠI chờ xác nhận

Đây là điểm kiểm soát bắt buộc của quy trình. Người dùng muốn duyệt bố cục **trước khi**
sinh slide, vì sửa mục lục thì rẻ còn sửa 30 frame đã viết thì đắt.

Trình bày trong khung chat (không ghi ra file) theo dạng:

```
## Chương 3: Cấu trúc điều khiển  —  đề xuất mục lục

1. Câu lệnh rẽ nhánh          (cell 4–15)   → 3 định nghĩa, 2 ví dụ, 1 bài tập
2. Vòng lặp for               (cell 16–31)  → 2 định nghĩa, 3 ví dụ, 1 bài tập
3. Vòng lặp while             (cell 32–40)  → 1 định nghĩa, 2 ví dụ, 1 bài tập
4. Lỗi thường gặp             (cell 41–46)  → 1 slide tổng hợp

Ước tính: 24 slide.
Chú giải dự kiến: mục 2 (cú pháp for — thẻ số), mục 3 (điều kiện dừng — thẻ số).
Bỏ qua: cell 0–3 (import và thiết lập), cell 22 (thử nghiệm trùng ví dụ 2.1),
        cell 47–52 (phần nháp cuối notebook).
```

Kèm theo tối đa 2–3 câu hỏi thực sự cần thiết, ví dụ: mục 4 nên là section riêng hay gộp
vào mục 3? có cần slide đáp án cho bài tập không? tên học phần ghi trên trang bìa là gì?

Rồi **dừng lại**. Không sinh file `.tex` ở lượt này, kể cả khi mục lục có vẻ hiển nhiên.

---

## BƯỚC 2 — Sinh file `.tex`

Sau khi người dùng xác nhận (kể cả khi họ sửa vài mục), mới bắt đầu viết.

1. Copy `assets/template_chuong.tex` thành `Chuong<N>.tex` trong thư mục làm việc, thay
   `<<<TEN HOC PHAN>>>`, `<<<N>>>`, `<<<TEN CHUONG>>>`.
2. Nếu notebook có biểu đồ cần đưa lên slide:
   ```bash
   python3 scripts/nb_tools.py extract notebook.ipynb --outdir figures --prefix ch3
   ```
3. Nạp nội dung theo từng mục, đừng nạp cả notebook một lần:
   ```bash
   python3 scripts/nb_tools.py cells notebook.ipynb --range 16-31
   ```
4. Đọc `references/mau-frame.md` và viết các frame. Với mục nào cần chú giải, đọc thêm
   `references/chu-giai.md`.

### Mạch nội dung của mỗi section

Bám đúng thứ tự này — đó là yêu cầu cốt lõi của người dùng:

1. **Định nghĩa / cú pháp** — dùng `block`. Nêu khái niệm bằng lời trước, rồi mới đến cú
   pháp. Đây là chỗ đặt chú giải nếu có nhiều thành phần cần gọi tên:
   * công thức toán → `annotate-equations` (mũi tên + nhãn);
   * cú pháp, chữ ký hàm, chuỗi phương thức → thẻ số `\cnum{n}` cuối dòng kèm danh sách
     `chugiai`. **Tuyệt đối không** dùng `annotate-equations` cho code.
2. **Ví dụ** — dùng `exampleblock` hoặc frame code kèm kết quả. Ví dụ lấy từ notebook,
   nhưng đã **rút gọn**: bỏ import lặp, bỏ dòng in kiểm tra, đổi tên biến cho rõ nghĩa nếu
   trong notebook đặt tạm (`a`, `tmp`, `x1`).
3. **Bài tập** — ít nhất một frame cuối mỗi section. Nếu notebook đã có bài tập thì dùng
   lại; nếu không, tự soạn bám sát ví dụ vừa dạy.

### Nguyên tắc biên tập

* **Một ý một slide.** Cell notebook dài 30 dòng phải tách; nội dung tràn khỏi khung là lỗi
  nghiêm trọng nhất của slide sinh tự động.
* **Tối đa ~12 dòng code mỗi frame.** Vượt thì tách phần, hoặc lược bằng `# ...`.
* **Mọi frame chứa `lstlisting`/`\lstinline`/`verbatim` phải có `[fragile]`.** Thiếu là lỗi
  biên dịch. Kiểm tra lại toàn file trước khi giao.
* **`\begin{lstlisting}` bắt đầu ở cột 1**, kể cả khi nằm trong `block`.
* **Chuyển văn xuôi markdown thành gạch đầu dòng.** Đoạn văn 5 dòng trong notebook thành
  2–3 bullet; chi tiết còn lại là lời giảng, không phải chữ trên slide.
* **Bỏ output nhiễu**: cảnh báo, thanh tiến trình, `<matplotlib...object at 0x...>`.
  DataFrame chuyển thành `tabular` gọn (xem mẫu frame 7), đừng dán HTML.
* **Giữ nguyên thuật ngữ tiếng Anh trong ngoặc** ở lần xuất hiện đầu: "biến (*variable*)",
  "quá khớp (*overfitting*)" — sinh viên cần đọc được tài liệu tiếng Anh.
* Tên biến, tên hàm, tên file trong văn xuôi để trong `\texttt{}` hoặc `\lstinline|...|`.
* Ký tự đặc biệt trong văn xuôi phải escape: `_` `%` `&` `#` `$`. Rất dễ sót khi chép tên
  hàm kiểu `train_test_split` ra ngoài môi trường code.

---

## BƯỚC 3 — Kiểm tra trước khi giao

Nếu môi trường có LaTeX, biên dịch **hai lần** (chú giải công thức cần lượt thứ hai để định
vị; chú giải code bằng thẻ số thì một lượt là đủ):

```bash
latexmk -pdf -interaction=nonstopmode Chuong3.tex
```

Rồi kết xuất vài trang ra ảnh và **nhìn thật sự** — đặc biệt các frame có chú giải và frame
nhiều code, để bắt lỗi tràn khung:

```bash
pdftoppm -png -r 90 Chuong3.pdf trang
```

Nếu không biên dịch được (thiếu gói `vietnam` chẳng hạn), nói rõ với người dùng là file chưa
được biên dịch thử, và tự rà lại checklist:

- [ ] Mọi frame có code đều `[fragile]`
- [ ] Không frame nào quá ~12 dòng code hoặc quá ~8 bullet
- [ ] Không có `\tikzmarknode`, `\eqnmarkbox` hay `\annotate` nào nằm trong `lstlisting`
- [ ] Tên node trong `\eqnmarkbox`/`\tikzmarknode` (chỉ ở công thức) duy nhất trên toàn file
- [ ] Có `\vspace` trước/sau mỗi công thức có chú giải
- [ ] Mỗi frame code có chú giải: thẻ số liên tục từ 1, khớp thứ tự với danh sách `chugiai`
- [ ] Đường dẫn hình khớp với thư mục `figures/` thực tế
- [ ] `UEL.png` nằm cùng thư mục file `.tex`
- [ ] `_ % & #` trong văn xuôi đã escape
- [ ] Mỗi section có đủ định nghĩa, ví dụ và bài tập

Giao file `.tex` (kèm `figures/` nếu có) và tóm tắt ngắn: bao nhiêu slide, chỗ nào đã đặt
chú giải, cell nào đã bỏ và vì sao. Nhắc người dùng biên dịch 2 lần nếu họ tự chạy.

---

## Ghi chú

* Mẫu đang dùng khổ 4:3 mặc định. Muốn 16:9 thì thêm `aspectratio=169` vào tuỳ chọn
  `\documentclass` — nhưng chỉ đổi khi người dùng yêu cầu, vì các file chương khác của Khoa
  đang là 4:3.
* Chú thích tiếng Việt bên trong `lstlisting` có thể lỗi phông tuỳ bản TeX. Ưu tiên viết
  chú thích code không dấu, hoặc đưa lời giải thích ra ngoài khối code dưới dạng bullet.
* Notebook R (`.ipynb` kernel R) dùng được cùng quy trình; chỉ cần đổi `language=R` trong
  `\lstdefinestyle{pycode}`.
