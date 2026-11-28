# Storytelling — Bemobi BMOB3 Private Equity Practice (deck final)

**Versão:** 27/11/2026 — **registro do deck entregue** `Apresentacao_BEMOBI_PEP_2026_vFinal.pdf` (raiz, 19 páginas) e do modelo
final `Modelo_BMOB3.xlsx` (raiz; é o `Modelo_BMOB3 v5.xlsx` do grupo).
**Data-cut:** 3Q26 nos slides de empresa (release 3T26) e 2Q26 no modelo · preço de referência R$23,76 (31/07/2026) ·
**Moeda:** R$ nominal, formato numérico inglês no deck.
**Deal:** compra secundária do bloco Otello (38,22% legal, 39,22% econômico), 100% equity do fundo, sem dívida de aquisição.
**Teses:** `TESES_BMOB3.md` (revisão 27/11/2026). **Ordem das teses no deck final:** 1 Consolidation Platform · 2 Recurring
Payments · 3 Cross-Selling · 4 Tier-1 Wallet Share. A escada da TIR no modelo continua volume → preço → margem → capital; só a
ordem de apresentação mudou.

<!-- QA-DESVIOS: deck final entregue pelo grupo; títulos e subtítulos transcritos como estão no PDF, mesmo quando passam dos limites da /legenda -->

## Work Order

- **Objetivo:** registrar, slide a slide, o que o deck final diz, de onde sai cada número (célula do Excel ou fonte) e o que ainda
  precisa ser corrigido antes da banca.
- **Entregável:** 19 slides (capa, agenda, 15 de corpo, Deal at a Glance, Q&A). Texto do deck em inglês; notas em português.
- **Fontes:** `Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`; `Modelo_BMOB3.xlsx` (v5); `DADOS_BMOB3.md`; Estatuto Social
  (`fontes_bemobi/Outros_BMOB3/Estatuto_Social_Bemobi.pdf`); `outputs/QA_Stress_Test_Bemobi.pdf` (perguntas da banca).
- **Onde parar:** o registro não altera o PDF. O que diverge do modelo fica na tabela abaixo, com a correção sugerida.
- **Teste de aceite:** cada número do deck reconciliado com uma célula do v5, ou marcado como fonte externa ou `[A PRODUZIR]`.

## ⚠ Errata do deck entregue

| Slide | O que está no PDF | O que o modelo final (v5) dá | Correção |
|---|---|---|---|
| **18** Returns by Scenario | `Bear + capital levers · 325 · 6.0x · 1.1x · 2.0%` | **677 · 6.33x · 2.7x · 22.0%** (`Returns!D25:I25`; operacional 2.80x / 20.4%) | trocar a linha (é a correção já combinada pelo grupo) |
| **18** Notes | `Bear = 20% entry premium, bear operations, exit at 6.0x` | bear do v5: sem prêmio na entrada (`Scenarios!E20` = 0), saída 5% abaixo do múltiplo de entrada (`E19` = −5% → 6.33x), drivers bear em `E46:I54` | `Bear = no entry premium, bear operations, exit at 6.33x (5% below entry); Bull = 10% entry discount, exit at 7.33x. Base exits at the 6.67x entry multiple, no multiple expansion.` |
| **3** Expected Returns | `the bear case returns 1.10x and 2.0%, so commercial diligence is the gate` | bear 2.72x / 22.0% | `the bear case still returns 2.7x and 22.0%, so the downside sits in entry price and governance, not in operations` (ver nota de calibração abaixo) |
| **4** Take-Rate risk | `a bear take rate alone cuts standalone IRR to 16.2%` | no v5 o take rate bear (2.28% → 2.15%) fica **acima** do base (2.20% → 2.00%); isolado, **sobe** o standalone para 18.0% (`Scenarios!E129`, recalculado 27/11) | trocar por um teste que ainda vale: `a 20% entry premium cuts the IRR to 19.7%` (`Scenarios!I132`) ou tirar o número |
| **4** Margin risk | `bear costs alone take standalone IRR from 17.3% to 13.1%` | custos bear do v5 (30.4% → 28%) ficam **abaixo** dos do base (31.5% → 29.5%); isolados, sobem o standalone para 19.3% (`Scenarios!E130`) | trocar por `an exit at 5.0x cuts the IRR to 19.6%` (`Scenarios!I133`) ou tirar o número |
| **15** caixa de IRR | `IRR from margin thesis (T2)` | Cross-Selling é a tese 3 | `(T3)` |
| **11** escada | interação `+0.2` | `Teses!I36 − F36 − G36 − H36` = 1.86 − 0.44 − 1.09 − 0.22 = **+0.11 p.p.** | `+0.1` (o total 24.4% não muda; hoje o +0.2 fecha o arredondamento) |

**Nota de calibração do bear (para a banca).** No v5 os drivers do bear ficaram entre o standalone e o caso com as teses: TPV bear
+26.5% em 2027 contra +22% do base standalone; take rate bear 2.28% contra 2.20%; custos bear abaixo dos do base. O "bear" passou a
ser "as teses entregam menos", não "o negócio piora". Defesa: o caso base do fundo usa drivers bull (`Build-Up!H11:H12`), e o bear
mede a entrega parcial das teses. Ataque provável: "um bear 2.4 p.p. abaixo do base não é stress". Resposta: os testes que doem
estão no preço de entrada (prêmio de 20% → 19.7%), no múltiplo de saída (5.0x → 19.6%) e na **OPA do Estatuto** (abaixo).

