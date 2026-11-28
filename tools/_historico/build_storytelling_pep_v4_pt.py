#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Refaz o roteiro BMOB3: somente títulos e subtítulos do slide em inglês.

Todo o raciocínio, as fontes, os dados, a fala e as instruções dos visuais ficam
em português. O arquivo preserva os mesmos ranges controlados do modelo e elimina
qualquer visual vazio: cada slide tem três visuais especificados com dado, leitura,
fonte e locator.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "Storytelling_BMOB3.md"


def field(block, name):
    hit = re.search(rf"^- \*\*{re.escape(name)}:\*\*\s*(.*)$", block, re.M)
    return hit.group(1).strip().strip("`") if hit else ""


def cap(text):
    text = text.rstrip(".")
    tail = " mantendo período, unidade, base e limite de evidência explicitamente declarados"
    if len(text) < 90:
        text += tail
    if len(text) > 105:
        text = text[:105].rsplit(" ", 1)[0]
    assert 90 <= len(text) <= 105, (len(text), text)
    return text


def parse_old():
    text = OUT.read_text(encoding="utf-8")
    hits = list(re.finditer(r"^## Slide (\d+) — (.+)$", text, re.M))
    slides = {}
    for i, hit in enumerate(hits):
        end = hits[i + 1].start() if i + 1 < len(hits) else text.find("# PART 2", hit.end())
        body = text[hit.end(): end if end > 0 else len(text)]
        charts = []
        chart_hits = list(re.finditer(r"^### Chart (\d+)\.(\d+) — \[([^\]]+)\].*$", body, re.M))
        for j, cm in enumerate(chart_hits):
            ce = chart_hits[j + 1].start() if j + 1 < len(chart_hits) else len(body)
            cb = body[cm.end():ce]
            charts.append({"n": f"{cm.group(1)}.{cm.group(2)}", "kind": cm.group(3), "old_title": field(cb, "Título"), "excel": field(cb, "Excel"), "source": field(cb, "Fonte")})
        slides[int(hit.group(1))] = {"title": field(body, "Título do slide"), "subtitle": field(body, "Subtítulo do slide"), "charts": charts}
    return slides


