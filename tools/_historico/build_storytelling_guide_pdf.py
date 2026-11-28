#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Create the readable slide-by-slide handoff for the controlled Bemobi story.

This is deliberately a deck specification, not a visual deck: it records the
exact approved copy, required evidence, Excel locator and decision role of every
page so a human can build the presentation without reinterpreting the thesis.
"""
from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Spacer, Table,
    TableStyle, KeepTogether,
)

ROOT = Path(__file__).resolve().parents[1]
STORY = ROOT / "Storytelling_BMOB3.md"
OUT = ROOT / "outputs" / "BMOB3_Guia_Storytelling_Final.pdf"

NAVY = colors.HexColor("#17365D")
BLUE = colors.HexColor("#1F4E78")
PALE = colors.HexColor("#EAF2F8")
GREY = colors.HexColor("#F3F6F8")
AMBER = colors.HexColor("#FFF2CC")
TEXT = colors.HexColor("#1F1F1F")


def clean(value: str) -> str:
    value = value or ""
    return (value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace("—", "-").replace("–", "-").replace("→", "to")
            .replace("×", "x").replace("≈", "approximately").replace("≤", "less than or equal to")
            .replace("≥", "greater than or equal to").replace("±", "+/-").replace("·", "-")
            .replace("✓", "OK").replace("✗", "DIVERGE")
            .replace("§", "Section ").replace("\n", " ").strip())


def field(block: str, name: str) -> str:
    hit = re.search(rf"^(?:- )?\*\*{re.escape(name)}:\*\*\s*(.*)$", block, re.M)
    return hit.group(1).strip().strip("`") if hit else "Not specified"


def section(slide: int) -> str:
    if slide <= 5:
        return "Abertura e enquadramento da decisão"
    if slide <= 9:
        return "Bemobi"
    if slide == 10:
        return "Indústria e modelo de negócio"
    if slide <= 19:
        return "Indústria, modelo de negócio e prova"
    if slide <= 25:
        return "Criação de valor operacional"
    if slide <= 29:
        return "Alocação de capital"
    if slide <= 33:
        return "Modelo financeiro"
    if slide <= 35:
        return "Transação"
    if slide <= 37:
        return "Retorno"
    if slide == 38:
        return "Saída"
    return "Perguntas e respostas"


def parse_story():
    text = STORY.read_text(encoding="utf-8")
    hits = list(re.finditer(r"^## Slide (\d+) — (.+)$", text, re.M))
    slides = []
    for i, hit in enumerate(hits):
        end = hits[i + 1].start() if i + 1 < len(hits) else text.find("# PART 2", hit.end())
        if end < 0:
            end = len(text)
        body = text[hit.end():end]
        charts = []
        chart_hits = list(re.finditer(r"^### Chart (\d+)\.(\d+) — (.+)$", body, re.M))
        for j, chart_hit in enumerate(chart_hits):
            chart_end = chart_hits[j + 1].start() if j + 1 < len(chart_hits) else len(body)
            chart_body = body[chart_hit.end():chart_end]
            charts.append({
                "number": f"{chart_hit.group(1)}.{chart_hit.group(2)}",
                "type": chart_hit.group(3),
                "title": field(chart_body, "Título"),
                "subtitle": field(chart_body, "Subtítulo"),
                "question": field(chart_body, "Pergunta que responde"),
                "visual_type": field(chart_body, "Tipo"),
                "axis": field(chart_body, "Eixo e unidade"),
                "period": field(chart_body, "Período e base"),
                "data": field(chart_body, "Dados"),
                "excel": field(chart_body, "Excel"),
                "source": field(chart_body, "Fonte"),
                "previous": field(chart_body, "Relação com o anterior"),
                "next": field(chart_body, "Relação com o seguinte"),
                "how": field(chart_body, "Como fica"),
                "reading": field(chart_body, "Leitura"),
                "counterpoint": field(chart_body, "Contraponto"),
                "status": field(chart_body, "Status"),
            })
        visuals = []
        visual_hits = list(re.finditer(r"^### Visual (\d+\.\d+) — (.+)$", body, re.M))
        for j, visual_hit in enumerate(visual_hits):
            visual_end = visual_hits[j + 1].start() if j + 1 < len(visual_hits) else len(body)
            visual_body = body[visual_hit.end():visual_end]
            visuals.append({
                "number": visual_hit.group(1), "type": visual_hit.group(2), "title": field(visual_body, "Título"),
                "subtitle": field(visual_body, "Subtítulo"), "question": field(visual_body, "Pergunta que responde"),
                "visual_type": field(visual_body, "Tipo"), "data": field(visual_body, "Dados"),
                "excel": field(visual_body, "Excel"), "source": field(visual_body, "Fonte"),
                "how": field(visual_body, "Como fica"), "reading": field(visual_body, "Leitura"),
                "counterpoint": field(visual_body, "Contraponto"), "status": field(visual_body, "Status"),
            })
        slides.append({
            "number": int(hit.group(1)), "heading": hit.group(2).strip(), "section": section(int(hit.group(1))),
            "title": field(body, "Título do slide"), "subtitle": field(body, "Subtítulo do slide"),
            "act": field(body, "Ato / Tempo"), "reference": field(body, "Cópia de referência"),
            "why": field(body, "Por que existe"), "fill": field(body, "O que preencher"),
            "message": field(body, "Mensagem única"), "question": field(body, "Pergunta respondida"),
            "function": field(body, "Função"), "layout": field(body, "Layout") if "**Layout:**" in body else field(body, "Layout sugerido"),
            "speech": field(body, "FALA"), "counterpoint": field(body, "Contraponto"),
            "transition": field(body, "Transição"), "risk": field(body, "Risco de pergunta"),
            "notes": field(body, "Notas"), "footer": field(body, "Fontes do rodapé"),
            "charts": charts, "visuals": visuals,
        })
    appendices = []
    appendix_hits = list(re.finditer(r"^## Appendix ([A-Z]) — (.+)$", text, re.M))
    for i, hit in enumerate(appendix_hits):
        end = appendix_hits[i + 1].start() if i + 1 < len(appendix_hits) else len(text)
        body = text[hit.end():end]
        appendices.append({"letter": hit.group(1), "heading": hit.group(2), "body": body})
    assert len(slides) == 39 and len(appendices) == 8, (len(slides), len(appendices))
    return slides, appendices


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("CoverTitle", parent=base["Title"], fontName="Helvetica-Bold", fontSize=25, leading=30, textColor=NAVY, alignment=TA_CENTER, spaceAfter=14),
        "subtitle": ParagraphStyle("CoverSubtitle", parent=base["Normal"], fontName="Helvetica", fontSize=11, leading=15, textColor=TEXT, alignment=TA_CENTER),
        "h1": ParagraphStyle("H1", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=NAVY, spaceAfter=8),
        "h2": ParagraphStyle("H2", parent=base["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=BLUE, spaceBefore=8, spaceAfter=4),
        "body": ParagraphStyle("Body", parent=base["BodyText"], fontName="Helvetica", fontSize=8.5, leading=11.5, textColor=TEXT, spaceAfter=4),
        "small": ParagraphStyle("Small", parent=base["BodyText"], fontName="Helvetica", fontSize=7.4, leading=9.2, textColor=TEXT),
        "label": ParagraphStyle("Label", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=8, leading=10, textColor=NAVY),
        "quote": ParagraphStyle("Quote", parent=base["BodyText"], fontName="Helvetica-Oblique", fontSize=9, leading=12, textColor=TEXT, leftIndent=8, borderColor=BLUE, borderWidth=0.7, borderPadding=7, spaceBefore=4, spaceAfter=8),
    }


def p(value, style):
    return Paragraph(clean(value), style)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D9E1F2"))
    canvas.line(doc.leftMargin, 1.25 * cm, A4[0] - doc.rightMargin, 1.25 * cm)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(doc.leftMargin, 0.82 * cm, "Bemobi BMOB3 - guia de storytelling - especificação controlada")
    canvas.drawRightString(A4[0] - doc.rightMargin, 0.82 * cm, f"Page {doc.page}")
    canvas.restoreState()


def info_table(rows, s, widths=(3.2 * cm, 13.0 * cm)):
    data = [[p(a, s["label"]), p(b, s["body"])] for a, b in rows]
    table = Table(data, colWidths=widths, hAlign="LEFT", repeatRows=0)
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("BACKGROUND", (0, 0), (0, -1), PALE),
        ("BOX", (0, 0), (-1, -1), 0.35, colors.HexColor("#D9E1F2")),
        ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#D9E1F2")),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return table


def chart_table(charts, s):
    flow = []
    for chart in charts:
        flow.append(p(f"Visual {chart['number']} - {chart['type']}", s["h2"]))
        flow.append(info_table([
            ("Título", chart["title"]), ("Subtítulo", chart["subtitle"]),
            ("Pergunta", chart["question"]), ("Tipo", chart["visual_type"]),
            ("Eixo e unidade", chart["axis"]), ("Período e base", chart["period"]),
            ("Dados", chart["data"]), ("Excel", chart["excel"]), ("Fonte", chart["source"]),
            ("Relação anterior", chart["previous"]), ("Relação seguinte", chart["next"]),
            ("Como fica", chart["how"]), ("Leitura", chart["reading"]),
            ("Contraponto", chart["counterpoint"]), ("Status", chart["status"]),
        ], s))
        flow.append(Spacer(1, 6))
    return flow


def exception_table(visuals, s):
    flow = []
    for visual in visuals:
        flow.append(p(f"Visual {visual['number']} - {visual['type']}", s["h2"]))
        flow.append(info_table([
            ("Título", visual["title"]), ("Subtítulo", visual["subtitle"]),
            ("Pergunta", visual["question"]), ("Tipo", visual["visual_type"]),
            ("Dados", visual["data"]), ("Excel", visual["excel"]), ("Fonte", visual["source"]),
            ("Como fica", visual["how"]), ("Leitura", visual["reading"]),
            ("Contraponto", visual["counterpoint"]), ("Status", visual["status"]),
        ], s))
        flow.append(Spacer(1, 6))
    return flow


def build():
    slides, appendices = parse_story()
    OUT.parent.mkdir(exist_ok=True)
    s = styles()
    doc = BaseDocTemplate(str(OUT), pagesize=A4, leftMargin=1.4 * cm, rightMargin=1.4 * cm, topMargin=1.35 * cm, bottomMargin=1.65 * cm)
    doc.addPageTemplates(PageTemplate(id="main", frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="body")], onPage=footer))
    story = []
    story += [Spacer(1, 3.2 * cm), p("Bemobi BMOB3", s["title"]), p("Guia Final do Storytelling", s["title"]), Spacer(1, 0.25 * cm), p("Especificação preenchida, slide a slide, para a tese de Private Equity", s["subtitle"]), Spacer(1, 0.55 * cm)]
    story.append(info_table([
        ("Objetivo", "Explica o que entra na apresentação final: título, subtítulo, mensagem, três visuais preenchidos, fonte e locator no Excel em cada slide."),
        ("Arquivos controlados", "Storytelling_BMOB3.md e Modelo_BMOB3/Modelo_BMOB3_v1.2.xlsx."),
        ("Data-corte", "2T26. Moeda R$. Todo conteúdo que entra no deck está em inglês; a orientação de produção permanece em português."),
        ("Decisão", "Secondary condicional all-equity no bloco Otello. Sem dívida de aquisição, vendedor presumido ou expansão de múltiplo no caso-base."),
        ("Status", "Controlado tecnicamente para revisão humana. Jurídico, comercial, proteção de preço e saída continuam gates de diligência."),
    ], s))
    story.append(PageBreak())
    story += [p("1. Tese e regra de decisão", s["h1"]), p("A apresentação não vende uma tese de bolsa para o minoritário. Ela testa se um investidor com influência consegue interromper uma política de payout que consome o capital de crescimento, com disciplina de preço e direitos verificáveis.", s["body"]), p("Tese em uma linha", s["h2"]), p("Um motor de pagamentos em crescimento, com política de capital inadequada e um bloco material sem vendedor comprovado. A mesma evidência que enfraquece a tese passiva cria uma agenda de diligência para um acionista com influência.", s["quote"])]
    story.append(info_table([
        ("Retorno", "Crescimento de EBITDA, margem Paytime e caixa/eficiência de capital. A expansão de múltiplo é zero no caso-base."),
        ("Não contar duas vezes", "Payout e float financiam crescimento; não são uma segunda fonte de EBITDA. A ponte de retorno separa crescimento, margem, caixa e múltiplo."),
        ("Falsificadores", "Direitos insuficientes, vendedor sem disposição, TPV/ramp não provado, take rate pior que o caso-base, margem Paytime não entregue, ou ausência de proteção na ponte de equity."),
        ("Métrica correta", "Use MOIC e XIRR do fundo após fees em Returns!B32:B33. Não substitua pela criação de valor da companhia em Aporte."),
    ], s))
    story.append(PageBreak())
    story += [p("2. Arquitetura do deck e referências", s["h1"]), p("A forma é PEP; os fatos e a conta são exclusivamente Bemobi. Nenhuma métrica ou conclusão de outra apresentação foi importada.", s["body"])]
    inspiration = [
        [p("Referência", s["label"]), p("O que foi adotado", s["label"]), p("Onde aparece", s["label"])],
        [p("Vasta", s["body"]), p("Resumo executivo answer-first, prova antes da alavanca, cascata de TIR, casos e disciplina de entrada.", s["body"]), p("Slides 2-4, 20-36", s["body"])],
        [p("Smart Fit 2025.2", s["body"]), p("Funil macro para micro, prova operacional antes do underwriting, trajetória de caixa e matrizes de entrada e saída.", s["body"]), p("Slides 10-19, 29-35", s["body"])],
        [p("Brisanet 2025", s["body"]), p("Disciplina de TAM/SAM/SOM, economia da unidade, perguntas de DD, governança por KPI e sensibilidades.", s["body"]), p("Slides 11-13, 21-34", s["body"])],
        [p("Template PEP", s["body"]), p("Sequência de resumo executivo, tese e riscos, deal, negócio, valor, finanças, transação, retorno, saída e Q&A.", s["body"]), p("Sequência completa de 39 slides", s["body"])],
    ]
    table = Table(inspiration, colWidths=(3.0 * cm, 9.6 * cm, 3.7 * cm), repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), BLUE), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#D9E1F2")), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    story += [table, Spacer(1, 10), p("Fonte: referencias_pe/PEP_DECK_TEMPLATE_BMOB3.md. Os decks de referência orientam a execução, não fornecem fatos sobre a Bemobi.", s["small"]), PageBreak()]
    story += [p("3. Limite entre o modelo e o staging do deck", s["h1"]), p("A v1.2 segue a arquitetura enxuta de Hologic e Mini Model. O workbook contém somente inputs essenciais, build-up, modelo, DCF, deal, retornos, sensibilidades e checks. Dados setoriais usados apenas para ilustração são preparados fora do modelo e permanecem rastreados à fonte primária no storytelling.", s["body"])]
    model_rows = [
        [p("Camada", s["label"]), p("Abas", s["label"]), p("Uso", s["label"])],
        [p("Orientação", s["body"]), p("D@G, Cover, Control Panel, Color Coding", s["body"]), p("Resumo do deal, chaves do caso e disciplina de modelagem.", s["body"])],
        [p("Inputs essenciais", s["body"]), p("Scenarios, Macro, Historical", s["body"]), p("Somente premissas e histórico da companhia usados para calibrar a conta.", s["body"])],
        [p("Build operacional", s["body"]), p("Build Up, Model", s["body"]), p("Cinco motores separados, EBITDA normalizado, FCFE e balanço econômico.", s["body"])],
        [p("Valor e transação", s["body"]), p("DCF, Deal, Returns, Sensitivity", s["body"]), p("FCFE DCF, all-equity Sources and Uses, ledger do sponsor e downside.", s["body"])],
        [p("Controles", s["body"]), p("Checks", s["body"]), p("Fontes e usos, ownership, MOIC, dívida zero e coerência de terminal.", s["body"])],
    ]
    table = Table(model_rows, colWidths=(3.2 * cm, 6.0 * cm, 7.1 * cm), repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), BLUE), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#D9E1F2")), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    story += [table, Spacer(1, 10), p("Outputs vivos: Returns!B32:B33 é MOIC/XIRR do sponsor após fees. D@G resume a decisão; Model integra o histórico e o forecast; Checks mantém os gates técnicos.", s["quote"]), PageBreak()]
    for slide in slides:
        story += [p(f"Slide {slide['number']:02d} - {slide['section']}", s["h1"]), p("Texto exato do slide", s["h2"])]
        story.append(info_table([
            ("Título", slide["title"]), ("Subtítulo", slide["subtitle"]), ("Mensagem única", slide["message"]),
            ("Ato e tempo", slide["act"]), ("Cópia de referência", slide["reference"]),
            ("Por que existe", slide["why"]), ("O que preencher", slide["fill"]),
            ("Pergunta", slide["question"]), ("Função", slide["function"]), ("Layout", slide["layout"]),
        ], s))
        story += [p("Fala", s["h2"]), p(slide["speech"], s["quote"])]
        if slide["charts"]:
            story += [p("Visuais obrigatórios e especificação completa", s["h2"])] + chart_table(slide["charts"], s)
        else:
            story += [p("Quadros preenchidos do formato PEP", s["h2"])] + exception_table(slide["visuals"], s)
        story += [Spacer(1, 7), info_table([("Contraponto", slide["counterpoint"]), ("Transição", slide["transition"]), ("Pergunta provável", slide["risk"]), ("Notas", slide["notes"]), ("Fontes do rodapé", slide["footer"])], s), PageBreak()]
    story += [p("Especificação dos apêndices", s["h1"])]
    for appendix in appendices:
        story += [p(f"Apêndice {appendix['letter']} - {appendix['heading']}", s["h2"]), p(re.sub(r"^[-*] ", "", clean(appendix["body"])).replace("\n", "<br/>"), s["body"]), Spacer(1, 8)]
    story += [p("Handoff final", s["h1"]), p("A recomendação é deliberadamente condicional: avançar para diligência, não pagar prêmio incondicional. A apresentação ganha convicção ao tornar a oportunidade de alocação de capital visível, separá-la do valor operacional e declarar o que precisa ser verdade antes de o retorno ser investível.", s["body"]), info_table([
        ("Especificação do storytelling", "Storytelling_BMOB3.md"),
        ("Modelo vigente", "Modelo_BMOB3/Modelo_BMOB3_v1.2.xlsx"),
        ("Fonte numérica de verdade", "DADOS_BMOB3.md"),
        ("Tese e blueprint", "analise/Roteiro_analise_bmob3_PEP.md e TESES_BMOB3.md"),
        ("Template e referências", "referencias_pe/PEP_DECK_TEMPLATE_BMOB3.md e referencias_pe/as_5_melhores/"),
        ("Controles", "tools/qa_padrao_deck.py, tools/qa_storytelling_bmob3.py, tools/_historico/red_team.py e Checks"),
    ], s)]
    doc.build(story)
    print(f"Created {OUT}")


if __name__ == "__main__":
    build()
