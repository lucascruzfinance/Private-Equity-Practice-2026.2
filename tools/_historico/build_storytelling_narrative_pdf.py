"""Build the concise Portuguese narrative companion for the Bemobi PEP deck."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "outputs" / "BMOB3_Narrativa_Executiva_PT.pdf"

NAVY = colors.HexColor("#12263A")
BLUE = colors.HexColor("#1976A3")
TEAL = colors.HexColor("#1F8A70")
LIGHT_BLUE = colors.HexColor("#EAF3F8")
LIGHT_GRAY = colors.HexColor("#F4F6F8")
MID_GRAY = colors.HexColor("#64748B")
DARK = colors.HexColor("#17212B")
WHITE = colors.white


def p(text, style):
    return Paragraph(text, style)


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D7E0E8"))
    canvas.line(doc.leftMargin, 1.25 * cm, A4[0] - doc.rightMargin, 1.25 * cm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MID_GRAY)
    canvas.drawString(doc.leftMargin, 0.82 * cm, "Bemobi BMOB3 | Narrativa executiva do storytelling")
    canvas.drawRightString(A4[0] - doc.rightMargin, 0.82 * cm, f"{doc.page}")
    canvas.restoreState()


def title_block(story, title, kicker=None):
    if kicker:
        story.append(p(kicker.upper(), styles["kicker"]))
        story.append(Spacer(1, 3))
    story.append(p(title, styles["h1"]))
    story.append(Spacer(1, 9))


def section_table(story, label, rows):
    title_block(story, f"Tabela objetiva — {label}", "Mapa slide a slide")
    data = [[p("Slides", styles["table_head"]), p("Mensagem que passa", styles["table_head"]), p("Função na história", styles["table_head"])]]
    for slides, message, function in rows:
        data.append([
            p(slides, styles["table_cell_center"]),
            p(message, styles["table_cell"]),
            p(function, styles["table_cell"]),
        ])
    table = Table(data, colWidths=[1.35 * cm, 8.45 * cm, 7.15 * cm], repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#D9E2EA")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(table)
    story.append(Spacer(1, 6))
    story.append(p("Leitura: a tabela descreve a mensagem e o papel de cada slide; não reproduz títulos, subtítulos ou a especificação dos visuais.", styles["note"]))


styles_base = getSampleStyleSheet()
styles = {
    "cover_kicker": ParagraphStyle("cover_kicker", parent=styles_base["Normal"], fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=BLUE, alignment=TA_CENTER, spaceAfter=12),
    "cover_title": ParagraphStyle("cover_title", parent=styles_base["Title"], fontName="Helvetica-Bold", fontSize=27, leading=32, textColor=NAVY, alignment=TA_CENTER, spaceAfter=11),
    "cover_subtitle": ParagraphStyle("cover_subtitle", parent=styles_base["Normal"], fontName="Helvetica", fontSize=12, leading=17, textColor=MID_GRAY, alignment=TA_CENTER),
    "cover_box": ParagraphStyle("cover_box", parent=styles_base["Normal"], fontName="Helvetica", fontSize=12, leading=17, textColor=colors.HexColor("#DCECF4"), alignment=TA_CENTER),
    "kicker": ParagraphStyle("kicker", parent=styles_base["Normal"], fontName="Helvetica-Bold", fontSize=8.5, leading=10, textColor=BLUE, tracking=0.5),
    "h1": ParagraphStyle("h1", parent=styles_base["Heading1"], fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=NAVY, spaceAfter=3),
    "h2": ParagraphStyle("h2", parent=styles_base["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=NAVY, spaceAfter=5),
    "body": ParagraphStyle("body", parent=styles_base["BodyText"], fontName="Helvetica", fontSize=9.7, leading=14, textColor=DARK, spaceAfter=7),
    "body_small": ParagraphStyle("body_small", parent=styles_base["BodyText"], fontName="Helvetica", fontSize=8.7, leading=12, textColor=DARK),
    "table_head": ParagraphStyle("table_head", parent=styles_base["Normal"], fontName="Helvetica-Bold", fontSize=8.2, leading=10, textColor=WHITE),
    "table_cell": ParagraphStyle("table_cell", parent=styles_base["Normal"], fontName="Helvetica", fontSize=8.1, leading=10.2, textColor=DARK),
    "table_cell_center": ParagraphStyle("table_cell_center", parent=styles_base["Normal"], fontName="Helvetica-Bold", fontSize=8.2, leading=10.2, alignment=TA_CENTER, textColor=NAVY),
    "card_title": ParagraphStyle("card_title", parent=styles_base["Normal"], fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=NAVY, spaceAfter=4),
    "card_body": ParagraphStyle("card_body", parent=styles_base["Normal"], fontName="Helvetica", fontSize=8.8, leading=12.2, textColor=DARK),
    "note": ParagraphStyle("note", parent=styles_base["Normal"], fontName="Helvetica-Oblique", fontSize=7.8, leading=10, textColor=MID_GRAY),
}


def make_card(title, body, width=5.85 * cm):
    content = [p(title, styles["card_title"]), p(body, styles["card_body"])]
    card = Table([[content]], colWidths=[width])
    card.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE),
        ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#BFD6E5")),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return card


SLIDE_GROUPS = [
    ("1. Abertura e decisão", [
        ("01", "Enquadra o caso: a questão não é comprar crescimento, mas corrigir a destinação do capital.", "Abre a diligência e deixa claro que direitos, preço e execução são condições."),
        ("02", "Resume ativo, problema, intervenção e retorno como um underwriting condicional.", "Entrega o veredito antes da prova, no formato executivo do PEP."),
        ("03", "Coloca as teses ao lado dos riscos que podem invalidá-las.", "Impede que o caso-base seja lido como promessa; introduz os mitigantes."),
        ("04", "Mostra a rota de transação sem transformar a disponibilidade do bloco em fato.", "Delimita o deal: equity, secundário condicional e gates de diligência."),
        ("05", "Explica que a história seguirá de prova operacional para conta, transação e retorno.", "Dá a lógica do comitê: a conclusão só chega depois da evidência."),
    ]),
    ("2. Ativo e governança", [
        ("06", "Apresenta a Bemobi como plataforma de pagamentos recorrentes, software e legado, não como um único negócio.", "Define o ativo cuja qualidade de receita e margem será testada."),
        ("07", "Mostra que a empresa migrou do legado para pagamentos e que o crescimento mudou de motor.", "Explica por que TPV e penetração passam a ser as variáveis centrais."),
        ("08", "Apresenta quem executa e quais incentivos precisam estar alinhados ao novo plano.", "Prepara a discussão de governança sem presumir apoio da administração."),
        ("09", "Mostra que o valor depende de influência real sobre a política de capital.", "Transforma governança em condição de investimento, não em benefício automático."),
    ]),
    ("3. Setor e oportunidade", [
        ("10", "Faz a ponte do ativo para o mercado que sustenta pagamentos recorrentes.", "Abre o funil macro para micro, padrão dos decks PEP."),
        ("11", "Explica por que contas recorrentes migram para trilhos digitais e criam demanda estrutural.", "Demonstra a existência do mercado antes de alegar captura de valor."),
        ("12", "Mostra a mecânica econômica da cobrança embutida e onde a monetização ocorre.", "Separa crescimento de volume de pressão sobre preço."),
        ("13", "Mostra que o espaço de crescimento está na penetração, mas depende de emissores de contas.", "Dimensiona a avenida e introduz concentração como limite econômico."),
    ]),
    ("4. Prova do mecanismo e diagnóstico", [
        ("14", "Conecta indústria, base instalada e operação em uma hipótese testável.", "Marca a transição de contexto de mercado para prova da empresa."),
        ("15", "Defende que contas embutidas podem elevar volume por cliente, sem depender de subir preço.", "Sustenta a alavanca de penetração com a base existente."),
        ("16", "Mostra que TPV é a avenida de crescimento, enquanto a pressão no take rate limita o bull case.", "Elimina a hipótese concorrente de que preço resolverá o retorno."),
        ("17", "Mostra que há alavancagem operacional, mas que ela precisa ser confirmada na execução.", "Cria o elo entre volume incremental e resultado operacional."),
        ("18", "Normaliza o lucro e incorpora minoritários para evitar superestimar o caixa atribuível ao equity.", "Define a base econômica correta para a avaliação."),
        ("19", "Mostra que o caixa gerado não ficou para financiar crescimento e que o payout é o problema central.", "Fecha o diagnóstico que justifica a intervenção do sponsor."),
    ]),
    ("5. Plano de criação de valor", [
        ("20", "Organiza a resposta ao diagnóstico: crescimento, margem e disciplina de capital em conjunto.", "Abre a seção de alavancas depois que a prova do problema foi construída."),
        ("21", "Defende reinvestir para ganhar penetração em TPV dentro da base embutida.", "Apresenta a principal alavanca de crescimento sem alterar artificialmente o take rate."),
        ("22", "Mostra que a margem da Paytime é uma oportunidade, mas requer entrega operacional e respeita minoritários.", "Isola a melhoria de margem da alavanca de volume."),
        ("23", "Explica que a execução precisa de metas, acompanhamento e mudança objetiva no uso do caixa.", "Liga a alavanca operacional à disciplina de governança."),
        ("24", "Apresenta a política de capital como o mecanismo que financia as alavancas operacionais.", "Separa a fonte de recursos do crescimento que ela habilita."),
        ("25", "Mostra que reduzir payout muda a destinação do caixa e precisa obedecer uma taxa mínima de retorno.", "Evita tratar retenção de caixa como valor por si só."),
        ("26", "Mostra que float e caixa ocioso podem apoiar produto, desde que não sejam contados duas vezes.", "Complementa a fonte de financiamento com disciplina econômica."),
        ("27", "Conclui que disciplina de capital só vale se for contratualmente e operacionalmente governável.", "Conecta plano de criação de valor aos direitos que o fundo precisa negociar."),
    ]),
    ("6. Modelo financeiro e retorno", [
        ("28", "Apresenta o modelo como consequência dos motores econômicos, não como uma projeção solta.", "Abre a etapa de quantificação depois da prova e das alavancas."),
        ("29", "Mostra que a receita só fecha se o TPV cresce dentro de hipóteses verificáveis.", "Faz o teste de coerência entre tese comercial e build-up."),
        ("30", "Mostra que o retorno vem de operação e caixa reinvestido, sem depender de expansão de múltiplo.", "Fecha a ponte entre modelo, FCFE e retorno do equity."),
    ]),
    ("7. Transação, saída e decisão", [
        ("31", "Traduz a tese em estrutura de transação, conselho, KPIs e proteção de preço.", "Mostra como o fundo pretende transformar a intervenção em algo executável."),
        ("32", "Trata o bloco Otello como rota de diligência, não como vendedor garantido ou controle assegurado.", "Concentra as perguntas de contraparte, direitos e preço que ainda precisam fechar."),
        ("33", "Atribui o retorno a crescimento, margem e caixa, mantendo múltiplo neutro no caso-base.", "Demonstra de onde vem a criação de valor e evita alavancagem ou rerating fictícios."),
        ("34", "Expõe os cenários em que take rate, TPV, preço ou governança pioram o retorno.", "Mostra o teste de quebra e disciplina a recomendação."),
        ("35", "Define saídas possíveis apenas quando existir uma narrativa operacional repetível para o próximo dono.", "Evita usar a saída como premissa abstrata; ela deve ser consequência do plano executado."),
        ("36", "Fecha com uma recomendação de avançar apenas sob condições precedentes explícitas.", "Entrega a decisão ao comitê: diligenciar, negociar proteções ou parar."),
        ("37", "Organiza as perguntas finais sobre prova, execução, transação e retorno.", "Fecha o deck e direciona o debate para os pontos que podem mudar a decisão."),
    ]),
]


def build():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = BaseDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=1.45 * cm,
        leftMargin=1.45 * cm,
        topMargin=1.45 * cm,
        bottomMargin=1.7 * cm,
        title="Bemobi BMOB3 - Narrativa Executiva do Storytelling",
        author="Private Equity Practice",
        subject="Resumo do storytelling final da tese de investimento da Bemobi",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="normal", frames=frame, onPage=on_page)])
    story = []

    # Cover
    story.append(Spacer(1, 4.3 * cm))
    story.append(p("PRIVATE EQUITY PRACTICE | BEMOBI BMOB3", styles["cover_kicker"]))
    story.append(p("Narrativa Executiva\ndo Storytelling", styles["cover_title"]))
    story.append(p("A história que a apresentação final contará ao comitê, sem reproduzir títulos ou especificações de visuais.", styles["cover_subtitle"]))
    story.append(Spacer(1, 2.3 * cm))
    cover_box = Table([[p("Data-corte 2T26 | Estrutura condicional de equity | Documento de narrativa", styles["cover_box"])]], colWidths=[15.5 * cm])
    cover_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#4D7893")),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(cover_box)
    story.append(PageBreak())

    # Thesis page
    title_block(story, "A história em uma frase", "Narrativa central")
    story.append(p("A Bemobi é uma plataforma de pagamentos recorrentes com espaço para crescer por volume, mas distribui capital que poderia financiar essa expansão. O investimento só faz sentido se um fundo conseguir adquirir um bloco relevante a preço protegido e, principalmente, garantir direitos para redirecionar o caixa para retornos superiores ao custo do equity.", styles["body"]))
    story.append(Spacer(1, 5))
    cards = [[
        make_card("O ativo", "Um negócio de pagamentos, SaaS e legado cujo crescimento depende de aumentar TPV dentro de uma base de emissores já embutida."),
        make_card("O problema", "A política de payout consome o caixa que poderia financiar penetração, produto e eficiência. Reter caixa sem retorno comprovado não cria valor."),
        make_card("A decisão", "Avançar somente para diligência e negociação condicional. O caso-base não pressupõe dívida de aquisição, re-rating, vendedor disposto ou direitos já obtidos."),
    ]]
    card_table = Table(cards, colWidths=[5.85 * cm, 5.85 * cm, 5.85 * cm], hAlign="LEFT")
    card_table.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 6)]))
    story.append(card_table)
    story.append(Spacer(1, 13))
    story.append(p("Resultado de referência do modelo: 2,34x de MOIC e 19,69% de XIRR após fees, sem dívida de aquisição e sem expansão de múltiplo no caso-base. Esses resultados são estimativas do modelo e valem apenas se os gates de transação e execução forem satisfeitos.", styles["body"]))
    story.append(p("O deck final terá os visuais como prova dessa sequência. Este PDF deliberadamente explica a narrativa, não a mecânica de cada visual.", styles["note"]))
    story.append(PageBreak())

    # Sequence page
    title_block(story, "A sequência que o comitê vai percorrer", "Do veredito à condição de investimento")
    sequence = [
        ("1", "Decisão", "A tese é condicional: primeiro delimitamos o que precisa ser verdade para investir."),
        ("2", "Ativo", "Mostramos o que a Bemobi é, como mudou e quem decide sobre o caixa."),
        ("3", "Mercado", "Provamos que há demanda e espaço de penetração, sem confundir TAM com captura automática."),
        ("4", "Mecanismo", "Demonstramos por que volume, e não preço, é a avenida; normalizamos a qualidade do lucro."),
        ("5", "Intervenção", "Explicamos como reinvestir payout, usar capital com disciplina e melhorar a execução."),
        ("6", "Conta", "Traduzimos os motores em receita, EBITDA, FCFE e retorno, sem dupla contagem."),
        ("7", "Transação", "Mostramos a estrutura, os direitos, as proteções e as diligências necessárias."),
        ("8", "Escolha", "Testamos downside, saída e recomendação: avançar condicionado, negociar ou parar."),
    ]
    seq_data = [[p("Etapa", styles["table_head"]), p("Pergunta que responde", styles["table_head"]), p("Mensagem", styles["table_head"])]]
    for number, step, message in sequence:
        seq_data.append([p(number, styles["table_cell_center"]), p(step, styles["table_cell"]), p(message, styles["table_cell"])])
    seq_table = Table(seq_data, colWidths=[1.4 * cm, 4.0 * cm, 12.2 * cm], repeatRows=1)
    seq_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#D9E2EA")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(seq_table)
    story.append(Spacer(1, 11))
    story.append(p("Regra de construção: o deck não pede que o comitê aceite uma projeção. Ele conduz do problema comprovado à intervenção, da intervenção à conta e da conta às condições que permitem ou impedem a transação.", styles["body"]))
    story.append(PageBreak())

    # References page
    title_block(story, "O que estamos copiando do PEP", "Referências de forma, não de fatos")
    ref_data = [
        [p("Referência", styles["table_head"]), p("O que é replicado na Bemobi", styles["table_head"]), p("Como foi adaptado", styles["table_head"])],
        [p("Vasta", styles["table_cell"]), p("Decisão answer-first, prova antes da alavanca, cascata de retorno e cenários consistentes.", styles["table_cell"]), p("A explicação sobre o vendedor vira diligência sobre a disponibilidade do bloco Otello; não é uma premissa de saída do acionista.", styles["table_cell"])],
        [p("Smart Fit", styles["table_cell"]), p("Funil do macro até a oportunidade específica, fórmula de mercado, entrada versus saída e rotas de saída nomeadas.", styles["table_cell"]), p("O funil chega à penetração de TPV por vertical e aos emissores de contas, não a expansão física de unidades.", styles["table_cell"])],
        [p("Brisanet", styles["table_cell"]), p("Tamanho de mercado com conta, prova na história da própria empresa, governança por KPI e transação com direitos explícitos.", styles["table_cell"]), p("A governança é apresentada como condição contratual a negociar; não se presume controle, assento ou adesão da gestão.", styles["table_cell"])],
    ]
    ref_table = Table(ref_data, colWidths=[3.1 * cm, 7.4 * cm, 7.1 * cm], repeatRows=1)
    ref_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#D9E2EA")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(ref_table)
    story.append(Spacer(1, 13))
    story.append(p("A adaptação central é econômica: a Bemobi não é um LBO. Não existe dívida de aquisição nem tese de desalavancagem. O retorno depende de crescimento de EBITDA, entrega de margem e geração de caixa a partir de capital reinvestido; múltiplo é neutro no caso-base.", styles["body"]))
    story.append(p("As referências definem a arquitetura e o padrão de prova. Todos os fatos, números e limitações continuam sendo específicos da Bemobi e das fontes primárias do repositório.", styles["note"]))

    for index, (group, rows) in enumerate(SLIDE_GROUPS):
        story.append(PageBreak())
        section_table(story, group, rows)

    doc.build(story)
    return OUTPUT


if __name__ == "__main__":
    print(build())