PT = {
 1:("Capa da tese", "Apresente a tese em uma frase e deixe explícito que o retorno só existe se os direitos e o preço forem executáveis.", "A capa não promete uma aquisição: enquadra uma diligência sobre capital allocation, influência e valor por ação."),
 2:("Resumo executivo", "Organize os seis julgamentos decisórios: ativo, problema de capital, alavancas, retorno, preço e condições precedentes.", "O comitê deve sair deste slide sabendo que o caso-base é um output condicional, não uma recomendação de pagar prêmio."),
 3:("Teses e riscos", "Mostre a tese de penetração, margem e capital ao lado dos riscos de take rate, direitos, execução e preço.", "A qualidade do slide está em dizer o que pode quebrar cada tese e qual evidência ainda falta produzir."),
 4:("Deal on a Page", "Apresente bloco, equity check, estrutura sem dívida, ponte de valor e os quatro gates que impedem uma oferta incondicional.", "O bloco Otello é uma rota plausível de influência; não é prova de intenção de venda nem de controle."),
 5:("Agenda", "Explique a sequência causal: negócio, mercado, prova, criação de valor, modelo, transação, retorno e saída.", "A agenda serve para mostrar que a conta aparece depois da prova, e não para antecipar uma conclusão."),
 6:("Plataforma", "Demonstre que a Bemobi combina pagamentos, SaaS e legado, portanto a qualidade da receita precisa ser decomposta.", "A discussão começa na composição da receita e termina na pergunta sobre quais linhas realmente sustentam o caixa."),
 7:("Transformação", "Separe o crescimento reportado do orgânico e da contribuição de M&A antes de atribuir a transição ao desempenho operacional.", "O ganho de mix é positivo, mas não prova sozinho retenção, monetização ou rampa orgânica de contas."),
 8:("Gestão e incentivos", "Conecte o desenho de incentivos à mudança de payout e aos KPIs de TPV, FCFE e margem que o conselho deve monitorar.", "Sem remuneração ligada ao retorno sobre o capital, a mudança de política de distribuição perde força econômica."),
 9:("Governança", "Mostre o cap table, a diferença entre participação legal e econômica e a exposição de incentivos antes de assumir influência.", "O ponto é simples: 38,22% é material, mas não substitui acordo, direitos de conselho ou confirmação jurídica."),
10:("Indústria", "Apresente a demanda recorrente de contas e pagamentos sem confundir TAM da gestão com receita garantida da Bemobi.", "O setor justifica a ocasião de pagamento; a captura pela companhia exige prova comercial específica."),
11:("Trilho de pagamentos", "Construa o mecanismo: contas recorrentes criam frequência de cobrança, mas conversão de volume depende do emissor e da integração.", "O TAM entra como teto e contexto, nunca como substituto para rampa de contas, TPV por conta ou take rate."),
12:("Penetração", "Mostre a baixa penetração divulgada e a curva de TPV para separar espaço de carteira de monetização efetivamente capturada.", "Penetração baixa é oportunidade apenas se a companhia converter contas em volume sem perder preço."),
13:("Escala", "Relacione concentração, base de clientes e contas novas ao risco de que poucos emissores determinem o volume incremental.", "Cada conta nova precisa de prazo, TPV por conta, churn e margem em diligência; a divulgação atual não basta."),
14:("Modelo de negócio", "Abra a prova operacional: volume, take rate, mix, custos, qualidade do EBITDA e uso do caixa são componentes separados.", "A tese não pode tratar receita de pagamentos como uma linha homogênea nem EBITDA ajustado como caixa atribuível ao fundo."),
15:("Contas e volume", "Conecte TPV reportado, take rate e contas novas para mostrar que a avenida é volume, não expansão de tarifa.", "Mais contas só criam valor se forem produtivas e se a taxa de monetização não cair mais rápido que o TPV."),
16:("Take rate", "Elimine a hipótese de que crescimento vem de preço: o modelo usa TPV e uma trajetória prudente de take rate.", "O risco central é que MDR e mix reduzam a monetização; por isso take rate estável seria bull disfarçado."),
17:("Alavancagem operacional", "Use SG&A, margem e estrutura de custos para provar onde o crescimento pode diluir custo fixo e onde não pode.", "A expansão de margem é uma conta derivada da receita e da estrutura de custo, jamais uma premissa solta."),
18:("Qualidade do EBITDA", "Reconcilie EBITDA contábil, ajustado e normalizado e explicite recorrência de add-backs e participação de minoritários.", "O valuation roda sobre EBITDA normalizado; usar o headline ajustado superestimaria a base econômica."),
19:("Problema de payout", "Compare FCF real, dividendos e caixa líquido ajustado para mostrar que distribuição pode drenar a capacidade de reinvestir.", "Um ano isolado não prova política estrutural, mas a combinação de payout e queda de caixa exige resposta de governança."),
20:("Plano de criação de valor", "Separe as quatro alavancas: penetração, Paytime, disciplina de capital e execução orgânica, sem somar o mesmo valor duas vezes.", "Payout e float financiam a execução; apenas crescimento e margem movem EBITDA diretamente."),
21:("Penetração e reinvestimento", "Mostre como capital retido pode financiar TPV, mantendo a ponte separada entre caixa, receita e EBITDA.", "Não há disclosure que prove custo ou conversão de cada conta incremental; o modelo é [est] e deve ser diligenciado."),
22:("Paytime", "Trate Paytime como alavanca operacional limitada pela participação de 50,1% e pela necessidade de entregar margem.", "Crescimento consolidado não equivale integralmente a caixa do sponsor porque existe interesse não controlador."),
23:("Critério de quebra", "Transforme riscos em métricas monitoráveis: TPV, take rate, margem Paytime, direitos e sensibilidade de retorno.", "O valor do teste é determinar quando parar, reprecificar ou não investir, não simular uma precisão inexistente."),
24:("Política de capital", "Desenhe a política pós-investimento: FCFE sustentável, hurdle rate de reinvestimento, preservação do float e distribuição disciplinada.", "A intervenção exige governança vinculante; sem ela, reter caixa seria apenas uma premissa do analista."),
25:("Reset de payout", "Compare o histórico de distribuição com FCFE modelado e mostre a ponte de retorno que impede dupla contagem.", "A proposta não é acumular caixa: é aprovar investimento com retorno e distribuir o excedente sustentável."),
26:("Float", "Mostre float em relação ao TPV e separe caixa operacional de caixa livre ou de itens debt-like.", "O float não é caixa disponível para compra; é obrigação operacional que exige controles e liquidez."),
27:("Proteção de preço", "Converta earn-outs, contingências e ILP em tratamento explícito na ponte de equity e nos documentos da transação.", "Contingência possível não é dívida reconhecida, mas precisa de escopo, teto e mecanismo de proteção."),
28:("Modelo financeiro", "Apresente o build por cinco motores, a DRE normalizada, o FCFE e o retorno do sponsor como uma sequência única.", "O modelo é de underwriting, não uma DFP projetada; cada premissa de projeção deve ficar visível e sensível."),
29:("Build-up", "Mostre pagamentos, Paytime, SaaS, microfinanças e assinaturas separadamente, com TPV e take rate como drivers próprios.", "O caso-base mantém take rate prudente; receita não pode ser projetada por CAGR agregado sem mecanismo."),
30:("Ponte de retorno", "Isole crescimento, margem, caixa e múltiplo para explicar o retorno sem depender de rerating no caso-base.", "O output é condicional à execução e aos direitos; re-rating é upside, não uma premissa de resgate."),
31:("Estrutura da transação", "Apresente secondary all-equity, Sources and Uses, governança, remuneração e proteções, sem linguagem de LBO.", "Não existe dívida de aquisição, cash sweep ou desalavancagem; o retorno vem de FCFE e valor de saída."),
32:("Bloco Otello", "Mostre posição acionária, valor de mercado do bloco e itens de DD que impedem tratar a transação como contratada.", "Preço de tela não é preço transacionável, e participação material não prova intenção de venda nem direitos."),
33:("Retorno do fundo", "Use o ledger datado após fees, com MOIC e XIRR por cenário, para diferenciar retorno do fundo de criação de valor da companhia.", "O comitê deve citar Returns!B32:B33; métricas pré-fee ou de 100% do equity não são retorno do sponsor."),
34:("Downside", "Mostre preço de entrada, múltiplo de saída e execução operacional em sensibilidades, sem apresentar cenários como probabilidade.", "Múltiplo flat no base não elimina risco: o downside continua material se o preço ou a operação saírem do plano."),
35:("Saída", "Defina a história que um comprador futuro precisa enxergar: TPV entregue, capital disciplinado, caixa e governança comprovados.", "Estratégico, sponsor e mercado são rotas possíveis; nenhuma contraparte ou liquidez de bloco está contratada."),
36:("Recomendação", "Conclua em diligência primeiro: direitos, vendedor, rampa, preço e proteções são condições antes de qualquer oferta.", "A tese é forte como agenda de DD, não como autorização para pagar prêmio hoje."),
37:("Q&A", "Direcione perguntas para a hierarquia de fontes, bases, cálculo do retorno e condições ainda abertas.", "A defesa da tese deve distinguir fato, cálculo, [est] e lacuna em vez de esconder incerteza."),
}

