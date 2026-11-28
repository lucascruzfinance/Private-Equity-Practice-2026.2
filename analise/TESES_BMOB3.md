# TESES_BMOB3 — as quatro teses, com a conta de cada uma

> **Versão final: 27/11/2026.** Alinhada ao deck entregue (`Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`) e ao modelo final
> (`Modelo_BMOB3.xlsx`, v5): bear recalibrado (2,72x / 22,01% com as teses, §5), DCF por múltiplo de saída (R$33,49/ação, §5.1),
> módulo de OPA do Estatuto (§4.5) e red team recalculado (§5). Caso com as quatro teses: **24,36% / 3,01x**.
> **Ordem no deck:** 1 Consolidation Platform (págs. 10–11) · 2 Recurring Payments (12–13) · 3 Cross-Selling (14–15) ·
> 4 Tier-1 Wallet Share (16–17). Este documento segue a ordem da escada da TIR (volume → preço → margem → capital), que é a do
> modelo; os números são os mesmos.
> **Trajetória:** as quatro teses substituíram, em 23/11/2026, uma primeira versão com três teses (Crescimento em Pagamentos,
> Eficiência Operacional, Estrutura de Capital). A mudança trocou "alavancas por linha de resultado" por teses com mecanismo de
> mercado, mantendo a regra de que cada tese move uma linha própria do modelo.
> **Premissas gerais:** data-corte 2T26, preço de 31/07/2026 (R$23,76), TIR nominal em R$, entrada 01/01/2027, saída 2032E ao
> múltiplo de entrada (6,67x), sem dívida de aquisição.

---

## 0. As quatro teses e a regra de não contar o mesmo real duas vezes

| # | Tese (deck) | O que move no modelo | Chave no `Build-Up` | TIR | MOIC | Etapa (`Atribuição TIR`) |
|---|---|---|---|---|---|---|
| — | **Standalone** (payout 100%, drivers sem tese) | — | `F4 = 0` | **17,28%** | 2,43x | `F9:F10` |
| 1 | **Tier-1 Wallet-Share Expansion** | **volume**: crescimento do TPV | linha 11 (`F4 >= 1`) | 18,71% (**+1,43 p.p.**) | 2,63x | `G9:G10` |
| 2 | **Recurring Payments** | **preço/mix**: take rate digital | linha 12 (`F4 >= 2`) | 19,80% (**+1,09 p.p.**) | 2,77x | `H9:H10` |
| 3 | **Cross-Selling on the Installed Base** | **margem**: CPV e SG&A sobre receita | linhas 30 e 35 (`F4 >= 3`) | 22,50% (**+2,70 p.p.**) | 3,10x | `I9:I10` |
| 4 | **Consolidation Platform** | **capital**: caixa ocioso, cessão do *float*, BNDES não sacado | aba `Teses` | **24,36%** (**+1,86 p.p.**) | **3,01x** | `Teses!I34:I35` |
| | **Total das teses** | | | **+7,08 p.p.** | | `Teses!J163` |

- **Decomposição gravada:** `Teses!E156:J163` e `Returns!E88:K96` (uma coluna por tese; as colunas somam 24,36%; checagens
  `Returns!I96:K96` = 0).
- **Ordem da escada:** volume → preço → margem → capital. A interação volume × preço (+0,13 p.p.) fica com a tese 2. Outra ordem
  muda o tamanho das barras, não o total. Declarar no slide.
- **Ganho do fundo por tese (R$ mm, fração do fundo, sem desconto; `Atribuição TIR!E139:I139`):** standalone 1.125,8 · Tier-1
  +160,3 · Recurring +111,8 · Cross-Selling +259,5 · total operacional 1.657,4. A tese 4 antecipa R$177,0 mm de dividendos e
  reduz o valor de saída ao fundo em R$246,7 mm (`Teses!E151:E152`): **sobe a TIR (o dinheiro volta antes) e baixa o MOIC**
  (3,10x → 3,01x).

