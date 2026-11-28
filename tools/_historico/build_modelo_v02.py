#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_modelo_v02.py — etapa 2 do plano de trabalho: completa o Excel com a base de dados
de TODOS os gráficos do índice (Roteiro §10.8). Cria a aba GRAF (um bloco por gráfico)
+ GRAF_INDEX (gráfico → intervalo → fonte). Parte da v0.1.

Regras: input azul + fonte em comentário; nada inventado (tudo de DADOS_BMOB3.md).
Unidades: R$ mm (÷1000 de R$ mil), TPV em R$ bi, % como fração. Cada bloco declara a sua.
Gráficos dependentes do modelo (B) entram como placeholder → P3.
"""
import openpyxl, os, shutil
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment

SRC = "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.1.xlsx"
OUT = "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.2.xlsx"
shutil.copyfile(SRC, OUT)
wb = openpyxl.load_workbook(OUT)

INPUT = Font(color="0000CC")
BOLD = Font(bold=True)
TITLE = Font(bold=True, color="1F3864", size=11)
IDF = Font(bold=True, color="C00000")
HDR = Font(bold=True, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="1F3864")
NOTE = Font(italic=True, size=9, color="595959")
MM, PCT, BI = '#,##0.0', '0.0%', '#,##0.0'

for s in ("GRAF", "GRAF_INDEX"):
    if s in wb.sheetnames:
        del wb[s]
ws = wb.create_sheet("GRAF")
idx = wb.create_sheet("GRAF_INDEX")
ws["A1"] = "GRAF — base de dados dos gráficos do deck (Roteiro §10.8). Cada bloco: título · [unidade] · fonte (comentário) · dados."
ws["A1"].font = TITLE
row = 3
index_rows = []  # (gid, slide, titulo, range, fonte)


def block(gid, slide, title, unit, source, headers, rows, fmts, flag="A"):
    global row
    r0 = row
    c = ws.cell(row, 1, gid); c.font = IDF
    ws.cell(row, 2, f"[{flag}]").font = NOTE
    t = ws.cell(row, 3, f"{title}  [{unit}]"); t.font = TITLE
    t.comment = Comment(source, "P2"); t.comment.width = 360; t.comment.height = 130
    row += 1
    for j, h in enumerate(headers):
        cell = ws.cell(row, 1 + j, h); cell.font = HDR; cell.fill = HFILL
        cell.alignment = Alignment("center", "center", wrap_text=True)
    row += 1
    data_r0 = row
    for rr in rows:
        for j, v in enumerate(rr):
            cell = ws.cell(row, 1 + j, v)
            if j > 0 and isinstance(v, (int, float)):
                cell.number_format = fmts[j] if j < len(fmts) else MM
                cell.font = INPUT
        row += 1
    data_r1 = row - 1
    rng = f"GRAF!A{r0}:{openpyxl.utils.get_column_letter(len(headers))}{data_r1}"
    dat = f"GRAF!A{data_r0}:{openpyxl.utils.get_column_letter(len(headers))}{data_r1}"
    ws.cell(row, 1, f"Fonte: {source}").font = NOTE
    row += 3
    index_rows.append((gid, slide, title, flag, dat, source))


def placeholder(gid, slide, title, note_txt):
    global row
    ws.cell(row, 1, gid).font = IDF
    ws.cell(row, 2, "[B]").font = NOTE
    ws.cell(row, 3, f"{title} — [A PRODUZIR no P3: modelo de aporte de equity]").font = Font(bold=True, color="7F7F7F")
    row += 1
    ws.cell(row, 1, note_txt).font = NOTE
    row += 3
    index_rows.append((gid, slide, title, "B", "—", "P3 (modelo)"))


# ---------- SETOR ----------
block("G04", "4", "Pix — indicadores de mercado", "vários", "DADOS §18 (agregadores; série completa = BCB primário)",
      ["Indicador", "Valor"],
      [["Usuários Pix (mm)", 170], ["Chaves Pix (mm)", 253], ["Volume jan–mai/26 (R$ tri)", 16.6],
       ["Transações mai/26 (bi)", 7.0], ["Pix Automático mai/26 (mm tx)", 2.0], ["Pix Automático % das tx", 0.0003]],
      ["", MM], flag="A")
block("G05", "5/13", "TAM, penetração e TPV por vertical", "R$ mm / %", "DADOS §18.1 (Bemobi Day; base 1T25 anualizado, gestão)",
      ["Vertical", "TAM", "TPV atual", "Penetr. atual", "Meta penetr.", "TPV potencial"],
      [["Telco", 182000, 6500, 0.036, 0.13, 24000],
       ["Utilities", 212000, 1800, 0.009, 0.068, 14000],
       ["Educação", 178000, 700, 0.005, 0.066, 12000]],
      ["", MM, MM, PCT, PCT, MM], flag="A")

# ---------- EMPRESA ----------
block("G06", "6", "Bemobi at a glance — KPIs", "R$ mm / %", "DADOS §2.1/§3.3/§6.1/§10.3/§15.1",
      ["KPI", "Valor"],
      [["Receita líquida 2025", 728.8], ["EBITDA ajustado 2025", 245.0], ["EBITDA normalizado 2025", 213.1],
       ["Lucro controladores 2025", 156.7], ["TPV 2T26 (R$ bi)", 3.9], ["Mix Pag+SaaS 2T26", 0.695],
       ["Caixa líquido ajustado 2T26", 114.0], ["Dívida/EBITDA", 0.17], ["Otello (% ações)", 0.3822]],
      ["", MM], flag="A")
block("G07", "7", "Mix de receita por segmento — 2025", "% da receita", "DADOS §3.3 (2025)",
      ["Segmento", "% receita"],
      [["Pagamentos", 0.392], ["SaaS", 0.214], ["Microfinanças", 0.109], ["Assinaturas", 0.285]],
      ["", PCT], flag="A")
block("G08a", "8", "Mix Pagamentos+SaaS vs. Legado", "% da receita", "DADOS §3.3 (Pag+SaaS e complemento)",
      ["Ano", "Pag+SaaS", "Legado"],
      [["2019", 0.146, 0.854], ["2020", 0.204, 0.796], ["2021", 0.345, 0.655], ["2022", 0.538, 0.462],
       ["2023", 0.564, 0.436], ["2024", 0.570, 0.430], ["2025", 0.607, 0.393], ["2T26", 0.695, 0.305]],
      ["", PCT, PCT], flag="A")
block("G08b", "8", "Crescimento YoY por linha de receita — 2T26", "% YoY", "DADOS §3.4 (2T26)",
      ["Linha", "YoY"],
      [["Pagamentos", 0.751], ["SaaS", 0.208], ["Microfinanças", -0.042], ["Assinaturas", -0.055]],
      ["", PCT], flag="A")
block("G09a", "9/26", "Ponte EBITDA ajustado → normalizado — 2025", "R$ mm", "DADOS §7 (add-backs)",
      ["Item", "R$ mm"],
      [["EBITDA ajustado", 245.0], ["(−) ILP", -19.3], ["(−) M&A/reestruturação", -12.6], ["EBITDA normalizado", 213.1]],
      ["", MM], flag="A")
block("G09b", "9", "Conversão declarada vs. FCF real — 2025", "R$ mm", "DADOS §9.1/§9.2",
      ["Item", "R$ mm"],
      [["EBITDA ajustado", 245.0], ["(−) ΔCapital de giro", -87.6], ["(−) IR/CS pagos", -61.0],
       ["(+) Outros (add-backs não-caixa)", 21.3], ["(−) Capex", -56.6], ["= FCF real", 61.0]],
      ["", MM], flag="A")
block("G10", "10", "Estrutura acionária (cap table)", "% das ações", "DADOS §15.1 (FRE §6.1/6.2)",
      ["Acionista", "%"],
      [["Otello", 0.3822], ["Pedro Ripper (CEO)", 0.0612], ["SPX", 0.0502],
       ["Tesouraria", 0.0255], ["Free float (outros)", 0.4809]],
      ["", PCT], flag="A")

# ---------- TESE 1 ----------
block("G12", "12", "Penetração de carteira (wallet)", "% do TPV", "DADOS §6.3 (2T26)",
      ["Base", "Penetração"],
      [["% do TPV dos clientes atuais", 0.038], ["% do TPV total dos setores", 0.019]],
      ["", PCT], flag="A")
block("G14", "14", "Receita de Pagamentos: hoje vs. potencial (fechando a penetração)", "R$ mm",
      "DADOS §18.1 + _RESUMO_Bemobi_Day §12 [estimativa: TPV×take rate; hoje @2,4%, potencial @2,0%]",
      ["Vertical", "Rec. hoje", "Rec. potencial"],
      [["Telco", 156, 480], ["Utilities", 43, 280], ["Educação", 17, 240], ["TOTAL", 216, 1000]],
      ["", MM, MM], flag="C")
block("G15", "15", "Contas âncora 2026 — TPV anual do cliente", "R$ mm", "DADOS §6.4",
      ["Cliente", "TPV anual"],
      [["Aegea", 16000], ["Qualicorp", 10000], ["Vitru", 2300], ["APSA", 1200], ["FMU", 290]],
      ["", MM], flag="A")
block("G16", "16", "TPV vs. take rate", "R$ bi / %", "DADOS §6.1",
      ["Período", "TPV (R$ bi)", "Take rate"],
      [["2022", 6.0, 0.030], ["2023", 6.3, 0.030], ["2024", 8.2, 0.026], ["2025", 10.9, 0.026],
       ["2T26 (run-rate)", 15.6, 0.024]],
      ["", BI, PCT], flag="A")

# ---------- TESE 2 ----------
block("G18a", "18", "Payout vs. FCF real — 2025", "R$ mm", "DADOS §9.3",
      ["Item", "R$ mm"],
      [["FCF real", 61.0], ["Devolvido ao acionista", -288.0], ["= Déficit (financiado por balanço)", -227.0]],
      ["", MM], flag="A")
block("G18b", "18", "Erosão do caixa líquido ajustado", "R$ mm", "DADOS §10.2",
      ["Período", "Caixa líq. ajustado"],
      [["2022", 552.4], ["2023", 478.3], ["2024", 578.0], ["2025", 198.7], ["1T26", 138.4], ["2T26", 114.0]],
      ["", MM], flag="A")
block("G19", "19", "Receita financeira sobre o caixa parado (custo de oportunidade)", "R$ mm",
      "DADOS §8 (rendimentos de aplicações) / §10.2 (caixa)",
      ["Item", "R$ mm"],
      [["Rendimentos de aplicações 2025", 50.3], ["Caixa + aplicações 2T26", 328.0]],
      ["", MM], flag="A")
block("G20", "20", "Float líquido vs. TPV", "R$ mm / R$ bi / %", "DADOS §11/§11.1",
      ["Trim.", "Float líq.", "TPV (R$ bi)", "Float % TPV"],
      [["1T25", 80.3, 2.4, 0.033], ["2T25", 94.2, 2.5, 0.038], ["3T25", 148.0, 2.9, 0.051],
       ["4T25", 160.1, 3.1, 0.052], ["1T26", 185.6, 3.5, 0.053], ["2T26", 200.1, 3.9, 0.051]],
      ["", MM, BI, PCT], flag="A")

# ---------- TESE 3 ----------
block("G23", "23", "SG&A e CPV como % da receita (alavancagem operacional)", "% da receita", "DADOS §4.3",
      ["Período", "SG&A/receita", "CPV/receita"],
      [["2021", 0.323, 0.308], ["2022", 0.397, 0.280], ["2023", 0.406, 0.268], ["2024", 0.386, 0.285],
       ["2025", 0.392, 0.272], ["1T26", 0.346, 0.318], ["2T26", 0.332, 0.319]],
      ["", PCT, PCT], flag="A")
block("G24", "24", "Margem EBITDA ajustada — trimestral", "%", "DADOS §5.2 (ex-Paytime 2T26 = 36,8%)",
      ["Trim.", "Margem EBITDA aj."],
      [["1T25", 0.339], ["2T25", 0.342], ["3T25", 0.334], ["4T25", 0.331], ["1T26", 0.336], ["2T26", 0.349]],
      ["", PCT], flag="A")
block("G25", "25", "Margem EBITDA: core Bemobi vs. Paytime (convergência)", "%", "DADOS §5.2 + fontes_bemobi/Outros_BMOB3/Bemobi.docx (Paytime ~20% SMB; meta ~30%)",
      ["Unidade", "Margem"],
      [["Core Bemobi (ex-Paytime 2T26)", 0.368], ["Paytime (atual, SMB)", 0.20], ["Paytime (meta gestão 2–3a)", 0.30]],
      ["", PCT], flag="A")

# ---------- TESE 4 ----------
placeholder("G28", "28", "Fluxo/valor do vendedor (Otello)", "Roteiro §9.5 (desconto ~10–19% sobre a fatia). Reconstruir no P3.")
placeholder("G29", "29", "Football field de entrada", "DCF + comps + faixa por hurdle de equity + 52-sem — P3.")
placeholder("G30", "30", "Sources & Uses 100% equity + cap table pré/pós", "S&U do cheque de equity (sem dívida) — P3.")
block("G31", "31", "Equity bridge — ajustes de preço do aporte", "R$ mm", "DADOS §24.1",
      ["Item", "R$ mm"],
      [["Dívida bruta (BNDES)", -41.2], ["Earn-outs (debt-like)", -172.8], ["Caixa + aplicações", 328.0],
       ["= Caixa líquido ajustado", 114.0], ["Contingências (escrow)", -102.4], ["ILP em caixa (a.a.)", -8.2]],
      ["", MM], flag="A")

# ---------- RETORNO (todos B) ----------
placeholder("G32", "32", "Matriz ano de saída × múltiplo (TIR|MOIC)", "Output do modelo — P3.")
placeholder("G33", "33", "Decomposição do retorno (waterfall ①②③, sem dívida)", "① crescimento × ② múltiplo flat × ③ acúmulo de caixa — P3.")
placeholder("G34", "34", "Cenários bear/base/bull + sensibilidade", "Output do modelo — P3.")
placeholder("G03", "3", "Deal on a Page + waterfall de retorno (Exec. Summary)", "Cheque, %, múltiplo entrada/saída, MOIC, TIR — P3.")

# ---------- RISCO ----------
block("G35", "35", "Matriz de risco — prob × impacto (top 5 do grupo; 16 completos em Roteiro §8)", "escala 1–3",
      "fontes_bemobi/Outros_BMOB3/Bemobi.docx (Risk Matrix) + Roteiro §8",
      ["Risco", "Probabilidade", "Impacto"],
      [["Diluição de margem Paytime", 3, 3], ["Compressão de take rate", 3, 2], ["Ramp de novas contas", 2, 3],
       ["Pix Automático (desintermediação)", 2, 3], ["Consumo de capital de giro", 2, 2.5]],
      ["", MM, MM], flag="A")

# ---------- GRAF_INDEX ----------
idx["A1"] = "GRAF_INDEX — gráfico → slide → flag → intervalo (para a linha 'Excel:' do storytelling) → fonte"
idx["A1"].font = TITLE
for j, h in enumerate(["Gráfico", "Slide", "Título", "Flag", "Intervalo (Excel)", "Fonte"]):
    cell = idx.cell(3, 1 + j, h); cell.font = HDR; cell.fill = HFILL
for i, (gid, slide, title, flag, rng, src) in enumerate(index_rows):
    idx.cell(4 + i, 1, gid); idx.cell(4 + i, 2, slide); idx.cell(4 + i, 3, title)
    idx.cell(4 + i, 4, flag); idx.cell(4 + i, 5, rng); idx.cell(4 + i, 6, src)
for col, w in {"A": 10, "B": 8, "C": 52, "D": 6, "E": 26, "F": 46}.items():
    idx.column_dimensions[col].width = w
ws.column_dimensions["A"].width = 30
for L in "BCDEF":
    ws.column_dimensions[L].width = 15

# nota no ToDo
todo = wb["01_ToDo"]
r = todo.max_row + 2
todo.cell(r, 1, "v0.2 (P2): criada a aba GRAF (blocos de dados por gráfico) + GRAF_INDEX. "
                "Gráficos A/C preenchidos de DADOS; gráficos B (retorno/football field/S&U) = placeholder → P3.").font = NOTE

wb.save(OUT)
print("OK ->", OUT)
print("blocos:", len(index_rows), "| A/C:", sum(1 for x in index_rows if x[3] != "B"), "| B:", sum(1 for x in index_rows if x[3] == "B"))
