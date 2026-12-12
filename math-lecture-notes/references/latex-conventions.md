# Quy ước soạn LaTeX cho lecture note

Đọc file này trước khi viết chương đầu tiên. Mẫu đầy đủ: `assets/template/chapters/chuong01.tex`.

## Khung một mục (section)

```latex
\section{Tên mục}\label{sec:2-tenmuc}
\muctieu{CLO2, CLO3}{Câu 3 – tự luận tính toán}

\TomTatLyThuyet
  \begin{dinhnghia}[label=dn:2-ten]{Tên tùy chọn} ... \end{dinhnghia}
  \begin{dinhly}[label=dl:2-ten]{} ... \end{dinhly}      % {} nếu không đặt tên
  \begin{chuy} ... \end{chuy}                             % lỗi hay gặp, điều kiện dễ quên
  \begin{ghinho} ... \end{ghinho}                         % 2–5 gạch đầu dòng cuối phần lý thuyết

\PhanViDu
  \begin{vidu}[label=vd:2-ten] ... \end{vidu}             % ngắn, minh họa đúng 1 ý

\PhanBaiTapMau
  \begin{baitapmau}[label=btm:2-ten]
    Đề bài (đúng dạng đề thi).
    \begin{phantich} Ý tưởng / chọn phương pháp. \end{phantich}
    \begin{loigiai} Lời giải từng bước, có kết luận. \end{loigiai}
  \end{baitapmau}

\PhanBaiTapTuLuyen
  \baitap[1]{bt:2-ten1} Đề bài mức cơ bản.
  \baitap[2]{bt:2-ten2} Đề bài mức vận dụng.
  \baitap[3]{bt:2-ten3} Đề bài mức nâng cao.
```

Cuối chương (một lần):
```latex
\begin{dapanchuong}
\dapan{bt:2-ten1}{Đáp số cuối cùng.}
\dapan{bt:2-ten2}{Đáp số + 1–2 câu gợi ý hướng giải.}
\dapan{bt:2-ten3}{Gợi ý các bước chính (bài chứng minh: ý chính của chứng minh).}
\end{dapanchuong}
```

Môi trường khác có sẵn: `menhde`, `hequa`, `bode`, `congthuc` (cùng cú pháp `dinhly`).

### Câu trắc nghiệm (khi đề thi có phần trắc nghiệm)

```latex
\baitap[1]{bt:2-tn-ten}\TN Câu dẫn?
\begin{phuongan}
  \item Phương án A. \item Phương án B. \item Phương án C. \item Phương án D.
\end{phuongan}
```
Đáp án ghi `(B)` kèm một câu giải thích ngắn. Trải đều đáp án đúng giữa A–D (kiểm tra lại sau khi soạn
xong cả chương), và dùng phương án nhiễu là các nhầm lẫn thật của sinh viên.

### Mã lệnh (Python / Stata)

```latex
\begin{pycode} ... \end{pycode}       % khung xanh lá, tiêu đề "Python"
\begin{statacode} ... \end{statacode} % khung xanh dương, tiêu đề "Stata"
```
- Chú thích trong mã viết **không dấu** (listings + XeLaTeX đảo thứ tự ký tự có dấu tiếng Việt).
- Môi trường mã là verbatim: không đặt trong đối số của macro (`\dapan{..}{..}`, `\textbf{..}`).
  Cần mã trong đáp án thì viết `\dapan{nhãn}{Xem mã:}` rồi đặt khối mã ngay sau.
- Mọi đoạn mã phải được trích ra và chạy thử trên dữ liệu thật trước khi bàn giao; lưu kèm dự án một
  script tái lập toàn bộ con số (`code/`) và dữ liệu (`data/`).
- Học phần có phần mềm ghi trong đề cương khác với slide → dùng phần mềm của đề cương làm chính, kèm bảng
  lệnh tương đương của phần mềm kia; hỏi tác giả nếu không rõ.

### Dữ liệu ví dụ

Nếu tác giả có bộ dữ liệu riêng (thường là bộ dùng trên slide), dùng nó làm **ví dụ xuyên suốt** để học liệu
nhất quán với bài giảng; bộ dữ liệu kinh điển (Grunfeld, nlswork…) dùng cho bài tự luyện. Không suy đoán đơn
vị đo của biến khi tệp không ghi — viết "đơn vị theo tệp gốc" và nhắc tác giả bổ sung.

## Liều lượng gợi ý mỗi mục

- Lý thuyết: chỉ phần **cần cho đề thi**; chứng minh dài → đưa ý chính hoặc chỉ dẫn tới tài liệu.
- Ví dụ: 1–3, mỗi ví dụ ngay sau khái niệm nó minh họa (không dồn cuối).
- Bài tập mẫu: 1–3, phủ **mỗi dạng câu hỏi** trong cấu trúc đề thi mà mục phục vụ.
- Bài tự luyện: 4–8, phân bố khoảng 40% mức 1, 40% mức 2, 20% mức 3.

