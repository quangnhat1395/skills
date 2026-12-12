"""
Builds assets/storyboard_template.xlsx — the blank H5P storyboard template,
formatted to match the user's "TEMPLATE STORYBOARD LITE VERSION" job aid
(6 columns; colors, widths and row heights sampled from that file).

Run this once to (re)generate the asset; it is NOT run at storyboard-generation
time — for each real job, COPY the .xlsx asset and fill in the copy (see SKILL.md).
Pass the real slide count as num_blank_rows so the copy has exactly the rows needed.

Usage: python3 build_template.py [output_path] [num_blank_rows]
"""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

OUT = sys.argv[1] if len(sys.argv) > 1 else "../assets/storyboard_template.xlsx"
N_BLANK_ROWS = int(sys.argv[2]) if len(sys.argv) > 2 else 20

# Colors sampled directly from the user's template (Google Sheets palette)
BLACK = "000000"
BLUE_HEADER = "4285F4"      # USER SEE band
GREEN_HEADER = "34A853"     # USER HEAR band
ORANGE_HEADER = "B45F06"    # USER INTERACT band
LIGHT_BLUE = "9FC5E8"       # sub-header under USER SEE
LIGHT_GREEN = "D9EAD3"      # sub-header under USER HEAR
LIGHT_ORANGE = "FCE5CD"     # sub-header under USER INTERACT

WHITE_BOLD = Font(color="FFFFFF", bold=True, name="Arial", size=10)
SUBHEADER_FONT = Font(bold=True, color=BLACK, name="Arial", size=10)
BODY_FONT = Font(name="Arial", size=10)
SUGGESTED_FONT = Font(italic=True, color="1155CC", name="Arial", size=10)  # AI-suggested, needs review

THIN = Side(style="thin", color="B7B7B7")
BORDER = Border(left=THIN, right=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top", horizontal="left")
WRAP_CENTER = Alignment(wrap_text=True, vertical="center", horizontal="center")

# (letter, row-2 header text, width, band); band None = plain black header
COLS = [
    ("A", "Scene/Slides # ", 6.63, None),
    ("B", "Objective: Mục tiêu (nếu có)", 20.27, None),
    ("C", "(1) Visual: Hình ảnh hiển thị", 21.27, "SEE"),
    ("D", "(2) Script/Narration: Tiếng thu âm", 21.27, "HEAR"),
    ("E", "(3) In video interaction: Tương tác của người học (Nếu có)", 23.73, "INTERACT"),
    ("F", "GHI CHÚ DÀNH CHO HẬU KỲ ", 14.91, None),
]

BAND = {
    "SEE": ("USER SEE", BLUE_HEADER, LIGHT_BLUE),
    "HEAR": ("USER HEAR", GREEN_HEADER, LIGHT_GREEN),
    "INTERACT": ("USER INTERACT", ORANGE_HEADER, LIGHT_ORANGE),
}

wb = Workbook()
ws = wb.active
ws.title = "Storyboard"

for letter, _label, width, _band in COLS:
    ws.column_dimensions[letter].width = width
ws.row_dimensions[1].height = 13
ws.row_dimensions[2].height = 39

# --- Row 1: band row. A, B, F are plain black; C/D/E carry the colored band labels ---
for letter, _label, _w, band in COLS:
    cell = ws[f"{letter}1"]
    if band is None:
        cell.fill = PatternFill("solid", fgColor=BLACK)
        cell.alignment = WRAP
    else:
        text, strong, _light = BAND[band]
        cell.value = text
        cell.fill = PatternFill("solid", fgColor=strong)
        cell.alignment = WRAP_CENTER
    cell.font = WHITE_BOLD
    cell.border = BORDER

# --- Row 2: column headers. A, B, F white-on-black; C/D/E take the pale band tint ---
for letter, label, _w, band in COLS:
    cell = ws[f"{letter}2"]
    cell.value = label
    if band is None:
        cell.fill = PatternFill("solid", fgColor=BLACK)
        cell.font = WHITE_BOLD
    else:
        _text, _strong, light = BAND[band]
        cell.fill = PatternFill("solid", fgColor=light)
        # The source template leaves the USER INTERACT header un-bolded; matched deliberately.
        cell.font = BODY_FONT if band == "INTERACT" else SUBHEADER_FONT
    cell.alignment = Alignment(wrap_text=True, vertical="top")
    cell.border = BORDER

# --- Blank numbered rows ready to fill in. No example rows: the job-aid samples
#     live in references/h5p_content_types.md so they can't leak into a deliverable ---
for n in range(1, N_BLANK_ROWS + 1):
    row = n + 2
    ws.cell(row=row, column=1, value=n).font = BODY_FONT
    for col_idx in range(1, len(COLS) + 1):
        c = ws.cell(row=row, column=col_idx)
        c.border = BORDER
        c.alignment = WRAP
        c.font = BODY_FONT
    ws.row_dimensions[row].height = 26

ws.freeze_panes = "A3"
wb.save(OUT)
print(f"Saved template to {OUT} ({N_BLANK_ROWS} blank rows)")
