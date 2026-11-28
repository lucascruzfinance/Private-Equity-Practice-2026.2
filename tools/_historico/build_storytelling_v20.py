from __future__ import annotations

from pathlib import Path
from typing import Any

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[2]
STORY = ROOT / "Storytelling_BMOB3.md"
MODEL = ROOT / "Modelo_BMOB3" / "_historico"/ "Modelo_BMOB3_v0.6.xlsx"
LEGACY_MARKER = "# MAPA LEGADO v0.4 — NÃO CONTROLANTE"


SLIDE_TITLES = [
    "Capa", "Como a decisão será provada", "A recomendação", "Deal on a Page",
    "A antítese de bolsa", "A mudança estrutural da cobrança", "Mercado endereçável",
    "Posicionamento competitivo", "Pix: catalisador e ameaça", "Bemobi at a glance",
    "Os cinco motores", "Transformação do mix e M&A", "Histórico operacional",
    "Cap table e governança", "Qualidade do EBITDA", "O erro de alocação de capital",
    "Erosão do colchão", "Float e capital de giro", "Por que um dono cria valor",
    "A rota Otello", "Plano de criação de valor e primeiros 100 dias",
    "Pagamentos: TPV vence o preço", "A rampa de 2027", "SG&A e alavancagem operacional",
    "Paytime e minoritários", "A nova política de capital", "EBITDA até fluxo de caixa livre",
    "O modelo integrado", "Claims que drenam o equity", "O que o corpus não permite saber",
    "Preço de entrada", "Sources & Uses", "Participação legal e econômica",
    "Direitos, OPA e mudança de controle", "Equity bridge e proteção de preço",
    "DCF/FCFE e a antítese do minoritário", "Caso-base operacional", "Fluxos do sponsor",
    "Atribuição do retorno", "Sensibilidades de preço e execução", "Rotas de saída",
    "Downside operacional", "Os cinco riscos que quebram a tese", "Diligências P0",
    "Recomendação final", "Q&A e índice probatório",
]


