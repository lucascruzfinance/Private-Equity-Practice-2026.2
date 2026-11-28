"""Gera ops_v15.json: as correções da v1.4 -> v1.5 aplicadas pelo Excel (COM) em 2_aplica_ops.ps1.

Correções (Etapa 1 do fechamento, 20/11/2026):
  A. Scenarios: tabela de dados (What-If, entrada de linha = F7) que roda o modelo inteiro em Bear, Base e Bull.
  B. Returns 25-27 e 68-70: casos lidos da tabela (antes: EBITDA base x 0,72 / x 1,22 e caixa de saída do base).
  C. Returns 34-40: ponte separa crescimento de receita e margem e inclui as taxas; fecha no ganho do fundo.
  D. Checks: ponte = ganho, Bear < Base < Bull, caso selecionado = linha da tabela.
Uso: python tools/build_modelo_v15/1_spec_v15.py  (grava ops_v15.json ao lado)
"""
import json
import pathlib

# Formatos copiados de células já corretas: pelo COM do PowerShell o código literal é lido no locale pt-BR.
MM = "nf:Returns!D36"
PCT = "nf:Scenarios!F10"
BLACK = 0  # Excel usa BGR; preto = 0
GREY = 0x7E7D7C  # RGB 7C7D7E em BGR
ops = []


def op(**k):
    ops.append(k)


# ---------------------------------------------------------------- A. Scenarios: tabela de saída por caso
S = "Scenarios"
op(op="copy", sheet=S, src="C43:I43", dst="C100:I100")
op(op="set", sheet=S, cell="C100", v="Scenario Output Table | Full Model Run per Case")
op(op="copy", sheet=S, src="C9:I9", dst="C102:I102")
for c, t in zip("CDEFGHI", ["Output", "[Units]", "Selected", "Bear", "Base", "Bull", "Source / rationale"]):
    op(op="set", sheet=S, cell=f"{c}102", v=t)
for r in range(103, 114):
    op(op="copy", sheet=S, src="C10:I10", dst=f"C{r}:I{r}")
op(op="set", sheet=S, cell="C103", v="Case index (data table input)")
op(op="set", sheet=S, cell="D103", v="[#]")
op(op="set", sheet=S, cell="E103", v="")
for c, n in zip("FGH", [1, 2, 3]):
    op(op="set", sheet=S, cell=f"{c}103", v=n)
op(op="nf", sheet=S, rng="F103:H103", nf="0")
op(op="plain", sheet=S, rng="E103:H103", color=GREY)
op(op="set", sheet=S, cell="I103", v="What-If data table, row input = F7 (selector)")

rows = [  # (rótulo, unidade, fórmula viva, formato, fonte)
    ("Net revenue 2031E", "[R$ mm]", "='Build-Up'!L24", MM, "Build-Up row 24"),
    ("Normalized EBITDA 2031E", "[R$ mm]", "='Build-Up'!L42", MM, "Build-Up row 42"),
    ("Normalized EBITDA margin 2031E", "[%]", "='Build-Up'!L43", PCT, "Build-Up row 43"),
    ("Entry EV / normalized EBITDA 2026E", "[x]", "=Deal!F19", "nf:Returns!E26", "Deal F19, includes entry premium"),
    ("Exit EV / normalized EBITDA", "[x]", "=H18", "nf:Returns!E26", "Scenarios row 18"),
    ("Fund equity", "[R$ mm]", "=Deal!F43", MM, "Deal F43, block plus fees"),
    ("Exit net cash, 100% of company", "[R$ mm]", "=Returns!J13", MM, "Returns J13"),
    ("Exit equity proceeds to fund", "[R$ mm]", "=Returns!J14", MM, "Returns J14"),
    ("MOIC", "[x]", "=Returns!F15", "nf:Returns!F26", "Returns F15, sponsor ledger"),
    ("XIRR", "[%]", "=Returns!F16", PCT, "Returns F16, sponsor ledger"),
]
for i, (lab, unit, f, nf, src) in enumerate(rows):
    r = 104 + i
    op(op="set", sheet=S, cell=f"C{r}", v=lab)
    op(op="set", sheet=S, cell=f"D{r}", v=unit)
    op(op="set", sheet=S, cell=f"E{r}", v=f)
    op(op="set", sheet=S, cell=f"I{r}", v=src)
    if nf.startswith("nf:"):
        op(op="nfcopy", src=nf[3:], dst=f"{S}!E{r}:H{r}")
    else:
        op(op="nf", sheet=S, rng=f"E{r}:H{r}", nf=nf)
op(op="plain", sheet=S, rng="E104:H113", color=BLACK)  # calculados: sem amarelo de input
op(op="table", sheet=S, rng="E103:H113", rowinput="F7")