## Nhãn và tham chiếu

- Tiền tố: `ch:` chương, `sec:` mục, `dn:` `dl:` `md:` `hq:` `ct:` lý thuyết, `vd:` ví dụ,
  `btm:` bài tập mẫu, `bt:` bài tự luyện, `eq:` phương trình. Sau tiền tố là số chương,
  rồi tên ngắn không dấu: `dl:3-taylor`.
- Dùng `\cref{...}` (tự sinh "định lý 3.2", "ví dụ 1.1"); đầu câu dùng `\Cref`.
- Không viết số cứng ("xem Ví dụ 2") — sẽ sai khi thêm/bớt.

## Chú giải công thức bằng annotate-equations

Gói `annotate-equations.sty` đi kèm mẫu (đã nạp trong `lecturenote.sty`). Dùng để chỉ rõ
**ý nghĩa từng thành phần** của công thức then chốt ở phần Tóm tắt lý thuyết — công thức
sinh viên phải nhớ và hay nhầm (công thức tích ma trận, khai triển Taylor, công thức
Bayes, hàm mật độ, công thức định giá…). Không dùng trong ví dụ, lời giải hay bài tập —
ở đó chú giải làm rối và lấn chỗ.

```latex
\vspace{1.2em}                                   % chừa chỗ cho nhãn phía trên
\begin{equation*}
  \eqnmarkbox[lnBlue]{c3-fx}{f(x)} = \sum_{k=0}^{n}
  \frac{\eqnmarkbox[lnGreen]{c3-dk}{f^{(k)}(x_0)}}{k!}(x-x_0)^k + \eqnmark[lnOrange]{c3-Rn}{R_n(x)}
\end{equation*}
\annotate[yshift=0.8em]{above,right}{c3-fx}{hàm cần xấp xỉ}
\annotate[yshift=-0.8em]{below,left}{c3-dk}{đạo hàm cấp $k$ tại $x_0$}
\annotate[yshift=-0.8em]{below,right}{c3-Rn}{phần dư}
\vspace{1.2em}                                   % chừa chỗ cho nhãn phía dưới
```

Quy tắc:
- Tên nút **duy nhất trong toàn tài liệu** → đặt dạng `c<chương>-<tên>` (script kiểm tra sẽ báo trùng).
- Tối đa ~4 chú giải mỗi công thức; nhãn ≤ 6 từ; xen kẽ trên/dưới để không đè nhau.
- Chỉ dùng màu của mẫu: `lnBlue`, `lnGreen`, `lnOrange`, `lnPurple` (cùng một đại lượng → cùng màu ở mọi chỗ).
- Dùng trong `equation*` hoặc `\[...\]`, không dùng trong `align` nhiều dòng (nhãn của dòng này đè lên
  dòng kia). Hệ nhiều công thức: chú giải công thức đầu, các công thức sau để trơn.
- Bỏ phần đuôi "$i=1,\dots,N,\ t=1,\dots,T$" ra khỏi công thức có chú giải (viết ở câu sau): công thức
  hẹp lại, được căn giữa, nhãn bên trái không tràn ra lề.
- Hộp định lý chứa công thức chú giải nên có `\Needspace{14\baselineskip}` ngay trước, để tiêu đề hộp
  không bị tách sang trang trước.
- Cần biên dịch 2 lần (latexmk tự làm). Sau khi biên dịch, **xem trang PDF** có chú giải
  để chắc nhãn không tràn lề hoặc đè chữ; tràn lề → đổi `left`/`right` hoặc rút ngắn nhãn.

## Văn phong

- Tiếng Việt học thuật, câu ngắn; thuật ngữ mới in nghiêng lần đầu, kèm tiếng Anh trong
  ngoặc nếu sinh viên sẽ gặp trong tài liệu nước ngoài: *đạo hàm riêng* (partial derivative).
- Một khái niệm — một thuật ngữ trong toàn bộ tài liệu (ghi vào bảng ký hiệu khi soạn).
- Theo ký hiệu của **giáo trình chính** của học phần, trừ khi tác giả yêu cầu khác.
- Lời giải: mỗi bước một ý, nêu lý do (định lý nào, tính chất nào) ở các bước không hiển nhiên;
  kết thúc bằng câu kết luận trả lời đúng câu hỏi.
- Hình vẽ: TikZ/pgfplots trong file `.tex`, hoặc ảnh trong `figures/` (tạo bằng Python,
  lưu PDF/PNG) — kèm file sinh hình nếu có để tác giả sửa được.