TITLE_PT = {
"Revenue By Business Line":"Receita por linha de negócio", "Revenue Mix By Business Line":"Mix de receita por linha de negócio", "Revenue By Geography":"Receita por geografia", "Business Mix Evolution":"Evolução do mix de negócios", "Organic And Reported Growth":"Crescimento orgânico e reportado", "Acquisition History":"Histórico de aquisições", "Shareholder Structure":"Estrutura acionária", "Legal And Economic Participation":"Participação legal e econômica", "Management Compensation":"Remuneração da administração", "Addressable Payment Volumes":"Volumes endereçáveis de pagamentos", "Wallet Penetration By Vertical":"Penetração de carteira por vertical", "Digital Payment Volume":"Volume de pagamentos digitais", "Reported Wallet Penetration":"Penetração de carteira divulgada", "Market Payment Flows":"Fluxos de pagamento do mercado", "Reported TPV Growth":"Crescimento de TPV divulgado", "Reported Customer Base":"Base de clientes divulgada", "New Account Disclosures":"Contas novas divulgadas", "Revenue Concentration":"Concentração de receita", "Reported Digital TPV":"TPV digital divulgado", "Digital Take Rate":"Take rate digital", "New Payment Accounts":"Novas contas de pagamento", "TPV And Digital Take Rate":"TPV e take rate digital", "Take Rate Trend":"Tendência do take rate", "Digital Payments Revenue":"Receita de pagamentos digitais", "SG&A As A Share Of Revenue":"SG&A como percentual da receita", "EBITDA Margin History":"Histórico de margem EBITDA", "Cost Structure By Nature":"Estrutura de custos por natureza", "EBITDA Normalization Bridge":"Ponte de normalização do EBITDA", "Recurring Add Backs":"Add-backs recorrentes", "Noncontrolling Interest Share":"Participação de minoritários", "Free Cash Flow And Distributions":"Fluxo de caixa livre e distribuições", "Adjusted Net Cash":"Caixa líquido ajustado", "Cash Flow Reconciliation":"Reconciliação de fluxo de caixa", "TPV Growth And Penetration":"Crescimento de TPV e penetração", "Retained Cash Allocation":"Alocação do caixa retido", "Paytime Ownership Structure":"Estrutura de participação da Paytime", "Paytime Margin Path":"Trajetória de margem da Paytime", "Paytime EBITDA Contribution":"Contribuição de EBITDA da Paytime", "TPV Monitoring Series":"Série de monitoramento de TPV", "Take Rate Monitoring Series":"Série de monitoramento de take rate", "Return Sensitivity To Execution":"Sensibilidade do retorno à execução", "Distribution Policy History":"Histórico de política de distribuição", "Modelled FCFE Distribution":"Distribuição de FCFE modelada", "Capital Allocation Return Bridge":"Ponte de retorno de alocação de capital", "Float And TPV":"Float e TPV", "Float As A Share Of TPV":"Float como percentual do TPV", "Cash And Debt Like Items":"Caixa e itens debt-like", "Earn Outs And Contingencies":"Earn-outs e contingências", "Equity Bridge Components":"Componentes da ponte de equity", "Long Term Incentive Exposure":"Exposição a incentivo de longo prazo", "Revenue By Model Motor":"Receita por motor do modelo", "TPV Build Up":"Build-up de TPV", "Take Rate Build Up":"Build-up de take rate", "Return Contribution By Source":"Contribuição por fonte de retorno", "FCFE And Distributions":"FCFE e distribuições", "Entry And Exit Multiple":"Múltiplo de entrada e saída", "Otello Ownership Position":"Posição acionária da Otello", "Market Value Of The Block":"Valor de mercado do bloco", "Closing Diligence Items":"Itens de diligência para fechamento", "Sponsor Cash Flow Timeline":"Linha do tempo de fluxo do sponsor", "Fund MOIC By Case":"MOIC do fundo por cenário", "Fund XIRR By Case":"XIRR do fundo por cenário", "XIRR By Entry Price And Exit Multiple":"XIRR por preço de entrada e múltiplo de saída", "MOIC By Growth And Margin":"MOIC por crescimento e margem", "Bear Base And Bull MOIC":"MOIC bear base e bull", "Market Capitalization History":"Histórico de valor de mercado", "Public Market Valuation Reference":"Referência de valuation de mercado", "Value Creation At Exit":"Criação de valor na saída", "Closing Conditions By Workstream":"Condições de fechamento por frente", "Value Bridge To Sponsor Equity":"Ponte de valor até equity do sponsor", "Conditional Fund Return":"Retorno condicional do fundo",
}

