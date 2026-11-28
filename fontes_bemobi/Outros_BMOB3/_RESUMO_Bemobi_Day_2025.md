# Deep-dive — Bemobi Day 2025 (Investor Day) · BMOB3

**Status:** ✅ CONCLUÍDO — leitura integral dos **98 slides**.
**Fonte:** `fontes_bemobi/Outros_BMOB3/Bemobi Day 2025 - Apresentação.pdf` (98 páginas; texto extraído via `tools/extract_pdf.py`).
**Data do evento / data-base dos números:** apresentado em **jun/2025**; a maioria das âncoras usa **1T25 anualizado** ("run-rate 1T25") e a série histórica **2020–2024**. Preço de referência de mercado: **BMOB3 R$19,06 em 31/mai/2025**.
**Por que este documento importa:** é a peça **estratégica** (não trimestral) da empresa — traz a **decomposição TAM/SAM/penetração por vertical** (o insumo das *alavancas de valor* da tese, hoje lacuna no `DADOS_BMOB3.md`), o **plano de IA em 3 ondas**, a **arquitetura do Bemobi Pay**, os **vetores de crescimento H1/H2/H3** e o **retorno ao acionista consolidado**.
**Relação com o `DADOS_BMOB3.md`:** a **série financeira histórica já está no DADOS** (2019–2025, base DFP auditada — mais completa e mais recente). Este deck **corrobora** essa série (checagem em §4 abaixo) e **adiciona** TAM/SAM, retorno ao acionista, múltiplos de mai/25, liquidez e KPIs de produto → âncoras novas a migrar para o DADOS.
**Legenda de verificação:** ✓ valor textual no slide (rastreável) · ◔ valor lido de rótulo de gráfico (confirmar contra DFP/ITR) · ✗ não divulgado.
**⚠ Base:** salvo indicação, os números são **da gestão / apresentação institucional** (não auditados) e em **base "run-rate 1T25 anualizado"**. **Não confundir com a base DFP/ajustada do DADOS.**

---

## 1. Agenda e mensageiros (s3, s4–15)

| Bloco | Quem | Slides |
|---|---|---|
| Abertura & Visão Geral | **Pedro Ripper** (CEO & co-fundador) | 4–15 |
| Plano de IA + Tendências da Indústria | Pedro Ripper | 16–47 |
| Bemobi Pay e casos de uso | **Felipe Goldin** (CTO/CPO) · **Lucas Zardo** (VP Pagamentos Conversacionais) | 48–72 |
| Oportunidades de Crescimento | **João Stricker** (CRO) | 73–83 |
| Pilares Financeiros | **André Veloso** (CFO & IRO) | 84–95 |
| Considerações finais | Pedro Ripper | 96–98 |

> **Leitura crítica:** o CFO André Veloso vem de **Time for Fun, Halex Istar (H.I.G.) e Unipar** (s15) — perfil de *turnaround*/PE. O CRO João Stricker é **ex-CMO da TIM** (s15) — coerente com a origem telecom e a estratégia de verticalização.

---

## 2. A história em 5 fases (s5–9) — âncoras de país/indústria/parceiros

| Fase | Marco | Países | Indústrias | Parceiros | Foco |
|---|---|---|---|---|---|
| **2009** | Fundação (spin-off da **M4U**), pagamentos p/ operadoras + jogos móveis | 1 | 1 | 1 | Pagamentos alternativos + assinaturas digitais |
| **2013–2019** | AppsClub, aquisição **Opera** & canais digitais | 8 | 1 | 12 | SaaS — Engajamento Digital |
| **2019–2021** | **IPO** & 1º M&A (volta pagamentos digitais + financeiro) | 36 | 2 | 65 | Digital Payments + Microfinanças |
| **2022–2023** | Expansão além das telcos (+Utilities) | 47 | 3 | 108 | Vertical SaaS + pagamentos |
| **2024–2025** | *Double down* como provedor de pagamentos verticais (+Educação +Saúde); aquisição **Wave** e **Friday IP¹** | 60 | 5 | **1.513** | Pagamentos verticais |

