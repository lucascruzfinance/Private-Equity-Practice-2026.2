# Bemobi (B3: BMOB3) · Tese de Private Equity

**Private Equity Practice 2026.2 · trilha Advent International + Warburg Pincus**

> 🇧🇷 Português · 🇺🇸 [English version](README.en.md)

<p align="center"><img src="docs/img/slide_01.png" width="72%" alt="Capa do deck final"></p>

> **A tese em uma frase:** a Bemobi é um motor de pagamentos recorrentes que cresce acima de 30% dentro das maiores contas do país,
> mas com uma política de capital que distribui mais caixa do que o negócio gera; o bloco de **38,22%** da Otello, sem acordo de
> acionistas, é a porta de entrada para um acionista de referência que muda essa política e acelera a monetização da base.

| | |
|---|---|
| 🏁 **Deck final** | [`Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`](Apresentacao_BEMOBI_PEP_2026_vFinal.pdf): 19 páginas, em inglês, valores em R$ |
| 🧮 **Modelo final** | [`Modelo_BMOB3.xlsx`](Modelo_BMOB3.xlsx): 16 abas, projeção por motor de receita, S&U 100% equity, escada das quatro teses, cenários, DCF e módulo de OPA |
| 🖼️ **A tese em uma página** | [`Bemobi_BMOB3_Thesis_OnePager.png`](Bemobi_BMOB3_Thesis_OnePager.png): retorno, deal, escada da TIR pelas quatro teses, por que a Bemobi e cenários numa imagem só, legível no feed do LinkedIn (em inglês) |
| 📚 **Tese aprofundada** | [`analise/TESE_APROFUNDADA_BMOB3.md`](analise/TESE_APROFUNDADA_BMOB3.md): setor, empresa, teses, deal, retornos, sensibilidades e as perguntas difíceis |
| 📊 **Base de dados** | [`analise/DADOS_BMOB3.md`](analise/DADOS_BMOB3.md): todos os números com fonte, página e base, e uma auditoria de 224 testes |

---

## Sumário