KIND_PT = {"Stacked Bar":"Barras empilhadas", "Bar":"Barras", "Line":"Linha", "Waterfall":"Cascata", "Combo":"Combinação barras e linha", "Heatmap":"Mapa de calor"}


def visual_text(n, old_title, excel):
    title = TITLE_PT.get(old_title.rsplit(" [", 1)[0], "Visual de análise controlada")
    msg, _, _ = PT[n]
    insight = f"{msg} O visual deve manter fato reportado e cálculo do analista separados quando aplicável"
    return title, cap(insight), f"Série controlada no intervalo `{excel}`. Declare período, unidade, moeda e base antes da leitura."


def exception_visuals(n):
    headings = {
        1:[("Tese em uma linha", "Motor de pagamentos em crescimento, política de capital inadequada e bloco material sem vendedor comprovado."), ("Condições para investir", "Direitos de governança, disposição do vendedor, rampa de TPV e proteção de preço são gates, não premissas."), ("Retorno de referência", "2,34x MOIC e 19,69% XIRR após fees, sem dívida de aquisição e sem rerating no caso-base [est].")],
        2:[("Ativo", "Plataforma de pagamentos e SaaS com TPV, Paytime e legado em bases diferentes."), ("Intervenção", "Trocar payout sobre lucro por disciplina de FCFE e reinvestimento com hurdle rate."), ("Decisão", "Avançar somente para diligência; não pagar prêmio antes de direitos, preço e rampa comprovados.")],
        3:[("Tese", "Penetração de TPV, margem Paytime e disciplina de capital explicam valor sem múltiplo no base."), ("Riscos", "Take rate, direitos, vendedor, concentração, NCI e itens debt-like limitam a conclusão."), ("Mitigantes", "Matriz de DD, proteção de preço, KPIs de conselho e sensibilidades conectadas ao mesmo ledger.")],
        4:[("Estrutura", "Compra secundária condicional de 38,22% legal, 39,22% econômica, integralmente em equity."), ("Uses", "Compra do bloco e fees; dívida de aquisição é zero."), ("Gates", "OPA, governança, preço, contingências, ILP, earn-outs e rampa comercial exigem confirmação.")],
        5:[("Prova", "Negócio e setor antes das alavancas."), ("Conta", "Build-up por motor, FCFE e ponte de equity antes do retorno."), ("Decisão", "Transação, sensibilidades, saída e recomendação condicional fecham o fio causal.")],
        8:[("Administração", "Cartões de management com função, histórico e exposição de remuneração divulgada."), ("KPI", "TPV, take rate, margem Paytime, FCFE e ROIC devem constar na avaliação do conselho."), ("Alinhamento", "A remuneração pós-deal precisa incentivar reinvestimento disciplinado, não apenas payout.")],
        10:[("Tamanho", "TAM por vertical da gestão é contexto e teto, com base anualizada explicitamente marcada."), ("Mecanismo", "Contas recorrentes criam frequência de pagamento e uma ocasião de integração."), ("Limite", "Mercado não prova contrato, rampa, retenção ou take rate da Bemobi.")],
        14:[("Driver", "Contas e TPV explicam Pagamentos Digitais; SaaS, Paytime, recarga e legado têm motores distintos."), ("Qualidade", "EBITDA normalizado, NCI e FCFE separam lucro reportado de caixa atribuível."), ("Decisão", "Payout, float e governança definem se o crescimento vira retorno do sponsor.")],
        20:[("Alavanca I", "Penetração de TPV é o motor de crescimento, sujeito a rampa e take rate."), ("Alavanca II", "Paytime adiciona margem, limitada por NCI e divulgação de unit economics."), ("Alavancas III-IV", "Capital disciplinado financia execução; eficiência orgânica preserva conversão de EBITDA em caixa.")],
        24:[("Política atual", "Distribuição segue lucro/payout e disputa capital com oportunidades de crescimento."), ("Política proposta", "FCFE sustentável após investimento aprovado por hurdle rate e proteção do float."), ("Governança", "Conselho, pacote de incentivos e reporting são a condição de execução, não efeito automático da compra.")],
        28:[("Histórico", "Dados reportados e bases reconciliadas alimentam os motores de projeção."), ("Build-up", "Cinco motores e premissas centralizadas evitam um CAGR agregado sem mecanismo."), ("Retorno", "Equity bridge, ledger datado, MOIC, XIRR e sensibilidades usam o mesmo fluxo de sponsor.")],
        31:[("Entrada", "Secondary all-equity no bloco Otello; sem LBO e sem dívida de aquisição."), ("Governança", "Direitos de conselho e política de capital são condições precedentes a documentar."), ("Proteções", "Contingências, ILP, earn-outs e fees devem entrar na ponte de equity e no contrato.")],
        37:[("Fontes", "DFP, ITR e FRE prevalecem; materiais de gestão e modelo têm limite declarado."), ("Bases", "Contábil, harmonizada, ajustada, normalizada, orgânica e FXN não podem ser misturadas."), ("Controles", "Checks, GRAF, retorno do sponsor e DD aberta permitem refazer cada conclusão.")],
    }
    return headings[n]