¹ Aquisição de licença (IP Friday) então pendente/finalizando (s9, s47, s134). ✓ (todas as contagens são textuais nos slides)

> **Casa com o DADOS §16 (M&A):** a lista real de aquisições é de **8** (deck lista 6; faltam Friday e Celer). Este deck confirma **Wave** e **Friday** como os movimentos 2024–25.

---

## 3. Escala e posicionamento atual (s10–13)

- **TPV processado: R$10+ bilhões/ano** (base **1T25 anualizado**) ✓ (s11)
- Base em pagamentos: **563 clientes** na solução de pagamentos ✓; **+168** clientes Telecom (MNOs e ISPs), **+377** Educação ✓ (s11, s75).
- **12 dos 15** maiores provedores de serviços recorrentes essenciais do Brasil são clientes ✓ (s11).
  → **No 1T26 (deck de resultados) virou "12 das 15 maiores empresas de capital privado" excluindo estatais** (Cemig, Celesc) — mesma âncora, recorte explicitado. No 2T26 o deck diz **"16 das 20"** (ver DADOS §6.3). **Registrar a evolução da métrica.**
- **Receita 2020 → 2024: R$241 M → R$607 M, CAGR ~26%** ✓ (s12) — *bate com o DADOS (24,8% em base 2020–25; 26% é a leitura do deck para 2020–24).*
- **Share da receita (1T25):** Pagamentos Digitais + SaaS = **58%** da receita, mas **80–90% do crescimento esperado 2024–26**; Microfinanças + Assinaturas (legado) = **42%** da receita, **10–20%** do crescimento ✓ (s13).

> **Leitura crítica (tese):** este é o *pivot* quantificado — **o legado ainda é 42% da receita mas quase não cresce**; o crescimento incremental está concentrado (80–90%) em Pagamentos+SaaS. É a prova de que o mix migra sozinho pelo denominador. Casa com o "de empresa **com** pagamentos para empresa **de** pagamentos" (2T26 s8).

---

## 4. ✅ Série financeira histórica — checagem contra o DADOS (s87–90)

O deck plota a **mesma série** do `DADOS_BMOB3.md §2.1` (base ajustada da empresa). Cheguei aos rótulos e confirmei a coerência:

| R$ M (base ajustada, gestão) | 2020 | 2021 | 2022 | 2023 | 2024 | **1T25 anualiz.** | CAGR 4a |
|---|---|---|---|---|---|---|---|
| **Receita Líquida Ajust.** | 241 | 328 | 556 | 541 | 607 | **668** | **+26%** |
| **EBITDA Ajustado** | 93 | 121 | 176 | 180 | 200 | **226** | **+21%** |
| Margem EBITDA | 39% | 37% | 32% | 33% | 33% | **34%** | — |
| **Lucro Líquido Ajustado** | 40 | 78 | 107 | 113 | 136 | ✗ | **+36%** |
| **Ger. caixa op.** (EBITDA aj − capex) | 78 | 95 | 128 | 133 | 148 | **173** | **+17%** |
| Conversão de caixa | 82% | 78% | 74% | 72% | 74% | **77%** | — |
| **Posição de caixa** (fim de ano) | 513 | 579 | 508 | 589 | 520 | — | — |

*Verificação:* os pontos 2020–2024 **conferem** com a série DFP/ajustada do DADOS §2.1 (receita 241→607; EBITDA aj. 93→200; lucro aj. 40 em 2020). ◔ = os rótulos vêm de gráfico; **os 2020–2024 são confirmados pelo DADOS**; o único ponto **novo** é o **1T25 anualizado** (668 / 226 / 173).

