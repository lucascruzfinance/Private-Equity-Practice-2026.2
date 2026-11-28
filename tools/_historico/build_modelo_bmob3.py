#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_modelo_bmob3.py — monta a v0.1 do modelo BMOB3 (esqueleto de 12 abas +
abas fundacionais preenchidas), partindo dos dados verificados do DADOS_BMOB3.md.

Princípio: simples, correto e rastreável.
  - INPUT = fonte azul + comentário citando a fonte (DADOS §x / deck).
  - DERIVADA = fonte preta, por fórmula (nunca valor digitado).
  - Unidade única: R$ mm (milhões) em todo o modelo; comentários trazem o valor-fonte.

NÃO altera nenhuma planilha-fonte da Bemobi. Gera um arquivo novo.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment

OUT = "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.1.xlsx"

# ---- estilos ----
INPUT_FONT = Font(color="0000CC")            # azul = input
CALC_FONT = Font(color="000000")             # preto = fórmula
HDR_FONT = Font(bold=True, color="FFFFFF")
HDR_FILL = PatternFill("solid", fgColor="1F3864")
SUB_FILL = PatternFill("solid", fgColor="D6DCE5")
TITLE_FONT = Font(bold=True, size=14, color="1F3864")
NOTE_FONT = Font(italic=True, size=9, color="595959")
BORD = Border(*(Side(style="thin", color="BFBFBF"),) * 4)
MM = '#,##0.0'
PCT = '0.0%'


def cmt(txt):
    c = Comment(txt, "Modelo BMOB3")
    c.width, c.height = 320, 140
    return c


def hdr(ws, row, cols, start=1):
    for j, v in enumerate(cols):
        c = ws.cell(row=row, column=start + j, value=v)
        c.font, c.fill, c.alignment, c.border = HDR_FONT, HDR_FILL, Alignment("center", "center", wrap_text=True), BORD


def title(ws, txt, sub=None):
    ws["A1"] = txt
    ws["A1"].font = TITLE_FONT
    if sub:
        ws["A2"] = sub
        ws["A2"].font = NOTE_FONT


wb = openpyxl.Workbook()

# ========================= 00_Capa =========================
ws = wb.active
ws.title = "00_Capa"
title(ws, "BEMOBI (B3: BMOB3) — Modelo de LBO/Valuation",
      "Private Equity Program (PEP) · InFinance · trilha Advent–Warburg")
rows = [
    ("Versão", "v0.1 (esqueleto + abas fundacionais)"),
    ("Data", "=TEXT(TODAY(),\"dd/mm/aaaa\")"),
    ("Autor", "Lucas Cruz (rascunho para revisão)"),
    ("Data-corte dos dados", "2T26 (ago/2026) · FRE 2026 · DFP 2025 (PwC) · Bemobi Day 2025"),
    ("Unidade", "R$ mm (milhões), salvo indicação"),
    ("Fonte de verdade", "DADOS_BMOB3.md (todo input tem fonte+base)"),
    ("Base de EBITDA p/ valuation", "NORMALIZADO R$213,1 mm (não o ajustado R$245,0)"),
]
r = 4
for k, v in rows:
    ws.cell(r, 1, k).font = Font(bold=True)
    c = ws.cell(r, 2, v)
    if str(v).startswith("="):
        c.number_format = "@"
    r += 1
r += 1
ws.cell(r, 1, "LEGENDA").font = Font(bold=True)
ws.cell(r + 1, 1, "Azul = input (com fonte em comentário)").font = INPUT_FONT
ws.cell(r + 2, 1, "Preto = derivada por fórmula").font = CALC_FONT
ws.cell(r + 4, 1, "TESE (Roteiro §7): \"O valor está preso na estrutura de capital, não no negócio.\"").font = NOTE_FONT
ws.cell(r + 5, 1, "3 fontes de retorno: ① crescimento EBITDA · ② múltiplo (flat) · ③ realocação de capital (o diferencial).").font = NOTE_FONT
ws.column_dimensions["A"].width = 34
ws.column_dimensions["B"].width = 60