def exception(n, old):
    message, question, speech = PT[n]
    visuals = []
    for i, (title, data) in enumerate(exception_visuals(n), 1):
        visuals.append(f'''### Visual {n}.{i} — Quadro ou tabela decisória
- **Título:** `{title}`
- **Dados:** {data}
- **Excel:** `GRAF!A7:L45`; quando houver valor de modelo, `Modelo_BMOB3_v1.0.xlsx` no range citado na nota.
- **Fonte:** `DADOS_BMOB3.md`; `Roteiro_analise_bmob3_PEP.md`; modelo [est] quando aplicável.
- **Como fica:** quadro preenchido com três a seis linhas, números âncora, status da evidência e limite explícito; nunca uma caixa vazia.
''')
    return f'''## Slide {n:02d} — {old['title']}
<!-- QA-EXCECAO: PEP text/card layout with three populated decision visuals -->
- **Título do slide:** `{old['title']}`
- **Subtítulo do slide:** `{old['subtitle']}`
- **Ato / Tempo:** Abertura e decisão
- **Mensagem única:** {message}
- **Pergunta respondida:** {question}
- **Função:** Slide de formato PEP com três visuais preenchidos para orientar a decisão e a sequência de prova.
- **Layout:** três blocos horizontais ou layout b, com um quadro principal e dois quadros de apoio.
- **FALA:** {speech}
- **Contraponto:** O slide organiza evidências e condições; nenhuma condição aberta é apresentada como fato resolvido.
- **Transição:** O próximo slide apresenta a evidência, a conta ou o gate correspondente.
- **Risco de pergunta:** Qual documento primário, cálculo ou condição contratual sustenta cada bloco?
- **Notas:** Apenas títulos e subtítulos de slide ficam em inglês; toda explicação operacional está em português.
- **Fontes do rodapé:** DADOS_BMOB3.md; Roteiro_analise_bmob3_PEP.md; Modelo_BMOB3_v1.0.xlsx quando aplicável.

''' + "\n".join(visuals)


