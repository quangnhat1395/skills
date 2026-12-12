#!/usr/bin/env bash
# Biên dịch lecture note và đóng gói zip mã nguồn cho tác giả.
# Cách dùng: bash build.sh <thư-mục-dự-án> <tên-đầu-ra-không-đuôi>
#   → <tên>.pdf và <tên>_source.zip đặt cạnh thư mục dự án.
set -euo pipefail
SCRIPTS="$(cd "$(dirname "$0")" && pwd)"
PROJ="$(cd "$1" && pwd)"
OUT="${2:-LectureNote}"
DEST="$(dirname "$PROJ")"

cd "$PROJ"
python3 "$SCRIPTS/check_notes.py" "$PROJ" || { echo ">> Sửa các LỖI cấu trúc ở trên trước khi biên dịch."; exit 1; }

latexmk -xelatex -r latexmkrc main.tex > build.log 2>&1 || {
  echo ">> Biên dịch thất bại. Lỗi đầu tiên:"; grep -n -m3 -A6 '^!' main.log || tail -30 build.log; exit 1; }

# Cảnh báo đáng chú ý
grep -E "undefined|Overfull \\\\hbox \((([2-9][0-9])|([1-9][0-9]{2,}))" main.log | sort -u | head -20 || true
echo ">> Số trang: $(pdfinfo main.pdf 2>/dev/null | awk '/Pages/{print $2}')"

cp main.pdf "$DEST/$OUT.pdf"
latexmk -c -r latexmkrc main.tex >/dev/null 2>&1 || true
rm -f build.log
( cd "$DEST" && rm -f "${OUT}_source.zip" && zip -qr "${OUT}_source.zip" "$(basename "$PROJ")" -x '*.listing' '*.aux' '*.log' '*.fls' '*.fdb_latexmk' '*.out' '*.toc' '*.blg' '*.xdv' '*.synctex.gz' )
echo ">> Xong: $DEST/$OUT.pdf  và  $DEST/${OUT}_source.zip"