# ========================= 01_ToDo =========================
ws = wb.create_sheet("01_ToDo")
title(ws, "01 · To-Do & Pendências (Fase 4)", "Fonte: Roteiro §11.8")
hdr(ws, 4, ["#", "Tarefa", "Responsável", "Status"])
todos = [
    "Definir premissa de take rate (estabiliza 2,4% ou cai a 2,0%?) — maior sensibilidade",
    "Estruturar dívida (tranches, CDI+spread, prazo) — começar pelos R$46 mm BNDES a TR+2,20%",
    "Calibrar WACC em BRL (Selic 14,0%, beta BMOB3, ERP Brasil)",
    "Modelar earn-out Paytime (opções 2029/2031) como passivo contingente",
    "Precificar contingências R$102,4 mm (escrow / ajuste de preço)",
    "Verificar se ILP acelera na mudança de controle (ler regulamento)",
    "Definir fração da meta de penetração no caso-base (04_BuildUp)",
    "Rodar audit-xls antes de entregar",
]
for i, t in enumerate(todos, 1):
    ws.cell(4 + i, 1, i)
    ws.cell(4 + i, 2, t)
    ws.cell(4 + i, 4, "aberto").font = Font(color="C00000")
ws.column_dimensions["B"].width = 82
for col in "ACD":
    ws.column_dimensions[col].width = 14

# ========================= 02_Macro =========================
ws = wb.create_sheet("02_Macro")
title(ws, "02 · Macro (BRL)", "Fonte: XP, jul/2026 — DADOS §17/§24")
hdr(ws, 4, ["Variável", "2026E", "Comentário"])
macro = [
    ("Selic (fim 2026)", 0.14, PCT, "XP jul/2026"),
    ("IPCA 2026", 0.051, PCT, "XP jul/2026"),
    ("USD/BRL", 5.00, MM, "~5,00 — relevante: 29% da receita 2T26 é internacional (38,4% FY25)"),
    ("Receita internacional (2T26)", 0.29, PCT, "exposição cambial — modelar cesta de moedas"),
]
for i, (k, v, fmt, src) in enumerate(macro, 1):
    ws.cell(4 + i, 1, k)
    c = ws.cell(4 + i, 2, v)
    c.number_format, c.font, c.comment = fmt, INPUT_FONT, cmt(src)
    ws.cell(4 + i, 3, src).font = NOTE_FONT
ws.column_dimensions["A"].width = 30
ws.column_dimensions["C"].width = 70

# ========================= 03_Hist =========================
ws = wb.create_sheet("03_Hist")
title(ws, "03 · Histórico — série anual (R$ mm)",
      "Fonte: DADOS_BMOB3.md §2.1 (base harmonizada/ajustada; valores originais em R$ mil no comentário). Regra: p/ lucro use a aba KPIs.")
years = [2019, 2020, 2021, 2022, 2023, 2024, 2025]
hdr(ws, 4, ["Linha (R$ mm)"] + [str(y) for y in years])
# séries em R$ mil (DADOS §2.1) -> exibidas em R$ mm
series = {
    "Receita líquida":        [221742, 241125, 328213, 556333, 541202, 607495, 728770],
    "EBITDA ajustado":        [84501, 93365, 121164, 179961, 176457, 200395, 244968],
    "Lucro ajustado":         [32340, 39795, 78078, 97275, 120349, 129314, 170139],
    "Lucro contábil (control.)": [37190, 45273, 75349, 85566, 86932, 120149, 156665],
    "Capex":                  [31471, 16571, 26378, 47327, 48979, 52302, 56603],
}
r = 5
row_of = {}
for name, vals in series.items():
    ws.cell(r, 1, name).font = Font(bold=True)
    row_of[name] = r
    for j, v in enumerate(vals):
        c = ws.cell(r, 2 + j, round(v / 1000, 1))
        c.number_format, c.font = MM, INPUT_FONT
        c.comment = cmt(f"DADOS §2.1: {name} {years[j]} = R$ {v:,} mil".replace(",", "."))
    r += 1