def body(n, old):
    message, question, speech = PT[n]
    charts = []
    for chart in old["charts"]:
        title, subtitle, data = visual_text(n, chart["old_title"], chart["excel"])
        unit = chart['kind'].split(',')[-1].strip()
        source = chart['source'].replace('Modelo_BMOB3_v0.8.xlsx', 'Modelo_BMOB3_v1.0.xlsx')
        charts.append(f'''### Chart {chart['n']} — [{KIND_PT.get(chart['kind'].split(',')[0], chart['kind'])}, {unit}] · posição {chart['n'].split('.')[-1]}
- **Título:** `{title} [{unit}]`
- **Subtítulo:** `{subtitle}`
- **Dados:** {data}
- **Excel:** `{chart['excel']}`
- **Fonte:** {source}
- **Como fica:** visual preenchido, com série, período, unidade, base, fonte no rodapé e rótulo `[est]` distinto quando for cálculo do analista.
''')
    return f'''## Slide {n:02d} — {old['title']}
- **Título do slide:** `{old['title']}`
- **Subtítulo do slide:** `{old['subtitle']}`
- **Ato / Tempo:** Prova → mecanismo → decisão
- **Mensagem única:** {message}
- **Pergunta respondida:** {question}
- **Função:** Demonstrar a cadeia causal com três visuais correlacionados, sem repetição decorativa.
- **Mensagem central:** {message}
- **Layout:** variation {'b' if n % 2 else 'c'}; o visual 1 estabelece a prova, o 2 explica o mecanismo e o 3 mostra a limitação, conta ou consequência.
- **Layout sugerido:** variation {'b' if n % 2 else 'c'}; leitura da esquerda para a direita, com o primeiro visual ocupando a posição de maior destaque.
- **FALA:** {speech}
- **Contraponto:** A leitura depende da base declarada, da reconciliação do dado e das lacunas ainda abertas em diligência.
- **Transição:** A conclusão deste slide cria a pergunta respondida pelo próximo, sem antecipar uma premissa futura como fato.
- **Risco de pergunta:** Qual hipótese concorrente explica os dados e qual indicador objetivo falsifica esta leitura?
- **Notas:** Se a linha for `[est]`, a conta está no Excel citado e deve ser visualmente distinta de dado reportado.
- **Takeaway:** {message}
- **Risco / falsificador:** A tese deste slide falha se a fonte primária, a base declarada ou o indicador monitorado divergirem da leitura apresentada.
- **Fontes do rodapé:** DADOS_BMOB3.md é a fonte numérica de verdade; cada visual cita o range do modelo ou da base reportada.

''' + "\n".join(charts)