**Regras de não dupla contagem (valem para o deck inteiro):**
- Tese 1 é **só volume** e tese 2 é **só preço**. O deck v1 atribuía o mesmo TPV de R$44,5 bi às duas (pág. 9): corrigido.
- Tese 3 é **só margem**. SaaS e Paytime crescem igual no standalone e na tese (`Build-Up!H19:H20` dependem só do cenário);
  a tese 3 não pode reivindicar essa receita, só o SG&A menor sobre ela.
- Tese 4 **não tem aquisição no caso-base**. O +1,86 p.p. é capital liberado. O *buy-and-build* é o uso opcional desse capital,
  testado à parte (§4.4).

---

## 1. Tese 1 — Tier-1 Wallet-Share Expansion (volume)

**Afirmação.** A Bemobi já está dentro das maiores contas recorrentes do Brasil e processa uma fração pequena do que elas
cobram. Crescer é aumentar a fatia de cada conta, não caçar logo novo.

| Fato (reportado) | Valor | Fonte |
|---|---|---|
| Presença Tier-1 | **7/10** telcos · **8/10** utilities · 2/5 educação básica · 2/7 superior · 2/5 saúde | apresentação 2T26; `DADOS §6.3` |
| **Wallet penetration (escrita)** | **3,8%** do TPV dos clientes atuais · 1,9% do TPV total dos setores | apresentação 2T26; `DADOS §6.3` |
| Wallet penetration (falada) | "5–10%" nas contas atendidas | call 2T26, 12/08/2026, CEO (transcrição Investing.com, **secundária**) |
| TPV | 2024 R$8,2 bi · 2025 R$10,9 bi (+32,9%) · 2T26 R$3,9 bi (run-rate ~R$15,6 bi) | `Build-Up!E10:F11`; release 2T26 |
| Origem do crescimento | ~2/3 contas existentes · ~1/3 novos logos | call 2T26 (gestão) |

**Decisão de base (23/11/2026):** o modelo e o deck usam **3,8%** (número escrito no deck de resultados; o regra do método põe a
apresentação acima de fala em call). "5–10%" só como citação do CEO, rotulada. O deck v1 usava os dois (pág. 8 × págs. 9 e 12).

**A conta (gravada em `Build-Up!G54:M59`, cálculo do analista):**

| Item | 2026E | 2032E tese | 2032E standalone | Célula |
|---|---|---|---|---|
| SAM = TPV 2026E ÷ 3,8% (congelado) | R$400 bi | R$400 bi | R$400 bi | `Build-Up!G55:M55` |
| TPV | R$15,2 bi | **R$44,5 bi** | R$35,9 bi | `Build-Up!M10`, `M57` |
| Wallet share implícita | 3,8% | **11,1%** | 9,0% | `Build-Up!M56`, `M58` |
| Receita por +1 p.p. de wallet share | R$90,7 mm | R$86,0 mm | — | `Build-Up!G59:M59` |
| Checagem com o TAM: 1,9% do setor → TPV setorial ≈ R$15,6 bi ÷ 1,9% ≈ R$820 bi, perto do TAM de R$1,0 tri do slide de mercado | | | | cálculo |

**Limitação.** O SAM congelado superestima a fatia de saída; com as contas crescendo 5% a.a. nominal, o SAM de 2032E seria
≈ R$536 bi e a fatia ≈ 8,3% `[est]`.

**Valor:** +1,43 p.p. (18,71% − 17,28%); EBITDA de saída R$620,1 mm contra R$551,3 mm (`Atribuição TIR!F11:G11`).