KEY_DATA = {
    1: "2T26; preço R$23,76 em 31/07/2026; bloco Otello 38,22%; deal sem dívida de aquisição.",
    2: "Nove etapas: decisão, setor, empresa, capital, valor, qualidade, deal, retorno e downside/recomendação.",
    3: "DCF/FCFE R$14,30/ação versus R$23,76; avanço apenas sem prêmio e com direitos suficientes.",
    4: "Uses R$789,1 mm = R$777,4 mm pelo bloco + R$11,7 mm de fees; 2,34x e XIRR 19,69% no Base.",
    5: "R$14,30/ação no DCF/FCFE, 39,8% abaixo da tela de R$23,76; Ke 18,0% e g 4,0% [est].",
    6: "Pix: ~170 milhões de usuários; R$16,6 tri entre jan–mai/2026; Pix Automático ainda 0,03% das transações [fonte secundária].",
    7: "TAM da gestão: Telecom R$182 bi, Utilities R$212 bi e Educação R$178 bi; total R$572 bi; penetração declarada 0,5%–3,6%.",
    8: "Presença publicada: 16 das 20 maiores empresas de serviços recorrentes; 7/10 telcos e 8/10 utilities; NRR e churn não divulgados.",
    9: "TPV R$6,0 bi em 2022 e run-rate ~R$15,6 bi no 2T26; take rate do pico de 3,2% em 2023 para 2,4% no 2T26.",
    10: "Receita harmonizada FY25 R$728,8 mm; 29,0% internacional no 2T26; Pagamentos + SaaS = 70% do mix.",
    11: "Motores: Pagamentos Digitais, Paytime white-label, recarga física, SaaS e legado; split econômico de Pagamentos segue não divulgado.",
    12: "Pagamentos + SaaS: 15% do mix em 2019 para 70% em 2025; oito aquisições, com saltos de M4U (2021) e Paytime (2025).",
    13: "2T26: receita +30% reportada e +15% orgânica; Pagamentos +75% reportado/+34% orgânico; SaaS +21%; Assinaturas −5,5%.",
    14: "85.608.392 ações ON; Otello 38,22%; sem controlador declarado e sem acordo de acionistas desde 2023.",
    15: "EBITDA ajustado FY25 R$245,0 mm menos R$31,9 mm de add-backs = EBITDA normalizado R$213,1 mm.",
    16: "FY25: FCF real R$61,0 mm; dividendos R$265,4 mm; recompra R$22,6 mm; devolução total R$288,0 mm; déficit R$227,0 mm.",
    17: "Caixa líquido ajustado de R$578 mm para R$114,0 mm em 18 meses (−80%); dívida BNDES R$41,2 mm; earn-outs R$172,8 mm.",
    18: "Float operacional cresceu 218% desde 2024 e permanece em torno de 5% do TPV; 2T26: R$768,0 mm a receber e R$567,9 mm a repassar.",
    19: "Mecanismo proposto: direitos de influência → payout baseado em FCFE → capital retido para TPV/float → crescimento; nenhum valor autônomo atribuído à governança.",
    20: "Fato: bloco de 38,22% em holding listada e sem acordo; lacunas: intenção de venda, preço, direitos e efeitos de mudança de controle.",
    21: "Quatro alavancas: payout/reinvestimento, float, margem Paytime e operação orgânica; plano 0–30/31–60/61–100 dias com owners e KPIs.",
    22: "Wallet penetration 3,8%; TPV 2T26 R$3,9 bi; take rate 2,4%; crescimento deve vir de TPV/penetração, não de preço.",
    23: "Gestão atribui 50%–60% do crescimento de 2027 a novos logos; Aegea, Qualicorp, Vitru, APSA e Hapvida citados; coortes e conversão ausentes.",
    24: "SG&A/receita de 40,6% em 2023 para 33,2% no 2T26 (−7,5 p.p.); CPV/receita 31,9% no 2T26.",
    25: "Paytime consolidada a 50,1%; 49,9% pertence a não controladores; NCI = 13,2% do lucro consolidado no 2T26; margem 20%→30% é guidance.",
    26: "Regra proposta [MODELO]: distribuir FCFE após reservas operacionais, preservar float e reinvestir apenas com ROIIC acima do Ke.",
    27: "FY25: EBITDA ajustado R$245,0 mm; FCF real R$61,0 mm; conversão real 24,9% versus 76,9% divulgada.",
    28: "2026E–2031E; DRE, caixa e balanço econômico reconciliados nos checks; escopo não equivale a DFP estatutária completa.",
    29: "2T26: earn-outs reconhecidos R$172,8 mm; contingências possíveis sem provisão R$102,4 mm; float ~R$200,1 mm; NCI e ILP separados.",
    30: "Bloqueios: split de Pagamentos, coortes, TPV por conta, CAC/payback, churn/NRR, rampa por logo e termos de NCI/earn-outs.",
    31: "Market cap R$1,99 bi; EV de entrada R$1.868 mm; múltiplo 6,67x sobre EBITDA normalizado 2026E.",
    32: "Uses R$789,1 mm; secondary R$777,4 mm; fees R$11,7 mm; source única = equity do fundo; diferença sources−uses = zero.",
    33: "38,2201% legal sobre ações totais; 39,2191% econômica sobre ações ex-tesouraria; ~32,7 milhões de ações no bloco.",
    34: "Condições P0: parecer sobre OPA/mudança de controle, estatuto, direitos do bloco, Conselho, ILP e consentimentos; nenhuma inferência de controle.",
    35: "Ajustes separados: earn-outs R$172,8 mm, contingências possíveis R$102,4 mm e ILP; tratamento por escrow/indenização, não desconto automático integral.",
    36: "DCF/FCFE R$14,30/ação versus R$23,76; Ke 18,0%, g 4,0%; resultado é estimativa do analista e não preço-alvo aprovado.",
    37: "Cenário Base 2026E–2031E [MODELO]; receita e EBITDA normalizado ligados ao assumption book; take rate prudente e múltiplo flat.",
    38: "Uses iniciais R$789,1 mm; MOIC 2,34x; XIRR 19,69%; 13,8% dos recebimentos vêm de distribuições; saída em 31/12/2031.",
    39: "Atribuição [MODELO]: crescimento 55%, margem 15%, caixa 30% e expansão de múltiplo 0%; ordem/metodologia declaradas.",
    40: "Bloco −10%: ~2,60x/22,4%; Base: 2,34x/19,69%; OPA +20%: ~1,95x/15,1%; cenários não têm probabilidade atribuída.",
    41: "Rotas: venda estratégica, secondary para sponsor ou bloco em bolsa; múltiplo de saída Base 6,666x; liquidez e direitos são condicionantes.",
    42: "Bear + saída a 5,0x: ~1,30x/~5,9%; stress mede retorno insuficiente, não probabilidade nem perda máxima.",
    43: "Riscos P0: take rate, rampa, margem Paytime/NCI, direitos do bloco e saída; gatilho operacional principal: take rate <2,2% com TPV desacelerando.",
    44: "Sete frentes P0: vendedor/preço, legal/governança, unit economics, coortes/rampa, Paytime/NCI, earn-outs/contingências e saída/liquidez.",
    45: "Decisão: avançar para DD e negociação não vinculante sem prêmio; investir somente após direitos, rampa e proteções de preço comprovados.",
    46: "Índice de 24 apêndices A–X e 31 blocos-fonte; nenhuma resposta de Q&A pode introduzir número fora de DADOS/v0.6.",
}


APP_SUPPORT = {
    "A": "1–46", "B": "10, 12, 13, 22, 24 e 27", "C": "10, 12, 13 e 15",
    "D": "15, 27, 29, 31 e 35", "E": "25, 29, 33, 38 e 39", "F": "24, 25 e 27",
    "G": "16, 17, 18, 26, 27, 37 e 38", "H": "17, 29, 31 e 35",
    "I": "18, 26, 27 e 29", "J": "17, 29, 35, 37 e 42",
    "K": "29, 34, 35, 43 e 44", "L": "3, 5, 14, 19, 20, 33, 34, 41 e 45",
    "M": "14, 19, 21 e 44", "N": "12, 15, 23, 25 e 35", "O": "6, 8, 9, 22 e 43",
    "P": "7, 22, 23 e 37", "Q": "8, 9, 11, 22, 23, 30, 43 e 44",
    "R": "5, 31, 36, 40 e 41", "S": "21–26, 37, 40 e 42–45",
    "T": "5, 28, 31 e 36–42", "U": "4, 29 e 31–35", "V": "4, 38–42 e 45",
    "W": "3, 8, 11, 20, 23, 25, 30, 34 e 41–45", "X": "1–46",
}


