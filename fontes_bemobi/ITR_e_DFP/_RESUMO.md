# Resumo — DFP 4T25, ITR 1T26 e ITR 2T26 (BMOB3)

**Status:** ✅ ATUALIZADO EM 06/11/2026 — DFP 2025 auditada, ITR 1T26 e ITR 2T26.
**Consolidado em:** `analise/Roteiro_analise_bmob3_PEP.md` (a tese) · `DADOS_BMOB3.md` (os números — doc único, consolidado).
**Fontes:** `DFP 4T25.pdf` (119 p., exercício 2025 **auditado** — auditor **PwC** em 2025; a partir de 2026, **EY**) · `ITR 1T26.pdf` (82 p., revisão limitada, 31/03/2026, publicado em 12/05/2026) · `ITR 2T26.pdf` (91 p., revisão limitada, 30/06/2026)
**Método:** leitura das demonstrações consolidadas + notas explicativas dirigidas. Lentes: lentes quality of earnings e auditoria de planilha (conferência aritmética de todas as pontes).
**Hierarquia de fontes:** o ITR/DFP é a **base contábil oficial** e **prevalece** sobre release/deck. Tudo em **R$ mil**, consolidado, salvo indicação.

> ⚠ **Esta etapa revela a diferença mais importante da análise inteira:** a Bemobi comunica um negócio de **R$729 mm de receita e 72,8% de margem bruta**; a contabilidade mostra **R$1,696 bilhão de receita e 25,7% de margem bruta**. Ambos estão corretos — e a ponte entre eles (§1) muda como se modela a empresa.

---

## 1. 🔑 A PONTE DA HARMONIZAÇÃO M4U — decifrada e reconciliada

A Nota 23 (Receita) e a Nota 24 (Custos) permitem reconstruir **exatamente** o ajuste que a empresa nunca mostra em número aberto:

| Linha (2025, R$ mil)                                                                                                   | Valor               |
| ---------------------------------------------------------------------------------------------------------------------- | ------------------- |
| Prestação de serviços                                                                                               | 710.244             |
| **Revenda de mercadorias** (recarga pré-paga via **Multidisplay**, onde a Bemobi atua como *principal*) | **1.119.050** |
| Receita bruta                                                                                                          | 1.829.294           |
| (−) Tributos sobre receita (ISS, PIS, COFINS, CPRB, ICMS)                                                             | (132.887)           |
| **= Receita líquida CONTÁBIL**                                                                                 | **1.696.407** |
| (−) Custo das mercadorias revendidas                                                                                  | (967.639)           |

**Reconciliação (cálculo do analista — confere na casa do milhar):**

```
Receita líquida contábil                      1.696.407
(−) Revenda de mercadorias (bruto)           (1.119.050)
(+) Margem líquida da revenda                   151.411   ← 1.119.050 − 967.639
= RECEITA LÍQUIDA HARMONIZADA                   728.768   ✓ = R$728,8 mm divulgados
```

**O que isso significa (julgamento — é material para a tese):**

1. A **distribuição física de recarga** movimenta **R$1,119 bi** e gera apenas **R$151,4 mm de margem bruta (13,5%)**. Ou seja: **66% da receita bruta contábil** vira **21% da receita harmonizada**.
2. A harmonização é **legítima e bem divulgada** (CPC 47/IFRS 15 — a empresa é principal, então contabiliza pelo bruto), mas **infla enormemente qualquer múltiplo calculado sobre receita contábil**. *EV/Receita usando a base contábil é inútil — sempre usar a harmonizada.*
3. **Consequência para o modelo:** a linha de revenda é um **negócio de baixíssima margem, capital-intensivo e em declínio** empacotado dentro do "legado". Ao projetar, modelar **em separado** (volume × margem de 13,5%), nunca junto com Pagamentos/SaaS.
4. **Margem bruta:** contábil **25,7%** (436.785/1.696.407) vs. harmonizada **72,8%**. A diferença adicional vem de o "Lucro Bruto Ajustado" **excluir do CPV** a depreciação/amortização (52.224) e o pessoal (44.571): 436.785 + 52.224 + 44.571 ≈ **533,6** ≈ 530,8 ✓.

---

## 2. 🔑 PONTE EBITDA CONTÁBIL → AJUSTADO (fecha a lacuna aberta desde o P1)