**Contraponto e quebra.** O +39% de TPV em 2026E depende do ramp de contas assinadas (Aegea, Qualicorp, Hapvida, Vitru/FMU;
50–60% do crescimento de 2027 segundo a gestão na call 2T26). **Quebra:** TPV 2027 abaixo de +22% (o standalone). Concentração
em poucas contas `[A PRODUZIR: participação dos 5 maiores clientes — FRE §1.5/§7]`. Stress: no v5 o TPV bear (+26,5% em 2027) fica
**acima** do TPV base standalone (+22%), então o teste isolado **sobe** o standalone para 18,35% (`Scenarios!E128`, recalculado em
27/11); o teste que dói é o ramp abaixo de +22%, que não está gravado.

---

## 2. Tese 2 — Recurring Payments (preço/mix)

**Afirmação.** A receita migrou de assinaturas (82,1% em 2019) para pagamentos e software (69,5% no 2T26). O mix recorrente (Pix
Automático, cartão recorrente, split/parcelado, cobrança com IA) segura o take rate melhor do que o pagamento avulso. A tese
**não** diz que o take rate sobe: diz que ele cai **menos** do que no standalone.

| Fato | Valor | Fonte |
|---|---|---|
| Pagamentos + SaaS na receita | 14,6% (2019) → **69,5%** (2T26) | `DADOS §3` |
| Take rate digital | pico 3,2% (1T23–2T23) → 2,6% (2025) → **~2,4%** (2T26) | `DADOS §6.1` |
| Pix Automático | ativo desde 1T26, 5 bancos / 16 clientes | release 1T26 (13/05/2026) |
| Custo de terceiros (MDR e adquirência) × receita de pagamentos | +56,0% × +35,1% (2025) | DFP 2025 Nota 24 |

| A conta | 2026E | 2032E | Célula |
|---|---|---|---|
| Take rate, tese | 2,27% | **2,15%** | `Build-Up!G12`, `M12` |
| Take rate, standalone | 2,27% | **1,95%** | `Scenarios!E68:I68` + regra de `Build-Up!M12` |
| EBITDA de saída: só volume → volume + preço | | R$620,1 → **R$656,6 mm** | `Atribuição TIR!G11:H11` |

**Valor:** +1,09 p.p. (19,80% − 18,71%). **Contraponto:** Pix Automático é catalisador e desintermediador (8,9 mm de
transações/mês em set/26, 9,7x jan/26, 0,12% do Pix; BCB, deck pág. 12). ⚠ O deck (pág. 4) diz que o take rate bear isolado leva o
standalone a 16,2%: era o bear de 23/11. No v5 o take rate bear (2,28% → 2,15%) fica acima do base (2,20% → 2,00%) e o teste isolado
dá **18,01%** (`Scenarios!E129`, recalculado em 27/11). **Quebra:** take rate abaixo de 2,0% antes de 2029.

---

## 3. Tese 3 — Cross-Selling on the Installed Base (margem)

**Afirmação.** Vender SaaS, Paytime e crédito à mesma conta Tier-1 custa pouco SG&A incremental: a receita nova chega por um
canal que já existe.

| Item (deck v1 págs. 13–14) | Valor | Confere |
|---|---|---|
| Receita 2025 → 2032E | R$728,8 → R$1.709,2 mm | ✓ `Build-Up!F24`, `M24` |
| SaaS 2026E → 2032E | R$183 → R$334 mm (+11% a.a.) | ✓ `Build-Up!G20`, `M20` |
| Paytime white-label 2026E → 2032E | R$101 → R$203 mm (+12% a.a.) | ✓ `Build-Up!G19`, `M19` |
| SG&A / receita | 39,2% (2025) → 27,5% (2032E) | ✓ `Build-Up!F35`, `M35` |
| SG&A por R$100 de receita nova | ΔSG&A R$184 mm ÷ ΔReceita R$980 mm ≈ **R$19** (R$39 em 2025) | ✓ cálculo |
| Margem EBITDA normalizada | 29,2% (2025) → 31,0% (2026E) → **42,4%** (2032E) | ✓ `Build-Up!F43:M43` |
| EBITDA normalizado 2032E | **R$725 mm** | ✓ `Build-Up!M42` |
| FCFE 2027–2032 | 65 · 148 · 113 · 232 · 233 · 305 | ✓ `Atribuição TIR!I151:I156` |
| "R$510mm Value from margin, 31% of gain" (pág. 14) | ✓ confere com a ponte por driver (`Returns!D35:E35`), que mede **toda** a expansão de margem, inclusive a do standalone; o incremental da tese 3 é **R$259,5 mm** (`Atribuição TIR!H139`). Declarar a base no slide | ✓ base a rotular |
| Matriz "11 of 25 cells sold today" (pág. 13) | mapeamento do grupo, sem fonte por célula | rotular "team mapping" |

