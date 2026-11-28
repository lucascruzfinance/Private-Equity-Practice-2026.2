#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Cross-check do Etapa 4 contra o modelo final na raiz, Modelo_BMOB3.xlsx (20/11/2026)."""
from pathlib import Path
import re
import sys

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
STORY = ROOT / "Storytelling_BMOB3.md"
MODEL = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "Modelo_BMOB3.xlsx"

story = STORY.read_text(encoding="utf-8")
slides = len(re.findall(r"^## Slide \d+ — ", story, re.M))
appendices = len(re.findall(r"^## Appendix [A-Z] — ", story, re.M))
charts = len(re.findall(r"^### Chart \d+\.\d+ — ", story, re.M))

wb = openpyxl.load_workbook(MODEL, read_only=False, data_only=True)
expected_sheets = ["Cover", "Control Panel", "Scenarios", "Historical", "BMOB Model >>", "Build-Up", "BMOB Standalone Model", "BMOB Valuation Standalone", "Transaction >>", "Deal", "Returns", "Atribuicao_TIR", "Teses_v2", "Checks", "Color Coding"]

hard_fails = []
if slides != 39:
    hard_fails.append(f"storytelling slides={slides}; expected=39")
if appendices != 8:
    hard_fails.append(f"storytelling appendices={appendices}; expected=8")
if charts != 82:
    hard_fails.append(f"storytelling charts={charts}; expected=82")
if wb.sheetnames != expected_sheets:
    hard_fails.append(f"workbook sheets={wb.sheetnames}; expected={expected_sheets}")
if any(name in wb.sheetnames for name in ["GRAF", "Mercado", "Governanca", "H_Anual", "H_Trim", "Balanco", "QoE"]):
    hard_fails.append("evidence-only or sector-database sheet remains in the slim workbook")

# Âncoras de retorno citadas no storytelling (regra do método) e integridade interna da v1.8
anchors = {("Teses_v2", "G30"): 0.2436, ("Teses_v2", "G31"): 3.01, ("Atribuicao_TIR", "D9"): 0.1728,
           ("Atribuicao_TIR", "D10"): 2.43, ("Returns", "F16"): 0.2250, ("Returns", "F15"): 3.10}
for (sh, cell), exp in anchors.items():
    val = wb[sh][cell].value
    if not isinstance(val, (int, float)) or abs(val - exp) > (0.0006 if exp < 1 else 0.006):
        hard_fails.append(f"{sh}!{cell}={val}; storytelling cita {exp}")
chk = wb["Teses_v2"]["C34"].value
if not isinstance(chk, (int, float)) or abs(chk) > 1e-6:
    hard_fails.append(f"Teses_v2!C34 (base = Atribuicao_TIR!G9) = {chk}; deve ser 0")
bad = [wb["Checks"].cell(r, 3).value for r in range(7, 19) if wb["Checks"].cell(r, 5).value != "OK"]
if bad:
    hard_fails.append(f"Checks com status diferente de OK: {bad}")
if wb["Scenarios"]["H20"].value != 1:
    hard_fails.append("Scenarios!H20 (payout) != 100%: Teses_v2 só reconcilia com payout de 100% (red team 20/11/2026)")
errs = sum(1 for ws in wb.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith("#"))
if errs:
    hard_fails.append(f"{errs} célula(s) com erro de fórmula")

print("RED TEAM — modelo final")
print(f"Storytelling: {slides} slides · {appendices} appendices · {charts} charts")
print(f"Workbook: {MODEL.name}")
print(f"Workbook: {len(wb.sheetnames)} abas · âncoras de retorno {len(anchors)} · erros de fórmula {errs}")
print(f"Hard fails: {len(hard_fails)}")
for issue in hard_fails:
    print(f"HARD FAIL | {issue}")
if hard_fails:
    print("STATUS: BLOCKED — storytelling e modelo final não estão sincronizados.")
    sys.exit(1)
print("STATUS: PASS — storytelling, âncoras de retorno e checks do modelo final sincronizados.")