**Aceleração recente (s88):** receita YoY por trimestre **1T24 +3% → 2T24 +11% → 3T24 +15% → 4T24 +18% → 1T25 +20%**; EBITDA aj. YoY **+7% → +11% → +17% → +19% → +22%**. "Crescimento QoQ por **7 trimestres consecutivos**." ✓
**Geração de caixa trimestral (s90):** 1T23 = R$95 M?* / R$43 M · 1T24 R$34 M · 1T25 R$29 M (conv. 67%/73%/77%). ◔ (rótulos ambíguos — confirmar; o DADOS §9.4 tem o fluxo trimestral descumulado auditado).

> **Leitura crítica:** o **CAGR 4 anos (+26% receita)** infla pelo salto **2021→2022** (M4U consolidada). O próprio DADOS §2.2 alerta: **CAGR orgânico de 3 anos (2022→25) = 9,4%**, não 25%. **Ao usar o número do Bemobi Day, declarar a janela.**

---

## 5. ⭐ Decomposição TAM / SAM / penetração por vertical (s76–82) — O INSUMO NOVO

Metodologia da empresa (s76): **TAM do segmento (TPV anual) → TAM dos clientes Bemobi (% do TAM) → SAM dos clientes → penetração atual (% do TPV no SAM) → potencial de crescimento 3–5 anos**. Todos os TPV **anualizados com base no 1T25**. ✓ (tabelas textuais)

### 5.1 H1 — Telecom (s77)

| Subsegmento | TAM (TPV anual) | TAM clientes (% TAM seg.) | SAM clientes (% TAM cli.) | Penetração atual (% TPV do SAM) | TPV atual | Potencial 3–5a |
|---|---|---|---|---|---|---|
| Móvel Pré-pago | **R$20 b** | 100% | 25% | 46% | R$2,4 b | **2x** |
| Móvel Pós-pago | **R$84 b** | 98% | 15% | 32% | R$3,9 b | **3x** |
| Residencial Banda Larga Fixa | **R$76 b** | 16% | 20% | 8% | R$0,2 b | **30x** |

### 5.2 H1 — Utilities / Distribuição de Energia (s78)

| | TAM | TAM clientes | SAM clientes | Penetração | TPV atual | Potencial |
|---|---|---|---|---|---|---|
| **Distribuição de Energia** | **R$212 b** | 68% | 8% | 16% | R$1,8 b | **8x** |
| Empresa A | R$35 b | — | — | 0,4% | — | 278x |
| Empresa B | R$32 b | — | — | 4,5% | — | 22x |
| Empresa C | R$30 b | — | — | 45,0% | — | 2x |
| Empresa D | R$21 b | — | — | 13,0% | — | 8x |
| Empresa E | R$13 b | — | — | 27,1% | — | 4x |
| Empresa F | R$11 b | — | — | 6,1% | — | 16x |

### 5.3 H1 — Educação (s79)

| | TAM | TAM clientes | SAM clientes | Penetração | TPV atual | Potencial |
|---|---|---|---|---|---|---|
| Básico privado (K12) | **R$120 b** | 7% | 35% | 26% | R$0,8 b | **7x** |
| Superior | **R$58 b** | 9% | 35% | — | — | — |

> **YDUQS** é o **primeiro cliente de ensino superior** (jun/25) — nova avenida ao lado do K12 estabelecido (s79).

### 5.4 Consolidado H1 (s80) — a foto do potencial 3–5 anos

| Vertical | TAM (TPV anual) | TPV atual (penetração) | TPV potencial 3–5a (penetração) | Múltiplo |
|---|---|---|---|---|
| **Telco** | **R$182 b** | R$6,5 b (**3,6%**) | R$24 b (**13%**) | **4x** |
| **Utilities** | **R$212 b** | R$1,8 b (**0,9%**) | R$14 b (**6,8%**) | **8x** |
| **Educação** | **R$178 b** | R$0,7 b (**0,5%**) | R$12 b (**6,6%**) | **15x** |
| **Total H1** | **~R$572 b** | **~R$9,0 b** | **~R$50 b** | **~5,5x** |

*(o total é soma dos três; a empresa não plota o agregado — cálculo próprio, marcar como derivado.)*

### 5.5 H2 — Novos segmentos e mercados (s81–82)