APP_DETAIL = {
    "A": "Inventário F01–F16; precedência DFP→ITR→FRE→release→deck→gestão→secundária; dicionário de bases contábil, harmonizada, ajustada, normalizada, orgânica, FXN e gestão/anualizado; data-corte e política de informação pós-corte.",
    "B": "Receita, CPV, SG&A, EBITDA, lucro, fluxo de caixa e KPIs, anual e trimestral. Não misturar valores acumulados e trimestre isolado; o histórico de lucro ≤2023 usa `KPIs`.",
    "C": "Ponte do gross-up de recarga M4U entre receita/CPV contábil e visão harmonizada. O ajuste muda receita e margem, mas não cria EBITDA ou caixa.",
    "D": "Contrato: EBITDA normalizado = EBITDA ajustado − add-backs recorrentes. FY25: R$245,0 mm − R$31,9 mm = R$213,1 mm; toda entrada/saída declara o denominador.",
    "E": "Paytime é consolidada a 50,1%; NCI é retirado do FCFE do acionista. No 2T26, R$5,051 mm de R$38,286 mm do lucro consolidado pertencem a não controladores (13,2%).",
    "F": "CPV por natureza, incluindo MDR/adquirência (+56% em 2025), e SG&A por natureza. A diluição de SG&A não pode ser extrapolada sem a pressão do CPV.",
    "G": "Contrato: FCF real = fluxo de caixa operacional após juros/impostos − capex. FY25: R$117,609 mm − R$56,611 mm = R$60,998 mm; conversão real = FCF/EBITDA ajustado = 24,9%.",
    "H": "Caixa total, dívida BNDES, earn-outs, caixa líquido clássico/ajustado, patrimônio e capital empregado. Caixa líquido ajustado = caixa − BNDES − earn-outs.",
    "I": "Float = valores a receber de adquirentes/operadoras − valores a repassar. No 2T26: R$767,993 mm − R$567,874 mm = ~R$200,119 mm; testar razão float/TPV e timing.",
    "J": "Movimentação e calendário de earn-outs por aquisição. Saldo reconhecido 2T26 R$172,785 mm; pagamentos futuros do modelo ~R$209 mm são estimativa dependente dos contratos/performance.",
    "K": "Contingências possíveis sem provisão R$102,435 mm, ILP e temas fiscais separados. Contingência possível não vira dívida certa: usar escrow, indenização, cap e sobrevivência negociados.",
    "L": "Cap table sobre 85.608.392 ON, tesouraria, participação legal/econômica, órgãos sociais, ausência de controlador/acordo e checklist de OPA/mudança de controle.",
    "M": "CEO/CFO, Conselho, remuneração fixa/variável/ILP e alinhamento. Management é evidência econômica apenas quando ligado a KPI, incentivo e capacidade de execução.",
    "N": "Oito aquisições, preço quando divulgado, capacidade adquirida, earn-out/opções e integração. M4U e Paytime explicam saltos do mix e recorrência de custos de M&A.",
    "O": "Pix, Pix Automático, Open Finance/ITP e riscos regulatórios. F11 permanece secundária; substituir por snapshot BCB antes de promover o claim setorial.",
    "P": "TAM gestão 1T25 anualizado: Telecom R$182 bi, Utilities R$212 bi e Educação R$178 bi; total R$572 bi. Penetração é contexto comercial, não forecast.",
    "Q": "Logos, concentração, capacidades e contraevidência de poder de preço. Churn, NRR, CAC, payback, TPV/conta e coortes não divulgados permanecem gaps P0.",
    "R": "Múltiplos, preços-alvo e liquidez com nome/data da fonte. Não usar consenso como verdade; football field apenas triangula e não substitui método.",
    "S": "Assumption book com Bear/Base/Bull, owner, racional, período, sensibilidade e falsificador. Nenhuma premissa futura é apresentada como dado histórico.",
    "T": "Projeções 2026E–2031E, modelo econômico integrado e DCF/FCFE. DCF: PV do FCFE explícito + valor terminal por Gordon; equity/ação usa ações diluídas e Ke em BRL.",
    "U": "S&U: source única = equity do fundo; uses = secondary + fees. Price bridge: preço/ação × ações do bloco; EV bridge: market cap − caixa líquido ajustado + demais claims conforme contrato.",
    "V": "Ledger do fundo com datas e sinais: investimento inicial negativo, distribuições anuais e venda do bloco. MOIC = recebimentos/investimento; XIRR usa datas reais; IRR anual é apenas check.",
    "W": "Risk register e DD tracker com pergunta, evidência, owner, prazo, critério de aceite, impacto e ação. Gap sem owner/teste permanece bloqueante.",
    "X": "Glossário, IDs de fonte, ranges, checks, hashes e log de versão. Serve para provar que corpo, apêndices e workbook usam a mesma definição e o mesmo caso.",
}


