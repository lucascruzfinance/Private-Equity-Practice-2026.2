"""Passo 2: aplica a gramática visual do Hologic (e o realce de projeção da Tigre) à v1.4.
Entrada: v14_stage1b.xlsx (colunas já deslocadas pelo Excel). Saída: v14_stage2.xlsx.
Não altera nenhuma fórmula de cálculo; só formato, rótulos, capa, painel e divisórias.
"""
import re, sys, io
import openpyxl
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.drawing.image import Image as XLImage
from openpyxl.drawing.spreadsheet_drawing import OneCellAnchor, AnchorMarker
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont
from PIL import Image

import os
# pasta de trabalho: precisa de v14_stage1b.xlsx (saída dos passos 1-2) e media/ (B_image1.png = logo Bemobi da v1.3;
# H_image2.png e H_image4.png = ícone-alvo e logo InFinance extraídos de referencias_pe/excels/Hologic - Modelo.xlsx)
S = os.environ.get("BMOB_V14_WORK", "./_work_v14/").replace("\\", "/").rstrip("/") + "/"
SRC, OUT = S + "v14_stage1b.xlsx", S + "v14_stage2.xlsx"

# ---- paleta e tipografia do Hologic (tema: accent1, accent2, accent6) ----
FN = "Moderat"
NAVY, ACC2, LAV, GREY = "1C1352", "2C3088", "8083B8", "7C7D7E"   # LAV = accent2 +40% (th5+0.40 do Hologic)
INPUT_FILL, BLUE, SCEN_BLUE, GREEN, RED, BLACK, WHITE = "FFF2CC", "0000FF", "3333CC", "008000", "C00000", "000000", "FFFFFF"
NUM1 = '#,##0.0;\\(#,##0.0\\);"-"'
NUM0 = '#,##0;\\(#,##0\\);"-"'
PCT1 = '0.0%;\\ \\(0.0%\\)'
PCT2 = '0.00%;\\ \\(0.00%\\)'
MULT = '0.00\\x'
PRICE = '"R$ "0.00'
DATE = 'd-mmm-yy'

def font(color=BLACK, b=False, i=False, sz=9, name=FN):
    return Font(name=name, size=sz, bold=b, italic=i, color="FF" + color)
def fill(c): return PatternFill("solid", fgColor="FF" + c)
NOFILL = PatternFill(fill_type=None)
HATCH = PatternFill("lightDown", fgColor="FFBFBFBF", bgColor="FFFFFFFF")
thin, med = Side("thin", color="FF000000"), Side("medium", color="FF000000")
NOB = Border()
CENTER, LEFT = Alignment(horizontal="center", vertical="center"), Alignment(horizontal="left", vertical="center")

MODEL = ["Scenarios", "Build-Up", "BMOB Standalone Model", "BMOB Valuation Standalone", "Deal", "Returns", "Checks", "Color Coding"]
TIMESERIES = {"Build-Up", "BMOB Standalone Model", "BMOB Valuation Standalone"}
DIVIDERS = ["BMOB Model >>", "Transaction >>"]
UNITS = {"R$ mm": "[R$ mm]", "R$ bn": "[R$ bn]", "%": "[%]", "x": "[x]", "R$/share": "[R$/share]", "date": "[date]",
         "shares": "[#]", "case": "[case]", "R$": "[R$]", "Unit": "[Units]", "Units": "[Units]", "years": "[years]", "mm": "[# mm]"}
SMALL = {"and", "of", "by", "to", "the", "in", "for", "per", "vs", "or", "a", "on", "at"}
ACRO = {"FCFE", "BNDES", "PP&E", "DCF", "SG&A", "NCI", "EBITDA", "TPV", "IRR", "MOIC", "XIRR", "QOE", "COGS", "BMOB", "EV", "FCF", "NWC", "SAAS", "D&A", "P&L"}

def title_case(s):
    if not isinstance(s, str) or s != s.upper() or not re.search("[A-Z]", s): return s
    out = []
    for k, w in enumerate(s.split(" ")):
        core = w.strip("|,()")
        if re.search(r"\d", core): out.append(w); continue
        if core.upper() in ACRO: out.append(w if core.upper() != "SAAS" else w.replace("SAAS", "SaaS")); continue
        lw = w.lower()
        out.append(lw if (k and lw in SMALL) else lw[:1].upper() + lw[1:])
    return " ".join(out)