**Risco fora do deck: OPA do Estatuto (Arts. 42–44).** Quem atinge 25% das ações tem de lançar OPA por todas as demais, ao maior
entre a máxima de 12 meses e 120% do maior preço pago em 6 meses (Art. 43). O bloco de 38,22% passa do gatilho. O v5 tem o módulo
(`Deal!C63:F95`), **desligado no caso base** (`Deal!F65` = 0). Ligado, a R$34,80 (máxima de 12 meses digitada em `Deal!F72`) e
com adesão de 100%: OPA de R$1.765 mm, cheque de R$2.580 mm, TIR com as teses **18,1% / 2,35x** (estrutura 1) ou **14,9% / 2,06x**
(estrutura 2, OPA voluntária), e free float abaixo do mínimo do Novo Mercado (recalculado no Excel em 27/11). As exceções do §5 do
Art. 43 não cobrem a compra privada do bloco. **Resposta para a banca:** a entrada é condicionada a uma dispensa da OPA aprovada
em assembleia, ou a compra fica abaixo de 25% `[A PRODUZIR: parecer jurídico sobre a dispensa]`.

**Outros pontos já apontados no `QA_Stress_Test_Bemobi.pdf` (não alteram número do modelo):**
- Clientes Tier-1: slide 7 "12 of the 15", 3T26 da empresa "16 of 20", slides 4 e 17 "7 of 10 telcos and 8 of 10 utilities". São
  universos diferentes; usar uma frase só e citar a evolução.
- Caixa líquido: slide 3 usa R$114 mm (ajustado, 2T26, depois de earn-outs; `DADOS §10.2`); slide 5 mostra (179) em 2025 (4T25).
  Conceitos e datas diferentes; rotular.
- Slide 5: free float 54.1%, Ripper 5.1% e 83.3 mm de ações divergem do FRE 2026 §6.1 (Ripper 6,12%, SPX 5,02%, free float
  48,09%, 85,6 mm ON); market cap R$2.1bn a R$24.66 (19/11) diverge do modelo (R$1,982 mm a R$23.76, 31/07); beta 1.56 não é o do
  modelo (beta observado 5 anos 0.11 em `WACC!E11`, não usado; Ke 18% `[est]`).
- Participação: 38.22% legal (slide 3) e 39.2% econômica (slide 18): a diferença vem das ações em tesouraria.
- Os números de 3Q26 (TPV R$4.6bn, crescimento orgânico, ponte de caixa, 7AZ, Paytime R$28.8 mm) vêm do release 3T26, que ainda não
  está em `fontes_bemobi/` nem no `DADOS_BMOB3.md` `[A PRODUZIR: baixar release e apresentação 3T26 do RI e registrar no DADOS]`.

# PART 1 — SLIDES

## Slide 01 — Cover
<!-- QA-EXCECAO: cover -->
- **Slide title:** `Private Equity Practice 2026.2`
- **Slide subtitle:** `Investment Thesis`
- **Key message:** capa. João Mendes, Camila Pires, Lucas Cruz, Julia Soares; mentores Fernando Varella e Fernando Maia.

## Slide 02 — Agenda
<!-- QA-EXCECAO: menu -->
- **Slide title:** `Agenda`
- **Key message:** I. Executive Summary · II. Bemobi · III. Industry · IV. Value Creation (a Consolidation Platform · b Recurring
  Payments · c Cross-Selling on the Installed Base · d Tier-1 Wallet-Share Expansion) · V. Transaction.

## Slide 03 — Executive Summary
<!-- QA-EXCECAO: menu -->
- **Slide title:** `Executive Summary`
- **Slide subtitle:** `The asset works only if governance pays out cash instead of profit and funds the float with receivables`
- **Ato / Tempo:** Abertura · ~1:30 (sugestão)
- **Key message:** comprar o bloco Otello a mercado, sem dívida, para mudar a política de capital; quatro teses levam a TIR de
  17.3% para 24.4%.
- **Layout:** formato PEP de seis linhas (Considerations | Description).

| Consideration | Texto do slide (resumo) | Excel / fonte |
|---|---|---|
| Objective | 38.22% Otello block for R$ 789.1 million, 100% fund equity | `Deal!F44:F47` |
| The Asset | revenue R$ 728.8 mm, normalized EBITDA R$ 213.0 mm (2025), TPV R$ 4.6 bn in 3Q26, 3.8% wallet penetration | `Build-Up!F24`, `F42`, `G54`; release 3T26 |
| The Problem | R$ 288 mm returned vs R$ 61 mm real FCF (2025); adjusted net cash R$ 114 mm | `DADOS §9`, `§10.2` |
| Value Creation | 17.3% → 24.4%: Tier-1 +1.4 · Recurring +1.1 · Cross-Selling +2.7 · Consolidation +1.9 p.p. | `Atribuição TIR!F9:I9`, `Teses!I34:I36` |
| Transaction | R$ 23.76/share, 6.67x normalized EBITDA 2026E, EV R$ 1,868.3 mm, entry 1 Jan 2027 | `Deal e Retornos!E11:E19` |
| Expected Returns | 24.4% / 3.01x, 2032 exit at the entry multiple, gain ~R$ 1.6 bn; **bear a corrigir: 2.7x / 22.0%** | `Teses!I34:I35`, `Returns!H25:I25` |