- **Novos segmentos (Brasil):** Distribuição de **Água** (Utilities) TAM **R$59 b**; **Seguros / Saúde Privada** TAM **R$316 b** (penetração 0%, SAM 10%). Sob avaliação: seguro de vida, seguro automotivo, **condomínios** ✓ (s81). → *casa com o DADOS §6.3, que já registra condomínios TAM +R$190 bi / 13 mm unidades — nota: são TAMs de recortes diferentes; não somar.*
- **Novos mercados (LatAm):** México (132 M hab / 35 M domicílios, ~85% pré-pago), Colômbia (53 M / 18 M, ~75% pré-pago), Chile (19 M / 6,6 M, ~80% pós-pago). **"Potencial de TPV equivalente ao mercado brasileiro"** ✓ (s82).

### 5.6 H3 — Cross-sell de novas soluções SaaS (s83)

Vender **Grace** (pagamento conversacional) e **Wave** (CX/engajamento) para a base atual de Telecom/Utilities/Educação — pagamentos viabilizando SaaS e vice-versa.

> ⭐ **Por que isto é o coração da tese:** é a **ponte macro→micro** que o método InFinance exige — mercado (TAM R$572 b nos 3 verticais atuais) → penetração atual baixíssima (0,5–3,6%) → potencial 4–15x. **Vira o gráfico-assinatura de "alavancas de crescimento"** (barras de TAM com penetração atual vs. potencial). ⚠ **Regra dos gráficos:** os TAM/SAM são **da gestão, base 1T25 anualizado** — publicáveis (dado real, divulgado) desde que **a fonte e a base sejam declaradas no rodapé**; o potencial "3–5 anos" é **meta/[est] da empresa** → **não plotar como fato**; vai em quadro de texto ou tabela rotulada "meta da administração".

---

## 6. Plano de IA em 3 ondas (s18–31)

| Onda | Nome | O que é | Métrica/meta |
|---|---|---|---|
| **1** | Super-impulso de produtividade | IA na **codificação/desenvolvimento** de produtos | Meta: **80% dos novos commits com IA**; estar no **top 1%** em adoção de IA; **receita crescendo acima do headcount** (s25) |
| **2** | Ampliar a proposta de valor ao cliente | Plataformas aprimoradas por IA (Smart Checkout, orquestração, antifraude, conversacional) | **+30% conversão** · **~40% transações mais rápidas** · **~35% redução de custo** de transação (s26) |
| **3** | Pioneirismo (Agent2Agent / A2A) | Infraestrutura **MCP** para pagamentos entre agentes de IA (checkout, liquidação, arrecadação, catálogo) | qualitativo (s27–31) |

> **Leitura crítica:** as métricas da Onda 2 (+30%/+40%/−35%) são **da gestão, sem período/base declarada** → **quadro de texto, nunca gráfico**. A Onda 3 (A2A) é **narrativa de opcionalidade** — vale como "por que agora" qualitativo, não como alavanca quantificada.

---

## 7. Bemobi Pay — arquitetura do produto (s48–72)

Três elementos (s49): **1) Smart Checkout** · **2) Orquestração de Pagamentos** · **3) Grace (pagamento conversacional, WhatsApp + IA)**.

- **Smart Checkout (s50–57):** omnicanal (Web/app/SmartPOS/WhatsApp/SMS/RCS), white-label, SDK nativo (iOS/Android/Flutter/React Native), integração com Google Pay/Apple Pay/PIX biométrico. **Carteira Unificada** (efeito de rede entre verticais) com **lançamento previsto 4T25** ✓ (s57).
- **Orquestração (s58–62):** gateway dinâmico, tokenização de rede, mecanismo de recorrência, retentativas inteligentes, fallback/cascata multi-rail, multi-adquirência. **KPI:** conversão básica de recorrentes **70%**, **+20 p.p. incremental** com tokenização + retentativas + cascata (s61). ✓
- **SNPL** ("Settle Now, Pay Later" — s62): usuário paga em **até 24 prestações**; empresa recebe à vista (risco de crédito vai ao emissor do cartão); **>40% de redução de inadimplência** ✓.
- **Grace (s63–72):** 1ª plataforma conversacional com IA da Bemobi, nativa por vertical, com pagamentos integrados (carteira PCI, cartões tokenizados, integração ERP/faturamento e WhatsApp Pay).