| (R$ mil, 2025)                                              | Valor                | Cálculo                 |
| ----------------------------------------------------------- | -------------------- | ------------------------ |
| EBIT (Resultado antes do fin. e tributos)                   | **143.651**    | DRE 3.05                 |
| (+) Depreciação e amortização                           | 66.495               | DFC 6.01.01.04           |
| (+) Depreciação de direitos de uso                        | 2.908                | DFC 6.01.01.02           |
| **= EBITDA CONTÁBIL**                                | **213.054**    | *cálculo do analista* |
| (+) Ajustes não recorrentes (reestruturação + M&A + ILP) | 31.946               | FRE §2.5 (R$32,0 mm)    |
| **= EBITDA AJUSTADO divulgado**                       | **245.000** ✓ | confere                  |

> **A estimativa do P3 estava certa e agora é fato:** o **EBITDA normalizado é R$213,1 mm**, não R$245,0 mm. A diferença de **R$31,9 mm (15,0% do EBITDA contábil)** são itens que **recorrem** num *serial acquirer* com 8 aquisições. **Impacto direto no valuation:** ao múltiplo de ~5,5x EV/EBITDA 2026E do sell-side (calculado sobre o ajustado), o múltiplo real sobre EBITDA normalizado é **~15% mais caro**.
> Série de ajustes: **2023 R$22,5 mm · 2024 R$13,8 mm · 2025 R$32,0 mm** — sem tendência estável, o que por si só desqualifica o rótulo "não recorrente".

---

## 3. DRE consolidada (contábil)

| (R$ mil)                                     | 2025                | 2024        | 2023      | 2T26              | 2T25      |
| -------------------------------------------- | ------------------- | ----------- | --------- | ----------------- | --------- |
| Receita líquida                             | **1.696.407** | 1.498.065   | 1.307.844 | **497.297** | 408.524   |
| Custo dos bens/serviços                     | (1.259.622)         | (1.153.457) | (997.409) | (363.724)         | (304.836) |
| **Resultado bruto**                    | **436.785**   | 344.608     | 310.435   | **133.573** | 103.688   |
| Margem bruta contábil                       | 25,7%               | 23,0%       | 23,7%     | 26,9%             | 25,4%     |
| Despesas G&A                                 | (293.309)           | (226.576)   | (217.432) | (80.353)          | (67.642)  |
| **EBIT**                               | **143.651**   | 120.024     | 94.832    | **53.014**  | 36.072    |
| Resultado financeiro                         | **+54.803**   | +44.266     | +37.071   | **−2.315** | +15.971   |
| — Receitas financeiras                      | 80.719              | 58.852      | 62.777    | 10.042            | 21.313    |
| — Despesas financeiras                      | (25.916)            | (14.586)    | (25.706)  | (12.357)          | (5.342)   |
| LAIR                                         | 198.454             | 164.290     | 131.903   | 50.699            | 52.043    |
| IR/CS                                        | (37.192)            | (44.127)    | (45.014)  | (12.413)          | (17.376)  |
| **Lucro líquido consolidado**         | **161.262**   | 120.163     | 86.889    | **38.286**  | 34.667    |
| — Atribuível aos**controladores**    | **156.660**   | 119.467     | 86.600    | **33.235**  | 33.233    |
| — Atribuível a**NÃO controladores** | **4.602**     | 696         | 289       | **5.051**   | 1.434     |
| LPA (R$/ação)                              | 1,86                | 1,39        | 1,00      | 0,39              | 0,39      |

**⚠ Leituras críticas:**

1. **A âncora "R$161 mm" confirmada em definitivo:** R$161.262 = lucro **consolidado** (antes de minoritários). O atribuível aos controladores é **R$156.660**. *Para P/E e para o equity value, usar R$156,7 mm.*
2. **🚨 Os minoritários estão explodindo:** de R$696 mil (2024) → R$4.602 (2025) → **R$5.051 só no 2T26** (13,2% do lucro consolidado do trimestre, vs. 4,1% no 2T25). Como a Bemobi detém **apenas 50,1% da Paytime**, **quase metade do lucro da Paytime não pertence ao acionista da BMOB3**. Um modelo que projete a Paytime a 100% **superestima o equity value**. *Este é um erro fácil de cometer e provavelmente o farão os outros grupos.*
3. **O resultado financeiro virou:** de **+R$16,0 mm** (2T25) para **−R$2,3 mm** (2T26) — R$18,3 mm de deterioração, por menor caixa (dividendos + Paytime) e efeito swap. Em 2025 o financeiro foi **+R$54,8 mm**, ou seja, **28% do LAIR veio de juros**, não da operação. Com o caixa caindo, essa muleta desaparece.
4. **Alíquota efetiva baixa:** 18,7% em 2025 (37.192/198.454) — via JCP e Lei do Bem. Sustentabilidade a monitorar.
5. **EBIT do 2T26 +47%** (36,1 → 53,0) — a operação de fato acelerou; o lucro só não acompanhou por causa do financeiro e dos minoritários.