- **Speech:** "Bemobi sits inside Brazil's largest billers and grows payments above thirty percent, but last year it paid out 288
  million against 61 million of real free cash flow. We buy Otello's 38 percent at the market price, 6.7 times normalized EBITDA,
  with no debt. Four theses take the return from 17 to 24 percent, and none of them needs the multiple to expand."
- **Counterpoint:** a tese inteira depende de governança que um bloco de 38% não garante sozinho.
- **Transition:** "Here is how each thesis contributes and what can break it."
- **Likely question:** *"Is 24.4% with or without the capital levers?"* → com; sem elas, 22.5% / 3.1x.
- **Footer sources:** Bemobi DFP 2025; release 3T26; FRE 2026; Modelo_BMOB3.xlsx.

## Slide 04 — Thesis & Risks
<!-- QA-EXCECAO: menu -->
- **Slide title:** `Thesis & Risks`
- **Slide subtitle:** `Base case delivers 3.0x / 24.4% IRR with no leverage and no multiple expansion; each risk is tied to a trackable KPI`
- **Ato / Tempo:** Abertura · ~1:30
- **Key message:** quatro teses com nível de confiança (pizzas) contra quatro riscos com probabilidade.
- **Layout:** formato Vasta: teses à esquerda, riscos à direita.

| Tese (slide) | Números | Excel | Risco (slide) | Números | Excel / status |
|---|---|---|---|---|---|
| Consolidation Platform | 6.7x vs ~10.1x Paytime; Paytime R$101 mm (11% da receita 2026E); alavancas +1.9 p.p. | `Teses!E14`, `Build-Up!G19`, `Teses!I36` | M&A Pricing & Earn-out | earn-outs R$173 mm (2027–31E); opções sobre 49,9% | `Deal!F30`, `Scenarios!E55:I56` ✓ |
| Recurring Payments | TPV R$15.2bn → R$44.5bn; payments + Paytime 49% → 68%; receita = 39% do ganho de R$1.66bn; +1.1 p.p. | `Build-Up!G10`, `M10`; `Returns!E34`, `D40` | Take-Rate Compression & Float | 2.6% → 2.2%; NWC R$226 → R$513 mm; **"16.2%" não reproduz no v5** | `Build-Up!F12:M12` ✓ · `Scenarios!E129` ✗ |
| Cross-Selling | SaaS R$183 → 334 mm; Paytime R$101 → 203 mm; margem 31% → 42%; +2.7 p.p. | `Build-Up!G20:M20`, `G19:M19`, `G43:M43` | Margin Delivery & Legacy Decay | +11 p.p. de margem; **"13.1%" não reproduz no v5**; Subscriptions −5%, Microfinance −2% a.a. | `Scenarios!E130` ✗ · `E50:I51` ✓ |
| Tier-1 Wallet Share | 7/10 telcos, 8/10 utilities; 3.8% → ~11%; +1 p.p. ≈ R$4bn TPV ≈ R$86 mm | `Build-Up!G54:M59` | Account Ramp & Concentration | TPV 2026E +39% depende de ramp | `Build-Up!G11` ✓ |

- **Speech:** "Each thesis moves one line of the model. Consolidation is the price gap: we enter at 6.7 times a company that paid
  10 for Paytime, and we put its idle capital to work. Recurring payments carry volume while take rate eases. Cross-selling is the
  largest, 2.7 points, because each new real of revenue costs half the SG&A of today. Wallet share is the room: Bemobi handles under
  4 percent of what its clients bill."
- **Counterpoint:** as pizzas de confiança são julgamento do grupo, não conta do modelo.
- **Transition:** "Who is the company behind this block."
- **Likely question:** *"Why is consolidation a thesis if you model no acquisition?"* → o capital que financia a consolidação é
  medido; aquisição só soma abaixo de ~4.65x (`Teses!E207`).
- **Notes:** ver correções da tabela inicial (16.2% e 13.1%).
- **Footer sources:** release 3T26; DFP 2025; Modelo_BMOB3.xlsx (Build-Up, Teses, Returns, Scenarios).

## Slide 05 — Bemobi at a Glance
- **Slide title:** `Bemobi at a Glance`
- **Slide subtitle:** `From app distribution via telcos to the payments layer for Brazil's largest recurring billers`
- **Ato / Tempo:** Empresa · ~1:30
- **Key message:** a Bemobi virou uma plataforma de pagamentos; receita e TPV crescem, take rate cai, caixa líquido encolhe.
- **Layout:** quadro lateral (overview, cap table, key stats) + 4 gráficos (variação a).

### Chart 5.1 — [combo bar + line, R$ million and %] · top center
- **Title:** `Net Revenue and EBITDA Margin`
- **Data:** receita 328 · 556 · 541 · 607 · 729 (2021–25); margem EBITDA ajustada 36.9% · 32.4% · 32.6% · 33.0% · 33.6%
- **Excel:** `Historical` (receita harmonizada); 2025 = `Build-Up!F24`, `F39`
- **Source:** Company's IR. Nota do slide: margem normalizada 2025 = 29.2% (`Build-Up!F43`).

### Chart 5.2 — [100% stacked bar, %] · top right
- **Title:** `Revenue Breakdown`
- **Data:** Subscription 56.2% → 28.5%; Payments 10.5% → 39.2%; SaaS 24.0% → 21.4%; Microfinance 9.2% → 10.9% (2021 → 2025)
- **Source:** Company's IR (`DADOS §3`).