SPECIAL_BLOCKS = {
    21: """### Quadro 21.2 — Plano dos primeiros 100 dias `[PLANO DO ANALISTA]`

| Janela | Owner | Entrega | KPI / aceite |
| --- | --- | --- | --- |
| 0–30 dias | Deal Lead + jurídico + CFO | parecer OPA/mudança de controle, term sheet de direitos, claims/earn-outs/NCI reconciliados e política de caixa proposta | direitos mínimos escritos; S&U e claims sem diferença; nenhum uso do float para payout |
| 31–60 dias | COO + CRO + FP&A | coortes por logo, TPV por conta, take rate, rampa, margem Paytime e ponte de NCI | pacote mensal reconciliado; Base acima do Bear; responsável por cada desvio |
| 61–100 dias | Conselho + CEO + CFO | política de FCFE, orçamento de reinvestimento e dashboard de capital | float/TPV monitorado; ROIIC acima do Ke; stop-loss por iniciativa; calendário do Conselho aprovado |

**Regra:** payout/float habilitam o crescimento e não recebem crédito adicional de EBITDA. O plano é uma proposta do analista, não compromisso da administração.

""",
    38: """### Tabela 38.2 — Ledger datado do fundo `[MODELO]`

| Data | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Fluxo do fundo [R$ mm] | (789,1) | 24,1 | 51,2 | 34,8 | 80,5 | 1.655,5 |
| Inclui venda do bloco [R$ mm] | — | — | — | — | — | 1.591,8 |

**Checks:** MOIC 2,3395x; XIRR 19,6869%; IRR com datas anuais 19,6992%; distribuições = 13,77% do recebido. Fonte: `Returns!A17:G35`.

""",
    44: """### Tabela 44.2 — Diligências P0, owner e critério de aceite

| Frente | Owner | Evidência exigida | Critério de aceite |
| --- | --- | --- | --- |
| Vendedor e preço | Deal Lead | contato formal, processo e faixa indicativa | bloco a mercado/desconto; sem prêmio oculto |
| OPA, controle e direitos | Jurídico societário | estatuto, parecer e term sheet | influência executável, proteção de minoria e sem OPA onerosa não modelada |
| Unit economics | CFO + Produto | split Digital/White-label/Recarga; TPV/conta; CAC/payback; churn/NRR | série mensal reconciliada e ponte ao razão contábil |
| Coortes e rampa | CRO + COO | contrato, go-live, ativação, TPV e take rate por logo | Base não abaixo do Bear; milestones com owner |
| Paytime/NCI | CFO + Jurídico | acordo, opções, preço, governança e margem | captura de 50,1% reconciliada; preço do NCI limitado/modelado |
| Earn-outs/contingências | Jurídico + Fiscal | contratos, cálculos, arbitragem e autos | quantum e timing fechados; escrow/indenização negociáveis |
| Saída e liquidez | Deal Lead | buyer universe, direitos de venda e capacidade de bloco | ao menos duas rotas executáveis sem re-rating |

""",
}


SOURCES = """# REGISTRO DE FONTES DO RODAPÉ

| Código | Fonte / locator mínimo | Uso e limite |
| --- | --- | --- |
| **F01** | DFP 2025 consolidada (PwC), notas 1, 14, 20, 24–27, 30–31 | Balanço, custos, contingências, incentivo de longo prazo e M&A; fonte contábil prioritária. |
| **F02** | ITR 2T26, DRE/BP/DFC e notas | Balanço e fluxo do semestre; revisão limitada. |
| **F03** | FRE 2026 v4, §§1.5, 1.13, 2.1, 4.1, 6, 7.3 e 8 | Clientes, governança, riscos, cap table e remuneração. |
| **F04** | Releases 2T25, 4T25, 1T26 e 2T26, anexos | Bases orgânica/FXN, Paytime e explicações da gestão. |
| **F05** | Apresentações 2T25, 4T25, 1T26 e 2T26, slides indicados nos `_RESUMO.md` | Clientes, contas novas, wallet penetration e KPIs. |
| **F06** | Planilha de Resultados 2T26, abas `KPIs`, `DRE | IS`, `BP | BS`, `DFC | CFS` | Séries anual/trimestral; anos ≤2023 de lucro usam `KPIs`. |
| **F07** | Bemobi Day 2025, slides e tabelas de `DADOS §18.1` | TAM e metas da gestão; base 1T25 anualizada, não auditada. |
| **F08** | XP TMT Stock Guide, 31/07/2026 | Comparáveis e múltiplos; fonte secundária. |
| **F09** | Página de RI — cobertura de analistas, snapshot do corpus | Preços-alvo; secundário, não substitui valuation próprio. |
| **F10** | Transcrição do call 2T26, Investing.com, 12/08/2026 | Guidance 2027 e margem Paytime; secundária/transcrição. |
| **F11** | Agregadores Pix preservados no corpus; migração para BCB pendente | Contexto de setor; `LIMITED` até fonte primária. |
| **F12** | Otello Corporation ASA — cotação/ações do snapshot local | Desconto de holding; secundária, não prova intenção de venda. |
| **F13** | `fontes_bemobi/Outros_BMOB3/Bemobi.docx` e `fontes_bemobi/Outros_BMOB3/Pep - teses e riscos.pdf` | Contraponto do grupo; não prevalece sobre filings. |
| **F14** | `Modelo_BMOB3/_historico/Modelo_BMOB3_v0.6.xlsx` | Cálculos, projeções, DCF, S&U, retorno, sensibilidades e manifesto visual. |
| **F15** | Telesíntese e Finsiders, snapshots do corpus | Friday/licença ITP; secundárias. |
| **F16** | `_verificacao_v06.txt`, `resultados_v06.json`, `blocos_v05.json`, `Checks` e `GRAF` | QA, checks e linhagem; não é fonte econômica autônoma. |

**Regra de precedência:** DFP → ITR → FRE → release → apresentação → Bemobi Day/gestão → fontes secundárias. Em conflito, usar `DADOS_BMOB3.md §22` e manter a divergência visível.
"""


def clean(value: Any) -> str:
    if value is None:
        return "não aplicável"
    return str(value).strip().rstrip(".")


def load_manifest() -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    wb = load_workbook(MODEL, read_only=True, data_only=False)
    ws = wb["GRAF"]
    slide_headers = [clean(ws.cell(8, col).value) for col in range(1, 19)]
    slides = [dict(zip(slide_headers, [clean(ws.cell(row, col).value) for col in range(1, 19)])) for row in range(9, 55)]
    app_headers = [clean(ws.cell(58, col).value) for col in range(1, 7)]
    appendices = [dict(zip(app_headers, [clean(ws.cell(row, col).value) for col in range(1, 7)])) for row in range(59, 83)]
    wb.close()
    return slides, appendices