---

## 4. Balanço patrimonial consolidado

| (R$ mil)                                                          | 30/06/2026           | 31/12/2025           | 31/12/2024 |
| ----------------------------------------------------------------- | -------------------- | -------------------- | ---------- |
| **Ativo total**                                             | **2.018.599**  | 1.865.280            | 1.627.212  |
| Caixa e equivalentes                                              | 297.100              | 241.156              | 378.610    |
| Aplicações financeiras                                          | 30.865               | 122.000              | 209.965    |
| **→ Caixa + aplicações**                                 | **327.965** ✓ | **363.156** ✓ | 588.575    |
| Contas a receber (circ.)                                          | 1.009.055            | 808.130              | 399.944    |
| — Clientes                                                       | 241.062              | 203.353              | 191.402    |
| —**Valores a receber de operadoras de meios de pagamento** | **767.993**    | **604.777**    | 208.542    |
| Estoques                                                          | 16.388               | 15.539               | 15.740     |
| **Intangível**                                             | **497.719**    | **510.839**    | 477.396    |
| Imobilizado                                                       | 18.772               | 21.434               | 16.393     |
| **Passivo circulante**                                      | **855.743**    | 686.239              | 405.790    |
| — Fornecedores                                                   | 135.400              | 131.628              | 122.843    |
| —**Valores a repassar a operadoras/utilities**             | **567.874**    | **444.723**    | 145.653    |
| — Contraprestações a pagar (circ.)                             | 46.388               | 8.912                | 0          |
| **Passivo não circulante**                                 | **194.262**    | 205.684              | 51.383     |
| — Empréstimos e financiamentos (BNDES)                          | 40.256               | 18.857               | 0          |
| —**Contraprestações a pagar (ñ circ.) = earn-out**      | **126.397**    | **155.589**    | 10.590     |
| **Patrimônio líquido**                                    | **968.594**    | 973.357              | 1.170.039  |
| — Ações em tesouraria                                          | **(53.425)**   | (18.502)             | (4.233)    |
| — Participação de não controladores                           | **27.739**     | 18.785               | 3.542      |

### 4.1 Dívida líquida — e por que há duas respostas

| (R$ mil, 30/06/2026)                                        | Valor              |
| ----------------------------------------------------------- | ------------------ |
| Caixa + aplicações                                        | 327.965            |
| (−) Empréstimos (circ. 944 + ñ circ. 40.256)             | (41.200)           |
| **= Caixa líquido "clássico"**                      | **+286.765** |
| (−)**Contraprestações a pagar** (46.388 + 126.397) | (172.785)          |
| **= Caixa líquido ajustado por earn-out**            | **+113.980** |

> **Julgamento:** as *contraprestações a pagar* (**R$172,8 mm**) são obrigação contratual de aquisição — em análise de PE tratam-se como **dívida** (*debt-like item*). Isso **derruba a folga de caixa de R$287 mm para R$114 mm**, e é decisivo para o *equity bridge* do valuation. A empresa é **caixa-líquido positivo**, mas muito menos do que o headline sugere. **Dívida bruta ainda é irrisória** — a estrutura de capital é praticamente 100% equity, o que abre espaço teórico para alavancagem numa tese de LBO.

### 4.2 🚨 O balanço de pagamentos (*float*) — o motor de consumo de caixa

| (R$ mil)                                      | 30/06/2026        | 31/12/2025        | 31/12/2024       |
| --------------------------------------------- | ----------------- | ----------------- | ---------------- |
| A receber de operadoras de meios de pagamento | 767.993           | 604.777           | 208.542          |
| (−) A repassar a operadoras/utilities        | (567.874)         | (444.723)         | (145.653)        |
| **= Float líquido investido**          | **200.119** | **160.054** | **62.889** |