wb = openpyxl.load_workbook(SRC)
vals = openpyxl.load_workbook(SRC, data_only=True)

# ---- imagens: logo Bemobi branco (a partir do logo da v1.3) e logos/ícones do Hologic ----
def white_logo(src, dst):
    im = Image.open(src).convert("RGBA"); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]; px[x, y] = (255, 255, 255, a)
    im.save(dst)
white_logo(S + "media/B_image1.png", S + "media/bemobi_white.png")
def add_img(ws, path, col, row, w_px, col_off_px=0, row_off_px=0):
    im = Image.open(path); h_px = round(w_px * im.height / im.width)
    xi = XLImage(path); xi.width, xi.height = w_px, h_px
    emu = 9525
    xi.anchor = OneCellAnchor(_from=AnchorMarker(col=col, colOff=col_off_px * emu, row=row, rowOff=row_off_px * emu),
                              ext=XDRPositiveSize2D(w_px * emu, h_px * emu))
    ws.add_image(xi)
    return h_px

def reset_cell(c):
    try:
        c.value = None; c.font = font(); c.fill = NOFILL; c.border = NOB; c.alignment = Alignment(); c.number_format = "General"
    except AttributeError:
        pass

def clear_sheet(ws, maxr=None, maxc=None):
    for m in list(ws.merged_cells.ranges): ws.unmerge_cells(str(m))
    ws._images = []
    for row in ws.iter_rows(min_row=1, max_row=maxr or max(ws.max_row, 40), max_col=maxc or max(ws.max_column, 16)):
        for c in row: reset_cell(c)
    for k in list(ws.column_dimensions.keys()): del ws.column_dimensions[k]
    for r in list(ws.row_dimensions.keys()): del ws.row_dimensions[r]

def base_view(ws, freeze=None, zoom=85, tab=NAVY):
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = zoom
    from openpyxl.worksheet.views import Selection
    ws.sheet_view.pane = None
    ws.sheet_view.selection = [Selection(activeCell="A1", sqref="A1")]
    if freeze: ws.freeze_panes = freeze
    ws.sheet_properties.tabColor = "FF" + tab

def banner(ws, lastcol):
    """Linhas 1-3: faixa accent1 com o logo branco; linha 4 (2,1 pt): filete accent2+40%."""
    for m in list(ws.merged_cells.ranges):
        if m.min_row <= 5: ws.unmerge_cells(str(m))
    for r in range(1, 6):
        for col in range(1, lastcol + 1): reset_cell(ws.cell(r, col))
    for r in (1, 2, 3):
        ws.row_dimensions[r].height = 15
        for col in range(1, lastcol + 1): ws.cell(r, col).fill = fill(NAVY)
    ws.row_dimensions[4].height = 2.1
    for col in range(1, lastcol + 1): ws.cell(4, col).fill = fill(LAV)
    ws.row_dimensions[5].height = 15
    ws._images = []
    add_img(ws, S + "media/bemobi_white.png", col=2, row=0, w_px=96, col_off_px=2, row_off_px=22)

import datetime
def is_const_number(v): return isinstance(v, (int, float, datetime.datetime)) and not isinstance(v, bool)
def is_hard_formula(v): return isinstance(v, str) and re.fullmatch(r"=\s*-?[\d.]+(\s*[-+*/]\s*-?[\d.]+)*", v) is not None

report = {"pct2": 0, "general_left": []}
merged_log = []