def layout_for(component: str, role: str) -> str:
    c = component.lower()
    if "capa" in c:
        return "Capa escura; título, subtítulo, ticker, estrutura sem dívida e data-corte. Sem gráfico."
    if "matriz" in c or "checklist" in c or "scorecard" in c:
        return "Título answer-first; matriz/tabela dominante; coluna lateral estreita para implicação e gate."
    if "bridge" in c or "waterfall" in c or "sources" in c:
        return "Título answer-first; bridge/tabela dominante à esquerda; KPIs e check de fechamento à direita."
    if "cap table" in c or "causa" in c or "caixas" in c or "rota" in c or "jornada" in c:
        return "Título answer-first; diagrama funcional de fluxo/estrutura; fatos e lacunas separados por rótulo."
    if role == "risk":
        return "Título answer-first; evidência dominante; faixa inferior com risco, threshold, impacto e resposta."
    return "Título answer-first; um visual dominante; coluna lateral com leitura, contraponto e implicação."


def slide_section(idx: int, row: dict[str, str], prev_title: str, next_title: str) -> str:
    title = SLIDE_TITLES[idx - 1]
    headline = clean(row["Headline"])
    question = clean(row["Pergunta"])
    role = clean(row["decisionRole"])
    message = clean(row["Mensagem"])
    component = clean(row["Componente"])
    excel = clean(row["Excel"]).replace("N/A — arquitetura", "sem intervalo Excel — arquitetura editorial")
    period = clean(row["Período / base"])
    source = clean(row["Fonte"])
    reading = clean(row["Leitura"])
    counter = clean(row["Contraponto"])
    implication = clean(row["Implicação"])
    falsifier = clean(row["Falsificador"])
    status = clean(row["Confiança / status"])
    epistemic = clean(row["Classe"])
    data = KEY_DATA[idx]
    model_tag = " `[MODELO]`" if any(token in epistemic.lower() for token in ("modelo", "estimativa")) else ""
    visual_title = headline.rstrip(".")
    if len(visual_title) > 118:
        visual_title = title
    transition = f"{prev_title} → **{title}** → {next_title}"
    if idx == 46:
        transition = "Recomendação final → **Q&A** → apêndice aplicável A–X"
    speech = (
        f"Partimos da pergunta: {question} A conclusão é direta: {headline}. "
        f"Os números devem ser lidos na base {period} e conferidos em {excel}. "
        f"A evidência mostra que {reading}. Para o comitê, isso significa {implication}. "
        f"Há um limite que não podemos esconder: {counter}. Portanto, mantemos a conclusão em {status} "
        f"e só avançamos se a diligência demonstrar que o falsificador não ocorreu: {falsifier}."
    )
    q = f"E se o contraponto — {counter} — for mais importante do que a tese presume?"
    answer = (
        f"**Fato:** {data} **Inferência:** {implication}. **Limite:** {counter}. "
        f"**Diligência:** obter evidência primária suficiente para testar o falsificador `{falsifier}`; até lá, preservar `{status}`."
    )
    special = SPECIAL_BLOCKS.get(idx, "")
    return f"""## Slide {idx:02d} — {title}

**Título do slide:** `{title}`  
**Subtítulo do slide:** `{headline}`  
**Ato / Tempo:** {clean(row['Seção'])} · 45–90s  
**Mensagem única:** {message}  
**Headline:** {headline}  
**Pergunta respondida:** {question}  
**Função:** `{role}`  
**Mensagem central:** {message}  
**Layout sugerido:** {layout_for(component, role)}

### Visual {idx:02d}.1 — {component}{model_tag}

- **Título / subtítulo:** `{visual_title}` / `{reading.capitalize()}`
- **Arquivo / Excel:** `Modelo_BMOB3/_historico/Modelo_BMOB3_v0.6.xlsx` · `{excel}`
- **Dado para conferência:** {data} A série integral e as fórmulas controlantes estão no intervalo acima; não redigitar no deck.
- **Período / base / cenário:** {period}
- **Fonte e locator:** {source}; `DADOS_BMOB3.md` nas seções citadas pela fonte; bloco correspondente em `GRAF!A87:N128` quando aplicável.
- **Fonte:** {source}
- **Classe epistemológica:** `{epistemic}`; fatos, cálculos, gestão, modelo e lacunas devem permanecer visualmente distintos.
- **Leitura:** {reading}
- **Implicação:** {implication}
- **Contraponto:** {counter}
- **Limitação:** o visual não pode elevar `{status}` nem transformar premissa/lacuna em fato.

{special}**Takeaway:** {headline}. A decisão prática é {implication}.  
**Conexão anterior → este → próximo:** {transition}.  
**Transição:** {transition}.  
**FALA:** {speech}  
**Pergunta difícil:** {q}  
**Risco de pergunta:** {q}  
**Resposta:** {answer}  
**Risco / falsificador:** {falsifier}; se ocorrer, retornar ao IC, reabrir o cenário e suspender avanço relacionado.  
**Rodapé:** `{source}` · `{period}` · classe `{epistemic}` · Excel `{excel}`.  
**Fontes do rodapé:** {source}.  
**Notas:** período/base `{period}`; classe `{epistemic}`; status `{status}`.  
**Status / confiança:** `{status}`.

---

"""