# EBITDA normalizado (só 2025)
ws.cell(r, 1, "EBITDA normalizado").font = Font(bold=True)
c = ws.cell(r, 8, round(213054 / 1000, 1)); c.number_format, c.font = MM, INPUT_FONT
c.comment = cmt("DADOS §5.3 / KPIs!S21: EBITDA normalizado 2025 = R$213.054 mil (base do valuation)")
norm_row = r
r += 1
# FCO = EBITDA aj - Capex (fórmula)
ws.cell(r, 1, "FCO (EBITDA aj − Capex)").font = Font(bold=True, italic=True)
for j in range(len(years)):
    col = 2 + j
    L = ws.cell(row_of["EBITDA ajustado"], col).coordinate
    K = ws.cell(row_of["Capex"], col).coordinate
    c = ws.cell(r, col, f"={L}-{K}"); c.number_format = MM
r += 1
# Margem EBITDA aj (fórmula)
ws.cell(r, 1, "Margem EBITDA aj. %").font = Font(italic=True)
for j in range(len(years)):
    col = 2 + j
    E = ws.cell(row_of["EBITDA ajustado"], col).coordinate
    Rc = ws.cell(row_of["Receita líquida"], col).coordinate
    c = ws.cell(r, col, f"={E}/{Rc}"); c.number_format = PCT
r += 2
ws.cell(r, 1, "CAGR receita 3a (orgânico, 2022→25) = 9,4% · 5a (com M&A, 2020→25) = 24,8% — DADOS §2.2").font = NOTE_FONT
ws.column_dimensions["A"].width = 26
for j in range(len(years)):
    ws.column_dimensions[chr(66 + j)].width = 11

# ========================= 04_BuildUp =========================
ws = wb.create_sheet("04_BuildUp")
title(ws, "04 · BuildUp de Receita — Pagamentos por vertical (R$ mm)",
      "Bottom-up TPV com TETO top-down do Bemobi Day §18.1. Motores Paytime/Recarga/SaaS/Legado: abas à parte (Roteiro §11.2).")
# premissas globais
ws.cell(4, 1, "PREMISSAS").font = Font(bold=True)
ws.cell(5, 1, "Take rate (caso-base)")
tk = ws.cell(5, 2, 0.024); tk.number_format, tk.font = PCT, INPUT_FONT
tk.comment = cmt("DADOS §6.1: take rate 2T26 = 2,40% (cai há 3 anos: 3,2%→2,4%). Caso-base declinante — testar 2,0%.")
ws.cell(6, 1, "Fração da meta atingida (caso-base, 5a)")
fr = ws.cell(6, 2, 0.5); fr.number_format, fr.font = PCT, INPUT_FONT
fr.comment = cmt("Premissa nossa [estimativa]: quanto da meta de penetração da gestão o caso-base captura em 5 anos. Meta cheia = bull. Roteiro §7.1(5)/§11.2.")
tk_ref, fr_ref = "$B$5", "$B$6"

hdr(ws, 8, ["Vertical", "TAM (TPV anual)", "TPV atual", "Penetr. atual",
            "Meta penetr. (gestão)", "TPV meta", "TPV caso-base", "Rec. Pag. hoje", "Rec. Pag. base"])