**Crescimento do capital empregado no float: +154% em 2025 e +25% em 6 meses de 2026.** Cada real de TPV novo exige capital de giro. A gestão descreve isso como *"decisão de investir num produto de forte crescimento com ROIC acima da média"* — plausível, **mas é caixa que sai** e escala com o TPV. **Modelar como investimento obrigatório atrelado ao crescimento do TPV, não como capital de giro neutro.**

---

## 5. 🚨 FLUXO DE CAIXA — o achado que desafia a Tese 2 ("compounder autofinanciado")

| (R$ mil)                                     | 2025                | 2024              | 6M26               | 6M25      |
| -------------------------------------------- | ------------------- | ----------------- | ------------------ | --------- |
| Caixa gerado nas operações                 | 266.887             | 234.917           | 153.472            | 120.823   |
| Variações em ativos/passivos               | **(87.616)**  | (22.708)          | **(74.046)** | (43.214)  |
| — a receber de operadoras                   | (382.152)           | (101.749)         | (163.216)          | (97.056)  |
| — a repassar a operadoras                   | +285.561            | +72.016           | +123.151           | +65.756   |
| IR/CS pagos                                  | (61.031)            | (44.306)          | (35.715)           | (19.568)  |
| **= Caixa líquido operacional (OCF)** | **117.609**   | **167.143** | **43.193**   | 57.667    |
| (−) Capex (imobilizado + intangível)       | (56.611)            | (52.305)          | (27.947)           | (28.037)  |
| **= FCF REAL**                         | **60.998**    | **114.838** | **15.246**   | 29.630    |
| Dividendos pagos                             | **(265.424)** | (40.425)          | (14.132)           | (109.256) |
| Recompra de ações                          | (22.578)            | (16.978)          | **(44.259)** | (22.579)  |
| Aquisição de controladas (Paytime+Celer)   | (27.725)            | (8)               | —                 | —        |
| Captação BNDES                             | +19.002             | 0                 | +21.415            | +19.002   |
| **Variação de caixa no período**    | **(137.454)** | +115.637          | +55.944*           | —        |

\* 6M26 inclui +91.135 de resgate de títulos (transferência entre aplicações e caixa, não geração).

### O confronto que precisa entrar no deck

| Métrica 2025                                    | Valor                | O que inclui                                              |
| ------------------------------------------------ | -------------------- | --------------------------------------------------------- |
| "Geração de Caixa Ajustada"**divulgada** | **R$188,4 mm** | EBITDA aj. − Capex                                       |
| **FCF real (contábil)**                   | **R$61,0 mm**  | OCF real − Capex —*inclui capital de giro e impostos* |
| **Gap**                                    | **R$127,4 mm** | capital de giro (−87,6), impostos (−61,0) e add-backs   |

**Conclusão (julgamento do analista — provavelmente o insight mais forte da nossa tese):**

> A métrica de **"conversão de caixa de 76,9%"** que a empresa (e o sell-side) usa **exclui capital de giro e impostos**. Considerando ambos, a conversão real de EBITDA ajustado em FCF foi de **24,9%** em 2025 (61,0/245,0), não 76,9%.
>
> Em 2025 a Bemobi devolveu **R$288,0 mm** ao acionista (R$265,4 dividendos + R$22,6 recompra) contra um **FCF real de R$61,0 mm** — um **déficit de R$227,0 mm**, financiado por **resgate de aplicações (R$88,0 mm)**, **queda de caixa (R$137,5 mm)** e **dívida BNDES (R$19,0 mm)**. O patrimônio líquido caiu de R$1.170,0 mm para **R$973,4 mm**.
>
> **Isso não torna a empresa ruim** — a operação gera caixa e o consumo de giro é crescimento real. Mas **o payout de 100% não é autofinanciado pelo fluxo de caixa corrente**: está sendo pago com o balanço herdado do IPO. Em 6M26 o padrão persiste (FCF R$15,2 mm vs. R$58,4 mm devolvidos). **A Tese 2 do Roteiro ("compounder autofinanciado, conversão 81,5%") precisa ser reescrita** — ou vira o furo que a banca vai encontrar.

---

## 6. Combinações de negócios (Notas 1.1 e 1.2) — Paytime e Celer

### Paytime Fintech S.A. — 50,1%, via **Bemobi Paytech Ltda.**, em **30/12/2025**

