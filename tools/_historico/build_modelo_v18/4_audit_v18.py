"""audit-xls (escopo model) sobre a v1.8: checagens de fórmula e de integridade. Só lê; não altera nada.

Uso: python tools/build_modelo_v18/4_audit_v18.py [arquivo.xlsx]
"""
import re
import sys
import openpyxl
from openpyxl.utils import get_column_letter

f = sys.argv[1] if len(sys.argv) > 1 else "Modelo_BMOB3/Modelo_BMOB3_v1.8.xlsx"
wf = openpyxl.load_workbook(f)
wv = openpyxl.load_workbook(f, data_only=True)
out = []


def add(sheet, rng, sev, cat, issue, fix):
    out.append((sheet, rng, sev, cat, issue, fix))


# 1. erros, ocultos, links externos
nf = 0
for ws in wf.worksheets:
    if ws.sheet_state != "visible":
        add(ws.title, "-", "Info", "Oculto", f"aba {ws.sheet_state}", "confirmar que não há override")
    hid = [r for r, d in ws.row_dimensions.items() if d.hidden]
    if hid:
        add(ws.title, f"linhas {hid[:6]}", "Info", "Oculto", f"{len(hid)} linhas ocultas", "revisar conteúdo")
    for row in ws.iter_rows():
        for c in row:
            v = c.value
            if isinstance(v, str) and v.startswith("="):
                nf += 1
                if re.search(r"\[\d+\]", v):
                    add(ws.title, c.coordinate, "Critical", "Link externo", v[:60], "remover referência externa")
for ws in wv.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value.startswith("#"):
                add(ws.title, c.coordinate, "Critical", "Erro", c.value, "corrigir")

# 2. hardcodes em fórmula no motor (números literais além de 0, 1, 100, 1000, 12, 365, %)
OK_LIT = {"0", "1", "2", "4", "6", "100", "1000", "12", "365", "2026", "2027", "0.005"}
for name in ("Build-Up", "BMOB Standalone Model", "Returns", "Deal"):
    ws = wf[name]
    hits = []
    for row in ws.iter_rows():
        for c in row:
            v = c.value
            if isinstance(v, str) and v.startswith("="):
                body = re.sub(r"'[^']*'!|[A-Z]{1,3}\$?\d+|\$[A-Z]{1,3}\$?\d+", "", v)
                lits = [x for x in re.findall(r"(?<![A-Za-z_])\d+(?:\.\d+)?%?", body) if x not in OK_LIT]
                if lits:
                    hits.append((c.coordinate, lits[:3], v[:70]))
    for coord, lits, v in hits[:40]:
        add(name, coord, "Warning", "Hardcode em fórmula", f"{lits} em {v}", "mover para célula de premissa com fonte")

# 3. consistência de fórmula ao longo dos anos (motor, 2028E..2037E = I..R)
def rel(v, col):
    """Normaliza uma fórmula trocando a coluna corrente/anterior por tokens."""
    cur = col
    prv = get_column_letter(openpyxl.utils.column_index_from_string(col) - 1)
    s = re.sub(rf"(?<![A-Z$]){cur}(?=\$?\d)", "<C>", v)
    s = re.sub(rf"(?<![A-Z$]){prv}(?=\$?\d)", "<P>", s)
    return s
for name, rows in (("Build-Up", range(10, 44)), ("BMOB Standalone Model", range(10, 127))):
    ws = wf[name]
    for r in rows:
        pats = {}
        for ci in range(9, 19):          # I..R
            col = get_column_letter(ci)
            v = ws.cell(r, ci).value
            if isinstance(v, str) and v.startswith("="):
                pats.setdefault(rel(v, col), []).append(col)
        if len(pats) > 1:
            groups = {k[:50]: v for k, v in pats.items()}
            # quebras esperadas: 2027-2031 (drivers do Scenarios) x 2032-2037 (convergência)
            cols = sorted(sum(pats.values(), []))
            exp = all(set(v) <= set("IJKL") or set(v) <= set("MNOPQR") for v in pats.values())
            if not exp:
                add(name, f"linha {r}", "Warning", "Fórmula inconsistente", str(groups)[:110], "padronizar")