verticals = [
    ("Telco",     182000, 6500, 0.13),
    ("Utilities", 212000, 1800, 0.068),
    ("Educação",  178000, 700,  0.066),
]
r0 = 9
for i, (name, tam, tpv, meta) in enumerate(verticals):
    r = r0 + i
    ws.cell(r, 1, name).font = Font(bold=True)
    a = ws.cell(r, 2, tam); a.number_format, a.font = MM, INPUT_FONT
    a.comment = cmt(f"Bemobi Day §18.1: TAM {name} = R$ {tam//1000} bi (TPV anual, gestão)")
    b = ws.cell(r, 3, tpv); b.number_format, b.font = MM, INPUT_FONT
    b.comment = cmt(f"Bemobi Day §18.1: TPV atual {name} = R$ {tpv/1000:.1f} bi (base 1T25 anualizado)")
    tam_c, tpv_c = ws.cell(r, 2).coordinate, ws.cell(r, 3).coordinate
    ws.cell(r, 4, f"={tpv_c}/{tam_c}").number_format = PCT                     # penetração atual (fórmula)
    m = ws.cell(r, 5, meta); m.number_format, m.font = PCT, INPUT_FONT
    m.comment = cmt(f"Bemobi Day §18.1: meta de penetração 3–5a {name} = {meta:.1%} (META DA GESTÃO — cenário bull)")
    meta_c = ws.cell(r, 5).coordinate
    ws.cell(r, 6, f"={tam_c}*{meta_c}").number_format = MM                     # TPV meta
    tpvmeta_c = ws.cell(r, 6).coordinate
    ws.cell(r, 7, f"={tpv_c}+{fr_ref}*({tpvmeta_c}-{tpv_c})").number_format = MM  # TPV caso-base
    tpvbase_c = ws.cell(r, 7).coordinate
    ws.cell(r, 8, f"={tpv_c}*{tk_ref}").number_format = MM                     # receita hoje
    ws.cell(r, 9, f"={tpvbase_c}*{tk_ref}").number_format = MM                 # receita base
# total
rt = r0 + len(verticals)
ws.cell(rt, 1, "TOTAL").font = Font(bold=True)
for col in (2, 3, 6, 7, 8, 9):
    L = openpyxl.utils.get_column_letter(col)
    ws.cell(rt, col, f"=SUM({L}{r0}:{L}{rt-1})").number_format = MM
    ws.cell(rt, col).font = Font(bold=True)
ws.cell(rt, 4, f"=C{rt}/B{rt}").number_format = PCT
ws.cell(rt, 4).font = Font(bold=True)
ws.cell(rt + 2, 1, "⚠ Paytime (B2B2B) é motor SEPARADO — não somar ao teto vertical (Roteiro §11.2 / Bemobi Day §12.2).").font = NOTE_FONT
ws.cell(rt + 3, 1, "⚠ 'Meta penetr.' e 'TPV meta' são META DA GESTÃO (bull), não caso-base — regra dos gráficos (regra do método).").font = NOTE_FONT
ws.column_dimensions["A"].width = 16
for L in "BCDEFGHI":
    ws.column_dimensions[L].width = 13

# ========================= stubs (Fase 4) =========================
stubs = [
    ("05_UnitEcon", "Economia de um cliente enterprise (payback, TIR por conta) — usar subsegmentos Telco (pré 46%/pós 32%/BL 8%) do Bemobi Day §18.1"),
    ("06_Model", "3 demonstrações integradas + Check + minoritários (Paytime 50,1%) + ponte M4U"),
    ("07_QoE", "Contábil → harmonizado → ajustado → NORMALIZADO (R$213,1 mm). DADOS §7"),
    ("08_LBO", "S&U · tranches em turns de EBITDA · cash sweep · circuit breaker. Roteiro §11.3"),
    ("09_DCF", "FCF desalavancado · WACC em BRL · terminal + múltiplo implícito"),
    ("10_D@G", "Executive Summary + decomposição da TIR por alavanca (waterfall Hologic-style)"),
    ("11_Returns", "XIRR · MOIC (=SUM(fluxos)/−entrada) · football field · matriz ano×múltiplo"),
]
for name, desc in stubs:
    s = wb.create_sheet(name)
    title(s, f"{name.split('_',1)[1]} — [A PRODUZIR: Fase 4]", desc)
    s.column_dimensions["A"].width = 100

import os
os.makedirs("Modelo_BMOB3", exist_ok=True)
wb.save(OUT)
print("OK ->", OUT, "| abas:", [w.title for w in wb.worksheets])