### Chart 5.3 — [combo bar + line, R$ million and %] · bottom center
- **Title:** `Digital Payments: TPV vs. Take Rate`
- **Data:** TPV 6,000 · 6,400 · 8,300 · 10,916 (2022–25); take rate 3.0% · 2.9% · 2.5% · 2.6%
- **Excel:** `Build-Up!F10`, `F12` (2025) · **Source:** Company's IR.

### Chart 5.4 — [combo bar + line, R$ million and x] · bottom right
- **Title:** `Leverage`
- **Data:** dívida líquida (430) · (552) · (478) · (578) · (179) (2021–25); dívida líquida/EBITDA (3.6x) … (0.7x)
- **Source:** Company's IR. Caixa líquido ajustado 4T25 = R$179 mm; no 2T26 = R$114 mm (slide 3).

- **Speech:** "Five years ago subscriptions were 56 percent of revenue; today payments are the largest line. Revenue more than
  doubled to 729 million. Take rate fell from 3.0 to 2.6 percent while TPV almost doubled. And the net cash that was 578 million
  in 2024 fell to 179 by year end: the dividend policy is eating the balance sheet."
- **Counterpoint:** quadro "Key Stats" usa data e base diferentes do modelo (ver correções).
- **Transition:** "How the business actually earns."
- **Footer sources:** Company's IR; Fundamentus, Investing.com, MarketScreener (19/11/2026).

## Slide 06 — Business Model Explained
- **Slide title:** `Business Model Explained`
- **Slide subtitle:** `SaaS puts Bemobi inside the client's app and WhatsApp, where the bill is delivered and paid. From there, every payment routed through Bemobi earns a fee, and better conversion leads clients to buy more journeys`
- **Ato / Tempo:** Empresa · ~1:30
- **Key message:** SaaS abre a porta, Pagamentos monetiza; um alimenta o outro.
- **Layout:** fluxo de uma conta de R$100 (esquerda) + flywheel (direita).

### Visual 6.1 — [process flow, R$] · left
- **Title:** `The Journey of a R$100 Phone Bill`
- **Data:** conta ilustrativa; take rate 3Q26 2.4% → R$97.60 à telco, R$2.40 à Bemobi; float ~5 dias. SaaS 21% e Payments 39% da
  receita (2025A); resto: Subscriptions 28%, Microfinance 11%, Paytime a partir de 2026.
- **Source:** Company's IR; team elaboration. Rótulo "illustrative".

### Visual 6.2 — [flywheel, text] · right
- **Title:** `Why Each Line Feeds the Other`
- **Data:** Payments + SaaS 60% → 70% da receita (2025 → 3Q26); 12 das 15 maiores empresas de serviço recorrente rodam o ciclo.
- **Source:** Company's IR (3T26).

- **Speech:** "Take a 100-real phone bill. Bemobi built the app or the WhatsApp flow where it arrives, routes the payment to the
  cheapest rail, retries if it fails, and keeps 2.40. The SaaS fee is paid even if the bill isn't; the payment fee grows with
  tariffs and bill count. Better conversion makes the client buy more journeys."
- **Counterpoint:** o flywheel é qualitativo; a prova numérica está nos slides 12 e 14.
- **Transition:** "And the clients are already inside."

## Slide 07 — Strong Client Expansion Throughout 2025
- **Slide title:** `Strong Client Expansion Throughout 2025`
- **Slide subtitle:** `12 of the 15 largest recurring-service companies in Brazil are Bemobi clients for SaaS & payments solutions`
- **Key message:** base Tier-1 em telecom, utilities, educação e saúde, +8 grandes clientes de Pagamentos em 2025.
- **Layout:** matriz de logos por vertical + coluna "2025 Wins".
- **Data:** Telecom (TIM, Claro, Vivo, Unifique, Nio, Alloha, +168) · Utilities (Energisa, Neoenergia, Equatorial, Enel, Copel,
  Light) · Education (Salta, +377) · Healthcare (Unimed). 2025 Wins: Telcel, Vero, Enel Chile, Sabesp, Farias Brito, YDUQS, Inspira,
  Hapvida.
- **Source:** Company's IR. Nota: só players privados.
- **Speech:** "Twelve of the fifteen largest private recurring billers already use Bemobi, and in 2025 alone eight large clients
  started paying through it, from Sabesp to Hapvida."
- **Likely question:** *"12 of 15 or 16 of 20?"* → universos diferentes; a evolução (12/15 → 16/20 no 3T26) é positiva.
- **Transition:** "The bills they collect are growing, and how they get paid is changing."

## Slide 08 — Industry Overview
- **Slide title:** `Industry Overview`
- **Slide subtitle:** `Essential bills grow steadily, but how Brazilians pay them is shifting fast: legacy bill rails fell from 49% to 12% of transactions in a decade`
- **Ato / Tempo:** Setor · ~1:30
- **Layout:** 3 gráficos lado a lado.

### Chart 8.1 — [bar, R$ billion] · left
- **Title:** `Telecom Gross Revenue` · **Data:** 238 · 242 · 259 · 273 · 276 · 319 · 338 (2019–25), CAGR 6%
- **Source:** Conexis Brasil Digital.

### Chart 8.2 — [combo bar + line, R$ trillion and billion] · center
- **Title:** `Bill Payments via Banks` · **Data:** valor 2.28 → 4.41 R$ tri (2015–25); volume 3.2 → 2.7 bi
- **Source:** Banco Central do Brasil, Estatísticas de Meios de Pagamento.