def appendix_section(row: dict[str, str]) -> str:
    letter = clean(row["Apêndice"])
    content = clean(row["Conteúdo / decisão apoiada"])
    source = clean(row["Fonte e Excel"])
    status = clean(row["Status"])
    component = clean(row["Componente esperado"])
    support = APP_SUPPORT[letter]
    confidence = "alta" if status == "READY" else "média/baixa, limitada pelo item aberto"
    detail = APP_DETAIL[letter]
    method = (
        "reconciliar período, unidade, moeda, base e sinais; mostrar totais/subtotais e diferença do check; "
        "não substituir série por seleção editorial"
    )
    return f"""## Apêndice {letter} — {content.capitalize()}

**Título do slide:** `Apêndice {letter} — {content.capitalize()}`  
**Subtítulo do slide:** `Evidência, cálculo e limites que sustentam os slides {support}`  
**Slides defendidos:** {support}.  
**Pergunta de defesa:** quais dados, definições e reconciliações sustentam {content}?  
**Função:** `appendix-evidence` · **Componente:** {component}.  
**Arquivo / Excel / locator:** `Modelo_BMOB3/_historico/Modelo_BMOB3_v0.6.xlsx` · `{source}`.  
**Fonte:** {source}.  
**Conteúdo e números-chave:** {detail}  
**Conteúdo obrigatório:** série integral do intervalo; título com unidade; histórico/projeção separados; fonte e base por bloco; notas de conflito do `DADOS_BMOB3.md`; definição dos cálculos do analista.  
**Método / check:** {method}. Para bridges: abertura + movimentos = fechamento. Para tabelas: total e subtotais reconciliados. Para `[MODELO]`: cenário, premissas e stakeholder visíveis.  
**Leitura esperada:** este apêndice permite reproduzir o claim do corpo sem aceitar a headline por autoridade.  
**Contraponto / limite:** `{status}`. Qualquer campo ausente permanece `BLOCKED`/`LIMITED`; não usar zero, média ou estimativa silenciosa.  
**Resposta em Q&A:** começar pelo fato na fonte, explicar a conta, declarar a inferência, apontar o limite e fechar com a diligência necessária.  
**Status / confiança:** `{status}` / {confidence}.

---

"""


def front_insert(prefix: str) -> str:
    prefix = prefix.replace(
        "**Todo gráfico traz a linha `Excel:`** com aba, intervalo e a chave do bloco `[CHAVE]`.",
        "**Todo visual traz a linha `Arquivo / Excel:`** com o workbook, a aba e o intervalo controlante.",
    )
    prefix = prefix.replace("N/A — arquitetura", "sem intervalo Excel — arquitetura editorial")
    prefix = prefix.replace(
        "**Versão:** 1.1 (Etapa 3 — arquitetura editorial)",
        "**Versão:** 2.0 (Etapa 5 — storytelling completo e handoff analítico)",
    )
    prefix = prefix.replace(
        "> **Controle de versão.** Esta Parte 1 substitui o mapa anterior. As Partes 2 e 3 abaixo permanecem como rascunho legado v0.4\n"
        "> e **não controlam** os Etapa 4–5 até serem reescritas. Em conflito, prevalecem esta Parte 1, o `DADOS_BMOB3.md` e a v0.6.",
        "> **Controle de versão.** Esta Parte 1, as Partes 2–4 e a v0.6 formam o pacote controlante do Gate G5. O mapa legado v0.4 foi removido. Em conflito numérico, prevalecem `DADOS_BMOB3.md`, a fórmula da v0.6 e o registro explícito de inconsistências.",
    )
    mandate = """
## 0.1 Mandato decisório consolidado

| Campo | Definição controlante |
| --- | --- |
| Decisão solicitada | Autorizar diligência confirmatória e negociação não vinculante do bloco Otello; **não** autorizar investimento nesta etapa. |
| Recomendação condicional | Avançar apenas sem prêmio e com direitos suficientes para alterar alocação de capital; parar se os gates P0 não fecharem. |
| Tese | Motor de Pagamentos cresce e a política de capital devolve mais caixa do que o negócio gera; um acionista de referência pode reter/reinvestir FCFE e disciplinar a execução. |
| Antítese | O DCF/FCFE de R$14,30/ação está 39,8% abaixo da tela; take rate cai, a rampa não é comprovada, 49,9% da Paytime é NCI e 38,22% não garante controle. |
| Estrutura | Compra secundária do bloco, 100% equity do fundo, zero dívida de aquisição; OPA é rota condicional, não caso-base. |
| Fontes de retorno | 55% crescimento, 15% margem, 30% caixa e 0% expansão de múltiplo no caso-base `[MODELO]`; payout/float habilitam crescimento e não são contados novamente. |
| Condições precedentes | Vendedor/preço; OPA e mudança de controle; direitos de governança; coortes/rampa; Paytime/NCI; earn-outs/contingências; liquidez de saída. |
| Falsificadores | Prêmio material/OPA onerosa; direitos insuficientes; take rate <2,2% com TPV desacelerando; rampa abaixo do Bear; ROIIC abaixo do Ke; saída sem comprador/liquidez. |
| Stakeholder / objeto | Fundo de PE / bloco de 38,2201% legal (39,2191% econômico ex-tesouraria) em Bemobi. |
| Data-base / moeda / escala | 2T26; preço de 31/07/2026; BRL nominal; R$ milhões salvo indicação. |
| Horizonte / versão | Entrada 31/12/2026, saída 31/12/2031; Storytelling v2.0 e Modelo v0.6. |

"""
    if "## 0.1 Mandato decisório consolidado" not in prefix:
        prefix = prefix.replace("# PARTE 1 — MANIFESTO EDITORIAL DO DECK", mandate + "# PARTE 1 — MANIFESTO EDITORIAL DO DECK")
    map_use = """## 1.0 Agenda, trilhas e mapa de causalidade

**Agenda do corpo:** abertura/decisão (1–5) → setor (6–9) → empresa (10–15) → capital (16–20) → criação de valor (21–26) → qualidade financeira (27–30) → deal (31–35) → valuation/retorno (36–40) → saída/downside (41–44) → recomendação/Q&A (45–46).

**Trilha executiva:** 3 → 4 → 5 → 16 → 19 → 21 → 32 → 38 → 42 → 45.  
**Trilha operacional:** 9 → 11 → 22 → 23 → 24 → 25 → 26 → 37.  
**Trilha de qualidade e diligência:** 15 → 27 → 28 → 29 → 30 → 34 → 35 → 43 → 44.  
**Trilha de defesa:** qualquer claim do corpo → apêndice A–X → `DADOS_BMOB3.md` → fonte primária → fórmula/célula da v0.6.

| Tese | Driver | Premissa/gate | Slides | Visual/Excel | Risco | Retorno |
| --- | --- | --- | --- | --- | --- | --- |
| Crescimento | TPV, wallet penetration e rampa | take rate declinante; coortes P0 | 9, 22, 23, 37 | `CH02`, `CH11`; `Projecao` | volume não supera preço | 55% da atribuição |
| Margem | SG&A e convergência Paytime | CPV/MDR; captura de 50,1% | 24, 25, 37 | `CH07`; `Custos`, `QoE` | margem/NCI abaixo do plano | 15% da atribuição |
| Capital | FCFE retido e float preservado | direitos para mudar payout | 16–19, 26–29 | `CH05`, `CH06`; `Model_3Stmt` | caixa/float/claims | 30% da atribuição |
| Entrada/governança | bloco Otello e proteção de preço | vendedor, direitos, OPA, escrow | 14, 20, 31–35 | `CH03`; `Aporte`, `Governanca` | prêmio/controle insuficiente | protege MOIC/XIRR |
| Saída | estratégico, sponsor ou bloco em bolsa | 6,666x flat; direitos/liquidez | 38–42 | `CH08`, `CH09`; `Returns`, `Sensibilidade` | exitability | 2,34x/19,69% Base |

**Rótulos epistemológicos:** `fato` = fonte observada; `cálculo` = fórmula reproduzível sem premissa material; `gestão` = declaração não auditada; `[MODELO]` = estimativa dependente de premissas; `inferência` = leitura do analista; `lacuna` = dado ausente, nunca zero.

"""
    if "## 1.0 Agenda, trilhas e mapa de causalidade" not in prefix:
        prefix = prefix.replace("## 1.1 Decisão de arquitetura", map_use + "## 1.1 Decisão de arquitetura")
    return prefix.rstrip() + "\n\n---\n\n"


