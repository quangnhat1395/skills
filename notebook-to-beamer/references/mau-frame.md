# Thư viện mẫu frame

Mọi frame có `lstlisting`, `verbatim`, hoặc `\lstinline` **bắt buộc** khai báo `[fragile]`,
nếu không LaTeX báo lỗi khó hiểu.

---

## 1. Mở đầu section

```latex
\section{Cấu trúc điều khiển}
\begin{frame}{Nội dung}
	\tableofcontents[currentsection]
\end{frame}
```

Chỉ chèn frame `currentsection` khi chương có từ 3 section trở lên; chương ngắn thì bỏ để
đỡ loãng.

---

## 2. Mục tiêu chương (đặt ngay sau slide Nội dung)

```latex
\begin{frame}{Mục tiêu chương}
	Sau chương này, sinh viên có thể:
	\begin{itemize}
		\item Giải thích được \dots
		\item Viết được chương trình \dots
		\item Vận dụng \dots\ để giải quyết \dots
	\end{itemize}
\end{frame}
```

Động từ nên bám thang Bloom (giải thích / viết / vận dụng / phân tích) để còn ánh xạ CLO.

---

## 3. Định nghĩa — khái niệm

```latex
\begin{frame}{Biến và phép gán}
	\begin{block}{Định nghĩa}
		\textbf{Biến} (\textit{variable}) là tên tham chiếu đến một vùng nhớ chứa dữ liệu.
	\end{block}
	\begin{itemize}
		\item Tên biến phân biệt hoa/thường.
		\item Gán bằng toán tử \lstinline|=|, đọc là \emph{gán}, không phải \emph{bằng}.
	\end{itemize}
	\begin{alertblock}{Lưu ý}
		\lstinline|x = x + 1| hợp lệ trong lập trình nhưng vô nghĩa trong toán học.
	\end{alertblock}
\end{frame}
```

Frame này có `\lstinline` → phải `[fragile]`. (Ở trên bỏ qua cho gọn; khi sinh file thật thì
luôn viết `\begin{frame}[fragile]{...}`.)

Ba loại block dùng nhất quán:

| Block | Dùng cho |
|---|---|
| `block` | định nghĩa, tính chất, cú pháp |
| `exampleblock` | ví dụ, minh hoạ, kết quả |
| `alertblock` | lỗi thường gặp, cảnh báo, điều kiện áp dụng |

---

## 4. Cú pháp (syntax box) — kiểu "khung mẫu"

```latex
\begin{frame}[fragile]{Câu lệnh \texttt{for}}
	\begin{block}{Cú pháp}
\begin{lstlisting}
for <bien_lap> in <doi_tuong_lap_duoc>:
    <than_vong_lap>
\end{lstlisting}
	\end{block}
	\begin{itemize}
		\item Dấu hai chấm kết thúc dòng đầu.
		\item Thân vòng lặp thụt vào 4 dấu cách --- Python dùng thụt lề thay cho ngoặc nhọn.
	\end{itemize}
\end{frame}
```

`\begin{lstlisting}` phải bắt đầu ở **cột 1**, không thụt lề, kể cả khi nằm trong block.

---

## 5. Ví dụ — code kèm kết quả

```latex
\begin{frame}[fragile]{Ví dụ 2.1: Tính tổng dãy số}
\begin{lstlisting}
tong = 0
for i in range(1, 11):
    tong += i
print("Tong 1..10 =", tong)
\end{lstlisting}
	\begin{exampleblock}{Kết quả}
\begin{lstlisting}[style=pyout]
Tong 1..10 = 55
\end{lstlisting}
	\end{exampleblock}
\end{frame}
```

Quy tắc dung lượng: **tối đa ~12 dòng code** trên một frame. Code dài hơn thì tách thành
"phần 1 / phần 2", hoặc lược bỏ dòng không cốt lõi và ghi `# ...` thay thế. Đừng dùng
`allowframebreaks` cho code — nó cắt giữa khối rất xấu.

---

## 5b. Code có chú giải (thẻ số)