### Chart 8.3 — [100% stacked bar, %] · right
- **Title:** `Share of Transactions by Payment Method` · **Data:** 2015, 2019, 2022, 2025; Pix 0 → 31.2% → 55.5%; convênios +
  boleto + cheque 49% → 12%
- **Source:** Banco Central do Brasil.

- **Speech:** "The bills themselves are steady: telecom revenue grows 6 percent a year and bank bill payments reached 4.4 trillion.
  What changes is the rail. Ten years ago half of transactions went through checks, boletos and bank agreements; today 12
  percent. Pix alone is 55 percent. Whoever orchestrates the rails captures the shift."
- **Counterpoint:** Pix barateia o trilho e pressiona o take rate (risco do slide 4).
- **Transition:** "How big is the pool Bemobi can reach."

## Slide 09 — Addressable Market
- **Slide title:** `Addressable market`
- **Slide subtitle:** `Bemobi taps a R$1tn bill-payment market; the base case only requires lifting wallet share from 3.8% to ~11% in existing Tier-1 accounts`
- **Layout:** caixas aninhadas TAM / SAM / SOM.
- **Data (cálculo do grupo, `[est]`):** TAM R$1.0 tri/ano de contas essenciais (telecom ~318 + energia ~275 + água ~80 + educação,
  saúde e outros ~330) × ~2.2% = **R$22bn**; SAM = R$15.2bn ÷ 3.8% ≈ R$400bn × 2.2% = **R$8.8bn**; SOM = TPV 2032E R$44.5bn ×
  2.2% = **R$1.0bn** (✓ 44.5 × 0.022 = 0.98).
- **Excel:** `Build-Up!G55`, `M10`, `M56` · **Source:** Company's IR, Safra, Conexis, ANEEL, PwC/Acende Brasil; team elaboration.
- **Speech:** "Essential recurring bills in Brazil add up to a trillion reais a year. The accounts Bemobi already serves bill 400
  billion. Our case needs 44 billion of that by 2032, about one bill in nine."
- **Counterpoint:** o SAM é congelado no nível de 2026E; com as contas crescendo, a fatia de saída seria menor (~8% `[est]`).
- **Transition:** "Now the four theses, starting with the price we pay."

## Slide 10 — 1 Consolidation Platform (the asset)
- **Slide title:** `Consolidation Platform: buying the consolidator below what it pays for its assets`
- **Slide subtitle:** `Every deal added a vertical or product, and Paytime adds growth on top of organic with margin room to capture`
- **Ato / Tempo:** Tese 1 · ~1:30
- **Layout:** a (4 visuais).

### Visual 10.1 — [timeline list, text] · top left
- **Title:** `Every deal opened a vertical or a product` · **Data:** M4U e Tiaxa (2021), 7AZ e Agenda Edu (2023), NomoWave/Wave Tech
  (2024), Paytime (2025); 7AZ 100% comprada no 3Q26 (R$18 mm). `DADOS §16` lista 8 aquisições (inclui Friday e Celer).

### Chart 10.2 — [clustered bar, % YoY] · top right
- **Title:** `M&A adds on top of organic growth` · **Data:** 3Q26 orgânico × com Paytime: TPV +41% × +58%; receita +15% × +31%;
  EBITDA aj. +27% × +38% · **Source:** release 3T26 `[A PRODUZIR no DADOS]`.

### Chart 10.3 — [clustered bar, %] · bottom left
- **Title:** `Margin room inside the acquired asset` · **Data:** margem bruta 72% × ~40%; margem EBITDA 37% × ~25% (Bemobi ex-Paytime ×
  Paytime, 3Q26; Paytime derivada de R$28.8 mm de receita e ~R$7 mm de EBITDA) · rótulo `~` = cálculo do grupo.

### Chart 10.4 — [bar, x] · bottom right
- **Title:** `The fund buys the platform cheaper than the platform buys` · **Data:** 6.7x (entrada do fundo, 2026E) × 10.1x (Paytime)
- **Excel:** `Deal e Retornos!E19`, `Teses!E14`.

- **Speech:** "Every acquisition opened a vertical or a product, and Paytime alone doubles revenue growth this quarter, from 15 to
  31 percent. It still runs at 25 percent EBITDA margin against 37 in the core, so there is margin to capture. And we enter the
  platform at 6.7 times, below the 10 times it paid for Paytime."
- **Counterpoint:** o múltiplo da Paytime inclui as opções sobre 49,9% e EBITDA anualizado `[est]`.
- **Likely question:** *"Will you keep buying at 10x?"* → não; o teste de bolt-on mostra que só soma abaixo de ~4.65x.
- **Transition:** "And the cash to do it is already there."

## Slide 11 — 1 Consolidation Platform (the account)
- **Slide title:** `Consolidation Platform: buying the consolidator below what it pays for its assets`
- **Slide subtitle:** `Bemobi's operations fund dividends, buyouts and growth at the same time, leaving the balance sheet intact. That idle capital is the fund's lever: putting it to work adds return before any new acquisition is made.`
- **Layout:** 2 cascatas.

### Chart 11.1 — [waterfall, R$ million] · left
- **Title:** `Cash pays dividends, M&A and growth at the same time` · **Data:** caixa 2Q26 328 → +70 (EBITDA − capex) −43 (capital de
  giro e impostos) −18 (7AZ) −17 (JCP) −1 → caixa 3Q26 319 (✓ soma) · **Source:** release 3T26.