def style_model_sheet(ws):
    name = ws.title
    v = vals[name]
    lastcol = ws.max_column
    merged_log.extend(f"{name}!{m}" for m in ws.merged_cells.ranges)
    for m in list(ws.merged_cells.ranges): ws.unmerge_cells(str(m))   # Hologic não mescla faixas
    banner(ws, lastcol)
    # anos do cabeçalho (linha 6) para separar histórico e projeção
    years = {}
    for col in range(5, lastcol + 1):
        t = ws.cell(6, col).value
        if isinstance(t, str) and re.fullmatch(r"(19|20)\d{2}[AE]", t): years[col] = t[-1]
    first_proj = min([c for c, k in years.items() if k == "E"], default=None)
    ts = name in TIMESERIES
    last_data_row = ws.max_row
    for r in range(6, ws.max_row + 1):
        cl = ws.cell(r, 3)
        lab = cl.value
        cl_fill = cl.fill.fgColor.rgb if cl.fill and cl.fill.fill_type else None
        row_cells = [ws.cell(r, col) for col in range(1, lastcol + 1)]
        ws.row_dimensions[r].height = 15
        # ---- END: Hologic não tem marcador de fim
        if isinstance(lab, str) and lab.startswith("◆"):
            for c in row_cells: reset_cell(c)
            last_data_row = min(last_data_row, r - 1)
            continue
        is_band = cl_fill in ("FF21185E",) or (r == 6)
        is_sub = cl_fill == "FFE8E9FF" and cl.font.b
        is_total = bool(cl.font.b) and (cl.border.bottom.style is not None) and not is_band
        nonempty = [c for c in row_cells if c.value is not None]
        if is_band:
            header_like = any(isinstance(c.value, (str, int, float)) and c.column > 3 for c in nonempty)
            if r == 6 and cl.value is None: cl.value = name
            for c in row_cells[2:]:
                if isinstance(c.value, str) and c.value in UNITS: c.value = UNITS[c.value]
                c.font = font(WHITE, b=True); c.fill = fill(NAVY); c.border = NOB
                c.alignment = LEFT if c.column == 3 else CENTER
                if isinstance(c.value, str) and re.fullmatch(r"(19|20)\d{2}E", c.value): c.fill = fill(LAV)
                if c.column == 3: c.value = title_case(c.value)
            if not header_like or r == 6:   # faixa de seção: marcadores Wingdings nas colunas A e B
                for col in (1, 2):
                    ws.cell(r, col).value = "w"; ws.cell(r, col).font = Font(name="Wingdings", size=9, bold=True, color="FF" + NAVY)
                    ws.cell(r, col).alignment = CENTER
                # Hologic repete [Units] e os anos em cada faixa de seção das abas de série temporal
                if ts and r != 6 and years and not header_like:
                    ws.cell(r, 4).value = "[Units]"
                    for col in years: ws.cell(r, col).value = f"={L(col)}$6"; ws.cell(r, col).fill = fill(LAV if years[col] == "E" else NAVY)
            continue
        if is_sub:
            for c in row_cells[2:]:
                c.font = font(BLACK, b=True); c.fill = NOFILL; c.border = Border(bottom=med)
                c.alignment = LEFT if c.column == 3 else CENTER
            cl.value = title_case(cl.value)
            continue
        # ---- linha comum / total
        unit_raw = ws.cell(r, 4).value
        if isinstance(unit_raw, str) and unit_raw in UNITS: ws.cell(r, 4).value = UNITS[unit_raw]
        unit = ws.cell(r, 4).value if ws.cell(r, 4).value in UNITS.values() else None
        has_input = any(is_const_number(c.value) or is_hard_formula(c.value) for c in row_cells[4:])
        lab_s = str(lab or "").lower()
        ratio = ts and unit == "[%]" and not has_input
        # casas no %: duas quando a grandeza é pequena (take rate, juros) — Hologic usa 0.00% nesses casos
        pct_fmt = PCT1
        if unit == "[%]":
            nums = [v.cell(r, c.column).value for c in row_cells[4:]]
            nums = [abs(x) for x in nums if is_const_number(x) and x != 0]
            if ("take rate" in lab_s) or (nums and max(nums) < 0.05): pct_fmt = PCT2; report["pct2"] += 1
        for c in row_cells:
            col = c.column
            if col <= 2:
                reset_cell(c); continue
            val = c.value
            # fonte
            if col == 3 and is_const_number(val) and not isinstance(val, datetime.datetime):
                c.font = font(BLACK, b=True); c.alignment = CENTER; c.number_format = '0%;\(0%\)'
            elif col == 3:
                c.font = font(GREY if ratio else BLACK, b=is_total)
                c.alignment = Alignment(horizontal="left", vertical="center", indent=(2 if ratio else 1) if (ts and not is_total) else 0)
            elif col == 4 and unit:
                c.font = font(GREY if ratio else BLACK, b=is_total); c.alignment = CENTER
            else:
                inp = is_const_number(val) or is_hard_formula(val)
                if isinstance(val, str) and val.strip().upper() in ("OPEN", "REQUIRED", "FAIL"):
                    c.font = font(RED, b=True); c.fill = fill(INPUT_FILL); c.alignment = CENTER
                elif isinstance(val, str) and not val.startswith("="):
                    note = len(val) > 12 or val.startswith("[") or (years and col > max(years))
                    c.font = font(GREY, i=True) if note else font(BLACK, b=is_total)
                    c.fill = NOFILL; c.alignment = LEFT if note else CENTER
                else:
                    if inp:
                        hist = years.get(col) == "A"
                        if name == "Scenarios": color, fl = SCEN_BLUE, fill(INPUT_FILL)
                        elif hist: color, fl = BLUE, NOFILL
                        else: color, fl = BLUE, fill(INPUT_FILL)
                    elif isinstance(val, str) and "!" in val: color, fl = GREEN, NOFILL
                    else: color, fl = BLACK, NOFILL
                    if ratio and not inp: color = GREY
                    if isinstance(val, str) and ("\"OK\"" in val): color = BLACK
                    c.font = font(color, b=is_total); c.fill = fl; c.alignment = CENTER
                    # formato numérico pela unidade da linha
                    if unit == "[R$ mm]" or unit == "[R$ bn]": c.number_format = NUM1
                    elif unit == "[%]": c.number_format = pct_fmt
                    elif unit == "[x]": c.number_format = MULT
                    elif unit == "[R$/share]": c.number_format = PRICE
                    elif unit == "[#]": c.number_format = NUM0
                    elif unit == "[date]": c.number_format = DATE
                    else:
                        nf = c.number_format
                        if "%" in nf: c.number_format = PCT2 if "0.00%" in nf else PCT1
                        elif "x" in nf: c.number_format = MULT
                        elif "mmm" in nf: c.number_format = DATE
                        elif "#,##0.0" in nf: c.number_format = NUM1
                        elif "R\\$" in nf or "R$" in nf: c.number_format = PRICE
                        elif nf == "General" and isinstance(v.cell(r, col).value, float) and not float(v.cell(r, col).value).is_integer():
                            report["general_left"].append(f"{name}!{c.coordinate}={v.cell(r, col).value}")
            # bordas
            c.border = Border(top=thin, bottom=med) if is_total else NOB
        # y-o-y: primeiro ano sem base de comparação recebe hachura (Hologic)
        if ts and ("y-o-y" in lab_s) and years:
            fc = min(years)
            if ws.cell(r, fc).value is None: ws.cell(r, fc).fill = HATCH
    # fronteira histórico | projeção (Tigre): filete vertical à esquerda do primeiro ano projetado
    if first_proj:
        for r in range(6, last_data_row + 1):
            c = ws.cell(r, first_proj)
            b = c.border
            c.border = Border(left=Side("thin", color="FF" + NAVY), top=b.top, bottom=b.bottom)
    # larguras (Hologic: A/B 2,9 · rótulo 37,1 · unidade 9,1 · anos 9,1–9,9)
    ws.column_dimensions["A"].width = 2.9; ws.column_dimensions["B"].width = 2.9
    ws.column_dimensions["C"].width = max(37.1, ws.column_dimensions["C"].width or 0)
    if ts or name in ("Scenarios",): ws.column_dimensions["D"].width = 10.4
    for col in years: ws.column_dimensions[L(col)].width = 9.9
    base_view(ws, freeze="E7" if ts else "A7", zoom=85)

