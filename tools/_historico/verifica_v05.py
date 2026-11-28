#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Auditoria independente da v0.5 após recálculo pelo Excel."""
from __future__ import annotations

import hashlib
import json
import math
from datetime import datetime
from pathlib import Path

import openpyxl


ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "Modelo_BMOB3" / "_historico"/ "Modelo_BMOB3_v0.5.xlsx"
LOG = ROOT / "Modelo_BMOB3" / "_historico"/ "_verificacao_v05.txt"
RESULTS = ROOT / "Modelo_BMOB3" / "_historico"/ "resultados_v05.json"
ERRORS = {"#NULL!", "#DIV/0!", "#VALUE!", "#REF!", "#NAME?", "#NUM!", "#N/A", "#CALC!", "#SPILL!"}


def xnpv(rate: float, flows: list[float], dates: list[datetime]) -> float:
    d0 = dates[0]
    return sum(cf / (1 + rate) ** ((d - d0).days / 365.0) for cf, d in zip(flows, dates))


def xirr(flows: list[float], dates: list[datetime]) -> float:
    lo, hi = -0.9999, 10.0
    flo, fhi = xnpv(lo, flows, dates), xnpv(hi, flows, dates)
    if flo * fhi > 0:
        raise ValueError("XIRR sem mudança de sinal no intervalo")
    for _ in range(300):
        mid = (lo + hi) / 2
        fm = xnpv(mid, flows, dates)
        if abs(fm) < 1e-12:
            return mid
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2