### Chart 11.2 — [waterfall, % IRR] · right
- **Title:** `Capital levers add IRR without new deals` · **Data:** 22.5% → +0.4 caixa ocioso → +1.1 cessão do float → +0.2 BNDES →
  +0.2 interação → 24.4%
- **Excel:** `Teses!E34:I36` (0.44 · 1.09 · 0.22; interação real **+0.11**, ver correções) · eixo começa em 20%.

- **Speech:** "In one quarter the business generated 70 million, paid taxes and working capital, bought out 7AZ and paid JCP, and
  cash barely moved. That capital sits idle. Paying out the idle cash, assigning the float receivables and drawing the cheap BNDES
  line add 1.9 points of IRR, before any acquisition."
- **Counterpoint:** cessão e BNDES são passivo na companhia; a saída devolve −R$247 mm ao fundo; o MOIC cai de 3.10x para 3.01x.
- **Transition:** "The second thesis: what the bills are paid with."

## Slide 12 — 2 Recurring Payments (the account)
- **Slide title:** `Recurring Payments: a higher-value mix driving growth`
- **Slide subtitle:** `Bills Brazilians already pay every month are moving to digital rails, and Bemobi earns on each one. As take rate eases, volume carries revenue, and Pix Automático opens the next wave of recurring payments`
- **Ato / Tempo:** Tese 2 · ~1:30
- **Layout:** 3 gráficos lado a lado.

### Chart 12.1 — [combo bar + line, R$ billion and %] · left
- **Title:** `TPV and Take Rate` · **Data:** TPV 10.9 · 15.2 · 19.5 · 24.1 · 29.0 · 34.2 · 39.3 · 44.5 (2025–32E); take rate 2.6% →
  2.2% · **Excel:** `Build-Up!F10:M10`, `F12:M12` · **Source:** team estimates `[est]`, projeção em cor distinta.

### Chart 12.2 — [bar, R$ million] · center
- **Title:** `Payments Revenue` · **Data:** 286 → 957 (2025–32E), CAGR 19% (✓ (957/286)^(1/7) − 1 = 18.8%)
- **Excel:** `Build-Up!F13:M13`.

### Chart 12.3 — [bar, million transactions] · right
- **Title:** `Pix Automático Adoption` · **Data:** 0.1 (set/25) · 0.9 (jan/26) · 8.9 (set/26) milhões de transações por mês (9.7x);
  ~1 mil → 14 mil empresas cobrando (fim-25 → ago/26); 0.12% de todas as transações Pix (set/26)
- **Source:** Banco Central do Brasil (dados abertos do Pix; Estatísticas de Pagamentos de Varejo 1S26).

- **Speech:** "TPV triples to 44.5 billion by 2032. We do not assume price goes up: take rate eases from 2.6 to 2.2 percent, and
  payments revenue still grows 19 percent a year. Pix Automático is the next wave: nine million transactions a month, nearly ten
  times January, and still a tenth of a percent of Pix."
- **Counterpoint:** o Pix Automático também deixa banco e biller se conectarem sem orquestrador.
- **Transition:** "Why the biller keeps paying Bemobi."

## Slide 13 — 2 Recurring Payments (why it holds)
- **Slide title:** `Recurring Payments: a higher-value mix driving growth`
- **Slide subtitle:** `Billers want bills paid on time at the lowest cost, and payers want to set them once and forget. Bemobi runs every rail behind one integration, so it gets paid whichever rail the payer picks, and keeps the mandate month after month.`
- **Layout:** diagrama de fluxo (esquerda) + tabela de trilhos (direita).
- **Visual 13.1 — `Where Bemobi Sits in a Recurring Bill`:** consumidor → orquestração Bemobi (Pix Automático, Pix biométrico,
  cartão em arquivo, débito, NuPay, retentativa, roteamento) → biller; três receitas na mesma conta: take rate, SaaS, float.
- **Visual 13.2 — `Why Bills Move to Digital Rails`:** boleto × débito × cartão recorrente × Pix Automático (ação do pagador, custo,
  liquidação, cobertura, retentativa). +10–20 p.p. de eficiência de cobrança (gestão, sem base declarada: quadro de texto).
- **Source:** Company's IR; team elaboration.
- **Speech:** "Bemobi is rail-agnostic: whatever the payer picks, it gets paid, and once a mandate is enrolled it renews every
  month. The watch item is price: cheaper rails win volume but cap the fee."
- **Transition:** "Third thesis: selling more to the same clients."

## Slide 14 — 3 Cross-Selling (the white space)
- **Slide title:** `Cross-Selling Turns the Installed Base Into Margin`
- **Slide subtitle:** `Bemobi serves most of Brazil's largest telcos and utilities, yet most buy only one or two products. Selling SaaS and Paytime to them lifts EBITDA margin from 31% to 42% by 2032E.`
- **Ato / Tempo:** Tese 3 · ~1:30
- **Visual 14.1 — `White space inside the installed base`:** matriz vertical × produto; 11 de 25 células vendidas, 14 abertas
  (mapeamento do grupo a partir de releases; rotular "team mapping").
- **Chart 14.2 — `New engines outgrow the legacy` [clustered bar, R$ million]:** 2026E → 2032E: Payments 345 → 957 (+19% a.a.);
  SaaS 183 → 334 (+11%); Paytime 101 → 203 (+12%); Microfinance 81 → 72 (−2%); Subscriptions 194 → 143 (−5%)
  · **Excel:** `Build-Up!G18:M22`.