# ---------------- abas de modelo ----------------
for n in MODEL: style_model_sheet(wb[n])

# Checks: portar os itens de diligência que viviam no Control Panel da v1.3
ck = wb["Checks"]
for r, (lab, st) in zip((16, 17), (("Price protection", "REQUIRED"), ("TPV account ramp evidence", "OPEN"))):
    ck.cell(r, 3).value = lab; ck.cell(r, 3).font = font(); ck.cell(r, 3).alignment = LEFT
    ck.cell(r, 4).value = "=1"; ck.cell(r, 4).font = font(BLUE); ck.cell(r, 4).fill = fill(INPUT_FILL); ck.cell(r, 4).alignment = CENTER
    ck.cell(r, 5).value = st; ck.cell(r, 5).font = font(RED, b=True); ck.cell(r, 5).fill = fill(INPUT_FILL); ck.cell(r, 5).alignment = CENTER
    ck.cell(r, 6).value = "Open diligence gate carried from the v1.3 Control Panel"; ck.cell(r, 6).font = font(GREY, i=True)
    ck.row_dimensions[r].height = 15

# Color Coding: regras reescritas para a convenção nova
cc = wb["Color Coding"]
rules = [
    ("Historical actual", 728.769, "Blue font, no fill", font(BLUE), NOFILL, NUM1),
    ("Forecast input / key assumption", 0.065, "Blue font, yellow fill", font(BLUE), fill(INPUT_FILL), PCT1),
    ("Scenario lever", 0.22, "Purple-blue font, yellow fill (Scenarios tab)", font(SCEN_BLUE), fill(INPUT_FILL), PCT1),
    ("Cross-sheet link", "=Deal!F10", "Green font", font(GREEN), NOFILL, PRICE),
    ("Calculation", "=D10*2", "Black font", font(BLACK), NOFILL, NUM1),
    ("Ratio row", 0.312, "Grey font, indented label", font(GREY), NOFILL, PCT1),
    ("Forecast boundary", "2026E", "Lighter header band and thin line before the first projected year", font(WHITE, b=True), fill(LAV), "General"),
    ("Open item", "OPEN", "Red bold font, yellow fill", font(RED, b=True), fill(INPUT_FILL), "General"),
]
for r in range(8, 17):
    for col in range(3, 6): reset_cell(cc.cell(r, col))
