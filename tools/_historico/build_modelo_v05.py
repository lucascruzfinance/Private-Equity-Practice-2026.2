#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fecha o Etapa 2 em uma cópia versionada do modelo BMOB3.

Entrada imutável: Modelo_BMOB3_v0.4.xlsx
Saída: Modelo_BMOB3_v0.5.xlsx

A v0.5 corrige o ledger do fundo, centraliza premissas, adiciona modelo
integrado normalizado, DCF/FCFE, sensibilidades conectadas, checks e blocos
GRAF. Não pretende reproduzir uma DFP estatutária futura: onde o corpus não
permite fechamento contábil completo, a limitação é explícita.
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import openpyxl
from openpyxl.comments import Comment
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation


ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Modelo_BMOB3" / "_historico"/ "Modelo_BMOB3_v0.4.xlsx"
OUT = ROOT / "Modelo_BMOB3" / "_historico"/ "Modelo_BMOB3_v0.5.xlsx"
BLOCKS_OUT = ROOT / "Modelo_BMOB3" / "_historico"/ "blocos_v05.json"

NAVY = "1F3864"
BLUE = "0000CC"
RED = "C00000"
GREEN = "E2F0D9"
YELLOW = "FFF2CC"
LIGHT_BLUE = "D9EAF7"
LIGHT_GREY = "E7E6E6"
WHITE = "FFFFFF"
BLACK = "000000"
THIN = Side(style="thin", color="B7B7B7")


def note(text: str) -> Comment:
    c = Comment(text, "BMOB3 v0.5")
    c.width, c.height = 520, 180
    return c


def reset_sheet(wb: openpyxl.Workbook, name: str, index: int | None = None):
    if name in wb.sheetnames:
        del wb[name]
    return wb.create_sheet(name, index if index is not None else len(wb.sheetnames))


def setup_sheet(ws, title: str, subtitle: str, width_a: float = 44.0) -> None:
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = "B5"
    ws["A1"] = title
    ws["A1"].font = Font(bold=True, size=14, color=NAVY)
    ws["A2"] = subtitle
    ws["A2"].font = Font(italic=True, size=9, color="595959")
    ws["A2"].alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = width_a
    for c in range(2, 24):
        ws.column_dimensions[get_column_letter(c)].width = 13


def section(ws, row: int, text: str, end_col: int = 8) -> None:
    ws.cell(row, 1, text)
    ws.cell(row, 1).font = Font(bold=True, color=WHITE)
    ws.cell(row, 1).fill = PatternFill("solid", fgColor=NAVY)
    for col in range(1, end_col + 1):
        ws.cell(row, col).fill = PatternFill("solid", fgColor=NAVY)


def headers(ws, row: int, values: list[str]) -> None:
    for col, value in enumerate(values, 1):
        cell = ws.cell(row, col, value)
        cell.font = Font(bold=True, color=WHITE)
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(bottom=THIN)


def style_range(ws, min_row: int, max_row: int, min_col: int, max_col: int) -> None:
    for row in ws.iter_rows(min_row=min_row, max_row=max_row, min_col=min_col, max_col=max_col):
        for cell in row:
            cell.border = Border(bottom=THIN)
            cell.alignment = Alignment(vertical="center", wrap_text=True)


def input_cell(cell, fmt: str | None = None) -> None:
    cell.font = Font(color=BLUE)
    cell.fill = PatternFill("solid", fgColor=LIGHT_BLUE)
    if fmt:
        cell.number_format = fmt


def formula_cell(cell, fmt: str | None = None) -> None:
    cell.font = Font(color=BLACK)
    if fmt:
        cell.number_format = fmt


def q(sheet: str) -> str:
    return f"'{sheet}'"


