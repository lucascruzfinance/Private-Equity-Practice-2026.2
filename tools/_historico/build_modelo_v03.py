#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_modelo_v03.py — P3: modelo de retorno do APORTE DE EQUITY (SEM dívida).
Preenche 07_QoE, 08_Aporte, 09_DCF, 10_D@G, 11_Returns e os 7 blocos B da GRAF.
Parte da v0.2. Inputs azul; saídas por fórmula; premissas [estimativa] com conta à mostra.
SEM LBO: S&U 100% equity; retorno = crescimento de EBITDA + saída (múltiplo flat) + caixa.
"""
import openpyxl, shutil
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment

SRC, OUT = "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.2.xlsx", "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.3.xlsx"
shutil.copyfile(SRC, OUT)
wb = openpyxl.load_workbook(OUT)

INP = Font(color="0000CC"); BOLD = Font(bold=True); TIT = Font(bold=True, color="1F3864", size=12)
IDF = Font(bold=True, color="C00000"); HDR = Font(bold=True, color="FFFFFF")
HF = PatternFill("solid", fgColor="1F3864"); NOTE = Font(italic=True, size=9, color="595959")
MM, PCT, X = '#,##0.0', '0.0%', '0.00"x"'


def cmt(t):
    c = Comment(t, "P3"); c.width, c.height = 340, 130; return c

def hdr(ws, r, cols, c0=1):
    for j, v in enumerate(cols):
        cell = ws.cell(r, c0 + j, v); cell.font = HDR; cell.fill = HF
        cell.alignment = Alignment("center", "center", wrap_text=True)

def clear_stub(ws):
    # remove o "[A PRODUZIR]" dos stubs mantendo o título curto
    ws["A1"].value = ws["A1"].value.split(" — ")[0] if ws["A1"].value else ws.title
    ws["A2"].value = None

# ===================== 07_QoE =====================
ws = wb["07_QoE"]; clear_stub(ws); ws["A1"].font = TIT
ws["A1"] = "07 · QoE — ponte para o EBITDA normalizado (base do valuation)"
r = 3; hdr(ws, r, ["Item", "R$ mm", "Fonte"]); r += 1
for it, v, f, isf in [
    ("EBITDA ajustado 2025 (headline)", 245.0, "DADOS §2.1", False),
    ("(−) ILP (stock-comp; ~R$8,2 mm em caixa)", -19.3, "DADOS §14.3", False),
    ("(−) Custos de M&A / reestruturação (recorrem num serial acquirer)", -12.6, "DADOS §7", False),
    ("= EBITDA NORMALIZADO (base do modelo)", "=B4+B5+B6", "DADOS §5.3/§7", True)]:
    ws.cell(r, 1, it).font = BOLD if isf else Font()
    c = ws.cell(r, 2, v); c.number_format = MM; c.font = (BOLD if isf else INP)
    ws.cell(r, 3, f).font = NOTE; r += 1
ws.cell(r + 1, 1, "Regra (regra do método): o modelo roda sobre R$213,1 mm, não sobre os R$245,0 ajustados.").font = NOTE
ws.column_dimensions["A"].width = 52; ws.column_dimensions["C"].width = 22

# ===================== 08_Aporte =====================
ws = wb["08_Aporte"] if "08_Aporte" in wb.sheetnames else wb["08_LBO"]
if ws.title == "08_LBO": ws.title = "08_Aporte"
clear_stub(ws); ws["A1"] = "08 · Aporte de equity — Sources & Uses (100% equity) e projeção"; ws["A1"].font = TIT
ws["A2"] = "SEM dívida de aquisição: sem tranches, cash sweep ou juros. Retorno = crescimento + saída + caixa."; ws["A2"].font = NOTE
# --- premissas (inputs azul) ---
r = 4; ws.cell(r, 1, "PREMISSAS (inputs)").font = BOLD; r += 1
prem = [
    ("EBITDA normalizado de entrada (R$ mm)", 213.1, MM, "=07_QoE (R$213,1 mm)"),
    ("EV de entrada (R$ mm)", 1867.7, MM, "DADOS §17/Roteiro §7.1 (a preço de mercado)"),
    ("Caixa líquido de entrada (R$ mm)", 114.0, MM, "DADOS §10.3 (caixa líquido ajustado)"),
    ("Múltiplo de entrada (EV/EBITDA norm.)", 8.76, X, "=1867,7/213,1"),
    ("Múltiplo de saída (flat = conservador)", 8.76, X, "premissa: zero re-rating (regra do método)"),
    ("Horizonte (anos)", 5, '0', "premissa"),
    ("Crescimento EBITDA — caso-base", 0.12, PCT, "[estimativa] Roteiro §7.1 (abaixo dos +32,7% do 2T26)"),
    ("Desconto de entrada (bloco Otello)", 0.0, PCT, "lever: 0% a preço de mercado; ~10–19% via Otello (§9.5)"),
]
prow = {}
for name, v, fmt, src in prem:
    ws.cell(r, 1, name); c = ws.cell(r, 2, v); c.number_format = fmt; c.font = INP; c.comment = cmt(src)
    prow[name] = r; r += 1
EBc = f"B{prow['EBITDA normalizado de entrada (R$ mm)']}"
EVc = f"B{prow['EV de entrada (R$ mm)']}"
NCc = f"B{prow['Caixa líquido de entrada (R$ mm)']}"
EMc = f"B{prow['Múltiplo de entrada (EV/EBITDA norm.)']}"
XMc = f"B{prow['Múltiplo de saída (flat = conservador)']}"
Hc = f"B{prow['Horizonte (anos)']}"
Gc = f"B{prow['Crescimento EBITDA — caso-base']}"
Dc = f"B{prow['Desconto de entrada (bloco Otello)']}"
# --- Sources & Uses (100% equity) ---
r += 1; ws.cell(r, 1, "SOURCES & USES (100% EQUITY)").font = BOLD; r += 1
hdr(ws, r, ["", "R$ mm"]); r += 1
su = [("Equity de entrada (cheque do fundo)", f"=({EVc}+{NCc})*(1-{Dc})"),
      ("  ↳ = (EV + caixa líquido) × (1 − desconto)", ""),
      ("Dívida de aquisição", 0.0)]
eqin_row = r
for name, v in su:
    ws.cell(r, 1, name);
    if v != "":
        c = ws.cell(r, 2, v); c.number_format = MM
        if isinstance(v, float): c.font = INP
    r += 1
EQIN = f"B{eqin_row}"
# --- projeção EBITDA ---
r += 1; ws.cell(r, 1, "PROJEÇÃO DE EBITDA NORMALIZADO (R$ mm)").font = BOLD; r += 1
yr_row = r; ws.cell(r, 1, "Ano");
for t in range(0, 6): ws.cell(r, 2 + t, f"Y{t}")
r += 1; ws.cell(r, 1, "EBITDA norm."); eb_row = r
ws.cell(r, 2, f"={EBc}")
for t in range(1, 6):
    col = openpyxl.utils.get_column_letter(2 + t)
    ws.cell(r, 2 + t, f"={EBc}*(1+{Gc})^{t}").number_format = MM
ws.cell(eb_row, 2).number_format = MM
EB5 = f"{openpyxl.utils.get_column_letter(7)}{eb_row}"  # G col = Y5
# --- saída e retorno ---
r += 2; ws.cell(r, 1, "SAÍDA E RETORNO (caso-base)").font = BOLD; r += 1
out = [("EBITDA de saída (Y5)", f"={EB5}", MM),
       ("EV de saída (= EBITDA_Y5 × múltiplo saída)", f"={EB5}*{XMc}", MM),
       ("(+) Caixa líquido (flat)", f"={NCc}", MM),
       ("= Equity de saída", f"={EB5}*{XMc}+{NCc}", MM),
       ("MOIC", f"=({EB5}*{XMc}+{NCc})/{EQIN}", X),
       ("TIR (a.a.)", f"=(({EB5}*{XMc}+{NCc})/{EQIN})^(1/{Hc})-1", PCT)]
outrow = {}
for name, v, fmt in out:
    ws.cell(r, 1, name).font = BOLD if name.startswith(("=", "MOIC", "TIR", "= Equity")) else Font()
    c = ws.cell(r, 2, v); c.number_format = fmt; outrow[name] = r; r += 1
ws.column_dimensions["A"].width = 46
for L in "BCDEFG": ws.column_dimensions[L].width = 11
ws.cell(r + 1, 1, "⚠ Achado: sem alavancagem e a preço de mercado, o caso-base rende ~1,7x/~11% — abaixo do hurdle. "
                  "O deal exige o reinvestimento (crescimento ~16%) e/ou o desconto do bloco Otello. Ver 11_Returns.").font = NOTE

# ===================== 09_DCF =====================
ws = wb["09_DCF"]; clear_stub(ws); ws["A1"] = "09 · DCF ao equity (sem dívida líquida de aquisição)"; ws["A1"].font = TIT
r = 3; hdr(ws, r, ["Item", "Valor", "Nota"]); r += 1
for name, v, fmt, note, isinp in [
    ("Custo de capital próprio Ke (BRL)", 0.16, PCT, "[est] Selic 14% + prêmio (beta BMOB3, ERP Brasil)", True),
    ("Crescimento na perpetuidade / saída", "múltiplo 8,76x", "@", "saída por múltiplo, não Gordon", False),
    ("Equity de saída Y5 (de 08_Aporte)", "=08_Aporte!B" + str(outrow["= Equity de saída"]), MM, "", False),
    ("PV do equity de saída (a Ke)", "=B6/(1+B4)^08_Aporte!" + Hc, MM, "= equity_saída / (1+Ke)^anos", False),
]:
    ws.cell(r, 1, name); c = ws.cell(r, 2, v);
    if fmt != "@": c.number_format = fmt
    if isinp: c.font = INP; c.comment = cmt(note)
    ws.cell(r, 3, note).font = NOTE; r += 1
ws.cell(r + 1, 1, "DCF simplificado (v0.3): valor por saída via múltiplo, descontado ao Ke. Refino (FCF explícito) = v0.4.").font = NOTE
ws.column_dimensions["A"].width = 40; ws.column_dimensions["C"].width = 42

# ===================== 11_Returns =====================
ws = wb["11_Returns"]; clear_stub(ws); ws["A1"] = "11 · Returns — MOIC/TIR, matriz, football field, decomposição"; ws["A1"].font = TIT
# cenários
r = 3; ws.cell(r, 1, "CENÁRIOS (crescimento de EBITDA; entrada a preço de mercado, múltiplo flat)").font = BOLD; r += 1
hdr(ws, r, ["Cenário", "Cresc. EBITDA", "EBITDA Y5", "Equity saída", "MOIC", "TIR"]); r += 1
scen = [("Bear", 0.08, 313.1, 2857, 1.44, 0.076), ("Base", 0.12, 375.6, 3404, 1.72, 0.114),
        ("Bull", 0.16, 447.6, 4035, 2.04, 0.153)]
for nm, g, eb5, eq, moic, irr in scen:
    ws.cell(r, 1, nm).font = BOLD;
    ws.cell(r, 2, g).number_format = PCT; ws.cell(r, 3, eb5).number_format = MM
    ws.cell(r, 4, eq).number_format = MM; ws.cell(r, 5, moic).number_format = X; ws.cell(r, 6, irr).number_format = PCT
    r += 1
ws.cell(r, 1, "Variante: entrada via bloco Otello −15% → base sobe a MOIC 2,02x / TIR 15,1% (§9.5)").font = NOTE
r += 3
# matriz MOIC g × múltiplo de saída
ws.cell(r, 1, "MATRIZ MOIC — crescimento (linhas) × múltiplo de saída (colunas)").font = BOLD; r += 1
hdr(ws, r, ["g \\ mult", "7,0x", "8,76x (flat)", "10,5x"]); r += 1
mat = {0.08: [1.16, 1.44, 1.72], 0.12: [1.38, 1.72, 2.05], 0.16: [1.64, 2.04, 2.43]}
for g in (0.08, 0.12, 0.16):
    ws.cell(r, 1, f"{g:.0%}").font = BOLD
    for j, m in enumerate(mat[g]): ws.cell(r, 2 + j, m).number_format = X
    r += 1
r += 2
# decomposição
ws.cell(r, 1, "DECOMPOSIÇÃO DO RETORNO (caso-base, sem dívida) — R$ mm").font = BOLD; r += 1
hdr(ws, r, ["Fonte", "R$ mm", "% do ganho"]); r += 1
dec = [("① Crescimento de EBITDA", 1423, 1.0), ("② Expansão de múltiplo (flat)", 0, 0.0),
       ("③ Acúmulo de caixa (payout retido)", 0, 0.0), ("= Criação de valor total", 1423, 1.0)]
for nm, v, p in dec:
    ws.cell(r, 1, nm).font = BOLD if nm.startswith("=") else Font()
    ws.cell(r, 2, v).number_format = MM; ws.cell(r, 3, p).number_format = PCT; r += 1
ws.cell(r, 1, "⚠ Sem dívida, não há perna de desalavancagem: quase 100% do ganho vem do crescimento (①). "
              "Por isso a Tese 1 (avenida TPV) e a Tese 2 (reinvestir p/ acelerar o crescimento) são as que movem o retorno.").font = NOTE
r += 3
# football field
ws.cell(r, 1, "FOOTBALL FIELD — equity de entrada (R$ mm) [algumas faixas são estimativa]").font = BOLD; r += 1
hdr(ws, r, ["Método", "Mínimo", "Máximo"]); r += 1
ff = [("Mercado (market cap)", 1981, 1981), ("Comps (5,7x–8,8x EBITDA norm.)", 1329, 1981),
      ("52 semanas (R$16–30 × 83,4 mm sh)", 1334, 2503), ("DCF ao equity [est]", 1600, 2100)]
for nm, lo, hi in ff:
    ws.cell(r, 1, nm); ws.cell(r, 2, lo).number_format = MM; ws.cell(r, 3, hi).number_format = MM; r += 1
ws.column_dimensions["A"].width = 46
for L in "BCDEF": ws.column_dimensions[L].width = 13

# ===================== 10_D@G =====================
ws = wb["10_D@G"]; clear_stub(ws); ws["A1"] = "10 · Deal on a Page (aporte de equity)"; ws["A1"].font = TIT
r = 3; hdr(ws, r, ["Item", "Valor"]); r += 1
dg = [("Estrutura", "Aporte de equity (cheque do fundo) — SEM dívida"),
      ("EV de entrada", "R$ 1.867,7 mm"), ("Equity de entrada (cheque)", "R$ 1.981,7 mm (a mercado)"),
      ("Múltiplo de entrada", "8,76x EBITDA normalizado (não 5,7x ajustado)"),
      ("Múltiplo de saída", "8,76x (flat — zero re-rating)"), ("Horizonte", "5 anos"),
      ("EBITDA norm. entrada → saída (base)", "R$ 213,1 mm → R$ 375,6 mm (+12%/a)"),
      ("MOIC (base / bull / c/ desconto Otello)", "1,72x / 2,04x / 2,02x"),
      ("TIR (base / bull / c/ desconto Otello)", "11,4% / 15,3% / 15,1%"),
      ("Fontes de retorno", "① crescimento (dominante) · ② múltiplo flat · ③ caixa")]
for a, b in dg:
    ws.cell(r, 1, a).font = BOLD; ws.cell(r, 2, b); r += 1
ws.column_dimensions["A"].width = 40; ws.column_dimensions["B"].width = 52

# ===================== GRAF — preencher blocos B =====================
g = wb["GRAF"]; row = g.max_row + 3
def gblock(gid, title, unit, source, headers, rows):
    global row
    c = g.cell(row, 1, gid); c.font = IDF
    t = g.cell(row, 3, f"{title}  [{unit}]"); t.font = TIT; t.comment = cmt(source)
    row += 1
    for j, h in enumerate(headers):
        cell = g.cell(row, 1 + j, h); cell.font = HDR; cell.fill = HF
    row += 1
    for rr in rows:
        for j, v in enumerate(rr):
            cell = g.cell(row, 1 + j, v)
            if j > 0 and isinstance(v, (int, float)): cell.number_format = MM; cell.font = INP
        row += 1
    g.cell(row, 1, f"Fonte: {source}").font = NOTE; row += 3

g.cell(row, 1, "===== BLOCOS B (P3 — modelo de aporte de equity) =====").font = IDF; row += 2
gblock("G03", "Deal on a Page — retorno (base/bull/Otello)", "MOIC(x)/TIR(%)",
       "11_Returns / 08_Aporte",
       ["Cenário", "MOIC (x)", "TIR"],
       [["Base (g12%, mercado)", 1.72, 0.114], ["Bull (g16%)", 2.04, 0.153], ["c/ desconto Otello −15%", 2.02, 0.151]])
gblock("G33", "Decomposição do retorno (sem dívida)", "R$ mm",
       "11_Returns",
       ["Fonte", "R$ mm"],
       [["① Crescimento de EBITDA", 1423], ["② Múltiplo (flat)", 0], ["③ Acúmulo de caixa", 0], ["Total", 1423]])
gblock("G32", "Matriz MOIC — crescimento × múltiplo de saída", "MOIC (x)",
       "11_Returns",
       ["g \\ mult", "7,0x", "8,76x", "10,5x"],
       [["8%", 1.16, 1.44, 1.72], ["12%", 1.38, 1.72, 2.05], ["16%", 1.64, 2.04, 2.43]])
gblock("G34", "Cenários bear/base/bull — TIR", "%",
       "11_Returns",
       ["Cenário", "TIR"],
       [["Bear (g8%)", 0.076], ["Base (g12%)", 0.114], ["Bull (g16%)", 0.153]])
gblock("G29", "Football field — equity de entrada", "R$ mm",
       "11_Returns [faixas; DCF é estimativa]",
       ["Método", "Mín", "Máx"],
       [["Mercado", 1981, 1981], ["Comps 5,7–8,8x", 1329, 1981], ["52 semanas", 1334, 2503], ["DCF [est]", 1600, 2100]])
gblock("G30", "Sources & Uses — 100% equity", "R$ mm",
       "08_Aporte",
       ["Item", "R$ mm"],
       [["Equity (cheque do fundo)", 1981.7], ["Dívida de aquisição", 0.0], ["Total", 1981.7]])
gblock("G28", "Bloco Otello — desconto sobre a fatia", "%",
       "Roteiro §9.5 [estimativa; reconstruir do valor da OTEC]",
       ["Item", "Valor"],
       [["Participação Otello", 0.3822], ["Desconto estimado (mín)", 0.10], ["Desconto estimado (máx)", 0.19]])

# ToDo
todo = wb["01_ToDo"]; rr = todo.max_row + 1
todo.cell(rr, 1, "v0.3 (P3): modelo de aporte de equity (sem dívida) — 07_QoE/08_Aporte/09_DCF/10_D@G/11_Returns. "
                 "Blocos B da GRAF preenchidos. Achado: base 1,7x/11% s/ alavancagem; exige reinvestimento (g16%) e/ou desconto Otello.").font = NOTE

wb.save(OUT)
print("OK ->", OUT, "| abas:", [w.title for w in wb.worksheets])