| Ativo identificado                                                          | R$ mil           | Vida útil |
| --------------------------------------------------------------------------- | ---------------- | ---------- |
| Ativos líquidos adquiridos (50,1%)                                         | 10.702           | indefinida |
| Tecnologia                                                                  | 9.438            | 60 meses   |
| **Carteira de clientes** (PMEs de subadquirência/varejo e serviços) | 18.457           | 84 meses   |
| **Ágio (goodwill) por rentabilidade futura**                         | **18.187** | indefinida |
| **Total do ativo reconhecido**                                        | **56.784** |            |

- **Pagamento em caixa no fechamento: R$18.971** (30/12/2025).
- **Retenção (escrow) de R$9.125 até 31/12/2031**, corrigida pelo **CDI**, para eventuais passivos.
- **Opções de compra da participação remanescente em 2029 e 2031**, atreladas à performance **2026–2030** (FRE).
- *A amortização de Tecnologia (60m) + Carteira (84m) ≈ **R$4,5 mm/ano** — é exatamente o tipo de item que a empresa exclui do "lucro ajustado".*

### Celer Processamento (hoje **Bemobi Soluções de Pagamentos Ltda.**) — 100%, em **30/12/2025**

| Ativo identificado                    | R$ mil          | Vida útil |
| ------------------------------------- | --------------- | ---------- |
| Ativos líquidos adquiridos           | 608             | indefinida |
| Tecnologia (gateway + gestão de POS) | 2.943           | 36 meses   |
| **Ágio**                       | **5.203** | indefinida |
| **Total**                       | **8.754** |            |

- Pago **R$8.840** em 29/12/2025; valor final R$8.754 (**R$86 a receber no 1S26**).
- Ativos destinados à nova unidade **Bemobi PaaS**.

**Ágio total das duas operações: R$23,4 mm.** O ágio consolidado vem de combinações de **2015, 2021, 2023, 2024 e 2025** (Nota 3.1) — o **"2024" confirma a aquisição Friday**, cujo valor **não é divulgado nem no FRE nem na DFP** (pendência). Intangível total: **R$497,7 mm** (2T26), ~25% do ativo. Tributos diferidos mostram **ágio de R$52.677** com efeito fiscal — a empresa espera **dedutibilidade fiscal** do ágio.

---

## 7. Indicadores calculados (com a conta explícita)

| Indicador                               | Cálculo                              | Resultado                                      |
| --------------------------------------- | ------------------------------------- | ---------------------------------------------- |
| **EBITDA contábil 2025**         | 143.651 + 66.495 + 2.908              | **R$213,1 mm**                           |
| Margem EBITDA s/ receita harmonizada    | 213.054 / 728.768                     | **29,2%** *(vs. 33,6% divulgada)*      |
| **Dívida líquida (clássica)**  | 41.200 − 327.965                     | **−R$286,8 mm (caixa líquido)**        |
| **Dívida líquida + earn-out**   | 41.200 + 172.785 − 327.965           | **−R$114,0 mm (caixa líquido)**        |
| Dívida bruta / EBITDA aj.              | 41.200 / 245.000                      | **0,17x** (praticamente sem alavancagem) |
| **Conversão real de caixa 2025** | FCF 60.998 / EBITDA aj. 245.000       | **24,9%** *(vs. 76,9% divulgada)*      |
| **ROIC aproximado 2025**          | NOPAT 116,7 ÷ Cap. investido 629,5   | **≈18,5%** ¹                           |
| ~~Take rate implícito~~               | ~~(% Pagamentos × receita) ÷ TPV~~ | **❌ CÁLCULO INVÁLIDO — ver ²**      |
| Alíquota efetiva 2025                  | 37.192 / 198.454                      | **18,7%**                                |
| Float líquido / TPV run-rate           | 200.119 / 15.600.000                  | ≈1,3% do TPV                                  |

¹ NOPAT = EBIT 143.651 × (1 − 18,74%) = 116,7; Capital investido = PL 973.357 + dívida 19.286 − caixa 363.156 = 629.487. *Estimativa: usa saldos de fim de exercício e não ajusta ágio.*
² ⚠ **ERRO CORRIGIDO PELO P5.** Este cálculo estava **errado** e a premissa de que "a empresa não divulga" também: **o take rate É divulgado**, na linha 12 da aba `KPIs` das planilhas. O valor real do 2T26 é **2,4%**, não 2,87%. O erro veio de usar como numerador **toda** a receita de Pagamentos, quando a linha contém três componentes (*Pagamentos Digitais* + *Paytime White Label* + *Distribuição de Recarga Física*) e o TPV mede **apenas os Digitais**. **Série real: 3,2% (pico 1T/2T23) → 2,6% (2024/2025) → 2,8% (1T26) → 2,4% (2T26)** — declínio estrutural de −25% em 3 anos. Ver **P5 §2**.