**Valor:** +2,70 p.p. (22,50% − 19,80%), a maior tese. **Contraponto:** o deck (pág. 4) diz que custos bear isolados levam o
standalone a 13,1%: era o bear de 23/11. No v5 os custos bear (CPV 30,4% → 28%, SG&A 31,4% → 28%) ficam abaixo dos do base (31,5% →
29,5%) e o teste dá **19,25%** (`Scenarios!E130`, recalculado em 27/11), ou seja, deixou de ser stress; a Paytime roda a ~20% de margem EBITDA contra ~36,8% do core e só converge para ~30% em 2–3 anos
(meta da gestão, `DADOS §16`). **Quebra:** margem normalizada abaixo de 35% em 2028E.

---

## 4. Tese 4 — Consolidation Platform (capital)

**Afirmação (com o limite).** A Bemobi é uma consolidadora (8 aquisições desde 2021) que financia a consolidação competindo com um
payout de 100%. O fundo entra a **6,67x** numa plataforma que pagou **~10,1x** pela Paytime. Com o bloco, muda a política de
capital: libera o caixa parado, financia o *float* com cessão de recebíveis e saca o BNDES contratado. **O caso-base mede só o
capital liberado. Aquisições novas não estão no caso-base.**

| Fato | Valor | Fonte |
|---|---|---|
| Aquisições | M4U, Tiaxa (2021) · 7aZ, Agenda Edu (2023) · Wave Tech, Friday (2024) · Paytime, Celer (2025) | `DADOS §16` |
| Paytime | R$28,1 mm (caixa + escrow) por 50,1% + opções sobre 49,9% (valor justo R$127,4 mm) ÷ EBITDA anualizado R$15,4 mm `[est]` (receita 9M25 R$57,9 mm × 4/3 × ~20%) = **10,07x** | `Teses!E8:E14`; DFP 2025 Nota 1.1 |
| Capital devolvido × FCF real (2025) | R$288 mm × R$61 mm | `DADOS §9` |
| Caixa líquido ajustado | R$578 mm (2024) → R$179 mm (4T25) → **R$114 mm** (2T26) | `DADOS §10.2` |

| Alavanca | ΔTIR sobre 22,50% | Célula |
|---|---|---|
| Caixa ocioso distribuído (R$114 mm em 2027) | +0,44 p.p. | `Teses!F36` |
| Cessão do *float* (80% do *float* líquido, 11% pré-IR) | +1,09 p.p. | `Teses!G36` |
| BNDES não sacado (R$46 mm, 5% pré-IR) | +0,22 p.p. | `Teses!H36` |
| **Todas, com interação** | **+1,86 p.p.** → 24,36% / 3,01x | `Teses!I34:I36` |
| = dividendo incremental − valor de saída | +4,00 p.p. − 2,13 p.p. | `Teses!E149:E150` |

### 4.4 O *buy-and-build* como opção (gravado em `Teses!C176:J214`)
Teste: R$200 mm investidos no fim de 2028, EBITDA adquirido crescendo 10% a.a., sem sinergia, conversão EBITDA → FCFE de 34,7%
(a do caso com teses), saída 2032 a 6,67x. Todos os inputs são `[est]` com comentário na célula.

