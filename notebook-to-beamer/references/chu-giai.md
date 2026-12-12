# Chú giải công thức và code

Hai cơ chế **khác nhau**, đừng trộn lẫn:

| Đối tượng | Cách chú giải | Gói cần |
|---|---|---|
| Công thức toán (`equation*`, `$...$`) | `annotate-equations` — mũi tên + nhãn | `annotate-equations`, `tikz` |
| Code (`lstlisting`) | thẻ số `\cnum{n}` + danh sách `chugiai` bên dưới | không cần gói nào thêm |

**Không dùng `annotate-equations` cho code.** Không `\tikzmarknode`, không `\eqnmarkbox`,
không `\annotate` bên trong `lstlisting`. Lý do: mũi tên vẽ đè lên khối code hay lệch cột,
tốn `\vspace` chống tràn, phải biên dịch 2 lần, và mất tô màu cú pháp ở đoạn bị escape.
Thẻ số cho cùng thông tin sư phạm mà chỉ cần một lượt biên dịch.

Các đoạn dưới đây **đã biên dịch thử và soi ảnh kết xuất**, dùng lại được ngay.

---

# PHẦN A — Công thức toán (`annotate-equations`)

Bắt buộc: gói này dựa trên `remember picture` của TikZ nên **phải biên dịch ít nhất 2 lần**
(hoặc dùng `latexmk`), lần đầu mũi tên sẽ lệch chỗ.

## A1. Đánh dấu mục tiêu

| Lệnh | Hiệu ứng |
|---|---|
| `\eqnmarkbox[màu]{tên}{nội dung}` | tô nền nhạt phía sau |
| `\eqnmark[màu]{tên}{nội dung}` | đổi màu chữ |
| `\tikzmarknode[outer ysep=4pt]{tên}{nội dung}` | không tô gì, chỉ đặt neo |

`tên` là định danh nội bộ, phải **duy nhất trong toàn file** (không chỉ trong frame).
Quy ước đặt tên: `<mục>-<khái niệm>`, ví dụ `lin-w`, `lin-b`, `grad-lr`.

## A2. Gắn nhãn

```latex
\annotate[<tùy chọn tikz>]{<khoá>}{<tên node>[,tên node...]}{<nội dung nhãn>}
\annotatetwo[<tùy chọn tikz>]{<khoá>}{<node 1>}{<node 2>}{<nội dung nhãn>}
```

* `<tùy chọn tikz>`: chủ yếu là `yshift` (dương = lên, âm = xuống) và `xshift`.
* `<khoá>` chọn trong: `above` (mặc định) / `below`, `right` (mặc định) / `left`,
  `label above` (mặc định) / `label below` — riêng `label above/below` chỉ có tác dụng
  với `\annotatetwo`.
* Nhãn **nằm dưới công thức thì phải có `below`** kèm `yshift` âm, nếu không mũi tên
  sẽ vẽ ngược.
* `\annotatetwo` dùng khi một nhãn giải thích hai vị trí giống nhau (ví dụ cùng một biến
  xuất hiện hai vế).

## A3. Mẫu chuẩn

```latex
\begin{frame}{Hồi quy tuyến tính}
\vspace{3em}
\begin{equation*}
\eqnmarkbox[blue]{yhat}{\hat{y}} = \eqnmarkbox[red]{w}{\mathbf{w}}^{\top}
\eqnmarkbox[green!60!black]{x}{\mathbf{x}} + \eqnmarkbox[orange]{b}{b}
\end{equation*}
\annotate[yshift=1.5em]{above,left}{yhat}{giá trị dự đoán}
\annotate[yshift=0.6em]{above}{w}{vector trọng số}
\annotate[yshift=-0.6em]{below}{x}{vector đặc trưng}
\annotate[yshift=-1.6em]{below,label below}{b}{hệ số chặn}
\vspace{2em}
\end{frame}
```

Điểm sống còn: **`\vspace` trước và sau công thức**. Chú giải được vẽ đè lên (overlay),
không chiếm chỗ trong dòng chảy văn bản, nên không chừa khoảng trắng thì nhãn sẽ đè lên
tiêu đề frame hoặc dòng kế tiếp. Kinh nghiệm: mỗi tầng nhãn cần khoảng `1.2em`; hai tầng
phía trên → `\vspace{3em}`, hai tầng phía dưới → `\vspace{3em}` sau công thức.

Các `yshift` nên cách nhau ~`1em` để nhãn không chồng nhau.

## A4. Tinh chỉnh

```latex
\renewcommand{\eqnhighlightheight}{\mathstrut}          % vùng tô cao đều nhau
\renewcommand{\eqnhighlightheight}{\vphantom{\hat{H}}\mathstrut}  % khi có mũ/dấu
\renewcommand{\eqnhighlightshade}{17}                   % 0 = trắng, 100 = màu đặc
\renewcommand{\eqnannotationfont}{\sffamily\scriptsize} % phông nhãn
\tikzset{annotate equations/arrow/.style={->}}          % đổi chiều mũi tên
```