- **Speech:** "Most of these clients buy one or two products. Payments, SaaS and Paytime grow 11 to 19 percent a year while the
  legacy lines shrink, and they are sold through the same Tier-1 relationship."
- **Counterpoint:** a receita de SaaS e Paytime cresce igual no standalone; a tese 3 reivindica só a margem, não a receita.
- **Transition:** "That revenue arrives with little new SG&A."

## Slide 15 — 3 Cross-Selling (the account)
- **Slide title:** `Cross-Selling Lifts EBITDA Margin 11pp and Turns It Into Cash`
- **Slide subtitle:** `New products double revenue on the same clients while SG&A (39% → 27.5%) and COGS (32% → 27.5%) shrink as a share of sales: EBITDA reaches R$725mm at 42% by 2032E, +2.7pp of IRR.`
- **Layout:** d (2 em cima, 1 embaixo) + caixas.

### Chart 15.1 — [stacked bar, R$ million and %] · top left
- **Title:** `Revenue more than doubles on a much lighter SG&A base` · **Data:** receita 729 → 1,709; SG&A 39% → 27.5%; R$39 de SG&A
  por R$100 de receita (2025) × R$19 por R$100 de receita nova (ΔSG&A 184 ÷ Δreceita 980)
- **Excel:** `Build-Up!F24:M24`, `F35:M36`.

### Chart 15.2 — [combo bar + line, R$ million and %] · top right
- **Title:** `EBITDA more than doubles, margin +11pp` · **Data:** EBITDA normalizado 213 → 725; margem 29% → 42%
- **Excel:** `Build-Up!F42:M43`.

### Chart 15.3 — [bar, R$ million] · bottom
- **Title:** `Margin becomes cash for the fund` · **Data:** FCFE 65 · 148 · 113 · 232 · 233 · 305 (2027–32, 100% da companhia,
  teses operacionais) · **Excel:** `Atribuição TIR!I151:I156`. Caixas: +2.7 p.p. (**rótulo "T2" → "T3"**); R$510 mm = 31% do ganho
  (`Returns!D35:E35`, mede toda a expansão de margem; o incremental só da tese 3 é R$259.5 mm, `Atribuição TIR!H139`).

- **Speech:** "Revenue more than doubles, but SG&A grows at half the pace: each new 100 reais of revenue costs 19 of SG&A against
  39 today. Normalized EBITDA goes from 213 to 725 million, margin from 29 to 42 percent, and it turns into cash we receive."
- **Counterpoint:** margem é a maior premissa; a Paytime roda a ~25% e precisa convergir.
- **Transition:** "Last thesis: how much more of each client's billing Bemobi can take."

## Slide 16 — 4 Tier-1 Wallet Share (the room)
- **Slide title:** `Tier-1 Wallet-Share Expansion: the growth is already inside the client base`
- **Slide subtitle:** `Bemobi already serves the billers; the upside is how many of their bills it handles. It processes under 4% of their R$400bn in annual billing today, and the fund case needs only about 11% by 2032E, through levers already running.`
- **Ato / Tempo:** Tese 4 · ~1:30
- **Layout:** a.
- **Visual 16.1 — `A R$400bn Wallet` [waffle]:** 1 quadrado = 1%; ~4% hoje, ~11% no caso do fundo. ⚠ pictograma/waffle está na lista
  negra visual InFinance; mantido no deck final por decisão do grupo.
- **Chart 16.2 — `Share Needed by 2032E` [bar, %]:** 3.8% (2026E) · 9.0% (standalone 2032E) · 11.1% (fundo 2032E) · **Excel:**
  `Build-Up!G54`, `M58`, `M56`.
- **Chart 16.3 — `TPV by Segment` [stacked bar, R$ billion]:** 3Q24 2.1 · 3Q25 2.9 · 3Q26 4.6 (telecom 1.9, utilities 1.6,
  educação e saúde 0.5, Paytime 0.5 no 3Q26); utilities 5x em dois anos · **Source:** release 3T26 `[A PRODUZIR no DADOS]`.
- **Visual 16.4 — `How Share Expands`:** mais trilhos por cliente; mais canais por conta; contas maiores (Afya + Cruzeiro do Sul:
  R$6.7bn de faturamento = 41% do TPV atual); cauda longa (+501 educação, +175 telecom em 9M26).
- **Speech:** "The 400 billion is what Bemobi's own clients bill every year. It handles under 4 percent. Our case needs 11 percent by
  2032, which still leaves 89 percent of their bills on other rails. Utilities went five times in two years."
- **Transition:** "And this is what that share is worth."

## Slide 17 — 4 Tier-1 Wallet Share (the account)
- **Slide title:** `Tier-1 Wallet Share Turns Existing Accounts Into Volume`
- **Slide subtitle:** `Bemobi serves 7 of the 10 largest telcos and 8 of the 10 largest utilities but captures only 3.8% of their bills. Lifting that share to ~11% takes TPV to R$44.5bn by 2032E and adds +1.4pp of IRR.`
- **Layout:** a.
- **Chart 17.1 — `Already inside most of Brazil's largest billers`:** telcos 7/10 · utilities 8/10 · educação básica 2/5 · superior
  2/7 · saúde 2/5 (`DADOS §6.3`).
- **Chart 17.2 — `TPV is accelerating as new accounts ramp up`:** 2.4 · 2.5 · 2.9 · 3.1 · 3.5 · 3.9 (1Q25–2Q26); ≈R$15.6bn anualizado.
- **Chart 17.3 — `Our case ends 24% above the standalone path`:** TPV com teses 15.2 → 44.5 × standalone → 35.9 (+R$8.6bn; ✓
  44.5/35.9 = 1.24) · **Excel:** `Build-Up!G10:M10`, `G57:M57`.