Không dùng `annotate-equations` ở đây — xem `references/chu-giai.md`, phần B.

```latex
\begin{frame}[fragile]{Cú pháp \texttt{range}}
\begin{lstlisting}
for i in range(1, 11, 2):(*\hspace{5pt}\cnum{1}*)
    print(i)(*\hspace{5pt}\cnum{2}*)
\end{lstlisting}
	\begin{chugiai}
		\item[\cnum{1}] \texttt{range(bat\_dau, ket\_thuc, buoc)} --- không lấy giá trị cuối.
		\item[\cnum{2}] Thân vòng lặp thụt vào 4 dấu cách.
	\end{chugiai}
\end{frame}
```

Tối đa 4 thẻ một frame, đánh số lại từ 1 ở mỗi frame.

---

## 6. Ví dụ có hình (biểu đồ từ notebook)

```latex
\begin{frame}[fragile]{Ví dụ 3.2: Phân phối biến \texttt{age}}
\begin{lstlisting}
import seaborn as sns
sns.histplot(df["age"], bins=20)
\end{lstlisting}
	\begin{center}
		\includegraphics[width=0.62\textwidth]{figures/ch3_cell021_0.png}
	\end{center}
\end{frame}
```

Ảnh lấy từ `nb_tools.py extract`. Bề rộng 0.55--0.7\textwidth là vừa khung 4:3; hình có
kèm code thì để nhỏ hơn.

---

## 7. Bảng kết quả (DataFrame)

Không dán HTML của pandas. Chuyển thành `tabular` gọn, chỉ giữ vài dòng đầu:

```latex
\begin{frame}{Dữ liệu mẫu}
	\begin{center}
	\begin{tabular}{lrrl}
		\toprule
		Tên & Tuổi & Điểm & Lớp \\
		\midrule
		An   & 20 & 8.5 & K21 \\
		Bình & 21 & 7.0 & K21 \\
		\bottomrule
	\end{tabular}
	\end{center}
	\small Nguồn: \texttt{sinhvien.csv} (5 dòng đầu trên tổng số 320 dòng).
\end{frame}
```

---

## 8. Bài tập

Mỗi section kết thúc bằng ít nhất một frame bài tập.

```latex
\begin{frame}[fragile]{Bài tập}
	\begin{enumerate}
		\item Viết chương trình in ra các số chẵn từ 1 đến 100.
		\item Cho \lstinline|s = "Hello UEL"|. In ra chuỗi đảo ngược mà không dùng
		      \lstinline|reversed()|.
		\item<2-> \textbf{Nâng cao:} Tính $\sum_{k=1}^{n} k^2$ bằng vòng lặp và bằng công
		      thức, so sánh thời gian chạy với $n = 10^6$.
	\end{enumerate}
\end{frame}
```

Ba tầng nên có: một bài nhận biết/áp dụng trực tiếp, một bài biến thể, một bài nâng cao.
Nếu người dùng muốn kèm đáp án, đặt ở frame riêng ngay sau, tiêu đề "Gợi ý / Đáp án".

---

## 9. Tổng kết chương

```latex
\begin{frame}{Tóm tắt chương 2}
	\begin{itemize}
		\item Vòng lặp \texttt{for} duyệt trên đối tượng lặp được; \texttt{while} lặp theo điều kiện.
		\item \texttt{break} thoát vòng lặp, \texttt{continue} bỏ qua lượt hiện tại.
		\item Lỗi phổ biến: quên thụt lề, quên cập nhật biến điều kiện $\Rightarrow$ lặp vô hạn.
	\end{itemize}
\end{frame}
```

---

## 10. Overlay (hiện dần)

Dùng tiết chế, chủ yếu cho bài tập và các bước suy luận:

```latex
\item<2-> ...            % xuất hiện từ slide 2
\onslide<2->{ ... }
\begin{lstlisting}[style=pyout]   % kết quả nên để lộ sau khi hỏi lớp
```

Với frame `fragile` + overlay trên `lstlisting`, bọc bằng `\onslide` **bên ngoài** môi
trường, đừng dùng `\only` bên trong.