# ---------------------------------------------------------------- B. Returns: casos e matriz caso x múltiplo
R = "Returns"
SC = {"Bear": "F", "Base": "G", "Bull": "H"}
for r, case in zip((25, 26, 27), ("Bear", "Base", "Bull")):
    col = SC[case]
    op(op="set", sheet=R, cell=f"D{r}", v=f"=Scenarios!{col}105")
    op(op="set", sheet=R, cell=f"E{r}", v=f"=Scenarios!{col}108")
    op(op="set", sheet=R, cell=f"F{r}", v=f"=Scenarios!{col}112")
    op(op="set", sheet=R, cell=f"G{r}", v=f"=Scenarios!{col}113")
op(op="plain", sheet=R, rng="E25:E27", color=BLACK)
for r, case in zip((68, 69, 70), ("Bear", "Base", "Bull")):
    col = SC[case]
    for c in "DEFGH":
        op(op="set", sheet=R, cell=f"{c}{r}",
           v=(f"=((Scenarios!${col}$105*{c}$67+Scenarios!${col}$110)*Deal!$F$21/Scenarios!${col}$109)"
              f"^(365/(DATE(2031,12,31)-Deal!$F$7))-1"))

# ---------------------------------------------------------------- C. Returns: ponte de valor
op(op="copy", sheet=R, src="C38:F38", dst="C39:F39")  # estilo de total desce uma linha
op(op="copy", sheet=R, src="C37:F37", dst="C38:F38")
op(op="copy", sheet=R, src="C37:F37", dst="C40:F40")
bridge = [
    (34, "Revenue growth", "=('Build-Up'!L24-'Build-Up'!G24)*'Build-Up'!G43*Deal!F19*Deal!F21",
     "Revenue added, at entry margin and entry multiple"),
    (35, "Margin expansion", "=('Build-Up'!L43-'Build-Up'!G43)*'Build-Up'!L24*Deal!F19*Deal!F21",
     "Normalized margin gain on exit revenue, entry multiple"),
    (36, "Net cash accumulation", None, "Retained FCFE less debt-like runoff, payout at zero"),
    (37, "Multiple expansion", None, "Zero in base case"),
    (38, "Transaction fees", "=-Deal!F42", "Paid at entry, never recovered"),
]
for r, lab, f, com in bridge:
    op(op="set", sheet=R, cell=f"C{r}", v=lab)
    if f:
        op(op="set", sheet=R, cell=f"D{r}", v=f)
    op(op="set", sheet=R, cell=f"E{r}", v=f"=D{r}/$D$39")
    op(op="set", sheet=R, cell=f"F{r}", v=com)
op(op="set", sheet=R, cell="C39", v="Total value creation")
op(op="set", sheet=R, cell="D39", v="=SUM(D34:D38)")
op(op="set", sheet=R, cell="E39", v="=SUM(E34:E38)")
op(op="nfcopy", src="Returns!E34", dst="Returns!E39")
op(op="set", sheet=R, cell="F39", v="Fund proceeds less fund equity")
op(op="plain", sheet=R, rng="D34:D35", color=0x008000)
op(op="plain", sheet=R, rng="D38", color=0x008000)
op(op="align", sheet=R, rng="F34:F40", h=-4131)
op(op="set", sheet=R, cell="C40", v="Check: bridge less sponsor gain")
op(op="set", sheet=R, cell="D40", v="=D39-(SUM(F11:J11)+J14+E10)")
op(op="set", sheet=R, cell="E40", v='=IF(ABS(D40)<0.001,"OK","FAIL")')
op(op="set", sheet=R, cell="F40", v="Must be zero")
op(op="plain", sheet=R, rng="C40:F40", color=GREY, italic=True)

# ---------------------------------------------------------------- D. Checks
C = "Checks"
op(op="copy", sheet=C, src="C14:F17", dst="C17:F20")  # portões de diligência descem 3 linhas
for r in (14, 15, 16):
    op(op="copy", sheet=C, src="C13:F13", dst=f"C{r}:F{r}")
checks = [
    (14, "Value bridge ties to sponsor gain", "=Returns!D40", '=IF(ABS(D14)<0.001,"OK","FAIL")',
     "Growth, margin, cash, multiple and fees sum to the gain"),
    (15, "Bear below Base below Bull", "=Scenarios!H112-Scenarios!F112",
     '=IF(AND(Scenarios!F112<Scenarios!G112,Scenarios!G112<Scenarios!H112),"OK","FAIL")',
     "MOIC ordering from the full model run per case"),
    (16, "Selected case equals output table", "=INDEX(Scenarios!F112:H112,Scenarios!F7)-Returns!F15",
     '=IF(ABS(D16)<0.000001,"OK","FAIL")', "Data table recalculated with the live selector"),
]
for r, lab, v, st, it in checks:
    for c, x in zip("CDEF", (lab, v, st, it)):
        op(op="set", sheet=C, cell=f"{c}{r}", v=x)
op(op="set", sheet=C, cell="F19", v="Open diligence gate, outside the model")
op(op="set", sheet=C, cell="F20", v="Open diligence gate, outside the model")
op(op="align", sheet=C, rng="F17:F20", h=-4131)
op(op="nf", sheet=C, rng="D17:D20", nf="0")

out = pathlib.Path(__file__).with_name("ops_v15.json")
out.write_text(json.dumps(ops, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(ops)} operações -> {out}")