# 4. integridade (valores)
sm, bu = wv["BMOB Standalone Model"], wv["Build-Up"]
yrs = range(7, 19)  # G..R = 2026..2037
gap = [round(sm.cell(126, c).value or 0, 6) for c in yrs]
if any(abs(x) > 1e-6 for x in gap):
    add("BMOB Standalone Model", "linha 126", "Critical", "Balanço", f"gap {gap}", "rastrear")
else:
    add("BMOB Standalone Model", "linha 126", "Info", "Balanço", "fecha em todos os anos 2026-2037 (mas linha 117 é plug)", "trocar o plug por contas explícitas")
for c in range(8, 19):
    col = get_column_letter(c); p = get_column_letter(c - 1)
    cash = sm.cell(96, c).value; bs = sm.cell(113, c).value
    if abs(cash - bs) > 1e-6:
        add("BMOB Standalone Model", f"{col}96/{col}113", "Critical", "Caixa", f"{cash} x {bs}", "ligar")
    roll = sm.cell(123, c - 1).value + sm.cell(33, c).value - sm.cell(92, c).value
    if abs(roll - sm.cell(123, c).value) > 1e-6:
        add("BMOB Standalone Model", f"{col}123", "Critical", "PL", "rollforward não fecha", "corrigir")
    if abs(sm.cell(21, c).value + sm.cell(56, c).value) > 1e-6:
        add("BMOB Standalone Model", f"{col}21", "Critical", "D&A", "D&A da DRE ≠ cronograma", "ligar")
    ebt, tax = sm.cell(29, c).value, sm.cell(30, c).value
    if ebt > 0 and abs(tax + ebt * 0.34) > 1e-3:
        add("BMOB Standalone Model", f"{col}30", "Warning", "Imposto", f"{tax} vs {ebt*0.34}", "rever")
    chg = sm.cell(96, c).value - sm.cell(96, c - 1).value
    if abs(chg - sm.cell(94, c).value) > 1e-6:
        add("BMOB Standalone Model", f"{col}94", "Critical", "Caixa", "Δcaixa ≠ variação líquida", "corrigir")
# 2026E: caixa de fechamento não deriva do fluxo
g86, g94, g96 = sm["G86"].value, sm["G94"].value, sm["G96"].value
if abs(g86 + g94 - g96) > 1e-3:
    add("BMOB Standalone Model", "G96", "Warning", "Caixa 2026E", f"abertura {g86:.1f} + variação {g94:.1f} ≠ fechamento {g96:.1f} (ancorado no 2T26)", "documentar ou reconciliar 2S26")
# razoabilidade
rev = [bu.cell(24, c).value for c in yrs]
gr = [rev[i] / rev[i - 1] - 1 for i in range(1, len(rev))]
if max(gr) > 1:
    add("Build-Up", "linha 24", "Warning", "Crescimento", f"máx {max(gr):.0%}", "explicar")
mg = [bu.cell(43, c).value for c in yrs]
add("Build-Up", "linha 43", "Info", "Margem", f"margem normalizada {mg[0]:.1%} → {mg[-1]:.1%} (2026-2037)", "comparar com pares")
tr = [bu.cell(12, c).value for c in yrs]
add("Build-Up", "linha 12", "Info", "Take rate", f"{tr[0]:.2%} → {tr[-1]:.2%} (caso com teses)", "antítese-chave")
dist = [sm.cell(92, c).value for c in yrs]; ni = [sm.cell(33, c).value for c in yrs]
over = [get_column_letter(7 + i) for i, (d, n) in enumerate(zip(dist, ni)) if d > n + 1e-6]
if over:
    add("BMOB Standalone Model", f"linha 92 {over}", "Info", "Dividendos", "distribuição > lucro nesses anos (FCFE > lucro)", "ok se FCFE positivo; conferir")
# DCF: peso do valor terminal
dv = wv["BMOB Valuation Standalone"]
cells = {c.coordinate: c.value for row in dv.iter_rows() for c in row if isinstance(c.value, (int, float))}
labels = {c.coordinate: c.value for row in wf["BMOB Valuation Standalone"].iter_rows() for c in row if isinstance(c.value, str)}
print("formulas", nf)
print("Valuation labels com 'terminal':", [(k, v[:40]) for k, v in labels.items() if "erminal" in v][:6])
sev = {"Critical": 0, "Warning": 0, "Info": 0}
for o in out:
    sev[o[2]] += 1
print(sev)
for i, o in enumerate(out, 1):
    print(i, " | ".join(str(x) for x in o)[:240])