def main() -> None:
    wf = openpyxl.load_workbook(PATH, data_only=False)
    wv = openpyxl.load_workbook(PATH, data_only=True)
    tests: list[tuple[str, bool, str]] = []

    def check(name: str, ok: bool, detail: str) -> None:
        tests.append((name, bool(ok), detail))

    required = {"Premissas", "Projecao", "Model_3Stmt", "Aporte", "Returns", "DCF_FCFE", "Sensibilidade", "Checks", "GRAF"}
    check("abas obrigatórias", required.issubset(set(wf.sheetnames)), str(sorted(required - set(wf.sheetnames))))

    formula_errors = []
    cached_errors = []
    formulas = 0
    for ws in wf.worksheets:
        vws = wv[ws.title]
        for row in ws.iter_rows():
            for cell in row:
                value = cell.value
                if isinstance(value, str) and value.startswith("="):
                    formulas += 1
                    if "#REF!" in value or "#NAME?" in value:
                        formula_errors.append(f"{ws.title}!{cell.coordinate}={value}")
                cached = vws[cell.coordinate].value
                if isinstance(cached, str) and cached in ERRORS:
                    cached_errors.append(f"{ws.title}!{cell.coordinate}={cached}")
    check("fórmulas sem referência quebrada", not formula_errors, "; ".join(formula_errors[:10]) or f"{formulas} fórmulas")
    check("cache sem erros Excel", not cached_errors, "; ".join(cached_errors[:10]) or "0 erros")
    hidden_sheets = [ws.title for ws in wf.worksheets if ws.sheet_state != "visible"]
    hidden_rows = {ws.title: [r for r, dim in ws.row_dimensions.items() if dim.hidden] for ws in wf.worksheets}
    hidden_rows = {k: v for k, v in hidden_rows.items() if v}
    hidden_cols = {ws.title: [c for c, dim in ws.column_dimensions.items() if dim.hidden] for ws in wf.worksheets}
    hidden_cols = {k: v for k, v in hidden_cols.items() if v}
    check("abas ocultas", not hidden_sheets, str(hidden_sheets) or "nenhuma")
    check("ocultações documentadas", set(hidden_rows) <= {"Sensibilidade"} and not hidden_cols, f"rows={hidden_rows}; cols={hidden_cols}")
    check("links externos", len(wf._external_links) == 0, f"{len(wf._external_links)} links")
    defined_names = list(wf.defined_names.values())
    bad_names = [getattr(n, "name", "?") for n in defined_names if "#REF!" in str(getattr(n, "attr_text", ""))]
    check("named ranges válidos", not bad_names, f"{len(defined_names)} nomes; quebrados={bad_names}")

    status = [wv["Checks"][f"E{r}"].value for r in range(5, 18)]
    check("13 checks terminais", all(x == "OK" for x in status), str(status))
    check("Gate G2", wv["Checks"]["E22"].value == "APROVADO COM LIMITAÇÕES", str(wv["Checks"]["E22"].value))

    # Sources & Uses, ownership e ausência de dívida de aquisição.
    ap = wv["Aporte"]
    check("Sources = Uses", abs((ap["B35"].value or 0) + (ap["B36"].value or 0) - (ap["B34"].value or 0)) < 1e-8, f"uses={ap['B34'].value:.6f}")
    check("sem dívida de aquisição", abs(ap["B36"].value or 0) < 1e-12, f"{ap['B36'].value}")
    ret = wv["Returns"]
    check("participação legal", abs(ret["B9"].value - 0.3822) < 1e-5, f"{ret['B9'].value:.8%}")
    check("participação econômica", abs(ret["B10"].value - 32719588 / 83427657) < 1e-10, f"{ret['B10'].value:.8%}")
    check("capital legal fecha", abs(ret["B13"].value) < 1e-12, f"{ret['B13'].value}")
    check("capital econômico fecha", abs(ret["B15"].value) < 1e-12, f"{ret['B15'].value}")

    # Reconstrução independente de MOIC/XIRR a partir do ledger visível.
    dates = [ret.cell(17, c).value for c in range(2, 8)]
    ledgers = {"Bear": (51, 52, 53), "Base": (31, 32, 33), "Bull": (71, 72, 73)}
    result_cases = {}
    for case, (flow_row, moic_row, xirr_row) in ledgers.items():
        flows = [float(ret.cell(flow_row, c).value) for c in range(2, 8)]
        moic_calc = sum(flows[1:]) / -flows[0]
        xirr_calc = xirr(flows, dates)
        moic_book = float(ret.cell(moic_row, 2).value)
        xirr_book = float(ret.cell(xirr_row, 2).value)
        check(f"MOIC {case}", abs(moic_calc - moic_book) < 1e-10, f"calc={moic_calc:.6f}; xlsx={moic_book:.6f}")
        check(f"XIRR {case}", abs(xirr_calc - xirr_book) < 1e-8, f"calc={xirr_calc:.6%}; xlsx={xirr_book:.6%}")
        result_cases[case] = {"flows": flows, "moic": moic_book, "xirr": xirr_book}

    # Fees precisam estar no mesmo t0 do ledger.
    check("fees no t0 Base", abs(ret["B31"].value + ap["B34"].value) < 1e-8, f"t0={ret['B31'].value:.6f}; uses={ap['B34'].value:.6f}")

    # Checks de caixa/balanço e DCF.
    m3 = wv["Model_3Stmt"]
    cash_checks = [abs(m3.cell(27, c).value or 0) for c in range(2, 8)]
    bs_checks = [abs(m3.cell(43, c).value or 0) for c in range(2, 8)]
    check("cash roll-forward", max(cash_checks) < 1e-8, str(cash_checks))
    check("balanço econômico", max(bs_checks) < 1e-8, str(bs_checks))
    dcf = wv["DCF_FCFE"]
    per_share = dcf["B16"].value * 1_000_000 / ap["B6"].value
    check("DCF por ação", abs(per_share - dcf["B17"].value) < 1e-10, f"R${dcf['B17'].value:.4f}")
    check("Ke > g", wv["DCF_FCFE"]["B7"].value > wv["DCF_FCFE"]["B12"].value, f"Ke={dcf['B7'].value:.1%}; g={dcf['B12'].value:.1%}")

    # Sensibilidades visíveis devem ser fórmula, não valores colados.
    sf = wf["Sensibilidade"]
    formula_ranges = ["B6:G10", "B15:G19", "B24:G26", "B31:G33", "B38:E40", "B45:I47", "B53:D56", "B63:E66"]
    sens_non_formula = []
    for rng in formula_ranges:
        for row in sf[rng]:
            for cell in row:
                if cell.value is not None and not (isinstance(cell.value, str) and cell.value.startswith("=")):
                    sens_non_formula.append(f"{cell.coordinate}={cell.value}")
    check("sensibilidades conectadas", not sens_non_formula, "; ".join(sens_non_formula[:10]) or "todos os outputs são fórmulas")

    # Premissas e blocos GRAF.
    check("premissas centralizadas", wf["Premissas"].max_row >= 52 and wf["Premissas"]["B3"].value == 2, f"linhas={wf['Premissas'].max_row}")
    check("blocos GRAF", wf["GRAF"].max_row >= 17, f"{wf['GRAF'].max_row - 4} blocos")

    passed = sum(ok for _, ok, _ in tests)
    lines = [
        "VERIFICAÇÃO MODELO BMOB3 v0.5",
        f"Arquivo: {PATH}",
        f"SHA-256: {hashlib.sha256(PATH.read_bytes()).hexdigest().upper()}",
        f"Fórmulas: {formulas}",
        f"Placar: {passed}/{len(tests)}",
        "",
    ]
    lines += [f"{'OK' if ok else 'FALHA'} | {name} | {detail}" for name, ok, detail in tests]
    LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
    results = {
        "file": str(PATH),
        "sha256": hashlib.sha256(PATH.read_bytes()).hexdigest().upper(),
        "tests_passed": passed,
        "tests_total": len(tests),
        "gate_g2": wv["Checks"]["E22"].value,
        "fund_uses_mm": ap["B34"].value,
        "legal_stake": ret["B9"].value,
        "economic_stake": ret["B10"].value,
        "returns": result_cases,
        "dcf_equity_mm": dcf["B16"].value,
        "dcf_per_share": dcf["B17"].value,
        "limitations": [
            "Modelo integrado normalizado de valuation, não DFP estatutária projetada.",
            "Ke e g são premissas do analista; DCF é triangulação.",
            "Earn-outs projetados de R$209 mm excedem o passivo reconhecido de R$172,785 mm e incorporam reavaliação/futuros pagamentos.",
        ],
    }
    RESULTS.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n".join(lines))
    if passed != len(tests):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