- **Chart 17.4 — `Wallet share only needs to reach ~11%`:** 3.8% → 11.1% × 9.0% · caixas +1.4 p.p. (17.3% → 18.7%,
  `Atribuição TIR!F9:G9`) e R$86 mm por +1 p.p. (`Build-Up!M59`).
- **Speech:** "Seven of ten telcos, eight of ten utilities, 3.8 percent of their bills. Quarterly TPV went from 2.4 to 3.9 billion in
  six quarters. Lifting share to 11 percent ends 24 percent above the standalone path and adds 1.4 points of IRR; each extra point
  of share is about 86 million of revenue."
- **Counterpoint:** o ramp de 2026E (+39%) ainda é item de diligência; concentração em poucas contas.
- **Transition:** "Putting it together: the deal."

## Slide 18 — Deal at a Glance
<!-- QA-EXCECAO: menu -->
- **Slide title:** `Deal at a Glance`
- **Slide subtitle:** `The fund buys Otello's 38% block at market, all equity, at 6.7x EBITDA. Operations return 3.1x and 22.5%; capital levers pull cash forward, lifting IRR to 24.4% at 3.0x.`
- **Ato / Tempo:** Fechamento · ~2:00
- **Layout:** faixa de 6 KPIs + 4 quadrantes.
- **KPIs:** cheque R$789mm · participação 39.2% econômica (38.2% legal) · equity value R$1,982mm (R$23.76) · EV R$1,868mm · MOIC 3.0x
  (3.1x sem alavancas) · TIR 24.4% (22.5% sem alavancas) · **Excel:** `Deal!F44`, `Deal!F21`, `Deal e Retornos!E15:E17`,
  `Teses!I34:I35`, `Returns!F15:F16`.
- **Quadrante 1 — Transaction Structure:** usos 777.4 (bloco) + 11.7 (fees 1.5%) = 789.1; fontes 789.1 equity, 0.0 dívida
  (`Deal!F40:F47`).
- **Quadrante 2 — Entry Valuation [waterfall]:** 1,982 − 328 (caixa bruto) + 41 (BNDES) + 173 (earn-outs) = 1,868; 6.67x sobre
  EBITDA normalizado 2026E de R$280mm (`Build-Up!G42`); contingências e ILP R$111mm deixados para a diligência (`Deal!F32:F34`).
- **Quadrante 3 — Fund Cash Flow [bar]:** −789 · 163 · 68 · 53 · 100 · 98 · 125 · saída 1,770 (`Deal e Retornos!G38:M38`; 2032 =
  125.0 de dividendos + 1,770.0 de saída) → R$607mm + R$1,770mm = R$2,377mm (3.01x).
- **Quadrante 4 — Returns by Scenario (versão corrigida):**

| Case | Exit EBITDA | Exit multiple | MOIC | IRR | Excel |
|---|---|---|---|---|---|
| Bear + capital levers | **677** | **6.33x** | **2.7x** | **22.0%** | `Returns!D25:E25`, `H25:I25` |
| **Base + capital levers** | **725** | **6.67x** | **3.0x** | **24.4%** | `Returns!D26:E26`, `Teses!I34:I35` |
| Bull + capital levers | 786 | 7.33x | 4.0x | 31.8% | `Returns!D27:E27`, `H27:I27` |
| Memo: base, operations only | 725 | 6.67x | 3.1x | 22.5% | `Returns!F15:F16` |

  Nota do slide: `Bear = no entry premium, bear operations, exit at 6.33x (5% below entry); Bull = 10% entry discount, exit at 7.33x. Base exits at the 6.67x entry multiple, no multiple expansion.`
- **Speech:** "We buy Otello's 38 percent at the market price with 789 million of fund equity and no debt. At 6.7 times normalized
  EBITDA the enterprise value is 1.87 billion, already net of 173 million of earn-outs. We receive 607 million of dividends and 1.77
  billion at exit: three times our money and 24 percent a year. If the theses deliver less, the bear still returns 2.7 times; the
  return is lost in the price we pay, not in the operation."
- **Counterpoint:** o bloco não é controle; a Otello não declarou intenção de vender; a OPA do Estatuto (Art. 42) não está no caso
  base (ver correções).
- **Likely question:** *"Doesn't buying 38% trigger the poison pill?"* → sim, o gatilho é 25%; a entrada é condicionada à dispensa
  em assembleia; com a OPA a 100% de adesão a TIR cai para 18.1% (`Deal!F65` = 1, estrutura 1).
- **Footer sources:** Modelo_BMOB3 (Deal, Returns, Deal e Retornos, Teses); Bemobi FRE 2026; Estatuto Social.

## Slide 19 — Q&A
<!-- QA-EXCECAO: menu -->
- **Slide title:** `Thank You!`
- **Slide subtitle:** `Q&A`
- **Notes:** perguntas prováveis e respostas em `outputs/QA_Stress_Test_Bemobi.pdf`. As cinco mais perigosas: governança com
  38%; assimetria do bear (agora 2.7x / 22.0%); desintermediação pelo Pix Automático; origem dos R$400bn e dos 3.8%; drivers bull no
  caso do fundo. Acrescentar: OPA do Art. 42 do Estatuto.