**Contexto WhatsApp/IA (s64–67):** **99%** dos celulares no Brasil têm WhatsApp; **95%** das empresas operam via WhatsApp; **96%** usam diariamente; **85%** preferem resolver por mensagem; **80%** das interações digitais serão conversacionais até 2026 (Gartner); custo das mensagens WhatsApp **−80% em 2024/2025**. ✓ (fontes citadas: Mobile Time/Opinion Box 2024, Olhar Digital, Gartner)

**Parcerias estratégicas (s47):** Visa/Mastercard (tokenização de rede, Click to Pay, 3DS 2.0, passkey), **Google** (Google Pay, Apple Pay, PIX), **Meta** (parceiro oficial WhatsApp — *em certificação como Business Solution Provider*), **Friday IP** (licenças para controlar a stack de PIX — PIX Automático e ITP).

---

## 8. ⭐ Retorno ao acionista (s91–92) — âncoras novas p/ o DADOS

- **R$320 M já retornados** aos acionistas ✓, sendo:
  - **~R$200 M** distribuídos em dividendos desde o IPO ✓;
  - **8,0 milhões de ações recompradas** em 4 anos = **~9% do total** de ações e **R$121 M** ✓;
  - **+2,3 milhões de ações em swap** a reverter = **3% do total atual** e **~R$44 M** ✓.
- **A declarar:** **+R$142 M** nos próximos trimestres (guidance de dividendos, s91) — reafirmado como **+~R$180 M → R$500 M** de retorno total no s92. ⚠ **Duas cifras** (R$142 M e R$180 M) para o adicional; registrar as duas leituras.
- **Série de dividendos (R$ M):** 2021 **18** · 2022 **20** · 2023 **45** · 2024 **114** · 2025E **142** ◔.
- **Dividend yield:** 1,2% (2021) · 1,7% (2022) · 3,7% (2023) · **8,8% (2024)²** · 9,8%? (2025E) ◔.
- **Pay-out:** 25% · 25% · 50% · **100% (2024)** · **100%+ (2025E)** ◔.
- **Recompra acumulada (M ações):** 2,3 (2021) · 4,2 (2022) · 5,1 (2023) · 6,4 (2024) · **8,0 (2025)** · +2,3 swap = **10,2** ◔.

² Yield considerando BMOB3 a **R$19,06 em 31/mai/2025**.

> **Leitura crítica:** pay-out saltando 25%→100% e dividend yield ~8,8% é **tese de *cash cow* / retorno de capital** — reforça o pilar "gera caixa e devolve ao acionista" (s86, s95). **Casa com o DADOS §19 (guidance/dividendos);** verificar se a série 2021–2025E e a recompra de 8 M ações já constam — **provável âncora nova**.

---

## 9. ⭐ Mercado de capitais — liquidez e valuation (s93–94) — âncoras novas

- **Liquidez (ADTV):** BMOB3 **+123% de ADTV** desde a divulgação do 4T24 (21/mar/2025), **dobrando para R$6,4 M**; o índice **SMLL** subiu **+24%** no mesmo período ✓ (s93).
- **Desempenho:** **BMOB3 +46% em 2025** (até 31/mai), superando IBOV e SMLL em **+20 p.p.** ✓ (s94).
- **Múltiplos (31/mai/2025, consenso 2025E):** **EV/Sales 1,6x · EV/EBITDA 4,8x · P/E 12,0x** ✓ (s94).

> **Leitura crítica (valuation):** compare com o DADOS §17.1 (**XP, 31/07/2026**). A foto de **mai/2025 (EV/EBITDA 4,8x)** é um **ponto novo na trajetória de re-rating** — útil para o gráfico de evolução do múltiplo. ⚠ São múltiplos **de consenso**, não da tese; publicáveis com fonte/data.