for k, (lab, ex, rule, fnt, fl, nf) in enumerate(rules):
    r = 8 + k
    cc.cell(r, 3).value = lab; cc.cell(r, 3).font = font(); cc.cell(r, 3).alignment = LEFT
    e = cc.cell(r, 4); e.value = ex; e.font = fnt; e.fill = fl; e.number_format = nf; e.alignment = CENTER
    cc.cell(r, 5).value = rule; cc.cell(r, 5).font = font(); cc.cell(r, 5).alignment = LEFT
    cc.row_dimensions[r].height = 15
cc.cell(12, 4).value = "=D8*2"

# ---------------- divisórias: branco, vazio, aba branca (Hologic/Tigre) ----------------
for n in DIVIDERS:
    ws = wb[n]; clear_sheet(ws, 40, 16); base_view(ws, None, 85, tab=WHITE)

# ---------------- Control Panel no desenho do Hologic ----------------
cp = wb["Control Panel"]; clear_sheet(cp, 40, 16)
base_view(cp, None, 120, tab=NAVY)
for col, w in {"A": 8.9, "B": 6.9, "C": 14.0, "D": 10.9, "E": 8.9, "F": 6.0, "G": 14.0, "H": 6.0, "I": 12.0, "J": 6.9, "K": 8.9}.items():
    cp.column_dimensions[col].width = w
for r in range(1, 24): cp.row_dimensions[r].height = 14.85
for r in range(2, 23):
    for col in range(1, 12): cp.cell(r, col).fill = fill(NAVY); cp.cell(r, col).font = font(WHITE)
W = Side("thin", color="FFFFFFFF"); DASH = Side("mediumDashDotDot", color="FFFFFFFF")
for col in range(2, 11):
    cp.cell(3, col).border = Border(top=W); cp.cell(21, col).border = Border(bottom=W)
for r in range(3, 22):
    cp.cell(r, 2).border = Border(left=W, top=cp.cell(r, 2).border.top, bottom=cp.cell(r, 2).border.bottom)
    cp.cell(r, 10).border = Border(right=W, top=cp.cell(r, 10).border.top, bottom=cp.cell(r, 10).border.bottom)