Chú giải toán tử quan hệ (`=`, `\leq`) làm hỏng khoảng cách của TeX — phải bọc thêm
`\mathrel`:

```latex
a \mathrel{\tikzmarknode{eq}{=}} b
```

---

# PHẦN B — Code (thẻ số, **không** dùng `annotate-equations`)

Template đã định nghĩa sẵn ba thứ:

```latex
\cnum{1}                  % thẻ số nền xanh, chữ trắng
\chl{\texttt{predict}}    % tô nền vàng một đoạn code cần nhấn
\begin{chugiai} ... \end{chugiai}   % danh sách giải thích, nhãn là \cnum{...}
```

Style `pycode` bật `escapeinside={(*}{*)}`: mọi thứ nằm giữa `(*` và `*)` được xử lý như
LaTeX bình thường ngay giữa đoạn code. Đó là cách chèn thẻ số vào cuối dòng.

## B1. Mẫu chuẩn — thẻ số cuối dòng

```latex
\begin{frame}[fragile]{Huấn luyện mô hình}
\begin{lstlisting}
model = LinearRegression()(*\hspace{5pt}\cnum{1}*)
model.fit(X_train, y_train)(*\hspace{5pt}\cnum{2}*)
y_pred = model.(*\chl{\texttt{predict}}*)(X_test)(*\hspace{5pt}\cnum{3}*)
\end{lstlisting}
\begin{chugiai}
	\item[\cnum{1}] Tạo đối tượng ước lượng --- chưa học gì cả.
	\item[\cnum{2}] Học tham số từ dữ liệu huấn luyện.
	\item[\cnum{3}] Dự đoán trên tập kiểm tra.
\end{chugiai}
\end{frame}
```

Quy tắc:

* `\hspace{5pt}` trước `\cnum` để thẻ không dính sát ký tự cuối dòng code.
* Thẻ đặt **cuối dòng**, không đặt giữa dòng — giữa dòng sẽ phá cột và làm code khó đọc.
* Đánh số **liên tục trong một frame**, bắt đầu lại từ 1 ở frame sau. Không cần duy nhất
  toàn file (khác hẳn `\tikzmarknode`).
* Tối đa **4 thẻ một frame**. Cần nhiều hơn nghĩa là frame đang ôm quá nhiều ý → tách.
* Thứ tự trong `chugiai` phải khớp thứ tự thẻ trong code.
* Mỗi mục chú giải một dòng, ≤ 12 từ. Phần còn lại là lời giảng.

## B2. Nhấn một đoạn code — `\chl`

Khi chỉ cần chỉ ra "chỗ này quan trọng" mà không cần giải thích dài:

```latex
x_train, x_test = (*\chl{\texttt{train\_test\_split}}*)(X, y, test_size=0.2)
```

* Luôn bọc trong `\texttt{...}` — không có nó, chữ nhảy sang phông thường và lệch cột.
* Trong `\texttt{}` phải escape `_` thành `\_`.
* Đoạn được escape **mất tô màu cú pháp**; chỉ escape đúng từ khoá cần nhấn, không escape
  cả dòng.

## B3. Biến thể — chú giải theo số dòng

Khi code có `numbers=left` và không muốn chèn gì vào trong khối:

```latex
\begin{frame}[fragile]{Vòng lặp \texttt{while}}
\begin{lstlisting}
i = 1
while i <= 10:
    print(i)
    i += 1
\end{lstlisting}
\begin{chugiai}
	\item[\textbf{2}] Điều kiện kiểm tra \emph{trước} mỗi lượt lặp.
	\item[\textbf{4}] Quên dòng này $\Rightarrow$ lặp vô hạn.
\end{chugiai}
\end{frame}
```

Cách này an toàn tuyệt đối (không đụng gì vào khối code) nhưng người học phải tự dò số
dòng. Ưu tiên B1; dùng B3 khi code có ký tự lạ dễ vỡ escape.

## B4. Bẫy cần tránh

* Ký tự `(*` và `*)` xuất hiện thật trong code là cực hiếm, nhưng nếu có (chuỗi chứa `(*`),
  đổi `escapeinside` cho frame đó sang cặp khác: `\begin{lstlisting}[escapeinside={@@}{@@}]`.
* Frame có `lstlisting` **luôn** cần `[fragile]`.
* `\begin{lstlisting}` bắt đầu ở **cột 1**, kể cả khi nằm trong `block`.
* Không cần `\vspace` chống tràn như bên công thức — `chugiai` chiếm chỗ thật trong dòng
  chảy văn bản, nên chỉ cần đếm dòng cho khỏi tràn khung.

---

# Khi nào dùng — và khi nào đừng

Dùng khi lần đầu giới thiệu một công thức hoặc dòng code mà **tên các thành phần chính là
bài học**: phương trình mô hình, hàm mất mát, quy tắc cập nhật, chữ ký hàm, chuỗi phương
thức.

Đừng dùng cho: code dài, mọi ví dụ, hay chỗ mà một dòng chú thích `#` trong code cũng đủ.
Mật độ hợp lý là **1–2 slide có chú giải cho mỗi section**. Lạm dụng thì slide rối.