| Múltiplo pago | 5,0x | 6,0x | 6,67x | 8,0x | 10,07x (Paytime) |
|---|---|---|---|---|---|
| ΔTIR, R$200 mm | −0,12 p.p. | −0,37 p.p. | **−0,50 p.p.** | −0,69 p.p. | −0,89 p.p. |

**Múltiplo máximo que não dilui a TIR: 4,65x** (`Teses!E207`). Leitura: como o caso com teses já rende 24%, uma aquisição só soma
se for comprada abaixo de ~4,6x ou com sinergia relevante. **Repetir o preço da Paytime destrói valor.** É o argumento para a
regra de capital vinculante (M&A só abaixo do hurdle), não para um plano de aquisições.

**Contraponto e quebra.** Cessão e BNDES são passivo na companhia (o deal segue sem dívida de aquisição); a saída carrega −R$247 mm
ao fundo. O bloco de 38,22% não é controle (sem acordo de acionistas desde 30/11/2023). **Quebra:** sem assento no conselho e sem
política de capital vinculante, a tese 4 vale zero e o caso volta a 22,50%.

### 4.5 A OPA do Estatuto (Arts. 42–44) — risco que o deck não mostra
**Fato (Estatuto Social, `fontes_bemobi/Outros_BMOB3/Estatuto_Social_Bemobi.pdf`, Art. 42):** quem atinge **25%** das ações
("Participação Relevante") tem 30 dias para lançar OPA por **todas** as ações dos demais acionistas. **Preço (Art. 43):** o maior
entre a cotação mais alta dos 12 meses anteriores e 120% do maior preço pago pelo adquirente em 6 meses. Se passar de 50% depois do
leilão, o adquirente compra as sobras em 30 dias (§2º). As exceções (§5º: OPA por todas as ações, fusão/incorporação, atingimento
involuntário) não cobrem a compra privada do bloco.

**Modelo (`Deal!C63:F95`, novo no v5):** chave `Deal!F65` (0 no caso base), estrutura `F66` (1 = bloco + OPA do Art. 42; 2 = OPA
voluntária em que a Otello vende no próprio leilão), máxima de 12 meses R$34,80 (`F72`, input), adesão 100% (`F83`).

| Caso (recalculado no Excel em 27/11/2026) | Preço da OPA | Custo da OPA | Cheque do fundo | TIR / MOIC, todas as teses |
|---|---|---|---|---|
| Caso base (OPA desligada) | — | — | R$789 mm | **24,36% / 3,01x** |
| Estrutura 1, adesão 100% | R$34,80 | R$1.765 mm | R$2.580 mm | **18,08% / 2,35x** |
| Estrutura 2, adesão 100% | R$34,80 | R$1.765 mm | R$2.947 mm | **14,94% / 2,06x** |

Nos dois casos o fundo fica com 100% e o free float cai abaixo do mínimo do Novo Mercado (`Deal!F94`). **Leitura:** a tese só fica
de pé se a OPA for dispensada em assembleia (ou a compra parar abaixo de 25%). É condição precedente do deal, como os assentos no
conselho. `[A PRODUZIR: parecer jurídico sobre a dispensa da OPA e eventual cláusula que penalize a supressão do Art. 42]`.

---

## 5. Retorno, cenários e sensibilidade

| Caso | TIR | MOIC | Múltiplo de saída | Célula |
|---|---|---|---|---|
| Standalone | 17,28% | 2,43x | 6,67x | `Atribuição TIR!F9:F10` |
| Teses operacionais (1+2+3) | 22,50% | 3,10x | 6,67x | `Returns!F15:F16`, `Control Panel!I14:I16` |
| **Todas as teses (headline)** | **24,36%** | **3,01x** | 6,67x | `Teses!I34:I35`, `Control Panel!I18:I20` |
| **Bear (v5: sem prêmio, operação bear, saída 5% abaixo do múltiplo de mercado)** | **22,01%** (operacional 20,36%) | **2,72x** (2,80x) | 6,33x | `Returns!D25:I25`, `Scenarios!F113:F116` |
| Bull (desconto 10%, saída 10% acima) | 31,81% (operacional 29,22%) | 3,99x (4,09x) | 7,33x | `Returns!H27:I27`, `Deal e Retornos!M19` |