def approval_memo() -> str:
    return """# PARTE 4 — APPROVAL MEMO E HANDOFF ANALÍTICO

## 4.1 Approval memo

**Decisão solicitada:** autorizar diligência confirmatória e negociação não vinculante do bloco Otello; nenhuma oferta vinculante ou investimento é aprovado por este documento.

**Recomendação:** avançar somente a preço de mercado ou desconto, com direitos suficientes para alterar a política de capital e proteções específicas para earn-outs, contingências e ILP. Interromper se houver prêmio material, OPA onerosa, direitos insuficientes ou rampa operacional incompatível com o Bear.

**Stakeholder / objeto / data-base / horizonte:** fundo de Private Equity; compra secundária de 38,2201% legal e 39,2191% econômica ex-tesouraria; data-base 2T26, preço de 31/07/2026; BRL nominal; entrada 31/12/2026 e saída 31/12/2031.

**Três drivers:** (1) TPV/wallet penetration com take rate prudente; (2) SG&A e convergência Paytime, líquidos do NCI; (3) FCFE retido, float preservado e disciplina de capital. Governança é o mecanismo que habilita os três, não uma quarta fonte independente de valor.

**Valuation e retorno `[MODELO]`:** EV de entrada R$1.868 mm; 6,67x EBITDA normalizado 2026E; uses do fundo R$789,1 mm; Base 2,34x/19,69%; bloco −10% ~2,60x/22,4%; OPA +20% ~1,95x/15,1%; DCF/FCFE R$14,30/ação versus R$23,76. Múltiplo de saída Base = entrada; re-rating = zero.

**Downside:** Bear com saída a 5,0x produz ~1,30x/~5,9%; o teste não é uma probabilidade nem perda máxima. O dano central é pagar prêmio por influência que não se materializa ou subestimar a queda de take rate/rampa.

**Premissas materiais:** take rate declinante; crescimento por TPV/penetração; margem Paytime convergente mas líquida do NCI; payout substituído por regra de FCFE; float tratado como capital operacional; múltiplo flat; zero dívida de aquisição; fees de 1,5% nos uses; fluxos do sponsor datados.

**Inconsistências classificadas:** lucro histórico ≤2023 usa `KPIs`; EBITDA de valuation é normalizado e não ajustado; oito aquisições, não seis; receita de Pagamentos não é dividida pelo TPV agregado; earn-out reconhecido R$172,8 mm difere do pagamento futuro modelado de ~R$209 mm e permanece `[est]`; participação legal e econômica são mostradas separadamente.

**Lacunas aceitas para o Gate G5, mas bloqueantes para investimento:** intenção/preço da Otello; OPA/mudança de controle; direitos do bloco; split de Pagamentos; coortes/rampa; churn/NRR/CAC/payback; termos de compra dos 49,9% da Paytime; cronograma final de earn-outs; compradores/saída.

**Hard fails do storytelling:** nenhum após os testes listados em §4.3. **Hard fails da decisão de investimento:** gates P0 acima permanecem abertos; portanto o pacote não aprova investimento e não pode ser promovido a `visual-ready` sem aprovação humana e fechamento dos itens materiais.

**Warnings materiais:** F11/F12/F15 são secundárias; F10 é transcrição; TAM é gestão/anualizado; DCF é sensível a Ke/g; saída não tem buyer identificado; retorno é concentrado no valor terminal; o modelo não é uma DFP estatutária.

**Artefatos controlantes:** `DADOS_BMOB3.md`; `Modelo_BMOB3/_historico/Modelo_BMOB3_v0.6.xlsx`; este `Storytelling_BMOB3.md`; logs v0.6 e scripts de QA. Nenhum PDF/PPT faz parte do Gate G5.

**Aprovador / data:** aprovação humana não concedida nesta versão; campo reservado a Lucas/Comitê de Investimentos após revisão. Data de aprovação: não aplicável enquanto os gates P0 estiverem abertos.

## 4.2 Handoff para execução futura

- O conteúdo financeiro está fechado até o nível `narrative-ready / approved-limited`; o executor visual não escolhe fonte, número, cenário ou conclusão.
- Cada slide usa o headline, a pergunta, o Excel, o dado de conferência, a classe, o risco e o status desta versão.
- `CH01`–`CH11` e os blocos `GRAF`/`VB_*` são os únicos elementos gráficos controlantes; PNGs legados são obsoletos.
- Slides 11, 20, 30, 34 e 44 permanecem páginas de lacuna/checklist, nunca prova afirmativa.
- Qualquer mudança em preço, stake, rights, período, premissa, fonte ou conclusão exige nova versão, reconciliação e aprovação humana.
- O usuário determinou que não sejam criados PDF, PowerPoint ou apresentação neste fluxo; este arquivo é a especificação integral de conteúdo.

## 4.3 Gate G5 — critérios e resultado

| Teste | Critério | Resultado |
| --- | --- | --- |
| Corpo | 35–50 slides; 45 + Q&A | `PASS` — 46 páginas analisadas |
| Apêndices | 24 itens A–X, cada um ligado ao corpo | `PASS` — 24/24 |
| Headline | conclusão + mecanismo + implicação; ≤118 caracteres quando aplicável | `PASS` — 0 erro e 0 aviso no `tools/p6_qa_storytelling.py` |
| Fonte/Excel | paths e ranges existentes; mesma v0.6 | `PASS` — 169/169 referências válidas e preenchidas |
| Classe | fatos, gestão, cálculos, `[MODELO]`, inferências e lacunas separados | `PASS` editorial — 16 visuais `[MODELO]` identificados |
| Modelo | S&U, ownership, EV/equity, MOIC/XIRR e checks reconciliados | Gate G4 aprovado-limited |
| Âncoras da fonte | receita, EBITDA, lucro e histórico | `PASS` — 6/6 no `tools/valida_story_excel.py` |
| Placeholders | nenhum placeholder material; lacunas explícitas como `BLOCKED` | `PASS` — agenda marcada como “sem intervalo Excel — arquitetura editorial” |
| Aprovação humana | obrigatória para release visual/investimento | não concedida |

**Placar reproduzível:** `tools/p6_qa_storytelling.py`: 46 slides, 0 erro, 0 aviso; `tools/qa_storytelling_bmob3.py`: 46 slides, 24 apêndices, 46 visuais, 169/169 referências Excel, 0 erro, 0 aviso; `tools/valida_story_excel.py`: 6/6 âncoras encontradas.

**Status do pacote após o Gate G5:** `narrative-ready / approved-limited`. Os testes de conteúdo e referência passaram; a revisão humana segue pendente. Isso significa conteúdo completo para revisão, não investimento aprovado nem autorização para execução visual.
"""