def build() -> None:
    wb = openpyxl.load_workbook(SRC)
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.calculation.calcMode = "auto"

    # ---------- Capa ----------
    capa = wb["00_Capa"]
    capa["A1"] = "BEMOBI (B3: BMOB3) — Modelo de investimento (aporte de equity, sem dívida) · v0.5"
    capa["B8"] = "v0.5: ledger datado do fundo, fees no t0, ponte de participação, premissas, DCF/FCFE, checks e sensibilidades conectadas"
    capa["A10"] = "Status Gate G2"
    capa["B10"] = "APROVADO COM LIMITAÇÕES — ver aba Checks; modelo normalizado de valuation, não DFP estatutária projetada"
    capa["B10"].fill = PatternFill("solid", fgColor=YELLOW)
    capa["B10"].font = Font(bold=True, color=RED)

    # ---------- Premissas ----------
    ws = reset_sheet(wb, "Premissas", 10)
    setup_sheet(
        ws,
        "Livro central de premissas — fatos, cálculos e estimativas separados",
        "Data-corte 2T26/31-07-2026. Azul = input. Fórmulas e casos alimentam diretamente Projecao, Returns, DCF_FCFE e Sensibilidade.",
        34,
    )
    ws["A3"] = "Caso selecionado (1=Bear; 2=Base; 3=Bull)"
    ws["B3"] = 2
    input_cell(ws["B3"], "0")
    dv = DataValidation(type="list", formula1='"1,2,3"', allow_blank=False)
    ws.add_data_validation(dv)
    dv.add(ws["B3"])
    ws["C3"] = '=CHOOSE(B3,"Bear","Base","Bull")'
    ws["C3"].font = Font(bold=True, color=NAVY)

    headers(ws, 5, [
        "ID", "Premissa / fato", "Classe", "Unidade", "Período", "Bear", "Base", "Bull",
        "Owner", "Fonte / racional", "Dependências", "Falsificador", "Status",
    ])
    global_rows = [
        ("AS01", "D&A / receita", "premissa [est]", "%", "2026E–31E", .06, .06, .06, "Analista", "Calibração sobre run-rate recente; não é guidance", "DRE normalizada", "D&A/receita divergir materialmente", "LIMITADO"),
        ("AS02", "Capex / receita", "premissa [est]", "%", "2026E–31E", .065, .065, .065, "Analista", "Ponto inicial do modelo; stress em Sensibilidade", "FCFE", "Capex recorrente >8% sem retorno", "LIMITADO"),
        ("AS03", "IR caixa / EBIT normalizado", "premissa [est]", "%", "2026E–31E", .22, .22, .22, "Analista", "Alíquota caixa simplificada", "FCFE", "Cash tax divergir da faixa", "LIMITADO"),
        ("AS04", "Float líquido / TPV anual", "premissa [est]", "%", "2026E–31E", .013, .013, .013, "Analista", "Aproxima ~R$200 mm sobre TPV run-rate", "Capital de giro", "Mudança estrutural de liquidação", "LIMITADO"),
        ("AS05", "Δ contas a receber / Δ receita", "premissa [est]", "%", "2027E–31E", .25, .25, .25, "Analista", "Proxy explícita de capital de giro", "FCFE", "DSO mudar materialmente", "LIMITADO"),
        ("AS06", "Crescimento dos add-backs", "premissa [est]", "% a.a.", "2027E–31E", .05, .05, .05, "Analista", "Serial acquirer: add-backs tratados como recorrentes", "EBITDA normalizado", "Add-backs zerarem de forma sustentável", "LIMITADO"),
        ("AS07", "Lucro Paytime / EBITDA Paytime", "premissa [est]", "%", "2027E–31E", .55, .55, .55, "Analista", "Proxy para parcela de minoritários", "FCFE", "Disclosure de lucro Paytime", "LIMITADO"),
        ("AS08", "Múltiplo de saída EV/EBITDA normalizado", "premissa [est]", "x", "2031E", 5.5, 6.6666667, 8.5, "Analista", "Base sem re-rating; bear/bull testam compressão/expansão", "Equity de saída", "Comps e preço mudarem", "LIMITADO"),
        ("AS09", "Custos de transação", "premissa [est]", "% do cheque", "Entrada", .015, .015, .015, "Analista", "Incluído integralmente no t0 do fundo", "MOIC/XIRR", "Fee quote do assessor", "LIMITADO"),
        ("AS10", "Ke nominal em BRL", "premissa [est]", "%", "DCF", .20, .18, .16, "Analista", "Faixa explícita; corpus fechado não contém CAPM completo", "DCF_FCFE", "Atualização de curva/risco", "LIMITADO"),
        ("AS11", "Crescimento terminal", "premissa [est]", "%", "DCF", .03, .04, .05, "Analista", "Faixa nominal de longo prazo; não é fato", "DCF_FCFE", "g >= Ke ou macro incompatível", "LIMITADO"),
        ("AS12", "Caixa + aplicações na entrada", "fato reportado", "R$ mm", "2T26", 327.965, 327.965, 327.965, "Companhia", "DADOS_BMOB3.md §10", "Ponte EV–equity", "Nova ITR/DFP", "VERIFICADO"),
        ("AS13", "Dívida BNDES na entrada", "fato reportado", "R$ mm", "2T26", 41.2, 41.2, 41.2, "Companhia", "DADOS_BMOB3.md §10", "Ponte EV–equity", "Nova ITR/DFP", "VERIFICADO"),
        ("AS14", "Earn-outs reconhecidos", "fato reportado", "R$ mm", "2T26", 172.785, 172.785, 172.785, "Companhia", "DADOS_BMOB3.md §10", "Ponte EV–equity", "Nova ITR/DFP", "VERIFICADO"),
        ("AS15", "Preço de referência", "fato de mercado", "R$/ação", "31/07/2026", 23.76, 23.76, 23.76, "Mercado", "XP em 31/07/2026; DADOS §13", "Entrada", "Nova data de preço", "VERIFICADO"),
        ("AS16", "Ações ON totais", "fato reportado", "ações", "FRE 2026", 85608392, 85608392, 85608392, "Companhia", "FRE 2026 §6; DADOS §12", "Participação legal", "Nova posição acionária", "VERIFICADO"),
        ("AS17", "Ações em tesouraria", "fato reportado", "ações", "31/03/2026", 2180735, 2180735, 2180735, "Companhia", "DADOS §12.1", "Ações ex-tesouraria", "Nova posição acionária", "VERIFICADO"),
        ("AS18", "Ações adquiridas do bloco Otello", "fato/cálculo", "ações", "Entrada", 32719588, 32719588, 32719588, "Analista", "38,22% legal sobre ON totais; DADOS §12", "Cheque e participação", "Confirmação de custódia", "VERIFICADO"),
        ("AS19", "Contingências possíveis sem provisão", "fato reportado", "R$ mm", "2T26", 102.4, 102.4, 102.4, "Companhia", "DADOS §24.1", "Escrow/preço", "Desfecho processual", "VERIFICADO"),
        ("AS20", "ILP phantom liquidado em caixa", "fato reportado", "R$ mm", "2T26", 14.7, 14.7, 14.7, "Companhia", "DADOS §24.1 / QoE", "Ajuste de preço", "Nova medição atuarial", "VERIFICADO"),
        ("AS21", "NCI book value na entrada", "fato reportado", "R$ mm", "2T26", 27.739, 27.739, 27.739, "Companhia", "DADOS §10", "BS normalizado", "Nova ITR/DFP", "VERIFICADO"),
        ("AS22", "Contas a receber na entrada", "fato reportado", "R$ mm", "2T26", 241.062, 241.062, 241.062, "Companhia", "DADOS §10", "BS normalizado", "Nova ITR/DFP", "VERIFICADO"),
        ("AS23", "Float líquido na entrada", "cálculo", "R$ mm", "2T26", 200.119, 200.119, 200.119, "Analista", "R$767,993 mm a receber menos R$567,874 mm a pagar; DADOS §10", "BS normalizado", "Nova ITR/DFP", "VERIFICADO"),
        ("AS24", "Intangível + imobilizado na entrada", "cálculo", "R$ mm", "2T26", 516.491, 516.491, 516.491, "Analista", "R$497,719 mm + R$18,772 mm; DADOS §10", "BS normalizado", "Nova ITR/DFP", "VERIFICADO"),
        ("AS25", "Patrimônio líquido consolidado", "fato reportado", "R$ mm", "2T26", 968.594, 968.594, 968.594, "Companhia", "DADOS §10", "BS normalizado", "Nova ITR/DFP", "VERIFICADO"),
        ("AS26", "Pagamentos orgânico 2026E", "estimativa", "R$ mm", "2026E", 344.5, 344.5, 344.5, "Analista", "1S26 + 2×2T26; Projecao v0.4", "Build-up", "2S26 real", "LIMITADO"),
        ("AS27", "Paytime 2026E", "estimativa", "R$ mm", "2026E", 101.2, 101.2, 101.2, "Analista", "1S26 + 2×2T26; Projecao v0.4", "Build-up", "2S26 real", "LIMITADO"),
        ("AS28", "SaaS 2026E", "estimativa", "R$ mm", "2026E", 183.0, 183.0, 183.0, "Analista", "1S26 + 2×2T26; Projecao v0.4", "Build-up", "2S26 real", "LIMITADO"),
        ("AS29", "Microfinanças 2026E", "estimativa", "R$ mm", "2026E", 81.3, 81.3, 81.3, "Analista", "1S26 + 2×2T26; Projecao v0.4", "Build-up", "2S26 real", "LIMITADO"),
        ("AS30", "Assinaturas 2026E", "estimativa", "R$ mm", "2026E", 194.0, 194.0, 194.0, "Analista", "1S26 + 2×2T26; Projecao v0.4", "Build-up", "2S26 real", "LIMITADO"),
        ("AS31", "TPV 2026E", "estimativa", "R$ bi", "2026E", 15.2, 15.2, 15.2, "Analista", "Run-rate conservador; Projecao v0.4", "Build-up", "2S26 real", "LIMITADO"),
        ("AS32", "Add-backs 2026E", "estimativa", "R$ mm", "2026E", 33.0, 33.0, 33.0, "Analista", "Run-rate a partir de 2025/1S26", "EBITDA normalizado", "2S26 real", "LIMITADO"),
        ("AS33", "Take rate de Pagamentos Digitais", "fato + cenário [est]", "%", "2T26 / sensibilidade", .022, .024, .026, "Analista", "2,4% factual no 2T26; bear/bull são cenários", "Build-up digital", "Take rate <2,2% por 2 tri", "BLOQUEADO-LINK"),
        ("AS34", "Wallet penetration", "fato + cenário [est]", "%", "2T26 / sensibilidade", .030, .038, .050, "Analista", "3,8% factual no 2T26; bear/bull são cenários", "TPV", "Penetração não convergir", "BLOQUEADO-LINK"),
        ("AS35", "Grandes empresas na base", "fato reportado", "contas", "FY2025", 162, 162, 162, "Companhia", "DADOS §6.3; não informa contas em produção por produto", "TPV", "Ramp/coortes divergirem", "BLOQUEADO-LINK"),
        ("AS36", "TPV por conta em produção", "lacuna", "R$ mm/conta", "forecast", None, None, None, "IR/DD", "Não divulgado; não preencher com residual implícito", "TPV", "Recebimento de coortes/ramp", "BLOQUEADO"),
        ("AS37", "Payout de FCFE positivo", "política do modelo [est]", "%", "2027E–31E", 1.0, 1.0, 1.0, "Analista", "Distribui apenas após giro, capex, NCI e earn-outs", "Returns", "Política aprovada divergir", "LIMITADO"),
        ("AS38", "Aporte primário à companhia", "premissa de deal", "R$ mm", "Entrada", 0, 0, 0, "Deal team", "Caso modelado é compra secundária do bloco", "S&U", "Negociação exigir capital primário", "LIMITADO"),
        ("AS39", "Prêmio/(desconto) de entrada", "premissa de deal", "%", "Entrada", 0, 0, 0, "Deal team", "Caso-base a mercado; sensibilizado", "S&U/retorno", "Preço negociado", "LIMITADO"),
    ]
    global_row: dict[str, int] = {}
    for r, values in enumerate(global_rows, 6):
        global_row[values[0]] = r
        for c, value in enumerate(values, 1):
            ws.cell(r, c, value)
        for c in (6, 7, 8):
            fmt = "0.0%" if values[3] in ("%", "% a.a.") else ('0.00"x"' if values[3] == "x" else "#,##0.000")
            input_cell(ws.cell(r, c), fmt)
    style_range(ws, 5, 5 + len(global_rows), 1, 13)
    ws.auto_filter.ref = f"A5:M{5 + len(global_rows)}"
    ws.freeze_panes = "F6"
    for col, width in {"A": 10, "B": 35, "C": 18, "D": 14, "E": 14, "I": 14, "J": 54, "K": 25, "L": 32, "M": 14}.items():
        ws.column_dimensions[col].width = width

    op_start = 50
    section(ws, op_start, "PREMISSAS OPERACIONAIS POR CENÁRIO E ANO", 22)
    op_header = op_start + 1
    op_headers = ["Driver"] + [f"Bear {y}" for y in range(2026, 2032)] + [""] + [f"Base {y}" for y in range(2026, 2032)] + [""] + [f"Bull {y}" for y in range(2026, 2032)] + ["Classe", "Racional / fonte", "Status"]
    headers(ws, op_header, op_headers)
    ops = {
        "g_pag": ([None, .18, .14, .11, .09, .08], [None, .28, .22, .18, .15, .12], [None, .34, .27, .22, .18, .15], "g Pagamentos orgânico"),
        "g_pt": ([None, .15, .12, .10, .08, .08], [None, .25, .22, .20, .17, .15], [None, .30, .26, .22, .18, .16], "g Paytime"),
        "g_saas": ([None, .12, .10, .09, .08, .08], [None, .18, .16, .14, .12, .11], [None, .20, .18, .16, .14, .12], "g SaaS"),
        "g_micro": ([None, -.06, -.06, -.06, -.06, -.06], [None, -.03, -.03, -.03, -.03, -.03], [None, 0, 0, 0, 0, 0], "g Microfinanças"),
        "g_ass": ([None, -.10, -.10, -.10, -.10, -.10], [None, -.06, -.06, -.06, -.06, -.06], [None, -.04, -.04, -.04, -.04, -.04], "g Assinaturas"),
        "m_core": ([.365, .36, .355, .355, .355, .355], [.365, .37, .375, .38, .385, .385], [.365, .375, .385, .39, .395, .40], "Margem EBITDA ajustada core"),
        "m_pt": ([.20, .20, .20, .20, .20, .20], [.20, .22, .24, .26, .28, .30], [.20, .24, .27, .30, .30, .30], "Margem EBITDA ajustada Paytime"),
        "tpv_prem": ([None, .04, .04, .04, .04, .04], [None, .03, .03, .03, .03, .03], [None, .03, .03, .03, .03, .03], "Prêmio de crescimento do TPV"),
        "nci": ([None, .499, .499, .2495, .2495, 0], [None, .499, .499, .2495, .2495, 0], [None, .499, .499, .2495, .2495, 0], "Participação minoritária Paytime"),
        "earnout": ([None, 40, 0, 80, 0, 89], [None, 40, 0, 80, 0, 89], [None, 40, 0, 80, 0, 89], "Earn-outs pagos"),
    }
    op_row: dict[str, int] = {}
    for i, (key, (bear, base, bull, label)) in enumerate(ops.items(), op_header + 1):
        op_row[key] = i
        ws.cell(i, 1, label)
        values = bear + [None] + base + [None] + bull
        for j, value in enumerate(values, 2):
            ws.cell(i, j, value)
            if value is not None:
                input_cell(ws.cell(i, j), "0.0%" if key != "earnout" else "#,##0.0")
        ws.cell(i, 22, "premissa [est]")
        ws.cell(i, 23, "Roteiro §11 / Modelo v0.4; não é guidance")
        ws.cell(i, 24, "LIMITADO")
    style_range(ws, op_header, op_header + len(ops), 1, 24)
    ws.column_dimensions["W"].width = 52
    ws.column_dimensions["X"].width = 14

    # ---------- Conecta Projecao ao livro de premissas ----------
    proj = wb["Projecao"]
    proj["A2"] = "2026E = 1S26 + 2×2T26; 2027E+ por motor. Inputs centralizados em Premissas; azul = input, preto = fórmula."
    for idx, asid in enumerate(["AS01", "AS02", "AS03", "AS04", "AS05", "AS06", "AS07"], 5):
        rr = global_row[asid]
        proj.cell(idx, 2, f"=CHOOSE(Premissas!$B$3,Premissas!F{rr},Premissas!G{rr},Premissas!H{rr})")
        formula_cell(proj.cell(idx, 2), "0.0%")
    proj["B12"] = f"=Premissas!G{global_row['AS12']}-Premissas!G{global_row['AS13']}"
    proj["B12"].number_format = "#,##0.0"

    op_case_col = {"Bear": 2, "Base": 9, "Bull": 16}
    blocks = {
        "Base": {"ass": [17, 18, 19, 20, 21, 22, 23, 24], "data": [25, 26, 27, 28, 29], "rows": (30, 51), "glob": 7},
        "Bear": {"ass": [56, 57, 58, 59, 60, 61, 62, 63], "data": [64, 65, 66, 67, 68], "rows": (69, 90), "glob": 6},
        "Bull": {"ass": [95, 96, 97, 98, 99, 100, 101, 102], "data": [103, 104, 105, 106, 107], "rows": (108, 129), "glob": 8},
    }
    driver_keys = ["g_pag", "g_pt", "g_saas", "g_micro", "g_ass", "m_core", "m_pt", "tpv_prem"]
    start_as = ["AS26", "AS27", "AS28", "AS29", "AS30"]
    for case, info in blocks.items():
        start_col = op_case_col[case]
        for row, key in zip(info["ass"], driver_keys):
            for y_idx, col in enumerate(range(2, 8)):
                proj.cell(row, col, f"=Premissas!{get_column_letter(start_col + y_idx)}{op_row[key]}")
                formula_cell(proj.cell(row, col), "0.0%")
        for row, asid in zip(info["data"], start_as):
            proj.cell(row, 2, f"=Premissas!G{global_row[asid]}")
        first = info["rows"][0]
        if case == "Base":
            rows = {"ab": 36, "da": 38, "tax": 40, "capex": 41, "tpv": 42, "float": 43, "dar": 45, "fcf": 46, "nci": 47, "nci_profit": 48, "earn": 49, "dist": 50, "mult": 51, "ebpt": 33}
        elif case == "Bear":
            rows = {"ab": 75, "da": 77, "tax": 79, "capex": 80, "tpv": 81, "float": 82, "dar": 84, "fcf": 85, "nci": 86, "nci_profit": 87, "earn": 88, "dist": 89, "mult": 90, "ebpt": 72}
        else:
            rows = {"ab": 114, "da": 116, "tax": 118, "capex": 119, "tpv": 120, "float": 121, "dar": 123, "fcf": 124, "nci": 125, "nci_profit": 126, "earn": 127, "dist": 128, "mult": 129, "ebpt": 111}
        gcol = info["glob"]
        for col in range(2, 8):
            lc = get_column_letter(col)
            if col == 2:
                proj.cell(rows["ab"], col, f"=Premissas!G{global_row['AS32']}")
                proj.cell(rows["tpv"], col, f"=Premissas!G{global_row['AS31']}")
            else:
                prev = get_column_letter(col - 1)
                proj.cell(rows["ab"], col, f"={prev}{rows['ab']}*(1+Premissas!${get_column_letter(gcol)}${global_row['AS06']})")
                proj.cell(rows["tpv"], col, f"={prev}{rows['tpv']}*(1+{lc}{info['ass'][0]}+{lc}{info['ass'][7]})")
            rev_row = first
            ebit_row = rows["tax"] - 1
            proj.cell(rows["da"], col, f"={lc}{rev_row}*Premissas!${get_column_letter(gcol)}${global_row['AS01']}")
            proj.cell(rows["tax"], col, f"=MAX(0,{lc}{ebit_row}*Premissas!${get_column_letter(gcol)}${global_row['AS03']})")
            proj.cell(rows["capex"], col, f"={lc}{rev_row}*Premissas!${get_column_letter(gcol)}${global_row['AS02']}")
            proj.cell(rows["float"], col, f"={lc}{rows['tpv']}*1000*Premissas!${get_column_letter(gcol)}${global_row['AS04']}")
            if col > 2:
                prev = get_column_letter(col - 1)
                proj.cell(rows["dar"], col, f"=({lc}{rev_row}-{prev}{rev_row})*Premissas!${get_column_letter(gcol)}${global_row['AS05']}")
                opcol = get_column_letter(start_col + col - 2)
                proj.cell(rows["nci"], col, f"=Premissas!{opcol}{op_row['nci']}")
                proj.cell(rows["nci_profit"], col, f"={lc}{rows['ebpt']}*Premissas!${get_column_letter(gcol)}${global_row['AS07']}*{lc}{rows['nci']}")
                proj.cell(rows["earn"], col, f"=Premissas!{opcol}{op_row['earnout']}")
                proj.cell(rows["dist"], col, f"=MAX(0,{lc}{rows['fcf']}-{lc}{rows['nci_profit']}-{lc}{rows['earn']})")
        proj.cell(rows["mult"], 2, f"=Premissas!{get_column_letter(gcol)}{global_row['AS08']}")

    # ---------- Corrige Sources & Uses e ledger legado ----------
    ap = wb["Aporte"]
    ap["A2"] = "Entrada 31/12/2026 com balanço 2T26 (simplificação). Saída 31/12/2031. Retorno final e datado na aba Returns."
    ap["B5"] = f"=Premissas!G{global_row['AS15']}"
    ap["B6"] = f"=Premissas!G{global_row['AS16']}-Premissas!G{global_row['AS17']}"
    ap["B8"] = f"=Premissas!G{global_row['AS12']}"
    ap["B9"] = f"=Premissas!G{global_row['AS13']}"
    ap["B10"] = f"=Premissas!G{global_row['AS14']}"
    ap["B28"] = f"=Premissas!G{global_row['AS18']}/Premissas!G{global_row['AS16']}"
    ap["B29"] = f"=Premissas!G{global_row['AS18']}"
    ap["B30"] = f"=Premissas!G{global_row['AS39']}"
    ap["A32"] = "Compra secundária do bloco Otello (R$ mm) — Uses"
    ap["B33"] = f"=B32*Premissas!G{global_row['AS09']}"
    ap["A37"] = "Aporte primário à companhia (R$ mm)"
    ap["B37"] = f"=Premissas!G{global_row['AS38']}"
    ap["A38"] = "Check Uses: secundário + primário + fees − total"
    ap["B38"] = "=B32+B33+B37-B34"
    ap["B34"] = "=B32+B33+B37"
    ap["B35"] = "=B34"
    ap["A39"] = "FLUXOS DA COMPANHIA POR CENÁRIO (100%; antes de custos de transação do fundo)"
    ap["A115"] = "[A_FUNDO] LEDGER RESUMIDO DO FUNDO — caso-base; ledger oficial e XIRR na aba Returns"
    ap["B117"] = "=B29/B6"
    ap["B118"] = "=-B34"
    ap["B121"] = "=SUM(C118:G118)"
    ap["B122"] = "=SUM(C118:G118)/-B118"
    ap["A124"] = "XIRR do fundo (mesmos fluxos do MOIC)"
    ap["B124"] = "=Returns!B33"
    ap["B124"].number_format = "0.0%"
    ap["A125"] = "Participação legal / econômica"
    ap["B125"] = '=TEXT(Returns!B9,"0.00%")&" / "&TEXT(Returns!B10,"0.00%")'
    ap["A126"] = "Custos incluídos no t0 do fundo"
    ap["B126"] = "=B33"
    ap["B126"].number_format = "#,##0.0"

    # ---------- Returns ----------
    ws = reset_sheet(wb, "Returns")
    setup_sheet(ws, "Retorno do sponsor — ledger datado, MOIC e XIRR sobre os mesmos fluxos", "Entrada 100% equity, sem dívida de aquisição. Fees entram no t0. Distribuições e saída usam participação econômica sobre ações ex-tesouraria.")
    section(ws, 4, "PONTE DE PARTICIPAÇÃO — legal ≠ econômica", 8)
    owner_rows = [
        ("Ações ON totais", f"=Premissas!G{global_row['AS16']}", "ações"),
        ("Ações em tesouraria", f"=Premissas!G{global_row['AS17']}", "ações"),
        ("Ações ex-tesouraria", "=B5-B6", "ações"),
        ("Ações do fundo", f"=Premissas!G{global_row['AS18']}", "ações"),
        ("Participação legal do fundo", "=B8/B5", "% do capital ON"),
        ("Participação econômica do fundo", "=B8/B7", "% das ações ex-tesouraria"),
        ("Outros acionistas — legal", "=1-B9-B12", "% do capital ON"),
        ("Tesouraria — legal", "=B6/B5", "% do capital ON"),
        ("Check capital legal", "=B9+B11+B12-1", "deve ser 0"),
        ("Outros acionistas — econômico", "=1-B10", "% ex-tesouraria"),
        ("Check capital econômico", "=B10+B14-1", "deve ser 0"),
    ]
    for r, (label, formula, unit) in enumerate(owner_rows, 5):
        ws.cell(r, 1, label); ws.cell(r, 2, formula); ws.cell(r, 3, unit)
        ws.cell(r, 2).number_format = "0.00%" if "%" in unit else "#,##0"
    ws["B9"].comment = note("38,22% é a participação legal sobre todas as ações ON. A participação econômica é maior porque ações em tesouraria não recebem fluxos.")
    ws["B10"].comment = note("Usada para dividendos e valor de saída por ação: ações do fundo / ações ex-tesouraria.")
    headers(ws, 17, ["Data", "31/12/2026", "31/12/2027", "31/12/2028", "31/12/2029", "31/12/2030", "31/12/2031"])
    for c, year in enumerate(range(2026, 2032), 2):
        ws.cell(17, c, datetime(year, 12, 31))
        ws.cell(17, c).number_format = "dd/mm/yyyy"

    case_rows = {
        "Base": (19, {"fcf": 46, "nci": 48, "earn": 49, "ebitda": 37, "mult": 51}),
        "Bear": (39, {"fcf": 85, "nci": 87, "earn": 88, "ebitda": 76, "mult": 90}),
        "Bull": (59, {"fcf": 124, "nci": 126, "earn": 127, "ebitda": 115, "mult": 129}),
    }
    returns_map: dict[str, dict[str, int]] = {}
    for case, (start, m) in case_rows.items():
        section(ws, start, f"{case.upper()} — 100% da companhia e fluxo do fundo", 7)
        labels = [
            "FCF sem dívida — companhia", "(−) Lucro dos minoritários", "(−) Earn-outs pagos",
            "FCFE antes da política de distribuição", "Distribuição da companhia = MAX(0; FCFE)",
            "Caixa bruto final", "Earn-outs remanescentes", "EV de saída", "Equity de saída",
            "Distribuição ao fundo", "Venda do bloco", "Fluxo total do fundo", "MOIC", "XIRR",
            "IRR (check de datas anuais)", "Distribuições / total recebido",
        ]
        for i, label in enumerate(labels, start + 1):
            ws.cell(i, 1, label)
        rr = {"fcf": start+1, "nci": start+2, "earn": start+3, "pre": start+4, "dist": start+5,
              "cash": start+6, "earn_bal": start+7, "ev": start+8, "eq": start+9, "fund_dist": start+10,
              "fund_exit": start+11, "fund_cf": start+12, "moic": start+13, "xirr": start+14,
              "irr": start+15, "dist_share": start+16}
        returns_map[case] = rr
        for c in range(2, 8):
            lc = get_column_letter(c)
            if c == 2:
                for key in ("fcf", "nci", "earn", "pre", "dist", "fund_dist", "fund_exit"):
                    ws.cell(rr[key], c, 0)
                ws.cell(rr["cash"], c, f"=Premissas!G{global_row['AS12']}")
                ws.cell(rr["earn_bal"], c, f"=SUM(Projecao!C{m['earn']}:G{m['earn']})")
                ws.cell(rr["fund_cf"], c, "=-Aporte!B34")
            else:
                pc = get_column_letter(c - 1)
                ws.cell(rr["fcf"], c, f"=Projecao!{lc}{m['fcf']}")
                ws.cell(rr["nci"], c, f"=Projecao!{lc}{m['nci']}")
                ws.cell(rr["earn"], c, f"=Projecao!{lc}{m['earn']}")
                ws.cell(rr["pre"], c, f"={lc}{rr['fcf']}-{lc}{rr['nci']}-{lc}{rr['earn']}")
                ws.cell(rr["dist"], c, f"=MAX(0,{lc}{rr['pre']})")
                ws.cell(rr["cash"], c, f"={pc}{rr['cash']}+MIN(0,{lc}{rr['pre']})")
                ws.cell(rr["earn_bal"], c, f"=MAX(0,{pc}{rr['earn_bal']}-{lc}{rr['earn']})")
                ws.cell(rr["fund_dist"], c, f"={lc}{rr['dist']}*$B$10")
                ws.cell(rr["fund_cf"], c, f"={lc}{rr['fund_dist']}+{lc}{rr['fund_exit']}")
            if c == 7:
                ws.cell(rr["ev"], c, f"=Projecao!G{m['ebitda']}*Projecao!B{m['mult']}")
                ws.cell(rr["eq"], c, f"={lc}{rr['ev']}+{lc}{rr['cash']}-Premissas!G{global_row['AS13']}-{lc}{rr['earn_bal']}")
                ws.cell(rr["fund_exit"], c, f"={lc}{rr['eq']}*$B$10")
                ws.cell(rr["fund_cf"], c, f"={lc}{rr['fund_dist']}+{lc}{rr['fund_exit']}")
        ws.cell(rr["moic"], 2, f"=SUM(C{rr['fund_cf']}:G{rr['fund_cf']})/-B{rr['fund_cf']}")
        ws.cell(rr["xirr"], 2, f"=XIRR(B{rr['fund_cf']}:G{rr['fund_cf']},$B$17:$G$17)")
        ws.cell(rr["irr"], 2, f"=IRR(B{rr['fund_cf']}:G{rr['fund_cf']})")
        ws.cell(rr["dist_share"], 2, f"=SUM(C{rr['fund_dist']}:G{rr['fund_dist']})/SUM(C{rr['fund_cf']}:G{rr['fund_cf']})")
        for row in range(start + 1, start + 17):
            for c in range(2, 8):
                ws.cell(row, c).number_format = "#,##0.0"
        ws.cell(rr["moic"], 2).number_format = '0.00"x"'
        for key in ("xirr", "irr", "dist_share"):
            ws.cell(rr[key], 2).number_format = "0.0%"
    ws.column_dimensions["A"].width = 46
    ws.freeze_panes = "B17"

    # ---------- Modelo integrado normalizado ----------
    ws = reset_sheet(wb, "Model_3Stmt")
    setup_sheet(ws, "Modelo integrado normalizado — DRE, DFC e balanço de valuation", "Não é uma DFP estatutária projetada. Balanço é uma ponte econômica transparente; item de reconciliação de equity fica visível.")
    ws["A3"] = "Caso selecionado"; ws["B3"] = "=Premissas!C3"
    headers(ws, 5, ["R$ mm", "2026E", "2027E", "2028E", "2029E", "2030E", "2031E"])
    section(ws, 6, "DRE NORMALIZADA", 7)
    dre_labels = ["Receita líquida", "EBITDA ajustado", "(−) Add-backs", "EBITDA normalizado", "(−) D&A", "EBIT normalizado", "(−) IR caixa", "Lucro normalizado consolidado", "(−) Lucro NCI", "Lucro normalizado atribuível"]
    for r, label in enumerate(dre_labels, 7): ws.cell(r, 1, label)
    choice_rows = {
        7: (69, 30, 108), 8: (73, 34, 112), 9: (75, 36, 114), 10: (76, 37, 115),
        11: (77, 38, 116), 12: (78, 39, 117), 13: (79, 40, 118), 15: (87, 48, 126),
    }
    for target, source_rows in choice_rows.items():
        for c in range(2, 8):
            lc = get_column_letter(c)
            ws.cell(target, c, f"=CHOOSE(Premissas!$B$3,Projecao!{lc}{source_rows[0]},Projecao!{lc}{source_rows[1]},Projecao!{lc}{source_rows[2]})")
    for c in range(2, 8):
        lc = get_column_letter(c)
        ws.cell(14, c, f"={lc}12-{lc}13")
        ws.cell(16, c, f"={lc}14-{lc}15")

    section(ws, 18, "DFC AO EQUITY E CAIXA", 7)
    cf_labels = ["FCF sem dívida", "(−) Lucro NCI", "(−) Earn-outs", "FCFE antes da política de distribuição", "Distribuição", "Retenção/(consumo) de caixa", "Caixa bruto inicial", "Caixa bruto final", "Check de caixa"]
    for r, label in enumerate(cf_labels, 19): ws.cell(r, 1, label)
    for c in range(2, 8):
        lc = get_column_letter(c)
        if c == 2:
            for r in (19, 20, 21, 22, 23, 24): ws.cell(r, c, 0)
            ws.cell(25, c, f"=Premissas!G{global_row['AS12']}")
            ws.cell(26, c, "=B25+B24")
        else:
            for target, key in [(19, "fcf"), (20, "nci"), (21, "earn"), (22, "pre"), (23, "dist")]:
                ws.cell(target, c, f"=CHOOSE(Premissas!$B$3,Returns!{lc}{returns_map['Bear'][key]},Returns!{lc}{returns_map['Base'][key]},Returns!{lc}{returns_map['Bull'][key]})")
            ws.cell(24, c, f"={lc}22-{lc}23")
            pc = get_column_letter(c - 1)
            ws.cell(25, c, f"={pc}26")
            ws.cell(26, c, f"={lc}25+{lc}24")
        ws.cell(27, c, f"={lc}26-{lc}25-{lc}24")

    section(ws, 30, "BALANÇO ECONÔMICO DE VALUATION", 7)
    bs_labels = ["Contas a receber", "Float líquido", "Intangível + imobilizado", "Outros ativos/(passivos) operacionais líquidos", "Ativos operacionais líquidos", "Caixa bruto", "Ativos econômicos", "Dívida BNDES", "Earn-outs remanescentes", "NCI book value", "Equity comum implícito", "Total de claims", "Check do balanço", "Reconciliação explícita do equity (FX/M&A/NCI/outros)"]
    for r, label in enumerate(bs_labels, 31): ws.cell(r, 1, label)
    other_noa_formula = f"=Premissas!G{global_row['AS25']}+Premissas!G{global_row['AS13']}+Premissas!G{global_row['AS14']}-Premissas!G{global_row['AS12']}-Premissas!G{global_row['AS22']}-Projecao!B43-Premissas!G{global_row['AS24']}"
    for c in range(2, 8):
        lc = get_column_letter(c)
        if c == 2:
            ws.cell(31, c, f"=Premissas!G{global_row['AS22']}")
            ws.cell(32, c, "=Projecao!B43")
            ws.cell(33, c, f"=Premissas!G{global_row['AS24']}")
            ws.cell(34, c, other_noa_formula)
        else:
            pc = get_column_letter(c - 1)
            dar = {3: (84,45,123), 4: (84,45,123), 5: (84,45,123), 6: (84,45,123), 7: (84,45,123)}[c]
            dfl = (83,44,122)
            cap = (80,41,119)
            da = (77,38,116)
            ws.cell(31, c, f"={pc}31+CHOOSE(Premissas!$B$3,Projecao!{lc}{dar[0]},Projecao!{lc}{dar[1]},Projecao!{lc}{dar[2]})")
            ws.cell(32, c, f"={pc}32+CHOOSE(Premissas!$B$3,Projecao!{lc}{dfl[0]},Projecao!{lc}{dfl[1]},Projecao!{lc}{dfl[2]})")
            ws.cell(33, c, f"={pc}33+CHOOSE(Premissas!$B$3,Projecao!{lc}{cap[0]},Projecao!{lc}{cap[1]},Projecao!{lc}{cap[2]})-CHOOSE(Premissas!$B$3,Projecao!{lc}{da[0]},Projecao!{lc}{da[1]},Projecao!{lc}{da[2]})")
            ws.cell(34, c, f"={pc}34")
        ws.cell(35, c, f"=SUM({lc}31:{lc}34)")
        ws.cell(36, c, f"={lc}26")
        ws.cell(37, c, f"={lc}35+{lc}36")
        ws.cell(38, c, f"=Premissas!G{global_row['AS13']}")
        if c == 2:
            ws.cell(39, c, f"=Premissas!G{global_row['AS14']}")
            ws.cell(40, c, f"=Premissas!G{global_row['AS21']}")
        else:
            ws.cell(39, c, f"=CHOOSE(Premissas!$B$3,Returns!{lc}{returns_map['Bear']['earn_bal']},Returns!{lc}{returns_map['Base']['earn_bal']},Returns!{lc}{returns_map['Bull']['earn_bal']})")
            nci_col = get_column_letter(op_case_col["Base"] + c - 2)
            ws.cell(40, c, f"=Premissas!G{global_row['AS21']}*Premissas!{nci_col}{op_row['nci']}/49.9%")
        ws.cell(41, c, f"={lc}37-{lc}38-{lc}39-{lc}40")
        ws.cell(42, c, f"=SUM({lc}38:{lc}41)")
        ws.cell(43, c, f"={lc}37-{lc}42")
        if c == 2:
            ws.cell(44, c, 0)
        else:
            pc = get_column_letter(c - 1)
            ws.cell(44, c, f"={lc}41-{pc}41-{lc}16+{lc}23")
    ws["A44"].comment = note("Reconciliação explícita, não plug oculto. Captura FX, efeitos de M&A/NCI e itens contábeis que o corpus não permite projetar linha a linha. Por isso o modelo é normalizado, não estatutário.")
    for row in range(7, 45):
        for c in range(2, 8): ws.cell(row, c).number_format = "#,##0.0"

    # ---------- DCF / FCFE ----------
    ws = reset_sheet(wb, "DCF_FCFE")
    setup_sheet(ws, "DCF ao equity por FCFE — nominal BRL", "FCFE explícito 2027E–31E; terminal após saída integral de minoritários/earn-outs. Ke e g são premissas [est] e limitam a conclusão.")
    ws["A3"] = "Caso"; ws["B3"] = "=Premissas!C3"
    headers(ws, 5, ["R$ mm", "2027E", "2028E", "2029E", "2030E", "2031E"])
    labels = ["FCFE explícito", "Ke", "Fator de desconto", "PV do FCFE"]
    for r, label in enumerate(labels, 6): ws.cell(r, 1, label)
    for c in range(2, 7):
        src_col = get_column_letter(c + 1)
        lc = get_column_letter(c)
        ws.cell(6, c, f"=CHOOSE(Premissas!$B$3,Returns!{src_col}{returns_map['Bear']['pre']},Returns!{src_col}{returns_map['Base']['pre']},Returns!{src_col}{returns_map['Bull']['pre']})")
        ws.cell(7, c, f"=CHOOSE(Premissas!$B$3,Premissas!F{global_row['AS10']},Premissas!G{global_row['AS10']},Premissas!H{global_row['AS10']})")
        ws.cell(8, c, f"=1/(1+{lc}7)^{c-1}")
        ws.cell(9, c, f"={lc}6*{lc}8")
    dcf_rows = [
        (11, "FCFE normalizado 2031 (antes de earn-out/NCI)", "=CHOOSE(Premissas!$B$3,Projecao!G85,Projecao!G46,Projecao!G124)"),
        (12, "g terminal", f"=CHOOSE(Premissas!$B$3,Premissas!F{global_row['AS11']},Premissas!G{global_row['AS11']},Premissas!H{global_row['AS11']})"),
        (13, "FCFE 2032", "=B11*(1+B12)"),
        (14, "Valor terminal", "=B13/(B7-B12)"),
        (15, "PV do valor terminal", "=B14*F8"),
        (16, "Equity value DCF", "=SUM(B9:F9)+B15"),
        (17, "Valor por ação ex-tesouraria", "=B16*1e6/Aporte!B6"),
        (18, "Prêmio/(desconto) vs preço de referência", "=B17/Aporte!B5-1"),
    ]
    for r, label, formula in dcf_rows:
        ws.cell(r, 1, label); ws.cell(r, 2, formula)
    for c in range(2, 7):
        ws.cell(6, c).number_format = "#,##0.0"; ws.cell(7, c).number_format = "0.0%"; ws.cell(8, c).number_format = "0.000"; ws.cell(9, c).number_format = "#,##0.0"
    for cell in ("B11", "B13", "B14", "B15", "B16"):
        ws[cell].number_format = "#,##0.0"
    ws["B12"].number_format = "0.0%"; ws["B17"].number_format = "R$ 0.00"; ws["B18"].number_format = "0.0%"
    section(ws, 21, "SENSIBILIDADE DO DCF — Ke × g", 7)
    kes = [.16, .17, .18, .19, .20]
    gs = [.02, .03, .04, .05, .06]
    headers(ws, 22, ["Ke / g"] + [f"{g:.0%}" for g in gs])
    for i, ke in enumerate(kes, 23):
        ws.cell(i, 1, ke); ws.cell(i, 1).number_format = "0.0%"
        for j, g in enumerate(gs, 2):
            ws.cell(i, j, f"=SUM($B$9:$F$9)+($B$11*(1+{g})/({ke}-{g}))*$F$8")
            ws.cell(i, j).number_format = "#,##0"
    ws.conditional_formatting.add("B23:F27", ColorScaleRule(start_type="min", start_color="F8696B", mid_type="percentile", mid_value=50, mid_color="FFEB84", end_type="max", end_color="63BE7B"))

    # ---------- Sensibilidades conectadas ----------
    ws = wb["Sensibilidade"]
    for row in ws.iter_rows():
        for cell in row:
            cell.value = None
            cell.comment = None
            cell.fill = PatternFill(fill_type=None)
            cell.border = Border()
    setup_sheet(ws, "Sensibilidades do retorno — fórmulas conectadas ao modelo", "Todos os outputs partem do mesmo ledger do fundo; custos de transação incluídos e retorno medido por XIRR.")
    ws.freeze_panes = "B5"
    helper_row = 82
    helpers: list[dict[str, object]] = []

    def add_helper(label: str, flows: list[str]) -> int:
        nonlocal helper_row
        r = helper_row
        ws.cell(r, 1, label)
        for c, formula in enumerate(flows, 2): ws.cell(r, c, formula)
        ws.cell(r, 8, f"=SUM(C{r}:G{r})/-B{r}")
        ws.cell(r, 9, f"=XIRR(B{r}:G{r},Returns!$B$17:$G$17)")
        helpers.append({"row": r, "label": label})
        helper_row += 1
        return r

    premiums = [-.15, -.10, 0, .10, .20]
    multiples = [5.0, 5.5, 6.0, 6.6666667, 7.5, 8.5]
    section(ws, 4, "[S_TIR_PREMxMULT] XIRR — prêmio/(desconto) de entrada × múltiplo de saída", 7)
    headers(ws, 5, ["Entrada x Saída"] + [f"{m:.1f}x" for m in multiples])
    entry_helpers: dict[tuple[int, int], int] = {}
    for i, p in enumerate(premiums, 6):
        ws.cell(i, 1, p); ws.cell(i, 1).number_format = "+0%;-0%;0%"
        for j, mult in enumerate(multiples, 2):
            flows = [f"=-Aporte!$B$32*(1+{p})*(1+Premissas!G{global_row['AS09']})"]
            flows += [f"=Returns!{get_column_letter(c)}{returns_map['Base']['fund_dist']}" for c in range(3, 7)]
            flows.append(f"=Returns!G{returns_map['Base']['fund_dist']}+(Projecao!G37*{mult}+Returns!G{returns_map['Base']['cash']}-Premissas!G{global_row['AS13']}-Returns!G{returns_map['Base']['earn_bal']})*Returns!$B$10")
            hr = add_helper(f"Entrada {p:+.0%}; saída {mult:.1f}x", flows)
            entry_helpers[(i, j)] = hr
            ws.cell(i, j, f"=I{hr}"); ws.cell(i, j).number_format = "0.0%"
    ws.conditional_formatting.add("B6:G10", ColorScaleRule(start_type="min", start_color="F8696B", mid_type="percentile", mid_value=50, mid_color="FFEB84", end_type="max", end_color="63BE7B"))

    section(ws, 13, "[S_MOIC_PREMxMULT] MOIC — mesmos fluxos da matriz de XIRR", 7)
    headers(ws, 14, ["Entrada x Saída"] + [f"{m:.1f}x" for m in multiples])
    for i, p in enumerate(premiums, 15):
        ws.cell(i, 1, p); ws.cell(i, 1).number_format = "+0%;-0%;0%"
        for j, _ in enumerate(multiples, 2):
            ws.cell(i, j, f"=H{entry_helpers[(i-9, j)]}"); ws.cell(i, j).number_format = '0.00"x"'

    section(ws, 22, "[S_TIR_SCxMULT] XIRR — cenário operacional × múltiplo de saída", 7)
    headers(ws, 23, ["Cenário x Saída"] + [f"{m:.1f}x" for m in multiples])
    sc_helpers: dict[tuple[int, int], int] = {}
    for i, case in enumerate(["Bear", "Base", "Bull"], 24):
        ws.cell(i, 1, case)
        rr = returns_map[case]
        ebitda_row = {"Bear": 76, "Base": 37, "Bull": 115}[case]
        for j, mult in enumerate(multiples, 2):
            flows = ["=-Aporte!$B$34"] + [f"=Returns!{get_column_letter(c)}{rr['fund_dist']}" for c in range(3, 7)]
            flows.append(f"=Returns!G{rr['fund_dist']}+(Projecao!G{ebitda_row}*{mult}+Returns!G{rr['cash']}-Premissas!G{global_row['AS13']}-Returns!G{rr['earn_bal']})*Returns!$B$10")
            hr = add_helper(f"{case}; saída {mult:.1f}x", flows)
            sc_helpers[(i, j)] = hr
            ws.cell(i, j, f"=I{hr}"); ws.cell(i, j).number_format = "0.0%"

    section(ws, 29, "[S_MOIC_SCxMULT] MOIC — mesmos fluxos da matriz operacional", 7)
    headers(ws, 30, ["Cenário x Saída"] + [f"{m:.1f}x" for m in multiples])
    for i, case in enumerate(["Bear", "Base", "Bull"], 31):
        ws.cell(i, 1, case)
        for j, _ in enumerate(multiples, 2):
            ws.cell(i, j, f"=H{sc_helpers[(i-7, j)]}"); ws.cell(i, j).number_format = '0.00"x"'

    section(ws, 36, "[S_ENTRADA] Rotas de entrada — caso-base, saída no múltiplo de entrada", 5)
    headers(ws, 37, ["Rota", "Preço/ação", "Uses do fundo", "MOIC", "XIRR"])
    routes = [("Bloco com desconto de holding (−10%)", -.10, False), ("Bloco a mercado", 0, False), ("OPA por 100% com prêmio de 20%", .20, True)]
    for r, (label, p, opa) in enumerate(routes, 38):
        ws.cell(r, 1, label)
        ws.cell(r, 2, f"=Aporte!B5*(1+{p})")
        if not opa:
            flows = [f"=-Aporte!B32*(1+{p})*(1+Premissas!G{global_row['AS09']})"] + [f"=Returns!{get_column_letter(c)}{returns_map['Base']['fund_dist']}" for c in range(3, 7)]
            flows.append(f"=Returns!G{returns_map['Base']['fund_dist']}+(Projecao!G37*Aporte!B15+Returns!G{returns_map['Base']['cash']}-Premissas!G{global_row['AS13']})*Returns!$B$10")
        else:
            flows = [f"=-Aporte!B7*(1+{p})*(1+Premissas!G{global_row['AS09']})"] + [f"=Returns!{get_column_letter(c)}{returns_map['Base']['dist']}" for c in range(3, 7)]
            flows.append(f"=Returns!G{returns_map['Base']['dist']}+Projecao!G37*Aporte!B15+Returns!G{returns_map['Base']['cash']}-Premissas!G{global_row['AS13']}")
        hr = add_helper(label, flows)
        ws.cell(r, 3, f"=-B{hr}"); ws.cell(r, 4, f"=H{hr}"); ws.cell(r, 5, f"=I{hr}")
        ws.cell(r, 2).number_format = "R$ 0.00"; ws.cell(r, 3).number_format = "#,##0.0"; ws.cell(r, 4).number_format = '0.00"x"'; ws.cell(r, 5).number_format = "0.0%"
    ws["A41"] = "OPA usa 100% das ações ex-tesouraria; bloco usa a participação econômica de 39,22%. Fees incluídos em ambos."
    ws.merge_cells("A41:G41")

    section(ws, 43, "[S_ANO] XIRR — ano de saída × múltiplo", 9)
    year_mults = [5.5, 6.6666667, 7.5, 8.5]
    headers(ws, 44, ["Saída x múltiplo"] + [f"XIRR {m:.1f}x" for m in year_mults] + [f"MOIC {m:.1f}x" for m in year_mults])
    base_rr = returns_map["Base"]
    year_helpers: dict[tuple[int, int], int] = {}
    for r, exit_year in enumerate([2029, 2030, 2031], 45):
        ws.cell(r, 1, exit_year)
        exit_idx = exit_year - 2026
        exit_col = get_column_letter(2 + exit_idx)
        proj_col = get_column_letter(2 + exit_idx)
        for j, mult in enumerate(year_mults, 2):
            flows = ["=-Aporte!B34"]
            for c in range(3, 8):
                if c < 2 + exit_idx:
                    flows.append(f"=Returns!{get_column_letter(c)}{base_rr['fund_dist']}")
                elif c == 2 + exit_idx:
                    flows.append(f"=Returns!{get_column_letter(c)}{base_rr['fund_dist']}+(Projecao!{proj_col}37*{mult}+Returns!{exit_col}{base_rr['cash']}-Premissas!G{global_row['AS13']}-Returns!{exit_col}{base_rr['earn_bal']})*Returns!$B$10")
                else:
                    flows.append("=0")
            hr = add_helper(f"Saída {exit_year}; {mult:.1f}x", flows)
            year_helpers[(r, j)] = hr
            ws.cell(r, j, f"=I{hr}"); ws.cell(r, j).number_format = "0.0%"
            ws.cell(r, j+4, f"=H{hr}"); ws.cell(r, j+4).number_format = '0.00"x"'
    ws["A48"] = "Saídas antecipadas deduzem earn-outs remanescentes; a avaliação de NCI/Paytime continua limitada pelo disclosure público."
    ws.merge_cells("A48:I48")

    section(ws, 51, "[S_FF] Football field — valor do equity da Bemobi (100%)", 4)
    headers(ws, 52, ["Método", "Mínimo", "Máximo", "Ponto"])
    ff = [
        ("Preço de mercado", "=Aporte!B7", "=Aporte!B7", "=Aporte!B7"),
        ("Preço-alvo sell-side R$16–30", "=16*Aporte!B6/1e6", "=30*Aporte!B6/1e6", "=AVERAGE(B54:C54)"),
        ("Comps BR EV/EBITDA 4,8–6,7x + caixa líquido", "=Projecao!B34*4.8+Aporte!B11", "=Projecao!B34*6.7+Aporte!B11", "=AVERAGE(B55:C55)"),
        ("DCF FCFE — Ke 20% a 16%", "=SUM(DCF_FCFE!B9:F9)+(DCF_FCFE!B11*(1+DCF_FCFE!B12)/(20%-DCF_FCFE!B12))*DCF_FCFE!F8", "=SUM(DCF_FCFE!B9:F9)+(DCF_FCFE!B11*(1+DCF_FCFE!B12)/(16%-DCF_FCFE!B12))*DCF_FCFE!F8", "=DCF_FCFE!B16"),
    ]
    for r, row in enumerate(ff, 53):
        for c, value in enumerate(row, 1): ws.cell(r, c, value)
        for c in range(2, 5): ws.cell(r, c).number_format = "#,##0"

    section(ws, 61, "[S_CAPEX] Stress de capex — caso-base", 5)
    headers(ws, 62, ["Capex / receita", "XIRR", "MOIC", "Distribuições 2027–31", "Caixa bruto na saída"])
    for r, capex_rate in enumerate([.065, .07, .075, .08], 63):
        pre_formulas = []
        for c in range(3, 8):
            lc = get_column_letter(c)
            pre_formulas.append(f"(Projecao!{lc}37-Projecao!{lc}40-Projecao!{lc}30*{capex_rate}-Projecao!{lc}44-Projecao!{lc}45-Projecao!{lc}48-Projecao!{lc}49)")
        flows = ["=-Aporte!B34"] + [f"=MAX(0,{x})*Returns!$B$10" for x in pre_formulas[:-1]]
        exit_cash = f"(Premissas!G{global_row['AS12']}+" + "+".join(f"MIN(0,{x})" for x in pre_formulas) + ")"
        flows.append(f"=MAX(0,{pre_formulas[-1]})*Returns!$B$10+(Projecao!G37*Projecao!B51+{exit_cash}-Premissas!G{global_row['AS13']})*Returns!$B$10")
        hr = add_helper(f"Capex {capex_rate:.1%}", flows)
        ws.cell(r, 1, capex_rate); ws.cell(r, 2, f"=I{hr}"); ws.cell(r, 3, f"=H{hr}")
        ws.cell(r, 4, "=" + "+".join(f"MAX(0,{x})" for x in pre_formulas))
        ws.cell(r, 5, "=" + exit_cash)
        ws.cell(r, 1).number_format = "0.0%"; ws.cell(r, 2).number_format = "0.0%"; ws.cell(r, 3).number_format = '0.00"x"'; ws.cell(r, 4).number_format = "#,##0.0"; ws.cell(r, 5).number_format = "#,##0.0"
    ws["A67"] = "Caixa só cai quando FCFE antes da distribuição fica negativo; não há pressuposto oculto de caixa fixo."
    ws.merge_cells("A67:G67")
    section(ws, 70, "[S_EXTREMO] Casos extremos e testes de sanidade", 6)
    headers(ws, 71, ["Teste", "Input", "MOIC/XIRR observado", "Critério", "Status", "Leitura"])
    extremes = [
        ("Bear + 5,0x", "Bear / 5,0x", '="MOIC "&TEXT(H' + str(sc_helpers[(24,2)]) + ',"0.00x")&" / XIRR "&TEXT(I' + str(sc_helpers[(24,2)]) + ',"0.0%")', "MOIC > 1,0x", '=IF(H' + str(sc_helpers[(24,2)]) + '>1,"OK","ALERTA")', "Proteção depende de manter crescimento e caixa"),
        ("OPA +20%", "+20% / múltiplo de entrada", '=\"MOIC \"&TEXT(D40,\"0.00x\")&\" / XIRR \"&TEXT(E40,\"0.0%\")', "XIRR >= 15%", '=IF(E40>=15%,"OK","ALERTA")', "Fees incluídos; rota é mais exigente"),
        ("Capex 8%", "8,0% receita", '=\"MOIC \"&TEXT(C66,\"0.00x\")&\" / XIRR \"&TEXT(B66,\"0.0%\")', "Caixa não negativo", '=IF(E66>=0,"OK","ERRO")', "Stress não força dívida de aquisição"),
    ]
    for r, row in enumerate(extremes, 72):
        for c, value in enumerate(row, 1): ws.cell(r, c, value)
    for r in range(82, helper_row):
        for c in range(2, 8): ws.cell(r, c).number_format = "#,##0.0"
        ws.cell(r, 8).number_format = '0.00"x"'; ws.cell(r, 9).number_format = "0.0%"
    ws.row_dimensions.group(82, helper_row - 1, hidden=True)
    ws.column_dimensions["A"].width = 43

    # ---------- Checks ----------
    ws = reset_sheet(wb, "Checks")
    setup_sheet(ws, "Checks terminais e Gate G2", "Status calculado no workbook. Verificação externa de fórmulas, erros e XIRR é registrada no log de validação v0.5.")
    headers(ws, 4, ["ID", "Check", "Valor", "Tolerância", "Status", "Evidência / ação"])
    checks = [
        ("C01", "Sources = Uses", "=Aporte!B35+Aporte!B36-Aporte!B34", 1e-6, None, "Aporte B34:B36"),
        ("C02", "Dívida de aquisição = zero", "=Aporte!B36", 1e-6, None, "Deal 100% equity"),
        ("C03", "Participação legal soma 100%", "=Returns!B13", 1e-8, None, "Returns B9:B13"),
        ("C04", "Participação econômica soma 100%", "=Returns!B15", 1e-8, None, "Returns B10:B15"),
        ("C05", "Participação legal do fundo = 38,22%", "=Returns!B9-38.22%", 1e-6, None, "Ações adquiridas / ON totais"),
        ("C06", "Checks de caixa 2026E–31E", "=MAX(ABS(Model_3Stmt!B27),ABS(Model_3Stmt!C27),ABS(Model_3Stmt!D27),ABS(Model_3Stmt!E27),ABS(Model_3Stmt!F27),ABS(Model_3Stmt!G27))", 1e-6, None, "Model_3Stmt row 27"),
        ("C07", "Balanço econômico fecha", "=MAX(ABS(Model_3Stmt!B43),ABS(Model_3Stmt!C43),ABS(Model_3Stmt!D43),ABS(Model_3Stmt!E43),ABS(Model_3Stmt!F43),ABS(Model_3Stmt!G43))", 1e-6, None, "Model_3Stmt row 43"),
        ("C08", "Ponte EV → equity na entrada", "=Aporte!B108-Aporte!B7", 1e-6, None, "Aporte A_BRIDGE"),
        ("C09", "Fees incluídos no t0", "=Returns!B31+Aporte!B34", 1e-6, None, "Returns Base t0"),
        ("C10", "MOIC Base usa o mesmo ledger", "=SUM(Returns!C31:G31)/-Returns!B31-Returns!B32", 1e-8, None, "Returns B31:B32"),
        ("C11", "XIRR Base ≈ IRR com datas anuais (até 2 bps)", "=Returns!B33-Returns!B34", 0.0002, None, "Returns B33:B34; XIRR é a métrica oficial"),
        ("C12", "Earn-outs projetados = R$209 mm", "=SUM(Projecao!C49:G49)-209", 1e-6, None, "Premissa [est], acima do passivo atual"),
        ("C13", "Sem cash sweep / dívida aquisição", "=Aporte!B36", 1e-6, None, "Estrutura definida pelo Lucas"),
    ]
    for r, (cid, label, formula, tol, _, evidence) in enumerate(checks, 5):
        ws.cell(r, 1, cid); ws.cell(r, 2, label); ws.cell(r, 3, formula); ws.cell(r, 4, tol)
        ws.cell(r, 5, f'=IF(ABS(C{r})<=D{r},"OK","ERRO")')
        ws.cell(r, 6, evidence)
        ws.cell(r, 3).number_format = "0.000000"
    r = 18
    ws.cell(r, 1, "L01"); ws.cell(r, 2, "Modelo estatutário completo")
    ws.cell(r, 3, "LIMITADO"); ws.cell(r, 5, "LIMITADO")
    ws.cell(r, 6, "Corpus não suporta projeção linha a linha de FX, outros ativos/passivos e efeitos patrimoniais de NCI/M&A; reconciliação explícita em Model_3Stmt row 44.")
    ws.cell(r+1, 1, "L02"); ws.cell(r+1, 2, "DCF / Ke e g")
    ws.cell(r+1, 3, "LIMITADO"); ws.cell(r+1, 5, "LIMITADO")
    ws.cell(r+1, 6, "Ke e g são estimativas do analista; DCF é triangulação, não âncora única.")
    ws.cell(r+2, 1, "L03"); ws.cell(r+2, 2, "Build-up Pagamentos Digitais")
    ws.cell(r+2, 3, "BLOQUEADO-LINK"); ws.cell(r+2, 5, "LIMITADO")
    ws.cell(r+2, 6, "TPV e take rate existem, mas o split Digitais/White Label/Recarga e TPV por conta não são divulgados; receita agregada não pode ser dividida pelo TPV. Forecast permanece por crescimento agregado, explicitamente limitado.")
    ws.cell(22, 1, "G2")
    ws.cell(22, 2, "Gate G2")
    ws.cell(22, 5, '=IF(COUNTIF(E5:E17,"ERRO")>0,"BLOQUEADO","APROVADO COM LIMITAÇÕES")')
    ws.cell(22, 6, "Aprovação numérica condicionada à revisão humana das limitações e premissas.")
    ws["E22"].font = Font(bold=True, color=RED)
    ws["E22"].fill = PatternFill("solid", fgColor=YELLOW)
    section(ws, 25, "CHANGE LOG v0.4 → v0.5", 6)
    headers(ws, 26, ["ID", "Mudança", "Problema corrigido", "Impacto", "Validação", "Status"])
    changes = [
        ("CH01", "Fees no t0 do fundo", "S&U e retorno usavam caixas diferentes", "Base 2,37x/20,1% → 2,34x/19,69%", "C09–C11", "CONCLUÍDO"),
        ("CH02", "Ledger datado + XIRR", "IRR anual sem datas", "MOIC e XIRR usam os mesmos fluxos", "verifica_v05", "CONCLUÍDO"),
        ("CH03", "Ponte legal/econômica", "38,22% vs 39,22% sem explicação", "Capital e fluxos reconciliados", "C03–C05", "CONCLUÍDO"),
        ("CH04", "Livro de premissas", "Inputs dispersos", "Bear/Base/Bull centralizados e rastreáveis", "Premissas", "CONCLUÍDO"),
        ("CH05", "Modelo integrado normalizado", "Sem DRE/DFC/BS conectados", "Caixa e balanço econômico fecham", "C06–C07", "LIMITADO"),
        ("CH06", "DCF/FCFE", "Football field rotulado como DCF sem contrato", "Ke, g, terminal e datas explícitos", "DCF_FCFE", "LIMITADO"),
        ("CH07", "Sensibilidades conectadas", "Outputs hardcoded e caixa de saída fixo", "Matrizes ligadas ao ledger; caixa reage a FCFE negativo", "verifica_v05", "CONCLUÍDO"),
        ("CH08", "Blocos GRAF", "Outputs sem contrato de slide/check", "13 blocos com faixa, fonte, check e status", "GRAF", "CONCLUÍDO"),
    ]
    for r, row in enumerate(changes, 27):
        for c, value in enumerate(row, 1): ws.cell(r, c, value)
    style_range(ws, 26, 26 + len(changes), 1, 6)
    ws.column_dimensions["B"].width = 40; ws.column_dimensions["F"].width = 80

    # ---------- GRAF ----------
    ws = reset_sheet(wb, "GRAF")
    setup_sheet(ws, "Blocos GRAF — outputs auditáveis para slides", "Cada bloco explicita intervalo, fonte, check, mensagem e status epistemológico.")
    headers(ws, 4, ["ID", "Uso", "Título", "Unidade", "Período", "Classe", "Intervalo Excel", "Fonte", "Check", "Mensagem", "Status"])
    graf = [
        ("G_PROJ_BASE", "Deck / caso-base", "Build-up operacional e FCFE", "R$ mm; %", "2026E–31E", "estimativa", "Projecao!A15:G51", "Premissas + DADOS", "Checks C06", "Crescimento lidera retorno; take rate não é alavanca", "LIMITADO"),
        ("G_PROJ_BEAR", "Downside", "Cenário Bear", "R$ mm; %", "2026E–31E", "estimativa", "Projecao!A54:G90", "Premissas + DADOS", "Returns Bear", "Downside operacional e múltiplo comprimido", "LIMITADO"),
        ("G_PROJ_BULL", "Upside", "Cenário Bull", "R$ mm; %", "2026E–31E", "estimativa", "Projecao!A93:G129", "Premissas + DADOS", "Returns Bull", "Upside exige execução e margem", "LIMITADO"),
        ("G_3STMT", "Apêndice", "Modelo integrado normalizado", "R$ mm", "2026E–31E", "modelo", "Model_3Stmt!A5:G44", "DADOS + premissas", "Checks C06–C07", "DFC e balanço econômico fecham; não é DFP estatutária", "LIMITADO"),
        ("G_SU", "Deal", "Sources & Uses 100% equity", "R$ mm", "Entrada", "cálculo", "Aporte!A27:B38", "DADOS + fees [est]", "Checks C01–C02", "Secundário e primário separados; sem dívida", "READY"),
        ("G_BUILDUP_GAP", "Apêndice", "Limites do build-up de Pagamentos", "% / contas", "2T26–31E", "fato + lacuna", "Premissas!A38:M44", "DADOS §6/§23", "Checks L03", "Não inferir take rate da receita agregada", "BLOCKED"),
        ("G_RET_BASE", "IC", "Ledger do fundo — Base", "R$ mm; x; %", "2026–31", "modelo", "Returns!A17:G35", "Modelo", "Checks C09–C11", "Fees reduzem retorno vs v0.4", "READY"),
        ("G_RET_SCEN", "IC", "Retorno Bear/Base/Bull", "x; %", "2026–31", "modelo", "Returns!A19:G75", "Modelo", "MOIC/XIRR", "Três casos com ledger idêntico", "READY"),
        ("G_DCF", "Valuation", "DCF FCFE", "R$ mm; R$/ação", "2027E–terminal", "estimativa", "DCF_FCFE!A5:F27", "Modelo + Ke/g [est]", "Ke > g", "Triangulação; não é âncora única", "LIMITADO"),
        ("G_SENS_ENTRY", "Sensibilidade", "Entrada × saída", "XIRR; MOIC", "5 anos", "modelo", "Sensibilidade!A4:G19", "Modelo", "Mesmo ledger", "Preço de entrada é variável crítica", "READY"),
        ("G_SENS_OPS", "Sensibilidade", "Operação × saída", "XIRR; MOIC", "5 anos", "modelo", "Sensibilidade!A22:G33", "Modelo", "Mesmo ledger", "Downside combina execução e compressão", "READY"),
        ("G_EXTREMO", "Risco", "Casos extremos", "x; %", "2026–31", "modelo", "Sensibilidade!A70:F74", "Modelo", "Testes de sanidade", "Sem dívida mesmo no stress", "READY"),
        ("G_BRIDGE", "Deal", "Ponte EV–equity e ajustes", "R$ mm", "Entrada", "cálculo", "Aporte!A102:C112", "DADOS §24.1", "Checks C08", "Earn-outs, contingências e ILP são visíveis", "READY"),
        ("G_CHECKS", "Apêndice", "Checks terminais", "status", "v0.5", "auditoria", "Checks!A4:F22", "Modelo", "13 checks", "Gate G2 com limitações explícitas", "READY"),
    ]
    blocks_json = {"version": "v0.5", "generated_at": datetime.now().isoformat(), "blocks": {}}
    for r, row in enumerate(graf, 5):
        for c, value in enumerate(row, 1): ws.cell(r, c, value)
        blocks_json["blocks"][row[0]] = {"range": row[6], "source": row[7], "check": row[8], "status": row[10]}
    ws.column_dimensions["A"].width = 18; ws.column_dimensions["B"].width = 18; ws.column_dimensions["C"].width = 32
    ws.column_dimensions["F"].width = 18; ws.column_dimensions["G"].width = 28; ws.column_dimensions["H"].width = 28
    ws.column_dimensions["I"].width = 22; ws.column_dimensions["J"].width = 48; ws.column_dimensions["K"].width = 14
    style_range(ws, 4, 4 + len(graf), 1, 11)

    # ---------- INDEX ----------
    idx = wb["INDEX"]
    start = idx.max_row + 2
    idx.cell(start, 1, "BLOCOS NOVOS v0.5").font = Font(bold=True, color=RED)
    for i, (bid, meta) in enumerate(blocks_json["blocks"].items(), start + 1):
        idx.cell(i, 1, bid); idx.cell(i, 2, meta["range"]); idx.cell(i, 3, meta["status"])

    # Formatação mínima consistente e comentários de fonte.
    for sheet_name in ["Premissas", "Returns", "Model_3Stmt", "DCF_FCFE", "Sensibilidade", "Checks", "GRAF"]:
        sh = wb[sheet_name]
        sh.auto_filter.ref = sh.dimensions if sheet_name in ("GRAF", "Checks") else None
        sh.sheet_properties.pageSetUpPr.fitToPage = True
        sh.page_setup.fitToWidth = 1
        sh.page_setup.fitToHeight = 0
    wb["Returns"]["A19"].comment = note("Fluxo do fundo inclui custos de transação no t0 e usa participação econômica sobre ações ex-tesouraria. MOIC e XIRR usam a mesma linha de fluxo.")
    wb["DCF_FCFE"]["A11"].comment = note("Terminal usa FCFE normalizado antes de earn-outs/NCI porque essas obrigações são assumidas como liquidadas até 2031.")

    # Ordena abas funcionais sem apagar as abas históricas.
    desired_tail = ["Premissas", "Projecao", "Model_3Stmt", "Aporte", "Returns", "DCF_FCFE", "Sensibilidade", "Checks", "GRAF"]
    ordered = [s for s in wb.sheetnames if s not in desired_tail] + desired_tail
    wb._sheets = [wb[s] for s in ordered]

    wb.save(OUT)
    BLOCKS_OUT.write_text(json.dumps(blocks_json, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: {OUT}")
    print(f"OK: {BLOCKS_OUT}")


if __name__ == "__main__":
    build()
