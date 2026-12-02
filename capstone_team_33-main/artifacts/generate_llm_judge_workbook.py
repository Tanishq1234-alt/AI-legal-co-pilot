import os
import sys
import json

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    print("openpyxl is required. Install with: pip install openpyxl")
    sys.exit(1)

OUTPUT_DIR = "/Users/prekshakreddy/Desktop/capstone_team_33/evaluation/results"
PREDICTIONS_FILE = os.path.join(OUTPUT_DIR, "legalagent_predictions_200.json")
EXCEL_FILE = os.path.join(OUTPUT_DIR, "LegalAgent_LLM_Judge_200.xlsx")

# ─────────────────────────────────────────────────────────────
# EXCEL STYLING HELPERS
# ─────────────────────────────────────────────────────────────

HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(name="Calibri", bold=True, color="FFFFFF", size=11)

GT_FILL = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
GT_FONT = Font(name="Calibri", bold=True, color="375623", size=11)

GPT_FILL = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")
GPT_FONT = Font(name="Calibri", bold=True, color="833C0B", size=11)

GEMINI_FILL = PatternFill(start_color="E4D5F0", end_color="E4D5F0", fill_type="solid")
GEMINI_FONT = Font(name="Calibri", bold=True, color="4A235A", size=11)

DATA_FONT = Font(name="Calibri", size=10)
WRAP_ALIGNMENT = Alignment(wrap_text=True, vertical="top")
THIN_BORDER = Border(
    left=Side(style="thin", color="B0B0B0"),
    right=Side(style="thin", color="B0B0B0"),
    top=Side(style="thin", color="B0B0B0"),
    bottom=Side(style="thin", color="B0B0B0"),
)

def style_header(ws, row, col, text, fill=HEADER_FILL, font=HEADER_FONT):
    cell = ws.cell(row=row, column=col, value=text)
    cell.fill = fill
    cell.font = font
    cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    cell.border = THIN_BORDER
    return cell

def style_data(ws, row, col, value):
    cell = ws.cell(row=row, column=col, value=value)
    cell.font = DATA_FONT
    cell.alignment = WRAP_ALIGNMENT
    cell.border = THIN_BORDER
    return cell

def auto_width(ws, min_width=15, max_width=60):
    for col_cells in ws.columns:
        col_letter = get_column_letter(col_cells[0].column)
        max_len = 0
        for cell in col_cells:
            if cell.value:
                lines = str(cell.value).split("\n")
                max_len = max(max_len, max(len(l) for l in lines))
        adjusted = min(max(max_len + 2, min_width), max_width)
        ws.column_dimensions[col_letter].width = adjusted

def main():
    if not os.path.exists(PREDICTIONS_FILE):
        print(f"File not found: {PREDICTIONS_FILE}")
        sys.exit(1)
        
    with open(PREDICTIONS_FILE, "r") as f:
        data = json.load(f)
        
    clauses = data.get("clauses", [])
    
    wb = Workbook()
    ws = wb.active
    ws.title = "LLM Evaluation"
    
    headers = [
        ("Clause ID", HEADER_FILL, HEADER_FONT),
        ("Clause Text", HEADER_FILL, HEADER_FONT),
        ("Ground Truth Category", GT_FILL, GT_FONT),
        ("Ground Truth Risk", GT_FILL, GT_FONT),
        ("Ground Truth Playbook", GT_FILL, GT_FONT),
        ("AI Category", HEADER_FILL, HEADER_FONT),
        ("AI Risk", HEADER_FILL, HEADER_FONT),
        ("AI Playbook ID", HEADER_FILL, HEADER_FONT),
        ("AI Playbook Title", HEADER_FILL, HEADER_FONT),
        ("AI Explanation", HEADER_FILL, HEADER_FONT),
        ("GPT Category Score", GPT_FILL, GPT_FONT),
        ("GPT Risk Score", GPT_FILL, GPT_FONT),
        ("GPT Playbook Score", GPT_FILL, GPT_FONT),
        ("GPT Explanation Score", GPT_FILL, GPT_FONT),
        ("GPT Overall Score (1-5)", GPT_FILL, GPT_FONT),
        ("Gemini Category Score", GEMINI_FILL, GEMINI_FONT),
        ("Gemini Risk Score", GEMINI_FILL, GEMINI_FONT),
        ("Gemini Playbook Score", GEMINI_FILL, GEMINI_FONT),
        ("Gemini Explanation Score", GEMINI_FILL, GEMINI_FONT),
        ("Gemini Overall Score (1-5)", GEMINI_FILL, GEMINI_FONT),
    ]
    
    for col, (title, fill, font) in enumerate(headers, 1):
        style_header(ws, 1, col, title, fill, font)
        
    for r, c in enumerate(clauses, 2):
        col = 1
        style_data(ws, r, col, c["clause_id"]); col += 1
        style_data(ws, r, col, c["raw_clause_text"]); col += 1
        
        style_data(ws, r, col, c["gt_category"]); col += 1
        style_data(ws, r, col, c["gt_risk"]); col += 1
        style_data(ws, r, col, c["gt_playbook_id"]); col += 1
        
        style_data(ws, r, col, c["ai_category"]); col += 1
        style_data(ws, r, col, c["ai_risk"]); col += 1
        style_data(ws, r, col, c["ai_playbook_id"]); col += 1
        style_data(ws, r, col, c["ai_playbook_title"]); col += 1
        style_data(ws, r, col, c["ai_explanation"]); col += 1
        
        # Empty evaluation columns for GPT and Gemini (10 columns)
        for _ in range(10):
            cell = ws.cell(row=r, column=col, value="")
            cell.border = THIN_BORDER
            col += 1
            
    ws.freeze_panes = "A2"
    auto_width(ws)
    ws.row_dimensions[1].height = 40
    for r in range(2, len(clauses) + 2):
        ws.row_dimensions[r].height = 80
        
    wb.save(EXCEL_FILE)
    print(f"Saved {EXCEL_FILE} with {len(clauses)} rows.")

if __name__ == "__main__":
    main()