1. [A tese em 60 segundos](#1-a-tese-em-60-segundos)
2. [O programa e o desafio](#2-o-programa-e-o-desafio)
3. [A Bemobi em um minuto](#3-a-bemobi-em-um-minuto)
4. [O problema que a tese resolve: a política de capital](#4-o-problema-que-a-tese-resolve-a-política-de-capital)
5. [As quatro teses de criação de valor](#5-as-quatro-teses-de-criação-de-valor)
6. [O deal](#6-o-deal)
7. [Retornos, cenários e sensibilidades](#7-retornos-cenários-e-sensibilidades)
8. [Riscos e o que mataria a tese](#8-riscos-e-o-que-mataria-a-tese)
9. [O deck, slide a slide](#9-o-deck-slide-a-slide)
10. [O Excel, aba a aba](#10-o-excel-aba-a-aba)
11. [Doze achados da pesquisa](#11-doze-achados-da-pesquisa)
12. [Método: como cada número foi construído](#12-método-como-cada-número-foi-construído)
13. [Código em Python](#13-código-em-python)
14. [Mapa do repositório](#14-mapa-do-repositório)
15. [A trajetória do projeto](#15-a-trajetória-do-projeto)
16. [Errata, limitações e aviso legal](#16-errata-limitações-e-aviso-legal)
17. [Equipe e agradecimentos](#17-equipe-e-agradecimentos)

---

## 1. A tese em 60 segundos

<p align="center"><img src="Bemobi_BMOB3_Thesis_OnePager.png" width="80%" alt="A tese em uma página"></p>
<p align="center"><sub>A tese inteira em uma página, no padrão visual do deck (gerada por <code>docs/onepager/gera_onepager.py</code>)</sub></p>

| Item | Valor | Onde está |
|---|---|---|
| **O que compramos** | bloco da Otello: 32.719.588 ações = **38,22%** legal, **39,22%** econômico (ex-tesouraria) | FRE 2026 §6.1; `Deal` |
| **Estrutura** | compra secundária, **100% equity**, sem dívida de aquisição | `Deal` |
| **Cheque do fundo** | **R$789,1 mm** = R$777,4 mm do bloco + R$11,7 mm de custos de transação | `Deal` |
| **Preço** | **R$23,76/ação** (31/07/2026), a mercado, sem prêmio | `Deal` |
| **Valuation de entrada** | EV de **R$1.868 mm** = **6,67x** o EBITDA normalizado 2026E (R$280,2 mm) | `Deal` |
| **Saída** | 31/12/2032 ao mesmo múltiplo, **sem re-rating** | `Scenarios`, `Returns` |
| **Retorno sem nós (standalone)** | **17,28% / 2,43x** | `Atribuição TIR!F9:F10` |
| **Retorno com as quatro teses** | **24,36% / 3,01x** (+7,08 p.p.) | `Teses!I34:I35` |
| **Bear / bull (com as teses)** | 22,01% / 2,72x · 31,81% / 3,99x | `Returns!C25:I27` |
| **Condição precedente** | dispensa da OPA obrigatória do Art. 42 do Estatuto e direitos de governança | `Deal!C63:F95` |

*TIR nominal em R$. Entrada em 01/01/2027. Data-corte dos dados: 2T26 (alguns números do deck já são do 3T26).*

<p align="center"><img src="docs/img/slide_18.png" width="85%" alt="Slide 18 — Deal at a Glance"></p>
<p align="center"><sub>Slide 18 · Deal at a Glance: o cheque, a estrutura, a ponte de valuation, o fluxo do fundo e os cenários</sub></p>

---

## 2. O programa e o desafio

O **Private Equity Practice (PEP) 2026.2** é um programa de formação em Private Equity na trilha **Advent International + Warburg
Pincus**. Cada grupo escolhe uma empresa e defende, diante de uma banca, uma **tese de investimento completa**: análise do setor →
análise da empresa → alavancas de criação de valor → estrutura do deal → decomposição do retorno (por onde entramos, o que fazemos,
por onde saímos).

A escolha foi a **Bemobi**, uma empresa **aberta** na B3. Isso muda o jogo em relação a um case de empresa fechada:

- **os dados são públicos e fartos** (DFP auditada, ITRs, Formulário de Referência, releases, Bemobi Day), então o padrão exigido é
  reconstruir cada número na fonte, e não aceitar o número de apresentação;
- **não há um vendedor declarado**: o "vendedor" é o *free float* e, principalmente, o bloco da Otello;
- **a tese de bolsa e a tese de PE são diferentes**: a ação já negocia acima do consenso do sell-side, então a tese só fecha para
  quem pode **mudar a regra** da empresa, e não para quem só compra a ação.

---

## 3. A Bemobi em um minuto

A Bemobi é a **camada de pagamentos das grandes empresas que cobram o consumidor todo mês**: telecom, energia, água, educação e
saúde. Entrega a conta no aplicativo ou no WhatsApp do cliente, orquestra todos os meios de pagamento (Pix, Pix Automático, cartão,
carteiras, boleto) por trás de uma integração única e é paga a cada transação que passa por ela.

| Indicador | Valor | Base e fonte |
|---|---|---|
| Receita líquida 2025 | **R$728,8 mm** | harmonizada (exclui o *gross-up* da revenda de recarga) · DFP 2025 |
| EBITDA ajustado 2025 | R$245,0 mm (33,6%) | ajustado, o *headline* da empresa |
| **EBITDA normalizado 2025** | **R$213 mm (29,2%)** | **base do valuation**: ajustado menos *add-backs* que recorrem |
| TPV 2025 → 2026E | R$10,9 bi → R$15,2 bi | `Build-Up` |
| Take rate digital | ~2,4% (2T26) | reportado; a variável mais sensível |
| Penetração da carteira das contas atendidas | **3,8%** | apresentação 2T26, pág. 18 |
| Clientes | 7 das 10 maiores telcos, 8 das 10 maiores utilities, 12 das 15 maiores empresas de serviço recorrente | RI |
| Market cap | R$1,98 bi (R$23,76/ação, 31/07/2026) | B3 |
| Maior acionista | Otello, **38,22%**, holding listada em Oslo, sem acordo de acionistas | FRE 2026 |

**Como a receita se divide (2025, R$728,8 mm):** Pagamentos 39% · Assinaturas e legado 28% · SaaS 21% · Microfinanças 11%. A partir
de 2026 entra a **Paytime** (50,1%, consolidada desde o 1T26), a plataforma de pagamentos *white-label* para PMEs.

<table>
<tr>
<td width="50%"><img src="docs/img/slide_05.png" alt="Slide 5 — Bemobi at a Glance"></td>
<td width="50%"><img src="docs/img/slide_06.png" alt="Slide 6 — Business Model Explained"></td>
</tr>
<tr>
<td align="center"><sub>Slide 5 · Bemobi at a Glance: receita, margem, mix, TPV e take rate</sub></td>
<td align="center"><sub>Slide 6 · o modelo de negócio pela jornada de uma conta de R$100</sub></td>
</tr>
</table>

---

## 4. O problema que a tese resolve: a política de capital

O achado central da pesquisa saiu da **DFP auditada**, e não das apresentações:

| Fato | Valor | Fonte |
|---|---|---|
| Devolvido aos acionistas em 2025 | **R$288,0 mm** | DFP 2025 |
| Fluxo de caixa livre real de 2025 | **R$61 mm** | DFP 2025, DFC descumulada (`DADOS` §9) |
| Caixa líquido ajustado | **R$578 mm** (2024) → R$179 mm (4T25) → **R$114 mm** (2T26) | `DADOS` §10.2 |
| *Float* líquido de pagamentos | R$62,9 mm (2024) → **R$200,1 mm** (2T26) | `DADOS` §11 |

A empresa distribuiu quase **cinco vezes** o que gerou de caixa livre, pagando a diferença com o balanço, enquanto o negócio que mais
cresce (pagamentos) **consome capital**: o *float* cresce junto com o TPV. O minoritário preso ao payout de 100% não muda essa regra.
**Quem compra o bloco de 38% muda.** A mesma evidência que enfraquece a tese de bolsa constrói a tese de PE.

<p align="center"><img src="docs/img/g05_caixa_payout.png" width="80%" alt="Caixa e payout"></p>

---

## 5. As quatro teses de criação de valor

Regra de construção: **cada tese move uma linha própria do modelo**, para nunca contar o mesmo real duas vezes. A escada da TIR segue
a ordem volume → preço → margem → capital.

| Ordem no deck | Tese | O que move | Linha do modelo | TIR | Δ TIR |
|---|---|---|---|---|---|
| — | **Standalone** (a empresa como está, payout 100%) | — | — | **17,28%** | — |
| 4 | **Tier-1 Wallet-Share Expansion** | volume: crescimento do TPV nas contas atuais | `Build-Up` linha 11 | 18,71% | **+1,43 p.p.** |
| 2 | **Recurring Payments** | preço e mix: take rate digital | `Build-Up` linha 12 | 19,80% | **+1,09 p.p.** |
| 3 | **Cross-Selling on the Installed Base** | margem: CPV e SG&A sobre receita | `Build-Up` linhas 30 e 35 | 22,50% | **+2,70 p.p.** |
| 1 | **Consolidation Platform** | capital: caixa ocioso, cessão do *float*, BNDES não sacado | aba `Teses` | **24,36%** | **+1,86 p.p.** |

<p align="center"><img src="docs/img/escada_tir.png" width="85%" alt="Escada da TIR"></p>
<p align="center"><sub>Escada da TIR do modelo final: 17,28% → 24,36% (<code>Atribuição TIR!F9:I9</code>, <code>Teses!I34</code>)</sub></p>

**1 · Tier-1 Wallet-Share Expansion: o crescimento já está dentro da base.** A Bemobi já atende os maiores *billers* do país, mas
processa só **3,8%** da carteira deles (~R$400 bi por ano). Cada +1 p.p. de *wallet share* ≈ R$4 bi de TPV ≈ R$86 mm de receita. O
caso com as teses leva o TPV de R$15,2 bi (2026E) para **R$44,5 bi (2032E)**, o que exige chegar a **~11%** da carteira, sem ganhar
nenhum cliente novo.

**2 · Recurring Payments: um mix de maior valor.** O Pix Automático e a recorrência no cartão transformam a conta mensal em mandato
permanente. O modelo **aceita a queda do take rate** (2,6% em 2025 → 2,2% em 2032E); a tese só desacelera essa queda pelo mix
recorrente. Pagamentos + Paytime passam de 49% para 68% da receita.

**3 · Cross-Selling on the Installed Base: mais produtos por cliente viram margem.** SaaS (R$183 mm → R$334 mm) e Paytime *white-label*
(R$101 mm → R$203 mm) são vendidos pelo mesmo canal Tier-1. A margem EBITDA normalizada vai de **31% para 42%** (2026E–2032E) porque cada
R$100 de receita nova custa **R$19 de SG&A**, contra R$39 em 2025. É a maior tese e a maior sensibilidade.

**4 · Consolidation Platform: o capital que só um acionista de referência libera.** Distribuir em 2027 o caixa líquido parado (R$114 mm),
antecipar 80% do *float* líquido via cessão de recebíveis e usar o BNDES contratado e não sacado (R$46 mm). **O caso base não inclui
aquisições**: o teste de *bolt-on* (`Teses!C176:J214`) mostra que comprar empresas sem sinergia só não dilui a TIR abaixo de **~4,65x**
EBITDA, contra os ~10,1x pagos pela Paytime.

<table>
<tr>
<td width="50%"><img src="docs/img/slide_17.png" alt="Slide 17 — Tier-1 Wallet Share"></td>
<td width="50%"><img src="docs/img/slide_15.png" alt="Slide 15 — Cross-Selling e margem"></td>
</tr>
<tr>
<td align="center"><sub>Slide 17 · Tier-1 Wallet Share: as contas atuais viram volume</sub></td>
<td align="center"><sub>Slide 15 · a receita mais que dobra sobre uma base de SG&A muito mais leve</sub></td>
</tr>
</table>

A defesa completa de cada tese (o que prova, o que **não** prova, a conta e o critério de quebra) está em
[`analise/TESES_BMOB3.md`](analise/TESES_BMOB3.md) e [`analise/TESE_APROFUNDADA_BMOB3.md`](analise/TESE_APROFUNDADA_BMOB3.md) §4.

---

## 6. O deal

**Fontes e usos (R$ mm):**

| Usos | | Fontes | |
|---|---|---|---|
| Compra secundária do bloco | 777,4 | Equity do fundo | 789,1 |
| Custos de transação (1,5%) | 11,7 | Dívida de aquisição | 0,0 |
| **Total** | **789,1** | **Total** | **789,1** |

**Ponte de valuation (R$ mm):** market cap 1.982 − caixa bruto 328 + BNDES 41 + *earn-outs* 173 = **EV 1.868** = 6,67x o EBITDA
normalizado 2026E de R$280 mm. Contingências e ILP (R$111 mm) ficam para a diligência como ajuste de preço.

**Por que 100% equity e sem dívida:** o valor vem de mudar a política de capital e reinvestir no crescimento, não de alavancagem
financeira. Sem dívida de aquisição o retorno depende só da operação e do capital liberado, o que torna a tese mais fácil de defender.

**O risco de estrutura:** o **Art. 42 do Estatuto** obriga quem passa de 25% das ações a fazer OPA por todas as ações. Com OPA a 100% de
adesão a TIR cai para **18,1% ou 14,9%**, conforme a estrutura. A dispensa em assembleia é condição precedente do investimento.

<table>
<tr>
<td width="50%"><img src="docs/img/fonte_Estatuto_pag12_art42.png" alt="Estatuto, Art. 42"></td>
<td width="50%"><img src="docs/img/g07_opa.png" alt="TIR com e sem OPA"></td>
</tr>
<tr>
<td align="center"><sub>Estatuto Social, pág. 12: o Art. 42 (fonte primária)</sub></td>
<td align="center"><sub>O impacto da OPA na TIR (<code>Deal!C63:F95</code>)</sub></td>
</tr>
</table>

---

## 7. Retornos, cenários e sensibilidades

| Caso | EBITDA de saída (R$ mm) | Múltiplo de saída | MOIC | TIR |
|---|---|---|---|---|
| Bear + alavancas de capital | 677 | 6,33x | 2,72x | 22,01% |
| Base, só operação (teses 1–3) | 725 | 6,67x | 3,10x | 22,50% |
| **Base + alavancas de capital (caso do fundo)** | **725** | **6,67x** | **3,01x** | **24,36%** |
| Bull + alavancas de capital | 786 | 7,33x | 3,99x | 31,81% |

**O fluxo do fundo:** R$789 mm investidos em 01/01/2027; R$607 mm de dividendos entre 2027 e 2032 e R$1.770 mm na saída = **R$2.377 mm
(3,0x)**. As alavancas de capital antecipam caixa: trocam 0,09x de MOIC por +1,9 p.p. de TIR.

<table>
<tr>
<td width="50%"><img src="docs/img/g03_fluxo_fundo.png" alt="Fluxo do fundo"></td>
<td width="50%"><img src="docs/img/g04_sensibilidade.png" alt="Sensibilidade"></td>
</tr>
<tr>
<td align="center"><sub>Fluxo de caixa do fundo, caso com as quatro teses</sub></td>
<td align="center"><sub>TIR com as quatro teses: preço de entrada × múltiplo de saída</sub></td>
</tr>
</table>

**O que mais mexe no retorno** (deck, pág. 4, e `Scenarios`): custos no cenário bear levam a TIR standalone de 17,3% para **13,1%** (a
maior sensibilidade isolada); o take rate bear, para **16,2%**; prêmio de 20% para a Otello, para 19,7%; saída a 5,0x, para 19,6%.

---

## 8. Riscos e o que mataria a tese

| Risco | Mecanismo | KPI de monitoramento |
|---|---|---|
| **Internalização e termos de liquidação** | grandes clientes podem internalizar parte do serviço, dividir entre fornecedores ou pedir liquidação mais rápida (encolhe o *float*) | renovações, prazo médio de liquidação |
| **Compressão de take rate e *float*** | Pix e bancos podem comprimir o take rate mais rápido; o capital de giro sobe de R$226 mm para R$513 mm (2025–2032E) | take rate trimestral, NWC/receita |
| **Entrega de margem e declínio do legado** | a margem precisa subir 11 p.p.; Assinaturas (−5% a.a.) e Microfinanças (−2% a.a.) encolhem | SG&A incremental por R$100 de receita |
| **Ramp das contas e concentração** | o crescimento de +39% do TPV em 2026E depende do ramp de novas contas Tier-1; receita concentrada em poucos clientes | TPV por conta, top-10 clientes |
| **Estrutura** | OPA do Art. 42, influência com 38% sem controle | dispensa em assembleia, direitos de governança |

**O que mata a tese:** margem bruta que não volta (TIR 21,3%), prêmio de 20% para a Otello (19,7%), saída a 5,0x (19,6%), OPA
obrigatória por todas as ações (14,9% a 18,1%) ou nenhum direito de governança (a tese 4 vale zero e o caso volta a 22,5%).

<p align="center"><img src="docs/img/slide_04.png" width="80%" alt="Slide 4 — Thesis & Risks"></p>

---

## 9. O deck, slide a slide

[`Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`](Apresentacao_BEMOBI_PEP_2026_vFinal.pdf) · 19 páginas · inglês · valores em R$ · molde dos
decks do Private Equity Practice (*answer-first*, do macro para o micro, "o título afirma, o gráfico prova").

| Pág. | Slide | O que prova |
|---|---|---|
| 1 | Capa | grupo e mentores |
| 2 | Agenda | Executive Summary → Bemobi → Industry → Value Creation (quatro teses) → Transaction |
| 3 | Executive Summary | objetivo, ativo, problema, criação de valor, transação e retorno em seis linhas |
| 4 | Thesis & Risks | as teses com nível de confiança, cada risco amarrado a um KPI |
| 5 | Bemobi at a Glance | receita, margem, mix de receita, TPV × take rate, alavancagem |
| 6 | Business Model Explained | a jornada de uma conta de R$100 e o *flywheel* entre SaaS e Pagamentos |
| 7 | Strong Client Expansion | 12 das 15 maiores empresas de serviço recorrente são clientes; vitórias de 2025 |
| 8 | Industry Overview | contas essenciais crescem estáveis; os trilhos legados caíram de 49% para 12% das transações em uma década (BCB) |
| 9 | Addressable Market | mercado de R$1 tri em contas; a carteira das contas atuais é de ~R$400 bi; o caso exige ~11% |
| 10 | Too Good to Leave, Too Hard to Rebuild | uma integração para todos os trilhos: por que o *biller* não sai e não internaliza |
| 11 | Competitive Advantage | amplitude de produto, capacidades acumuladas e integração operacional |
| 12 | Recurring Payments | TPV, take rate, receita de Pagamentos e adoção do Pix Automático |
| 13 | Where Bemobi Sits | o fluxo de uma conta mensal e como a Bemobi é paga em qualquer trilho |
| 14 | White Space in the Installed Base | produtos vendidos por vertical e os motores novos crescendo acima do legado |
| 15 | Margin | a receita mais que dobra sobre um SG&A muito mais leve; margem +11 p.p.; FCFE |
| 16 | Tier-1 Wallet Share (divisória) | a carteira de R$400 bi e a participação necessária até 2032E |
| 17 | Tier-1 Wallet Share | presença nos maiores *billers*, TPV trimestral e o caminho até ~11% |
| 18 | Deal at a Glance | cheque, estrutura, ponte de valuation, fluxo do fundo e retornos por cenário |
| 19 | Q&A | — |

<details>
<summary><b>Ver todos os slides</b></summary>

| | |
|---|---|
| <img src="docs/img/slide_02.png"> | <img src="docs/img/slide_03.png"> |
| <img src="docs/img/slide_07.png"> | <img src="docs/img/slide_08.png"> |
| <img src="docs/img/slide_09.png"> | <img src="docs/img/slide_10.png"> |
| <img src="docs/img/slide_11.png"> | <img src="docs/img/slide_12.png"> |
| <img src="docs/img/slide_13.png"> | <img src="docs/img/slide_14.png"> |
| <img src="docs/img/slide_16.png"> | <img src="docs/img/slide_19.png"> |

</details>

O registro completo do deck (cada gráfico com dados, fonte e célula do Excel, a fala e o contraponto de cada slide) está em
[`analise/Storytelling_BMOB3.md`](analise/Storytelling_BMOB3.md).

---

## 10. O Excel, aba a aba

[`Modelo_BMOB3.xlsx`](Modelo_BMOB3.xlsx) · 16 abas · inputs em azul com fonte, fórmulas em preto, ligações em verde · todo input
histórico sai do [`DADOS_BMOB3.md`](analise/DADOS_BMOB3.md).

| Aba | Papel |
|---|---|
| `Cover` | capa |
| `Control Panel` | seletor de cenário (bear/base/bull), payout, dívida de aquisição (desligada) e estrutura; mostra TIR e MOIC operacionais e com todas as teses |
| `Scenarios` | drivers por cenário (TPV, take rate, CPV, SG&A, capital de giro) e o *red team* recalculado (`C123:J134`) |
| `Historical` | séries históricas por motor de receita, EBITDA ajustado e normalizado, lucro, capex, FCF real, distribuições, caixa e take rate, mais os inputs de entrada do 2T26 (caixa, BNDES, *earn-outs*, *float*, contingências, ILP, preço e ações) |
| `Build-Up` | **o coração do modelo**: cinco motores de receita separados (Pagamentos = TPV × take rate, Paytime, SaaS, Microfinanças, Assinaturas), custos, EBITDA normalizado e o memo de *wallet share* (`G54:M59`) |
| `BMOB Standalone Model` | projeção completa da empresa sem as teses: DRE, imobilizado e intangível, capital de giro, *float*, BNDES e FCFE |
| `Valuation` | DCF por múltiplo de saída (R$33,49/ação) |
| `WACC` | custo de capital próprio em R$ (Ke de 18%, marcado como estimativa) |
| `Macro` | premissas macroeconômicas do Brasil (PIB, desemprego, IPCA, Selic, TJLP) e dos EUA (Treasury de 10 anos, inflação), e câmbio PTAX |
| `Deal` | fontes e usos, ponte de valuation, participação econômica e o **módulo de OPA** do Estatuto (`C63:F95`) |
| `Deal e Retornos` | fluxo datado do fundo e ano de saída selecionável (2030–2037) |
| `Returns` | *ledger* do fundo, casos bear/base/bull, tabelas de sensibilidade vivas e a decomposição da TIR por fonte |
| `Atribuição TIR` | a escada standalone → tese 1 → tese 2 → tese 3 (`F9:I9`) |
| `Teses` | premissas da tese 4, resumo por caso, escada final (`E156:J163`) e teste de *bolt-on* (`C176:J214`) |

<p align="center"><img src="docs/img/excel_control_panel.png" width="60%" alt="Excel — Control Panel"></p>
<p align="center"><sub><code>Control Panel</code>: um seletor muda o cenário do modelo inteiro</sub></p>

<p align="center"><img src="docs/img/excel_build_up.png" width="100%" alt="Excel — Build-Up"></p>
<p align="center"><sub><code>Build-Up</code>: TPV × take rate, receita por motor, custos, EBITDA normalizado e o memo de wallet share</sub></p>

<table>
<tr>
<td width="50%"><img src="docs/img/excel_teses.png" alt="Excel — Teses"></td>
<td width="50%"><img src="docs/img/excel_deal.png" alt="Excel — Deal"></td>
</tr>
<tr>
<td align="center"><sub><code>Teses</code>: premissas da Consolidation Platform e resumo por caso</sub></td>
<td align="center"><sub><code>Deal</code>: fontes e usos e ponte de valuation</sub></td>
</tr>
</table>

<p align="center"><img src="docs/img/excel_returns.png" width="100%" alt="Excel — Returns"></p>
<p align="center"><sub><code>Returns</code>: o ledger do fundo e os retornos por caso</sub></p>

**Regras de higiene que impedem um modelo errado** (detalhe em `DADOS` §22 e `TESE_APROFUNDADA` §8.3):

1. rodar sobre o **EBITDA normalizado** (R$213 mm), não o ajustado (R$245 mm): os *add-backs* recorrem num adquirente serial;
2. **nunca dividir a receita de Pagamentos pelo TPV**: a receita tem três componentes e o TPV só mede o digital (2,4%, não 2,87%);
3. **take rate declinante no caso base**: take rate estável seria um bull disfarçado;
4. **Paytime consolidada a 50,1%**, com minoritários (13,2% do lucro) no *equity bridge*;
5. o **float consome caixa** e entra no FCFE;
6. **descumular a DFC**: as colunas trimestrais da empresa são acumuladas no ano;
7. séries de lucro sempre da aba reapresentada (`KPIs`) da planilha de RI;
8. partir do caixa líquido de **R$114 mm**, não do de 18 meses antes.

---

## 11. Doze achados da pesquisa

A versão completa, com a leitura de cada achado, está em [`TESE_APROFUNDADA_BMOB3.md` §11](analise/TESE_APROFUNDADA_BMOB3.md#11-os-doze-achados-que-sustentam-a-tese-brainstorm-crítico).

1. **R$288 mm devolvidos contra R$61 mm de FCF real** em 2025: a distribuição foi paga pelo balanço.
2. **Caixa líquido ajustado −80% em 18 meses** (R$578 mm → R$114 mm).
3. **O *float* triplicou** (R$63 mm → R$200 mm) e é financiado com capital próprio.
4. **Otello com 38,22%, sem acordo de acionistas** e sem controlador declarado: o bloco é transacionável.
5. **Art. 42 do Estatuto:** OPA obrigatória acima de 25%, o maior risco de estrutura.
6. **3,8% de penetração** nas contas que a Bemobi já atende: o crescimento está dentro da base.
7. **O take rate cai** e o modelo aceita isso: 2,6% → 2,2% até 2032E.
8. **O take rate certo é ~2,4%, não 2,87%**: erro clássico de dividir a receita total pelo TPV.
9. **EBITDA ajustado de R$245 mm × normalizado de R$213 mm**: o valuation usa o normalizado.
10. **77% do CPV é repasse de recarga**: a margem bruta econômica é de ~60%, entre os 25,7% contábeis e os 72,8% ajustados.
11. **Comprar barato não basta:** aquisições sem sinergia só não diluem a TIR abaixo de ~4,65x EBITDA.
12. **224 testes de reconciliação, 219 aprovados**; as 5 falhas são inconsistências da própria planilha de RI, e a contabilidade mostra
    **8 aquisições** onde a apresentação lista 6.

<table>
<tr>
<td width="50%"><img src="docs/img/fonte_2T26_pag18_wallet.png" alt="Apresentação 2T26, pág. 18"></td>
<td width="50%"><img src="docs/img/fonte_BemobiDay_pag77_penetracao.png" alt="Bemobi Day, pág. 77"></td>
</tr>
<tr>
<td align="center"><sub>Fonte primária: apresentação de resultados 2T26, pág. 18 (penetração de 3,8%)</sub></td>
<td align="center"><sub>Fonte primária: Bemobi Day 2025, pág. 77 (penetração por vertical)</sub></td>
</tr>
</table>

---

## 12. Método: como cada número foi construído

**Hierarquia de fontes (qual número vence quando duas fontes divergem):** DFP auditada → ITR → Formulário de Referência → release de
resultados → apresentação de resultados → Bemobi Day (base gerencial, não auditada) → sell-side e agregadores (secundário).

**A regra das bases.** A Bemobi reporta em várias bases, e misturá-las é o maior risco de erro do projeto. Todo número do repositório
declara a sua:

| Base | O que é |
|---|---|
| Contábil | visão CVM, sem harmonização |
| Harmonizada | exclui o *gross-up* da revenda de recarga da M4U |
| Ajustada | harmonizada menos *add-backs* (ILP, M&A, reestruturação): o *headline* da empresa |
| **Normalizada** | sem os *add-backs* que recorrem: **a base do valuation** |
| Orgânica | ex-Paytime |
| FX-neutra | sem variação cambial |
| Gerencial | base do Bemobi Day (*run-rate* anualizado), nunca usada para sobrepor número auditado |

**Separação epistemológica.** Cada afirmação é rotulada como **fato reportado**, **cálculo nosso**, **fala da gestão**, **premissa**,
**estimativa** ou **lacuna**. Número sem fonte vira lacuna, nunca chute.

**Reconstruir o número, não copiar.** Cada âncora foi recalculada na fonte: **224 testes de reconciliação** (`DADOS` §25), com o
placar reportado mesmo quando falha. As 19 inconsistências encontradas entre deck, release, planilha e DFP estão registradas em
`DADOS` §22, e as lacunas (o que a empresa não divulga, como NRR, churn e CAC) em `DADOS` §23.

**Lente crítica em quatro camadas.** Todo dado relevante responde: o que mostra (fato, unidade, período, base) → o que implica (bom ou
ruim, e para quem) → o que prova sobre a tese → qual é o contraponto.

---

## 13. Código em Python

O projeto usou Python para extrair os PDFs de RI, montar e versionar o modelo, auditar fórmulas, validar o storytelling contra o Excel
e gerar os gráficos. Instalação:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
```

### Ferramentas ativas (`tools/`)

| Script | O que faz | Como rodar |
|---|---|---|
| [`extract_pdf.py`](tools/extract_pdf.py) | extrai o texto de PDFs de RI (releases, ITR/DFP, FRE) página a página para `.txt`, ou só os títulos de cada slide | `python tools/extract_pdf.py "fontes_bemobi/ITR_e_DFP/DFP 4T25.pdf" saida.txt` |
| [`valida_story_excel.py`](tools/valida_story_excel.py) | confere as âncoras do storytelling (receita, EBITDA, lucro) contra as células da planilha de RI, listando todas as abas, inclusive as ocultas | `python tools/valida_story_excel.py` |
| [`docs/onepager/gera_onepager.py`](docs/onepager/gera_onepager.py) | monta a tese em uma página em HTML/CSS com gráficos SVG e renderiza o PNG de 2160 × 2700 px (4:5, formato retrato do LinkedIn) | `python docs/onepager/gera_onepager.py` |
| [`gera_imagens_readme.py`](tools/gera_imagens_readme.py) | gera os gráficos e prints deste README a partir do deck, do `Modelo_BMOB3.xlsx` e das páginas das fontes | `python tools/gera_imagens_readme.py` |

### Construção do modelo, versão a versão (`tools/_historico/`)

| Script | O que fez |
|---|---|
| `build_modelo_bmob3.py` | monta a v0.1: esqueleto de 12 abas e abas fundacionais a partir do `DADOS_BMOB3.md` |
| `build_modelo_v02.py` | v0.2: cria a base de dados de todos os gráficos (aba `GRAF`) |
| `build_modelo_v03.py` | v0.3: modelo de retorno do aporte de equity sem dívida (QoE, aporte, DCF, retornos) |
| `build_modelo_v04.py` | v0.4: reconstrução completa depois de achar um erro material na v0.3 (projeção a partir da base errada) |
| `build_modelo_v05.py` | v0.5: corrige o *ledger* do fundo e centraliza premissas |
| `verifica_v04.py`, `verifica_v05.py` | auditoria independente das fórmulas (recálculo com `pycel` e conferência após recálculo pelo Excel) |
| `sens_v04.py`, `snapshot_valores_v04.py` | tabelas de sensibilidade e cópia do modelo com fórmulas trocadas por valores |
| `gen_graficos.py`, `sync_graf_v07.py` | renderizam os gráficos da aba `GRAF` e sincronizam o manifesto de gráficos com o storytelling |
| `build_modelo_v09_hologic_style.ps1`, `build_modelo_v14/` a `build_modelo_v18/` | formatação institucional do Excel e correções de método versionadas (cada pasta tem as operações, a aplicação e a verificação) |
| `red_team.py` | *cross-check* do modelo final: recalcula as âncoras de retorno e a integridade interna |
| `qa_padrao_deck.py`, `qa_storytelling_bmob3.py`, `p6_qa_storytelling.py` | validadores do roteiro do deck na fase de construção (campos obrigatórios, 3 a 4 visuais por slide, tamanho de títulos) |
| `build_storytelling_*.py` | geradores dos roteiros e guias de storytelling em PDF |

Os resultados das verificações ficam em `Modelo_BMOB3/_historico/` (`_verificacao_v0X.txt`, `resultados_v0X.json`).

---

## 14. Mapa do repositório

```
Private-Equity-Practice-2026.2/
│
├── README.md                                  este guia (português)
├── README.en.md                               English version
├── Apresentacao_BEMOBI_PEP_2026_vFinal.pdf    🏁 o deck final (19 págs.)
├── Modelo_BMOB3.xlsx                          🧮 o modelo final (16 abas)
├── Bemobi_BMOB3_Thesis_OnePager.png           🖼️ a tese em uma página
├── requirements.txt · LICENSE
│
├── analise/                                   🔬 a pesquisa e a tese
│   ├── TESE_APROFUNDADA_BMOB3.md                  a tese inteira em profundidade + os 12 achados
│   ├── TESES_BMOB3.md                             a defesa de cada uma das quatro teses, com a conta
│   ├── DADOS_BMOB3.md                             o compêndio de dados: fonte, página e base em cada número; 224 testes
│   ├── Roteiro_analise_bmob3_PEP.md               a análise de base: empresa, setor, financeiro, moats, riscos, sell-side
│   ├── funcionamento_detalhado.md                 a Bemobi por dentro: pagamentos, IA, custos, switching costs, riscos do FRE
│   └── Storytelling_BMOB3.md                      o deck slide a slide: dados, células do Excel, fala e contraponto
│
├── fontes_bemobi/                             📁 fontes primárias públicas + um _RESUMO.md por tipo
│   ├── ITR_e_DFP/                                 DFP 2025 auditada, ITR 1T26 e 2T26
│   ├── Formulario_de_referencia/                  FRE 2026
│   ├── Release_de_resultados/                     releases 2T25, 4T25, 2T26
│   ├── Apresentacao_de_resultados/                apresentações 2T25, 4T25, 1T26, 2T26
│   ├── Planilha_de_resultados/                    planilhas de RI 4T25 e 2T26
│   └── Outros_BMOB3/                              Bemobi Day 2025 (Investor Day) e Estatuto Social
│
├── Modelo_BMOB3/                              🧮 a evolução do modelo
│   ├── Modelo_BMOB3_2026-11-23_pre-v5.xlsx        a versão de 23/11 (primeira com as quatro teses)
│   ├── _historico/                                v0.1 a v1.9 + verificações (txt/json)
│   └── graficos/                                  gráficos de dados históricos da fase de pesquisa
│
├── outputs/                                   📤 outras peças
│   ├── Apresentacao_BEMOBI_PEP_2026_v1.pdf        primeira versão do deck
│   ├── Apresentacao_BEMOBI_PEP_2026_vFinal_2026-11-27.pdf   versão de 27/11
│   └── QA_Stress_Test_Bemobi.pdf                  as perguntas mais prováveis da banca e como respondê-las
│
├── tools/                                     🔧 código Python (ativo) · _historico/ = builds do modelo
└── docs/                                      🖼️ img/ = prints dos slides, do Excel, das fontes e gráficos; onepager/ = fonte da imagem única
```

**Como ler, conforme o objetivo:**

| Se você quer… | Vá em |
|---|---|
| entender a tese em 5 minutos | este README, seções 1 a 8 |
| ver a apresentação | [`Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`](Apresentacao_BEMOBI_PEP_2026_vFinal.pdf) |
| auditar um número | [`analise/DADOS_BMOB3.md`](analise/DADOS_BMOB3.md) → a fonte em `fontes_bemobi/` |
| entender o retorno | [`Modelo_BMOB3.xlsx`](Modelo_BMOB3.xlsx): `Control Panel` → `Build-Up` → `Returns` → `Teses` |
| atacar a tese | [`analise/TESE_APROFUNDADA_BMOB3.md`](analise/TESE_APROFUNDADA_BMOB3.md) §7, §9 e §10 |
| entender a empresa por dentro | [`analise/funcionamento_detalhado.md`](analise/funcionamento_detalhado.md) |

---

## 15. A trajetória do projeto

| Quando (2026) | Etapa |
|---|---|
| set | leitura integral das fontes primárias (DFP, ITRs, FRE de 276 páginas, releases, apresentações, planilhas de RI, Bemobi Day); um `_RESUMO.md` por fonte |
| set–out | compêndio de dados com 224 testes de reconciliação; descoberta do desencontro entre caixa gerado e caixa devolvido |
| out | primeiro modelo (v0.1–v0.2) e a **decisão de estrutura: aporte 100% equity, sem dívida de aquisição** (v0.3), em vez de um LBO; o valor passa a vir da política de capital e do crescimento |
| out | reconstrução completa na v0.4 depois de achar um erro material de base na projeção; auditoria independente das fórmulas |
| nov | modelo v0.5–v1.9: *ledger* do fundo com fluxos datados (XIRR), formatação institucional, motores de receita separados, red team |
| 21/11 | versão com três teses (Crescimento em Pagamentos, Eficiência Operacional, Estrutura de Capital) |
| 23/11 | **as quatro teses finais**, cada uma movendo uma linha própria do modelo |
| 27/11 | modelo final (v5): bear recalibrado, DCF por múltiplo de saída, módulo de OPA do Estatuto, red team recalculado |
| 28/11 | apresentação final do deck à banca |

As versões do modelo estão em [`Modelo_BMOB3/_historico/`](Modelo_BMOB3/_historico/) e os scripts que construíram cada uma, em
[`tools/_historico/`](tools/_historico/).

---

## 16. Errata, limitações e aviso legal

**Errata do deck entregue.** O slide 3 traz o cenário bear de uma versão anterior do modelo (1,10x e 2,0%). O número correto é o do
slide 18 e da aba `Returns` do modelo final: **2,72x e 22,01%**. A lista completa de pontos a corrigir está em
[`analise/Storytelling_BMOB3.md`](analise/Storytelling_BMOB3.md) ("Errata do deck entregue").

**Limitações.** A empresa não divulga retenção, NRR, churn, CAC nem curva de ramp por cliente; o caso com as teses usa os drivers
operacionais do cenário bull, e cada diferença em relação ao base precisa ser provada na diligência comercial. O custo de capital
próprio (18%) é estimativa. Dados com data-corte no 2T26 e preço de 31/07/2026.

**Fontes.** Todas as fontes primárias são documentos públicos da Bemobi (RI e CVM). Relatórios de sell-side e materiais de terceiros
consultados na pesquisa são citados com fonte e data, mas não são redistribuídos aqui.

**Aviso legal.** Trabalho acadêmico, feito no âmbito de um programa de formação. Não é recomendação de investimento, não representa a
visão da Advent International, da Warburg Pincus ou da Bemobi, e não usa nenhuma informação não pública.

---

## 17. Equipe e agradecimentos

**Grupo:** João Mendes · Camila Pires · Lucas Cruz · Julia Soares
**Mentores:** Fernando Varella e Fernando Maia

Obrigado aos mentores pelas revisões que mudaram a tese para melhor, e ao grupo pelo trabalho conjunto até a banca.

<sub>Licença MIT para o código e os documentos autorais deste repositório. Os documentos da Bemobi em `fontes_bemobi/` pertencem à
companhia e estão aqui apenas como fonte pública citada.</sub>