> **Correção de 27/11/2026 (bear do v5 — é a correção do slide 18 do deck).** O deck final ainda mostra o bear de 23/11
> (EBITDA de saída 325, 6,0x, **1,1x / 2,0%**, com prêmio de 20% na entrada). O v5 mudou as premissas do bear: prêmio de entrada
> 20% → **0%** (`Scenarios!E20`), saída −10% → **−5%** do múltiplo de entrada (`E19`, 6,33x), e drivers bear mais brandos
> (`E46:I54`: TPV +26,5% → +14,25%; take rate 2,28% → 2,15%; CPV 30,4% → 28%; SG&A 31,4% → 28%; Paytime e SaaS iguais ao base;
> Microfinance −2% e Subscriptions −5% a.a.). Resultado: EBITDA de saída **677**, **2,72x / 22,0%** com as teses. As demais
> premissas do bear (capex, rendimento do caixa, juros do BNDES, fees, Ke, g, lucro da Paytime) passaram a ser iguais às do base
> (`Scenarios!E10:E23`).
> **O slide 3 (Expected Returns) cita o mesmo bear de 1,10x / 2,0% e precisa da mesma troca.**
>
> **Leitura crítica (para a banca).** O bear do v5 ficou **acima do standalone** (22,0% contra 17,3%) e só 2,35 p.p. abaixo do
> caso base com as teses, porque os drivers bear superam os drivers base nas linhas de TPV, take rate e custos. Ele passou a medir
> "as teses entregam menos", não "o negócio piora". A defesa é que o caso do fundo usa drivers bull (`Build-Up!H11:H12`); o ataque
> é "isso não é um bear". O downside real está no **preço** (prêmio de 20% → 19,7%), no **múltiplo de saída** (5,0x → 19,6%) e na
> **OPA do Estatuto** (até 14,9%, §4.5).
>
> **Correção de 23/11/2026 (múltiplo de saída, mantida).** O múltiplo de saída parte do múltiplo de mercado na entrada (6,67x),
> não do preço pago com prêmio/desconto (`Scenarios!E18:G18`).

### 5.1 DCF (aba `Valuation`, mudou no v5)
O valor terminal passou de perpetuidade de Gordon para **múltiplo de saída**: 6,67x o EBITDA normalizado de 2032E (`Valuation!E12:E13`,
`P27`), descontado ao WACC de 17,7% (`E11`). Resultado: EV R$2.696 mm, valor terminal = 67% do EV, g implícito 9,6% (`E40:E42`);
equity R$2.794 mm; **R$33,49/ação** (`E51`), 40,9% acima do preço de R$23,76 (antes R$25,89, +9%). A entrada fica 29% abaixo do DCF
(`Deal e Retornos!E23`). Ressalva: com valor terminal no mesmo múltiplo da entrada, o DCF deixa de ser um teste independente do preço;
o g implícito de 9,6% nominal é alto para perpetuidade.

**TIR por ano de saída, todas as teses** (`Atribuição TIR!F200:G207`): 2030 27,6% / 2,35x · 2031 26,0% / 2,71x · **2032 24,4% /
3,01x** · 2033 23,1% / 3,32x · 2034 22,1% / 3,63x · 2035 21,3% / 3,93x · 2036 20,6% / 4,22x · 2037 19,9% / 4,49x.

**Sensibilidade, todas as teses** (`Returns!M56:S61`, tabela viva): prêmio 0% e saída 5,0x → 19,6%; prêmio 10% → 21,9%; prêmio 20%
→ 19,7%; desconto 10% e saída 7,5x → 29,3%. Teses operacionais: `Returns!C56:I61` (prêmio 20% → 18,5%; saída 5,0x → 18,1%).