---

## Atualização 06/11/2026 — ITR 1T26 oficial

**Fonte e integridade.** Arquivo baixado do RI da Bemobi: `ITR 1T26.pdf`, publicado em **12/05/2026**, 82 páginas, demonstrações consolidadas em **R$ mil** e relatório de revisão limitada da **EY** sem modificação. Hash SHA-256: `F104C334A2B3465D37A807BF1639421FD3C21DD09EEB7016875F1A1D38EA1408`. Link de origem: `https://api.mziq.com/mzfilemanager/v2/d/deed72f2-beae-4c6f-b423-db57178bae31/231806ba-ccff-1fe4-ad02-a005d41f9d7c?origin=2`.

| Evidência primária | Valor | Localizador no ITR 1T26 | Tratamento |
| --- | ---: | --- | --- |
| Receita líquida contábil | R$482.959 mil | Demonstração do resultado, p. 13 | Fato contábil; não confundir com receita harmonizada. |
| Lucro líquido consolidado | R$38.229 mil | Demonstração do resultado, p. 13 | R$34.212 mil atribuível aos controladores e R$4.017 mil aos não controladores. |
| Caixa + aplicações financeiras | R$349.216 mil | Balanço, pp. 11–12 | R$229.828 mil + R$119.388 mil; base contábil. |
| Float líquido de pagamentos | R$185.592 mil | Balanço, pp. 11–12 | R$744.554 mil a receber de operadores menos R$558.962 mil a repassar. |
| Fluxo de caixa operacional | -R$11.341 mil | DFC, pp. 15–16 | O consumo de giro de R$67.223 mil explica a diferença para o caixa operacional antes de giro. |

**Testes aritméticos executados (R$ mil):** `38.229 = 34.212 + 4.017` ✓; `349.216 = 229.828 + 119.388` ✓; `185.592 = 744.554 - 558.962` ✓; `-11.341 = 73.739 - 67.223 - 17.857` ✓; `-11.328 = -11.341 - 12.102 + 20.586 - 8.471` ✓. Os resultados já constavam nas séries da planilha de RI e agora possuem confirmação na fonte contábil primária. Nenhuma projeção, ajuste de valuation ou decisão de deal foi introduzida por esta atualização.

---

## Checklist de aceite

- [X] Ponte **EBITDA contábil → ajustado** construída e reconciliada (§2).
- [X] **Ponte da harmonização M4U** quantificada e reconciliada ao centavo (§1) — *não estava em nenhum documento; foi reconstruída*.
- [X] **Goodwill e intangível de aquisições** quantificados (§6): ágio Paytime R$18,2 mm + Celer R$5,2 mm.
- [X] **Earn-out da Paytime identificado no passivo**: R$172,8 mm em 30/06/2026 (§4.1).
- [X] Indicadores com a conta explícita (§7), incluindo **take rate** (pendência do P1/P2 — calculado).
- [X] Reconciliação de caixa: R$363,2 mm (2025) e R$328,0 mm (2T26) ✓ batem com o release.

## Pendências (para P5/P7/P8)

1. **ITR 1T26** → **resolvido em 06/11/2026**; para arquivo estatutário trimestral completo, seguem ausentes no corpus o ITR 1T25 e o ITR 3T25.
2. **Receita por segmento em R$** — a DFP declara **segmento único** ("toda a receita provém do mesmo segmento"), então **não há nota de segmento**; só os % dos releases → **P5**.
3. **% exato de Claro + Vivo** — não divulgado nem no FRE nem na DFP (só ">10% cada") → provavelmente indisponível; tratar como faixa.
4. **Valor da aquisição Friday (2024)** — não divulgado em nenhum documento local → **P7 (imprensa)**.
5. **Nota de ILP em detalhe** (diluição potencial, nº de ações outorgadas) → FRE §8.4–8.13 → **P8**.
6. **Bemobi Finance IP (49%)** — não aparece nas notas de investimento da DFP → **P7**.
7. **Reprojetar a Tese 2** do Roteiro à luz do FCF real (§5) → **P8**.
