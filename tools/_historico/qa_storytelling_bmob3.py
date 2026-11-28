#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""QA do storytelling BMOB3 no formato PEP atual.

Verifica campos do slide, três ou quatro gráficos nos slides de corpo, fontes,
etiquetas de cálculo do analista e referências preenchidas no workbook vivo.
"""
import re
import sys
from pathlib import Path

import openpyxl
from openpyxl.utils import range_boundaries

ROOT = Path(__file__).resolve().parents[1]
MD = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "analise" / "Storytelling_BMOB3.md"
XL = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "Modelo_BMOB3.xlsx"
text = MD.read_text(encoding="utf-8")
wb = openpyxl.load_workbook(XL, read_only=False, data_only=False)

errors = []
stats = {"slides": 0, "appendices": 0, "charts": 0, "references": 0, "references_ok": 0, "model_charts": 0}
slides = list(re.finditer(r"^## Slide (\d+) — (.+)$", text, re.M))
blocks = []
for i, hit in enumerate(slides):
    end = slides[i + 1].start() if i + 1 < len(slides) else text.find("# PART 2", hit.end())
    if end < 0:
        end = len(text)
    blocks.append((int(hit.group(1)), hit.group(2), text[hit.end():end]))

required = [
    "Título do slide", "Subtítulo do slide", "Ato / Tempo", "Mensagem única",
    "Pergunta respondida", "Função", "Mensagem central", "Layout sugerido", "FALA:",
    "Transição:", "Risco de pergunta:", "Notas:", "Takeaway:", "Risco / falsificador:",
    "Fontes do rodapé:",
]
ref_re = re.compile(r"`?'?([A-Za-zÀ-ÿ0-9_ \-]+)'?!([A-Z]+\d+)(?::([A-Z]+\d+))?`?")


XL18 = XL   # modelo final único (20/11/2026)
_wb18 = []


def book_for(line):
    """Usa a v1.8 só quando a própria linha cita Modelo_BMOB3_v1.8.xlsx; o resto segue o workbook padrão."""
    if "Modelo_BMOB3_v1.8.xlsx" in line and XL18.exists():
        if not _wb18:
            _wb18.append(openpyxl.load_workbook(XL18, read_only=False, data_only=False))
        return _wb18[0]
    return wb


def check_ref(sheet, first, last, where, book=None):
    book = book or wb
    sheet = sheet.strip()
    stats["references"] += 1
    if sheet not in book.sheetnames:
        errors.append(f"{where}: worksheet missing: {sheet}")
        return
    try:
        min_col, min_row, max_col, max_row = range_boundaries(f"{first}:{last or first}")
    except ValueError:
        errors.append(f"{where}: invalid range: {sheet}!{first}:{last}")
        return
    ws = book[sheet]
    populated = any(
        ws.cell(row, col).value not in (None, "")
        for row in range(min_row, max_row + 1)
        for col in range(min_col, max_col + 1)
    )
    if not populated:
        errors.append(f"{where}: empty range: {sheet}!{first}:{last or first}")
    else:
        stats["references_ok"] += 1


for number, title, block in blocks:
    stats["slides"] += 1
    exception = "QA-EXCECAO" in block
    if not exception:
        for field in required:
            if field not in block:
                errors.append(f"slide {number}: missing '{field}'")
        charts = list(re.finditer(r"^### Chart \d+\.\d+ — .+$", block, re.M))
        visuals = list(re.finditer(r"^### (?:Chart|Visual) \d+\.\d+ — .+$", block, re.M))
        if not 3 <= len(visuals) <= 4:
            errors.append(f"slide {number}: expected 3–4 visuals (charts, tables or shape visuals), found {len(visuals)}")
        stats["charts"] += len(charts)
        if not re.search(r"\*\*Layout:\*\* variation [a-e]", block):
            errors.append(f"slide {number}: PEP layout variation missing")
        for chart_hit in charts:
            nxt = re.search(r"^### ", block[chart_hit.end():], re.M)
            end = chart_hit.end() + nxt.start() if nxt else -1
            chart_block = block[chart_hit.end(): end if end >= 0 else len(block)]
            for field in ("Título", "Subtítulo", "Dados", "Excel", "Fonte", "Como fica"):
                if f"**{field}:**" not in chart_block:
                    errors.append(f"slide {number}: chart missing '{field}'")
            if "[est]" in chart_block:
                stats["model_charts"] += 1
                if "**Excel:**" not in chart_block:
                    errors.append(f"slide {number}: analyst calculation without Excel range")
    seen = set()
    for line in block.splitlines():
        book = book_for(line)
        for sheet, first, last in ref_re.findall(line):
            key = (sheet, first, last, id(book))
            if key not in seen:
                check_ref(sheet, first, last, f"slide {number}", book)
                seen.add(key)

appendices = re.findall(r"^## Appendix [A-Z] — .+$", text, re.M)
stats["appendices"] = len(appendices)
print(f"QA Storytelling BMOB3 — {MD.name}")
print("  slides: {slides} · appendices: {appendices} · charts: {charts} · model charts: {model_charts}".format(**stats))
print("  Excel references: {references} · valid and populated: {references_ok}".format(**stats))
print(f"  ERRORS: {len(errors)}")
for err in errors:
    print(f"  ERROR  {err}")
sys.exit(1 if errors else 0)