---

## 10. Mensagens de encerramento (s97) — a tese pela própria empresa

1. De *mobile gaming*/telecom → **fornecedor multivertical de Pagamentos + SaaS**.
2. Clientes-âncora em diversos segmentos = **60% do negócio e >80% do crescimento esperado**.
3. **IA** como prioridade — liderar em pagamentos por IA.
4. **Gap de expectativas** = ameaça a incumbentes, oportunidade a *players* focados.
5. Bemobi Pay + SaaS = fechar o gap = destravar valor nos verticais.
6. **Vetores de crescimento: H1** (penetrar verticais atuais) · **H2** (novos verticais + países) · **H3** (cross-sell SaaS).
7. **M&A como alavanca estratégica** para novas capacidades/segmentos.
8. Equilibrar crescimento + lucratividade + retorno — **acelerar crescimento mantendo margem e elevando dividendos**.

---

## 11. Âncoras a migrar para o `DADOS_BMOB3.md` (checklist p/ a próxima etapa)

- [ ] **§18 Setor / novo bloco "TAM por vertical"** — as tabelas s77–82 (Telecom R$182 b, Utilities R$212 b, Educação R$178 b; H2 água R$59 b, seguros/saúde R$316 b; LatAm) → **preenche a lacuna da linha 1294**.
- [ ] **§17 Valuation** — múltiplos 31/mai/2025 (EV/Sales 1,6x, EV/EBITDA 4,8x, P/E 12x) + ADTV +123%/R$6,4 M + BMOB3 +46% 2025.
- [ ] **§19 Dividendos/retorno** — R$320 M retornados, recompra 8 M ações (~9%, R$121 M), swap 2,3 M (R$44 M), série dividendos 2021–2025E, yield/pay-out; adicional R$142 M vs. R$180 M (R$500 M total).
- [ ] **§6 KPIs** — TPV R$10+ bi (1T25 an.); 563 clientes pagamentos; +168 Telecom / +377 Educação; conversão recorrência 70% + 20 p.p.
- [ ] **Nota de base:** a série do deck é **1T25 anualizado / gestão** — não confundir com DFP.

---

## 12. ⭐⭐ Ponte para a tese de PE e para o modelo (o BuildUp de receita) — foco Fase 4

> **Por que esta seção existe:** o Bemobi Day dá o **teto top-down** que faltava ao `BuildUp` do modelo (`Roteiro §11.2`, aba `04_BuildUp`). O modelo constrói a receita de Pagamentos **de baixo para cima** (`TPV = nº de contas × TPV/conta × wallet penetration`; `Receita = TPV × take rate`). A decomposição TAM/SAM por vertical (§5/§18.1) é o **cross-check de cima para baixo**: quanto de TPV o mercado comporta e a que velocidade a penetração pode subir. **Serve para calibrar a premissa de crescimento — hoje fixada em +12% a.a. no §7.1 de forma conservadora — ancorando-a na rampa de penetração, vertical a vertical.**

### 12.1 A matemática TPV → receita, por vertical `[estimativa: conta à mostra]`

**Fatos (Bemobi Day §18.1, base 1T25 anualizado, gestão):** TPV atual dos 3 verticais-alvo ≈ **R$9,0 bi**; potencial 3–5 anos (meta da gestão) ≈ **R$50 bi**.
**Premissa de take rate:** o caso-base do §7.1 projeta **declínio** de 2,40% (2T26) → ~2,0%. Uso as duas pontas.

| Vertical | TPV atual | TPV potencial (meta gestão) | Receita Pag. hoje `[est @2,4%]` | Receita Pag. no potencial `[est @2,0%]` | Δ receita |
|---|---|---|---|---|---|
| Telco | R$6,5 bi | R$24 bi (4x) | ~R$156 mm | ~R$480 mm | +R$324 mm |
| Utilities | R$1,8 bi | R$14 bi (8x) | ~R$43 mm | ~R$280 mm | +R$237 mm |
| Educação | R$0,7 bi | R$12 bi (15x) | ~R$17 mm | ~R$240 mm | +R$223 mm |
| **Total (3 verticais)** | **R$9,0 bi** | **R$50 bi** | **~R$216 mm** | **~R$1.000 mm** | **+~R$784 mm** |

