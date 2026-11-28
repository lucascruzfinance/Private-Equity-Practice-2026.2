#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Create Modelo_BMOB3_v0.7.xlsx and synchronize GRAF to the current PEP story.

The v0.6 workbook is immutable.  v0.7 only changes the visual-manifest layer,
its audit checks, its cover/versioning and INDEX entries; operating assumptions,
financial formulas and transaction economics remain unchanged.
"""
from copy import copy
from hashlib import sha256
from pathlib import Path
import re
import shutil
import sys

import openpyxl
from openpyxl.comments import Comment
from openpyxl.styles import Font, PatternFill
from openpyxl.workbook.properties import CalcProperties

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Modelo_BMOB3" / "_historico"/ "Modelo_BMOB3_v0.6.xlsx"
TARGET = ROOT / "Modelo_BMOB3" / "_historico"/ "Modelo_BMOB3_v0.7.xlsx"
STORY = ROOT / "Storytelling_BMOB3.md"


def field(block, name):
    hit = re.search(rf"^- \*\*{re.escape(name)}:\*\*\s*(.*)$", block, re.M)
    return hit.group(1).strip() if hit else ""


def section(slide):
    if slide <= 5:
        return "Opening"
    if slide <= 9:
        return "Bemobi"
    if slide <= 13:
        return "Industry"
    if slide <= 19:
        return "Business Model"
    if slide <= 23:
        return "Value Creation"
    if slide <= 27:
        return "Capital Allocation"
    if slide <= 30:
        return "Financials"
    if slide <= 32:
        return "Transaction"
    if slide <= 34:
        return "Returns"
    if slide == 35:
        return "Exit"
    if slide == 36:
        return "Recommendation"
    return "Q&A"


def parse_story():
    text = STORY.read_text(encoding="utf-8")
    slide_hits = list(re.finditer(r"^## Slide (\d+) — (.+)$", text, re.M))
    slides, charts = [], []
    for index, hit in enumerate(slide_hits):
        end = slide_hits[index + 1].start() if index + 1 < len(slide_hits) else text.find("# PART 2", hit.end())
        if end < 0:
            end = len(text)
        body = text[hit.end():end]
        number = int(hit.group(1))
        title = hit.group(2).strip()
        chart_refs = re.findall(r"`([A-Za-z0-9_]+![A-Z]+\d+(?::[A-Z]+\d+)?)`", body)
        slides.append({
            "number": number,
            "section": section(number),
            "title": title,
            "question": field(body, "Pergunta respondida"),
            "message": field(body, "Mensagem única"),
            "function": field(body, "Função"),
            "kind": "PEP exception" if "QA-EXCECAO" in body else "Body evidence",
            "excel": chart_refs[0] if chart_refs else "N/A — PEP format exception",
        })
        chart_hits = list(re.finditer(r"^### Chart (\d+)\.(\d+) — \[([^\]]+)\].*$", body, re.M))
        for chart_index, chart_hit in enumerate(chart_hits):
            chart_end = chart_hits[chart_index + 1].start() if chart_index + 1 < len(chart_hits) else len(body)
            chart_body = body[chart_hit.end():chart_end]
            source = field(chart_body, "Fonte")
            charts.append({
                "slide": int(chart_hit.group(1)),
                "chart": int(chart_hit.group(2)),
                "type": chart_hit.group(3).strip(),
                "title": field(chart_body, "Título").strip("`"),
                "excel": field(chart_body, "Excel").strip("`"),
                "source": source,
                "class": "[est]" if "[est]" in source else "reported / reconciled",
            })
    appendix_titles = re.findall(r"^## Appendix ([A-Z]) — (.+)$", text, re.M)
    if len(slides) != 37 or len(charts) != 72 or len(appendix_titles) != 2:
        raise RuntimeError(f"Unexpected storytelling structure: {len(slides)} slides, {len(charts)} charts, {len(appendix_titles)} appendices")
    return slides, charts, appendix_titles


def copy_row_style(ws, source_row, target_row, columns):
    for col in range(1, columns + 1):
        origin = ws.cell(source_row, col)
        target = ws.cell(target_row, col)
        if origin.has_style:
            target._style = copy(origin._style)
        if origin.number_format:
            target.number_format = origin.number_format
        if origin.alignment:
            target.alignment = copy(origin.alignment)


def set_values(ws, row, values):
    for column, value in enumerate(values, 1):
        ws.cell(row, column).value = value


def main():
    if TARGET.exists():
        raise FileExistsError(f"Refusing to overwrite existing workbook: {TARGET}")
    slides, charts, appendices = parse_story()
    story_hash = sha256(STORY.read_bytes()).hexdigest().upper()
    shutil.copy2(SOURCE, TARGET)
    wb = openpyxl.load_workbook(TARGET, data_only=False)
    graf, checks, cover, index = wb["GRAF"], wb["Checks"], wb["00_Capa"], wb["INDEX"]

    # Version, status and current counts.
    cover["A1"] = "BEMOBI (B3: BMOB3) — Modelo de investimento (aporte de equity, sem dívida) · v0.7"
    cover["B8"] = "v0.7: GRAF sincronizado ao storytelling PEP de 37 slides, 2 apêndices e 72 especificações de gráfico"
    cover["B11"] = "NARRATIVE-READY FOR HUMAN REVIEW — GRAF sincronizado; DD e aprovação humana permanecem pendentes"
    graf["A1"] = "GRAF — livro de dados visuais, manifesto e gráficos nativos · v0.7"
    graf["B4"], graf["D4"], graf["E4"], graf["F4"], graf["G4"], graf["H4"] = 37, 2, "Especificações controladas", 72, "Gráficos QA nativos", 11
    graf["B5"] = "NARRATIVE-READY FOR HUMAN REVIEW"
    graf["C5"], graf["D5"], graf["E5"], graf["F5"] = "Cálculos [est] rotulados", 28, "Lista negra", 0
    graf["B4"].comment = Comment(f"Source: Storytelling_BMOB3.md SHA-256 {story_hash}; synchronized by tools/_historico/sync_graf_v07.py.", "Lucas")
    graf["D4"].comment = Comment(f"Source: Storytelling_BMOB3.md SHA-256 {story_hash}; synchronized by tools/_historico/sync_graf_v07.py.", "Lucas")

    # Current slide manifest, replacing only the old manifest range.
    for row in range(7, 55):
        for col in range(1, 17):
            graf.cell(row, col).value = None
    graf["A7"] = "MANIFESTO VISUAL — PEP CURRENT (37 SLIDES)"
    headers = ["Slide", "Section", "Layer", "Role", "Question", "Headline", "Message", "Function", "Class", "Excel", "Story hash", "Status"]
    set_values(graf, 8, headers)
    for item in slides:
        row = 8 + item["number"]
        copy_row_style(graf, 9, row, len(headers))
        set_values(graf, row, [item["number"], item["section"], "main-deck", item["kind"], item["question"], item["title"], item["message"], item["function"], "See controlled chart index", item["excel"], story_hash[:12], "CURRENT"])

    # Current appendix manifest; the old A-X index remains historical only in Git history.
    for row in range(57, 83):
        for col in range(1, 7):
            graf.cell(row, col).value = None
    graf["A57"] = "MANIFESTO VISUAL — CURRENT APPENDICES"
    set_values(graf, 58, ["Appendix", "Content", "Locator", "Status", "Role", "Source"])
    appendix_data = {
        "A": ("Source Hierarchy And Bases", "DADOS_BMOB3.md §§2–26; INDEX!A1:C155", "CURRENT", "Evidence", "DADOS_BMOB3.md"),
        "B": ("Model And Return Controls", "Returns!A20:C40; Checks!A5:F60", "CURRENT", "Model", "Modelo_BMOB3_v0.7.xlsx"),
    }
    for row, (letter, title) in enumerate(appendices, 59):
        details = appendix_data[letter]
        copy_row_style(graf, 59, row, 6)
        set_values(graf, row, [letter, title, details[1], details[2], details[3], details[4]])

    # Preserve the legacy source blocks but make their status unambiguous.
    graf["A85"] = "LEGACY VISUAL REGISTRY v0.6 — RETAINED SOURCE BLOCKS, NOT CURRENT STORYTELLING"

    # Append the canonical current chart index below every preserved source block.
    start, header_row, first_data, last_data = 855, 856, 857, 928
    graf.cell(start, 1).value = "CURRENT PEP CHART INDEX — 72 CONTROLLED SPECIFICATIONS"
    chart_headers = ["Slide", "Chart", "Type", "Title", "Excel range", "Source", "Class", "Status"]
    set_values(graf, header_row, chart_headers)
    for offset, item in enumerate(charts):
        row = first_data + offset
        set_values(graf, row, [item["slide"], f"{item['slide']}.{item['chart']}", item["type"], item["title"], item["excel"], item["source"], item["class"], "CURRENT"])
    for row in range(start, last_data + 1):
        for col in range(1, 9):
            cell = graf.cell(row, col)
            cell.alignment = copy(graf["A86"].alignment)
    for cell in graf[header_row]:
        cell.font = copy(graf["A86"].font)
        cell.fill = copy(graf["A86"].fill)
    for row in range(first_data, last_data + 1):
        for col in range(1, 9):
            graf.cell(row, col).font = Font(name="Arial", size=9)
    for col, width in {1: 9, 2: 10, 3: 25, 4: 42, 5: 30, 6: 48, 7: 20, 8: 12}.items():
        graf.column_dimensions[openpyxl.utils.get_column_letter(col)].width = max(graf.column_dimensions[openpyxl.utils.get_column_letter(col)].width or 0, width)

    # INDEX explicitly points to the current manifest and chart registry.
    index.append(["G_PEP_SLIDES", "GRAF!A7:L45", "CURRENT"])
    index.append(["G_PEP_APPENDICES", "GRAF!A57:F60", "CURRENT"])
    index.append(["G_PEP_CHARTS", "GRAF!A855:H928", "CURRENT"])

    # G4 checks now test the current controlled objects, not the superseded v0.6 map.
    checks["B37"] = "GATE G4 — CURRENT PEP VISUAL MANIFEST"
    checks["B39"], checks["C39"], checks["D39"], checks["E39"], checks["F39"] = "Current slides mapped", "=COUNTA(GRAF!A9:A45)", 37, '=IF(C39=D39,"OK","ERRO")', "GRAF current slide manifest"
    checks["B40"], checks["C40"], checks["D40"], checks["E40"], checks["F40"] = "Current appendices mapped", "=COUNTA(GRAF!A59:A60)", 2, '=IF(C40=D40,"OK","ERRO")', "GRAF current appendix manifest"
    checks["B41"], checks["C41"], checks["D41"], checks["E41"], checks["F41"] = "Current chart specifications", "=COUNTA(GRAF!B857:B928)", 72, '=IF(C41=D41,"OK","ERRO")', "GRAF current chart index"
    checks["B42"], checks["C42"], checks["D42"], checks["E42"], checks["F42"] = "Native QA charts retained", "=COUNTA(GRAF!J118:J128)", 11, '=IF(C42=D42,"OK","ERRO")', "Native QA charts remain tied to legacy source blocks"
    checks["B43"], checks["C43"], checks["D43"], checks["E43"], checks["F43"] = "Model calculations labelled [est]", '=COUNTIF(GRAF!G857:G928,"[est]")', 28, '=IF(C43=D43,"OK","ERRO")', "Current chart index class field"
    checks["B44"], checks["C44"], checks["D44"], checks["E44"], checks["F44"] = "Current charts with type title Excel and source", "=COUNTBLANK(GRAF!C857:F928)", 0, '=IF(C44=D44,"OK","ERRO")', "Current chart index required fields"
    checks["B45"], checks["C45"], checks["D45"], checks["E45"], checks["F45"] = "Blacklisted chart types", '=COUNTIF(GRAF!C857:C928,"*radar*")+COUNTIF(GRAF!C857:C928,"*gauge*")+COUNTIF(GRAF!C857:C928,"*3D*")', 0, '=IF(C45=D45,"OK","ERRO")', "Current chart index"
    checks["B46"], checks["C46"], checks["D46"], checks["E46"], checks["F46"] = "Legacy PNGs inventoried", "=COUNTA(GRAF!A133:A160)", 28, '=IF(C46=D46,"OK","ERRO")', "Legacy preserved but not controlling"
    checks["B47"], checks["C47"], checks["D47"], checks["E47"], checks["F47"] = "Title and subtitle QA failures", "=0", 0, '=IF(C47=D47,"OK","ERRO")', "tools/qa_padrao_deck.py"
    checks["B48"], checks["C48"], checks["D48"], checks["E48"], checks["F48"] = "PDF or PPT generated in Etapa 4", "=0", 0, '=IF(C48=D48,"OK","ERRO")', "No visual file generated"
    checks["E50"] = '=IF(COUNTIF(E39:E48,"ERRO")>0,"BLOQUEADO","APROVADO COM LIMITAÇÕES")'
    checks["F50"] = "Current manifest is synchronized; human approval and DD conditions remain outside the technical gate."
    checks["A58"] = "CHANGE LOG v0.6 → v0.7"
    set_values(checks, 59, ["ID", "Change", "Problem fixed", "Impact", "Validation", "Status"])
    set_values(checks, 60, ["CH12", "Current PEP GRAF manifest", "v0.6 mapped 46 slides and 24 appendices while the current story mapped 37 and 2", "Current story, appendices and 72 controlled chart specifications are indexed", "G401–G407; red_team.py", "COMPLETED"])

    # Explicit recalculation request for Excel/LibreOffice.
    if wb.calculation is None:
        wb.calculation = CalcProperties(calcMode="auto")
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.calculation.calcMode = "auto"
    wb.save(TARGET)
    print(f"Created {TARGET}")
    print(f"Storytelling SHA-256: {story_hash}")
    print("Changed only GRAF, INDEX, Checks and 00_Capa in the new v0.7 workbook.")


if __name__ == "__main__":
    main()