add_img(cp, S + "media/bemobi_white.png", col=2, row=4, w_px=150, col_off_px=30, row_off_px=4)
for col in (3, 4, 5): cp.cell(8, col).border = Border(top=W)
cp.merge_cells("C9:E9"); cp["C9"].value = "Value Creation I Scenarios"; cp["C9"].font = font(WHITE, b=True); cp["C9"].alignment = CENTER
cp.merge_cells("C10:E10"); cp["C10"].value = "Control Panel"; cp["C10"].font = font(WHITE, b=True); cp["C10"].alignment = CENTER
BOX = Border(left=W, right=W, top=W, bottom=W)
def selector(r, label, value, nf="General"):
    cp.cell(r, 3).value = label; cp.cell(r, 3).font = font(WHITE)
    c = cp.cell(r, 4); c.value = value; c.font = font(WHITE); c.border = BOX; c.alignment = CENTER; c.number_format = nf
selector(12, "Scenarios:", 2)                       # ⭐ input único do modelo (1 Bear · 2 Base · 3 Bull)
for col in (3, 4, 5): cp.cell(14, col).border = Border(top=DASH)
selector(15, "Payout:", "=Scenarios!H20", '0%')
selector(17, "Acquisition Debt:", "Off")
selector(19, "Structure:", "Equity")
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="3", allow_blank=False,
                    showErrorMessage=True, errorTitle="Scenario", error="1 = Bear · 2 = Base · 3 = Bull")
cp.add_data_validation(dv); dv.add("D12")
cp.merge_cells("G5:I5"); cp["G5"].value = "=UPPER(Scenarios!H7)"; cp["G5"].font = font(WHITE, b=True, sz=16); cp["G5"].alignment = CENTER
for col in (7, 8, 9): cp.cell(11, col).border = Border(top=DASH); cp.cell(17, col).border = Border(bottom=DASH)
def metric(r, label, f, nf):
    cp.cell(r, 7).value = label; cp.cell(r, 7).font = font(WHITE, b=True); cp.cell(r, 7).alignment = CENTER
    cp.cell(r, 8).value = "="; cp.cell(r, 8).font = font(WHITE, b=True); cp.cell(r, 8).alignment = CENTER
    cp.cell(r, 9).value = f; cp.cell(r, 9).font = font(WHITE, b=True); cp.cell(r, 9).alignment = CENTER; cp.cell(r, 9).number_format = nf
    cp.cell(r, 8).data_type = "s"
metric(12, "Exit Multiple", "=Scenarios!H18", "0.00\\x")
metric(14, "IRR", "=Returns!F16", "0.0%")
metric(16, "MOIC", "=Returns!F15", "0.00\\x")
# ícones Bear/Base/Bull do Hologic: o passo 3 tenta pô-los dentro da célula (dinâmicos); aqui ficam os arquivos
Image.open(S + "media/H_image2.png").convert("RGBA").save(S + "media/target_rgba.png")
add_img(cp, S + "media/target_rgba.png", col=7, row=5, w_px=62, col_off_px=4, row_off_px=2)   # ícone do caso-base (Hologic); fixo

# Scenarios passa a ler o seletor do Control Panel (como no Hologic)
sc = wb["Scenarios"]
sc["F7"].value = "='Control Panel'!D12"; sc["F7"].font = font(GREEN); sc["F7"].fill = NOFILL
sc["C6"].value = "Scenario Selection"
for col in range(1, sc.max_column + 1): reset_cell(sc.cell(7, col))
sc["C7"].value = "Selected scenario"; sc["C7"].font = font(); sc["C7"].alignment = LEFT
sc["D7"].value = "[case]"; sc["D7"].font = font(); sc["D7"].alignment = CENTER
sc["F7"].value = "='Control Panel'!D12"; sc["F7"].font = font(GREEN); sc["F7"].alignment = CENTER; sc["F7"].number_format = "0"
sc["H7"].value = '=CHOOSE(F7,"Bear","Base","Bull")'; sc["H7"].font = font(BLACK, b=True); sc["H7"].alignment = CENTER
sc["I7"].value = "Set in Control Panel: 1 Bear, 2 Base, 3 Bull"; sc["I7"].font = font(GREY, i=True); sc["I7"].alignment = LEFT