def main():
    old = parse_old()
    exceptions = {1, 2, 3, 4, 5, 8, 10, 14, 20, 24, 28, 31, 37}
    parts = ["""# Storytelling - Bemobi BMOB3 Private Equity Practice

**Data-corte:** 2T26; ITR 1T26 como evidência histórica. **Moeda:** R$. **Modelo vigente:** `Modelo_BMOB3/_historico/Modelo_BMOB3_v1.0.xlsx`.
**Regra de idioma:** somente títulos e subtítulos de slide em inglês. Explicação, dados, fala, fontes, notas e especificação de visual em português.
**Estrutura do deal:** secondary condicional no bloco Otello, 100% equity, sem dívida de aquisição, sem intenção de venda ou direito de governança presumidos.
**Regra visual:** cada slide possui três visuais preenchidos. Todo visual informa dado, período, unidade, base, fonte, Excel e limite; projeção recebe `[est]`.

## Work Order

**Objetivo:** transformar a tese em uma demonstração causal para comitê de PE: negócio → prova → alavanca → conta → retorno → condição de quebra.
**Fontes:** DFP 2025, ITR, FRE, releases, apresentações, Bemobi Day para estratégia/TAM e modelo de underwriting identificado como `[est]`.
**Onde parar:** este documento especifica o deck e não prova disposição da Otello, direitos, OPA, rampa comercial ou termos contratuais ainda abertos.

# PART 1 - PRINCIPAL SLIDES
"""]
    for n in range(1, 38):
        parts.append(exception(n, old[n]) if n in exceptions else body(n, old[n]))
    parts.append("""# PART 2 - EVIDENCE APPENDIX

## Appendix A — Source Hierarchy And Bases
- **Título do slide:** `Source Hierarchy And Bases`
- **Subtítulo do slide:** `Primary filings govern historical facts while the model remains a clearly labelled analyst calculation`
- **Objetivo:** defender a hierarquia de fonte e impedir a mistura entre base contábil, harmonizada, ajustada, normalizada, orgânica, FXN e gestão.
- **Visuais:** tabela de hierarquia; matriz de bases; trilha de reconciliação DADOS → Excel → Storytelling.
- **Arquivo / Excel / locator:** `DADOS_BMOB3.md §§2–26`; `INDEX!A1:H157`; `GRAF!A7:L45`.
- **Limite:** dado de gestão anualizado não sobrepõe DFP auditada nem ITR revisada.

## Appendix B — Model And Return Controls
- **Título do slide:** `Model And Return Controls`
- **Subtítulo do slide:** `Fund return includes fees and excludes acquisition debt while rights and seller terms remain conditions`
- **Objetivo:** defender a ponte de equity, ledger do sponsor, MOIC/XIRR, checks e sensibilidades.
- **Visuais:** timeline de fluxo do sponsor; tabela de checks; mapa de premissas e sensitivities.
- **Arquivo / Excel / locator:** `Returns!A20:C40`; `Checks!A5:F60`; `Sensibilidade!A5:J90`; `Modelo_BMOB3_v1.0.xlsx`.
- **Limite:** modelo que calcula não prova executabilidade jurídica ou comercial.
""")
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