*Contas: receita = TPV × take rate. Ex.: Telco potencial = 24.000 × 2,0% = R$480 mm. Total hoje = 9.000 × 2,4% = R$216 mm; total potencial = 50.000 × 2,0% = R$1.000 mm.*

> ⭐ **A leitura que ancora a tese A (crescimento orgânico):** mesmo **com o take rate caindo de 2,4% para 2,0%** (−17%), a receita de Pagamentos dos 3 verticais atuais poderia ir de **~R$216 mm para ~R$1,0 bi** — **~4,6x** — só **fechando a penetração até a meta da gestão**. É a prova quantitativa de que **a avenida está no TPV (volume), não no take rate (preço)** — exatamente a antítese que o §7.1 levanta (take rate estrutural em queda). **O volume compensa o preço com folga**, se a penetração entregar.

### 12.2 ⚠ Reconciliação dos dois números de TPV (não dupla-contar)

- **§18.1 / Bemobi Day:** TPV dos **3 verticais recorrentes** ≈ R$9,0 bi (base 1T25 anualizado).
- **DADOS §6.1 / 2T26:** TPV **run-rate ~R$15,6 bi** (R$3,9 bi × 4).
- **A diferença** = (i) crescimento de 1T25→2T26 e (ii) o **TPV B2B2B da Paytime (white-label)**, que **não** está nos 3 verticais recorrentes. **No modelo, Paytime é motor separado (§11.2, consolidar a 50,1%).** Não somar o R$9 bi vertical com o run-rate cheio.

### 12.3 Inputs prontos para o Excel (mapeados às abas do §11.1)

| Aba | Input do Bemobi Day | Uso |
|---|---|---|
| `04_BuildUp` | TAM por vertical (Telco R$182 bi, Utilities R$212 bi, Educação R$178 bi); penetração atual (3,6%/0,9%/0,5%) | **teto e ponto de partida** da rampa de TPV por vertical (cross-check do bottom-up) |
| `04_BuildUp` | meta de penetração 3–5a (13%/6,8%/6,6%) | cenário **bull**; caso-base ramp a fração disso (declarar %) |
| `05_UnitEcon` | subsegmentos Telco (pré 46%, pós 32%, banda larga 8% de penetração) + "empresas A–F" utilities | granularidade de conta para a economia unitária |
| `07_QoE` / `06_Model` | série ajustada 2020–1T25an (§4) | validação cruzada da série histórica (a fonte primária é a DFP) |
| `11_Returns` | múltiplos mai/25 (EV/EBITDA 4,8x) → jul/26 (5,7x) | trajetória de re-rating para o football field / matriz de saída |
| `10_D@G` | retorno ao acionista (R$320 mm; recompra 8 mm ações; pay-out 100%) | pilar "cash-cow" do executive summary |

> **Premissa a decidir na Fase 4 (pendência §11.8):** que **fração da meta de penetração** da gestão o caso-base adota. A gestão diz **5,5x de TPV em 3–5 anos**; um caso-base de PE deve usar uma fração (ex.: metade em 5 anos → ~2,5–3x de TPV) e deixar a meta cheia como **bull**. **Isto substitui o "+12% a.a." genérico do §7.1 por uma rampa ancorada em penetração** — é o próximo refinamento da ponte de retorno.

---

*Deep-dive do Bemobi Day 2025 · leitura integral dos 98 slides · verificado contra `DADOS_BMOB3.md §2.1/§2.2`. As metas "3–5 anos" e as métricas de produto (+30%/+40%/−35%) são da gestão → fala/quadro de texto, nunca gráfico factual (regra dos gráficos, guia de método). §12 é a ponte dado→tese→Excel (foco Fase 4).*