**Red team** (`Scenarios!C123:J134`, **recalculado no Excel em 27/11/2026 com o bear do v5** e gravado na planilha):

| Teste | Standalone | Teses operacionais | Todas as teses |
|---|---|---|---|
| Base | 17,28% / 2,43x | 22,50% / 3,10x | 24,36% / 3,01x |
| Operação bear a preço de mercado e saída flat | 17,28% / 2,43x | 21,16% / 2,91x | 22,88% / 2,83x |
| TPV bear isolado | **18,35%** / 2,58x | sem efeito | sem efeito |
| Take rate bear isolado | **18,01%** / 2,51x | sem efeito | sem efeito |
| CPV e SG&A bear isolados | **19,25%** / 2,64x | sem efeito | sem efeito |
| Capital de giro bear isolado | sem efeito (igual ao base) | sem efeito | sem efeito |
| Prêmio de entrada de 20% | 13,44% / 2,02x | 18,48% / 2,58x | **19,70%** / 2,51x |
| Saída a 5,0x | 13,14% / 1,97x | 18,10% / 2,50x | **19,59%** / 2,41x |

Antes (23/11), com o bear antigo: custos bear → 13,1%; TPV bear → 15,4%; take rate bear → 16,2%; operação bear flat → 7,5%. **Esses
são os números citados no slide 4 do deck final e não se reproduzem no v5.** Prêmio de 20% e saída a 5,0x não mudaram.

---

## 6. Os pontos de ataque (e a resposta)

1. **Teses 1 e 2 parecem a mesma coisa.** Volume × preço, linhas diferentes do modelo, +1,4 e +1,1 p.p.
2. **"Consolidation" sem aquisição no caso-base.** O caso-base mede o capital que financia a consolidação; o teste de bolt-on mostra
   que só vale abaixo de ~4,6x. A alternativa seria chamá-la de "Capital Policy"; mantivemos o nome porque o capital liberado é o que financia a consolidação.
3. **3,8% × 5–10%.** Uma métrica (3,8%), uma fonte, todos os slides.
4. **Margem +11 p.p.** Maior tese e maior sensibilidade; a prova é o R$19 por R$100 de receita nova.
5. **Influência sem controle.** Tudo depende de direitos de governança ainda não negociados.
6. **Beta.** Beta observado de 5 anos = 0,11 (StockAnalysis, 23/11/2026; `WACC!E11`); a Investing.com não divulga e a TradingView dá
   1,41 em 1 ano. O CAPM com 0,11 daria Ke de 10,4%, sem robustez; o Ke usado continua 18% `[est]` (`WACC!E38`). Resposta à banca:
   beta observado de small cap pouco líquida não é estimador confiável; o retorno do fundo (TIR) não depende do Ke. (O slide 5 do
   deck final mostra beta 1,56, de agregador, sem uso no modelo.)
7. **"Comprar 38% não dispara a poison pill?"** Sim: o gatilho do Art. 42 é 25%. Resposta: dispensa em assembleia como condição
   precedente; sem ela, a TIR cai para 18,1% (estrutura 1) ou 14,9% (§4.5).
8. **"Seu bear é quase o base."** Bear do v5 = 22,0% contra 24,4%. Resposta: o bear mede entrega parcial das teses; o downside está
   em preço, múltiplo e OPA (§5).
9. **Inconsistências do deck já mapeadas** (`outputs/QA_Stress_Test_Bemobi.pdf` e `Storytelling_BMOB3.md`, "Errata do deck entregue"): 12/15 × 16/20 × 7/10 e 8/10 clientes; caixa líquido R$114 mm (2T26) × R$179 mm (4T25); rótulo "T2" no slide 15; bear
   1,1x / 2,0% nos slides 3 e 18; 16,2% e 13,1% no slide 4.