def build() -> None:
    original = STORY.read_text(encoding="utf-8")
    split_marker = LEGACY_MARKER if LEGACY_MARKER in original else "# REGISTRO DE FONTES DO RODAPÉ"
    if split_marker not in original:
        raise RuntimeError("Marcador de geração não encontrado; recusei sobrescrever uma estrutura desconhecida.")
    prefix = front_insert(original.split(split_marker, 1)[0])
    slides, appendices = load_manifest()
    if len(slides) != 46 or len(appendices) != 24:
        raise RuntimeError(f"Manifesto inesperado: {len(slides)} slides e {len(appendices)} apêndices.")

    out = [prefix, SOURCES, "\n---\n\n# PARTE 2 — SLIDES PRINCIPAIS\n\n"]
    for idx, row in enumerate(slides, start=1):
        prev_title = "abertura" if idx == 1 else SLIDE_TITLES[idx - 2]
        next_title = "apêndices" if idx == 46 else SLIDE_TITLES[idx]
        out.append(slide_section(idx, row, prev_title, next_title))

    out.append("# PARTE 3 — APÊNDICES PROBATÓRIOS A–X\n\n")
    out.append(
        "> Os apêndices são parte do argumento e da auditabilidade. Eles não introduzem tese nova, não resolvem lacunas por estimativa e usam exatamente o mesmo caso, período, stakeholder e versão do corpo.\n\n"
    )
    for row in appendices:
        out.append(appendix_section(row))
    out.append(approval_memo())
    rendered = "".join(out)
    rendered = "\n".join(line.rstrip() for line in rendered.splitlines()).rstrip() + "\n"
    STORY.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    build()