# ---------------- Cover no desenho do Hologic ----------------
cv = wb["Cover"]; clear_sheet(cv, 40, 16)
base_view(cv, None, 110, tab=WHITE)
for col, w in {"A": 8.9, "B": 3.1, "C": 10.4, "D": 34.0, "E": 8.9, "F": 14.0, "G": 8.9, "H": 8.9, "I": 13.0, "J": 11.9, "K": 3.1, "L": 8.9}.items():
    cv.column_dimensions[col].width = w
for r in range(1, 30): cv.row_dimensions[r].height = 14.85
cv.row_dimensions[4].height = 10.35
for r in range(2, 27):
    for col in range(1, 13): cv.cell(r, col).fill = fill(NAVY); cv.cell(r, col).font = font(WHITE)
for col in range(2, 12):
    cv.cell(3, col).border = Border(top=W); cv.cell(25, col).border = Border(bottom=W)
for r in range(3, 26):
    cv.cell(r, 2).border = Border(left=W, top=cv.cell(r, 2).border.top, bottom=cv.cell(r, 2).border.bottom)
    cv.cell(r, 11).border = Border(right=W, top=cv.cell(r, 11).border.top, bottom=cv.cell(r, 11).border.bottom)
add_img(cv, S + "media/H_image4.png", col=2, row=3, w_px=80, col_off_px=10, row_off_px=4)   # logo InFinance (do Hologic)
add_img(cv, S + "media/bemobi_white.png", col=3, row=8, w_px=190, col_off_px=40, row_off_px=0)
cv["D12"].border = Border(bottom=W)
cv["D14"].value = "Private Equity I Equity Investment Thesis"; cv["D14"].font = font(WHITE, b=True); cv["D14"].alignment = CENTER
cv["D15"].value = "InFinance - November 2026"; cv["D15"].font = font(WHITE, b=True); cv["D15"].alignment = CENTER
cv.merge_cells("F6:J6"); cv["F6"].value = "BEMOBI MOBILE TECH S.A. (BVMF:BMOB3)"; cv["F6"].font = font(WHITE, b=True, sz=10); cv["F6"].alignment = CENTER
for col in range(6, 11): cv.cell(6, col).border = Border(bottom=Side("mediumDashDot", color="FFFFFFFF"))
def field(r, label, value, nf="General", bi=False):
    cv.cell(r, 6).value = label; cv.cell(r, 6).font = font(WHITE, b=bi, i=bi)
    c = cv.cell(r, 9); c.value = value; c.font = font(WHITE, b=bi, i=bi); c.alignment = CENTER; c.number_format = nf
field(9, "Company Name:", "Bemobi Mobile Tech S.A.", bi=True)
field(10, "Industry:", "Recurring Payments & Software", bi=True)
field(12, "Share Price (R$):", "=Deal!F8", "0.00")
field(13, "Shares Outstanding ex-Treasury (mm):", "=Deal!F11/10^6", "#,##0.0")
field(14, "Market Cap (R$ mm):", "=I12*I13", "#,##0.0")
field(16, "Entry EV / EBITDA 2026E:", "=Deal!F19", "0.00\\x")
field(17, "Selected Case MOIC:", "=Returns!F15", "0.00\\x")
field(18, "Selected Case IRR:", "=Returns!F16", "0.0%")
field(22, "Pricing Date:", "=Deal!F7", DATE, bi=True)
def rich(cell, bold, rest):
    cell.value = CellRichText([TextBlock(InlineFont(rFont=FN, sz=9, b=True, color="FFFFFFFF"), bold),
                               TextBlock(InlineFont(rFont=FN, sz=9, color="FFFFFFFF"), rest)])
rich(cv["C20"], "Program: ", "Private Equity Program (PEP) I InFinance")
rich(cv["C21"], "Authors: ", "Lucas Cruz")
rich(cv["C22"], "Track: ", "Advent International I Warburg Pincus")

# ordem e visibilidade das abas: igual à v1.3 (Cover, Control Panel, Scenarios, divisória, ...)
wb.active = 0
wb.save(OUT)
print("merges desfeitos:", merged_log)
print("ok", OUT, "| pct 2 casas:", report["pct2"], "| General com decimais (revisar):", len(report["general_left"]), report["general_left"][:25])
