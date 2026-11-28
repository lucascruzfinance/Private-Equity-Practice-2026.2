# Roteiro de Análise — Bemobi (BMOB3) · Private Equity Practice 2026.2

> **O que é:** a análise de base da tese, escrita entre setembro e novembro de 2026: empresa, segmentos, setor, histórico
> financeiro e KPIs, moats, a primeira formulação da tese, riscos ranqueados e a leitura de sell-side e do Bemobi Day.
> **Como ler:** setor, empresa, qualidade do resultado, *float* e política de capital continuam valendo. As **teses finais**
> são as quatro do deck (Consolidation Platform, Recurring Payments, Cross-Selling, Tier-1 Wallet Share), defendidas em
> [`TESES_BMOB3.md`](TESES_BMOB3.md) e aprofundadas em [`TESE_APROFUNDADA_BMOB3.md`](TESE_APROFUNDADA_BMOB3.md). Onde este
> documento fala em alavancas I–IV, LBO ou dívida de aquisição, ele registra a primeira versão da tese, depois substituída
> pela estrutura 100% equity.
> **Dados:** todo número rastreia até [`DADOS_BMOB3.md`](DADOS_BMOB3.md) (compêndio de dados com fonte, página e base).

> **Convenção de bases da Bemobi (obrigatória em todo número).** A empresa reporta em seis bases diferentes:
> **contábil** (CVM) · **harmonizada** (ex-gross-up da M4U) · **ajustada** (ex-add-backs) · **normalizada**
> (nossa, sem os add-backs recorrentes) · **orgânica** (ex-Paytime) · **FX-neutro (FXN)**. Um número sem base
> declarada é um número inutilizável.

---
## 1. Sumário executivo — a tese em uma página

**A empresa.** A Bemobi (B3: **BMOB3**, Novo Mercado) é a **infraestrutura white-label de cobrança recorrente**
de empresas de serviços essenciais: telecom, utilities, educação, saúde, ecossistemas e — novo em 2026 —
condomínios. *A Aegea cobra a conta de água → a Bemobi provê checkout, Pix, cartão, recorrência, antifraude e
conciliação → você paga a conta.* Está dentro de **7 das 10 maiores telcos, 8 das 10 maiores utilities e 16 das
20 maiores empresas de serviços recorrentes do Brasil**, com **R$3,9 bi de TPV no 2T26** (+54%) e receita de
**R$227,3 mm** no trimestre (**R$728,8 mm** em 2025).

**O que o mercado vê.** Um *compounder* barato com dividendo: Pagamentos+SaaS já são ~70% da receita, EBITDA
ajustado cresce 24% organicamente, "conversão de caixa de 81,5%", payout de 100% e EV/EBITDA de ~5,7x (2026E).

**O que a fonte primária mostra — sete achados que mudam a história:**

| #           | Achado                                                                                                                                                                                                                                                 | Evidência                                                                                                                                                                            | Onde está                      |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| **1** | **O payout de 100% não é financiado pelo fluxo de caixa.** O **FCF real de 2025 foi R$61,0 mm** contra **R$288,0 mm** devolvidos. O déficit de R$227 mm saiu do balanço: o PL caiu de R$1.170 mm para **R$973 mm**         | DFC auditada. A "conversão de 76,9%"**exclui capital de giro e impostos** — a própria planilha define *"FCO = EBITDA Ajustado − Capex"*. **Conversão real: 24,9%** | `fontes_bemobi/ITR_e_DFP/_RESUMO.md` §5    |
| **2** | **A ação já negocia acima do consenso.** Cobertura oficial (5 analistas nomeados): **R$22,40** contra preço de **R$23,76**                                                                                                       | Página de RI da própria companhia. Os R$30,95 do case do grupo vêm do Investing.com e foram**misatribuídos** ao RI                                                          | §9.1                           |
| **3** | **O take rate cai há três anos:** **3,2% (1T23) → 2,40% (2T26)**, −25%                                                                                                                                                                 | Divulgado pela empresa (`KPIs` L12). A gestão chama de *"flat year-on-year"*; a série mostra **−14% só no 2T26**                                                        | `DADOS_BMOB3.md` §6.1        |
| **4** | **O lucro é de qualidade inferior à anunciada:** EBITDA normalizado **R$213,1 mm**, não R$245,0 mm                                                                                                                                      | Os*add-backs* valem **15%** e cresceram **132%** em 2025, numa empresa com **8 aquisições** (o deck lista 6)                                                    | `fontes_bemobi/ITR_e_DFP/_RESUMO.md` §2    |
| **5** | 🆕**O legado parou de crescer e começou a encolher — em reais.** Assinaturas: **−9,0% (1T26), −5,5% (2T26)** YoY. Microfinanças: **−4,2% (2T26)**. E a **receita internacional encolhe**: −0,3% e **−5,7%**      | Série trimestral da planilha de RI. O anual esconde: em 2025 as duas linhas ainda cresciam                                                                                           | `DADOS_BMOB3.md` §3.2, §3.6 |
| **7** | 🆕**O colchão de caixa encolheu 80% em 18 meses** — o caixa líquido ajustado caiu de **R$578,0 mm (2024) para R$114,0 mm (2T26)** e o PL, de R$1.170,0 mm para R$968,6 mm                                                               | Payout de 100% + earn-out da Paytime + capital de giro.**O *float* passou de 3,3% para 5,1% do TPV** — cresceu mais rápido que o volume                                     | `DADOS_BMOB3.md` §11, §10.2 |
| **6** | 🆕**Há R$102,4 mm de contingências sem provisão** (+375% em 2025 = **10,5% do PL**), incluindo um **auto de infração de R$52,6 mm** contra a dedução fiscal do ágio Opera/Bemobi e a **arbitragem do earn-out da M4U** | Nota 30 da DFP.**Não está no release, no case do grupo nem em nenhum relatório de sell-side**                                                                                | `DADOS_BMOB3.md` §13         |

**Por isso a tese de bolsa não se sustenta — mas a de Private Equity, sim.**

> ### 🎯 A TESE: o valor está preso na estrutura de capital, não no negócio.
>
> A Bemobi está **financeiramente configurada para uma audiência de bolsa**: distribui **100% do lucro**, enquanto
> o crescimento do *float* de pagamentos consome capital de giro (R$200,1 mm no 2T26). Um acionista de referência
> pode suspender o payout integral e realocar o FCF, o caixa disponível e o capital retido para financiar a avenida
> de TPV. O deal é **100% equity e sem dívida de aquisição**: o retorno vem de crescimento de EBITDA, melhora de
> margem e caixa acumulado após reinvestimento — não de desalavancagem. O *float* não é “caixa livre”; é uma
> necessidade de capital de giro que precisa ser financiada conforme o TPV cresce.
>
> ⏱️ **E há urgência.** O colchão de caixa que torna o ativo confortável **está sendo consumido**: caiu 80% em
> 18 meses (R$578,0 → R$114,0 mm). Cada trimestre de payout de 100% destrói parte da folga que a tese quer
> capturar. *A janela não é permanente.*

**A prova de que o motor operacional é real (e não retórica).** Desde o pico de 2023, o **SG&A caiu de 40,6%
para 33,2% da receita** — **7,5 pontos percentuais de diluição**. É por isso que a margem EBITDA subiu de 33,6%
(2025) para **34,9%** (2T26) **mesmo com a margem bruta caindo 473 bps** (72,8% → 68,1%) por mix de Paytime e
Pix. Alavancagem operacional medida, não afirmada. *(Fonte: DRE ajustada da planilha; a janela correta é a do
pico de 2023, não a de 2021 — ver §5.2.)*

**Por que agora e por que é executável.** O bloco de **38,22% está numa holding listada (Otello, Oslo)**,
**sem acordo de acionistas** e **sem controlador declarado** (venceu em 2023, não renovado) — o ativo é
**transacionável** e a Otello negocia com desconto de ~10–19% sobre a própria fatia. O *free float* é
pulverizado (48%) e o market cap (~R$2,0 bi) é compatível com um *take-private* de middle market. Some-se
que **67,8% da remuneração da diretoria já é em ações** — o management é acionista e um evento de liquidez
lhe interessa. *(FRE §6.1/§13; `DADOS_BMOB3.md` §14.2.)*

**O que precisa dar certo:** (i) as contas assinadas em 2026 (Aegea, Qualicorp, Vitru, APSA) entregarem os
**50–60% do crescimento de 2027** que a gestão prometeu; (ii) a margem da Paytime convergir de ~20% para ~30%;
(iii) o take rate estabilizar acima de ~2,2%.

**O que nos faria desistir:** take rate abaixo de 2,2% por dois trimestres com TPV desacelerando; *float*
crescendo mais rápido que o TPV; margem da Paytime estagnada após 4 trimestres; desfecho adverso do auto de
infração de R$52,6 mm sem espaço para ajuste de preço.

**De onde viria o retorno.** A arquitetura está fechada na **§7.1**: as cinco alavancas com a conta de cada uma,
e a **decomposição do retorno** em três fontes — **① crescimento de EBITDA · ② expansão de múltiplo (assumida
zero) · ③ desalavancagem/realocação de capital**. Lá também está o **múltiplo de entrada implícito calculado dos
nossos dados (8,8x o EBITDA normalizado, não os 5,7x do sell-side)** e uma ponte ilustrativa com a aritmética
à mostra. *Nenhum preço de entrada é afirmado — isso sai do football field da Fase 4.*

**Recomendação preliminar:** **avançar para modelagem** (Fase 4), estruturando o caso como **aquisição de
controle com realocação de capital**, e **não** como compra de participação minoritária a múltiplo deprimido.
As contingências da §12 entram como **ajuste de preço ou escrow**, não como *deal-breaker*.
*A validação depende do LBO/DCF a construir — nenhum preço de entrada é afirmado neste documento.*

## 2. A empresa

### 2.1 Identidade e história

**Bemobi Mobile Tech S.A.** — B3 **BMOB3**, Novo Mercado (1 ação = 1 voto, tag-along 100%). IPO em fev/2021 a
R$22/ação (captação líquida ~R$850 mm). Sede no Rio de Janeiro. Nasceu como *spin-off* da **Otello** (ex-Opera
Software, Noruega). CEO **Pedro Ripper**, CFO/DRI **André Pinheiro Veloso**.

### 2.2 Como ganha dinheiro

Fornece a grandes empresas a infraestrutura white-label para **cobrar seus clientes todo mês**: gateway, Pix,
cartão, orquestração/multi-adquirência, antifraude, recorrência, split e conciliação (**Pagamentos**); camadas
de engajamento, cobrança e CX (**SaaS**); e duas linhas legadas — microcrédito telecom (**Microfinanças**) e
o pacote de apps cobrado na conta do celular (**Assinaturas**). Detalhamento técnico completo, incluindo a
mecânica de cada produto, em `funcionamento_detalhado.md`.

### 2.3 A estrutura de custos, aberta (o que quase ninguém olha)

> Fonte: Notas 24 e 25 da DFP 2025. Abertura completa em `DADOS_BMOB3.md` §4.

| CPV contábil 2025 — R$1.259,6 mm | R$ mil         | %                | YoY             |                  |
| ----------------------------------------------------- | ---------------- | --------------- | ---------------- |
| Custo de mercadorias revendidas (recarga pré-paga)   | 967.639          | **76,8%** | —               |
| Comissões, direitos autorais e aquisição de mídia | 127.141          | 10,1%           | —               |
| Depreciação e amortização                         | 52.224           | 4,1%            | —               |
| **Serviços de terceiros (essencialmente MDR)** | **45.082** | 3,6%            | **+56,0%** |
| Pessoal                                               | 44.571           | 3,5%            | —               |
| Perdas com recargas                                   | 16.841           | 1,3%            | —               |
| Outros                                                | 6.124            | 0,5%            | —               |

| SG&A 2025 — R$293,3 mm | R$ mil   | %                | YoY             |                   |
| ------------------------------------ | ---------------- | --------------- | ----------------- |
| Pessoal                              | 148.229          | **50,5%** | **+29,6%**  |
| Serviços de terceiros e hosting     | 94.653           | 32,3%           | —                |
| **Outras despesas, incl. PDD** | **24.001** | 8,2%            | **+163,5%** |
| Depreciação e amortização        | 17.179           | 5,9%            | —                |
| Viagens                              | 6.338            | 2,2%            | —                |
| Aluguéis                            | 2.909            | 1,0%            | —                |

> **Duas leituras de analista, ambas relevantes para a tese:**
>
> 1. **O MDR sobe 56% enquanto o take rate cai 25%.** O custo de aceitação (o que a Bemobi paga ao adquirente)
>    cresce muito mais rápido que o preço que ela cobra. Isso **corrobora a leitura de poder de precificação
>    limitado** da §6 — a empresa está absorvendo custo, não repassando.
> 2. **A PDD subiu 163,5%.** Numa empresa com **38,1% da receita internacional** em emergentes, é o indicador
>    antecedente do risco de crédito (§8, risco #9). Nenhum release menciona.

### 2.4 Estrutura acionária ✓ confirmada (FRE §6.1/6.2 — 85.608.392 ações ON)

**Otello Technology Investment AS 38,22%** (32.719.588 ações; → Otello Corporation ASA, listada em **Oslo**) ·
**Pedro Ripper (CEO) 6,12%** · **SPX Gestão de Recursos 5,02%** · **tesouraria 2,55%** · **free float/outros
48,09%** (13.738 pessoas físicas).

### 2.5 ⚠ Governança — o achado mais relevante para a estrutura do deal (FRE §1.13)

**Não há acordo de acionistas em vigor** (o de Otello × Ripper venceu em 30/11/2023 e não foi renovado) e
**nenhum acionista é declarado controlador**. Na prática, **controle difuso** com um bloco de 38,2% numa
holding **estrangeira e listada** que não está amarrada. Duas leituras: (a) a Otello é **vendedora natural**
de um bloco → catalisador de M&A/take-private; (b) risco de ***overhang*** se vender em mercado. Análise
completa em §9.5.

### 2.6 Management, conselho e — o dado novo — como eles são pagos

- **CEO Pedro Ripper** (desde jul/2013; ex-Oi, ex-presidente Cisco Brasil; conselheiro de Iguatemi e Vibra).
- **CFO/DRI André Pinheiro Veloso** (desde out/2021; 11 anos como CFO, incluindo uma investida de **private
  equity** — relevante: ele já operou sob dono de PE).
- **Conselho:** **Lars Boilesen** (presidente, ex-CEO da Opera — o elo com a Otello), Francisco Tosta Valim
  Filho (ex-CEO Nextel e Via Varejo), **Diego Parente** e **Érica Maimone** (independentes).

**A remuneração da diretoria em 2025 — R$19,44 mm para 3 pessoas** *(DFP Nota 27.1; `DADOS_BMOB3.md` §14.2)*:

| Componente                                 | R$                   | %               |
| ------------------------------------------ | -------------------- | --------------- |
| Salário                                   | 3.082.638            | 15,9%           |
| Benefícios                                | 482.807              | 2,5%            |
| Participação nos resultados (bônus)     | 2.692.527            | 13,9%           |
| **Remuneração baseada em ações** | **13.179.712** | **67,8%** |
| **Total**                            | **19.437.683** | 100%            |

Maior remuneração individual: R$7,24 mm (2023) → R$10,52 mm (2024) → **R$11,56 mm (2025)**. O **conselho é
100% pró-labore, com zero equity**.

> **Por que isso importa para a nossa tese (julgamento).** Três consequências diretas:
>
> 1. **Alinhamento a favor de um evento de liquidez.** Com 67,8% do pacote em ações e o CEO detendo 6,12% da
>    companhia, a diretoria **ganha** com uma transação de controle. Isso reduz o risco de resistência da
>    administração — um fator que costuma matar *take-privates* no Brasil.
> 2. **Mas o conselho não tem skin in the game.** Zero equity no board significa que a decisão de vender será
>    tomada por gente sem exposição econômica ao preço. É neutro-negativo: menos alinhamento, mas também menos
>    incentivo para bloquear.
> 3. **O ILP tem uma perna que sai em caixa.** Dos três planos (R$19,3 mm em 2025), **R$8,2 mm (42,6%) é
>    *phantom* liquidado em dinheiro** — não dilui, mas **consome caixa** e é um passivo que sobe com o preço
>    da ação. Num LBO isso vira **item de negociação obrigatório**: o comprador precisa saber se o plano
>    acelera na mudança de controle. *Ver `DADOS_BMOB3.md` §14.3.*

### 2.7 O ágio e por que o Fisco está atrás dele

Dos **R$275,9 mm de ágio**, **R$154,9 mm (56,2%) vêm de uma única origem: a incorporação Opera/Bemobi** — não
de uma aquisição de mercado, mas da própria reorganização societária que criou a companhia em 2015. As demais:
Tiaxa R$40,5 mm · Agenda Edu R$25,0 mm · M4P R$22,8 mm · Paytime R$18,2 mm · 7aZ R$6,1 mm · Celer R$5,2 mm ·
Wave R$3,3 mm · Bemobi Finance R$8 mil.

> **A conexão que ninguém fez:** o **auto de infração de R$52,6 mm** lavrado em **11/07/2025** ataca exatamente
> **a dedutibilidade fiscal desse ágio da Opera** — o maior item do intangível. Não é uma autuação periférica;
> é sobre o ativo que representa 56% do ágio total. *(DFP Nota 30; `DADOS_BMOB3.md` §12–§13.)*

---

## 3. Segmentos de receita — a série completa, ano a ano

### 3.1 Onde a receita está hoje (2T26)

| Segmento                          | O que é                                           | Monetização            | Peso (2T26)     | YoY 2T26                              |
| --------------------------------- | -------------------------------------------------- | ------------------------ | --------------- | ------------------------------------- |
| **Pagamentos Digitais**     | Bemobi Pay: orquestração de cobrança recorrente | take rate sobre TPV      | **49,3%** | **+75,1%** *(+34% orgânico)* |
| **SaaS**                    | Engajamento/CX e cobrança (7aZ, Agenda Edu, Wave) | assinatura/licença      | **20,3%** | **+20,8%**                      |
| **Assinaturas** (legado)    | Apps Club cobrado na conta do celular              | assinatura via operadora | **21,4%** | **−5,5%**                      |
| **Microfinanças** (legado) | Microcrédito telecom + Credit Score               | por transação          | **9,0%**  | **−4,2%**                      |

### 3.2 ⭐ A transformação do mix, ano a ano — **% da receita por fonte**

> Fonte: aba `KPIs` da planilha de RI, linhas 31–34. Série completa e trimestral em `DADOS_BMOB3.md` §3.2.

| Fonte                    | 2019  | 2020  | 2021  | 2022  | 2023  | 2024  | 2025  | **2T26**  |
| ------------------------ | ----- | ----- | ----- | ----- | ----- | ----- | ----- | --------------- |
| **Pagamentos**     | 2,1%  | 2,8%  | 10,5% | 31,9% | 34,4% | 34,8% | 39,2% | **49,3%** |
| **SaaS**           | 12,5% | 17,6% | 24,0% | 21,9% | 22,1% | 22,1% | 21,4% | **20,3%** |
| **Microfinanças** | 3,3%  | 4,7%  | 9,2%  | 12,1% | 12,8% | 11,9% | 10,9% | **9,0%**  |
| **Assinaturas**    | 82,1% | 74,9% | 56,2% | 34,1% | 30,7% | 31,2% | 28,5% | **21,4%** |

> **A leitura crítica que a tabela permite e o release não faz.** O salto de Pagamentos de **10,5% (2021) para
> 31,9% (2022)** não foi crescimento orgânico: foi a **consolidação da M4U**. De 2022 a 2024 o mix ficou
> praticamente parado (31,9% → 34,8%). O segundo salto — 34,8% → 49,3% — é **Paytime**. **Ou seja: a
> transformação do mix da Bemobi foi comprada duas vezes, não construída.** Isso não invalida a tese (o motor
> orgânico de Pagamentos cresce +34%), mas **desmonta a narrativa de "transformação orgânica"** e é exatamente
> o tipo de coisa que a banca vai perguntar.

### 3.3 🆕 O legado virou — e só a série trimestral mostra

| Crescimento**YoY** | 1T25   | 2T25   | 3T25   | 4T25             | 1T26             | 2T26             |
| ------------------------ | ------ | ------ | ------ | ---------------- | ---------------- | ---------------- |
| Pagamentos               | +23,2% | +25,7% | +39,9% | +49,6%           | +77,0%           | **+75,1%** |
| SaaS                     | +11,6% | +14,0% | +15,7% | +23,0%           | +25,1%           | **+20,8%** |
| Microfinanças           | −5,0% | +27,1% | +11,9% | +6,1%            | +18,3%           | **−4,2%** |
| **Assinaturas**    | +25,9% | +12,2% | +11,5% | **−7,1%** | **−9,0%** | **−5,5%** |

> **Três conclusões que mudam o modelo:**
>
> 1. **Assinaturas está em queda absoluta há 3 trimestres.** Não é "participação em declínio" — é **menos
>    receita em reais**. O modelo tem de projetar declínio absoluto, não crescimento baixo.
> 2. **Microfinanças virou no 2T26** (+27,1% no 2T25 → −4,2% no 2T26). A reversão é recente e brusca.
> 3. **SaaS é a linha mais limpa da companhia**: cresce ~20% de forma estável, **sem depender de aquisição**.
>    É o único motor genuinamente orgânico e previsível — e está subvalorizado na narrativa da empresa.

### 3.4 Concentração e bases de reporte

- **Concentração:** Claro e Vivo, **cada uma >10%** da receita líquida de 2025 (FRE, fator de risco declarado).
  Das 162 contas *enterprise*, **121 ainda são operadoras móveis**.
- **Paytime consolida desde dez/2025** — daí a obrigação de distinguir **reportado × orgânico**.
- **⚠ Margem por divisão não existe.** A Bemobi reporta **segmento único** (CPC 22/IFRS 8). Só há consolidado
  e ex-Paytime. Qualquer margem por linha de negócio em um deck é **estimativa** e precisa ser rotulada como
  tal. *(Ver `DADOS_BMOB3.md` §21 e §23.)*

---

## 4. O setor e sua dinâmica

### 4.1 Cadeia de valor

Empresa de serviço recorrente (ex.: Aegea cobra a conta de água) → **Bemobi** (checkout, Pix/cartão,
recorrência, cobrança, conciliação) → adquirente/arranjo → cliente final. Modelo **B2B2C**; com a Paytime,
também **B2B2B** (Bemobi → software/distribuidor/banco → milhares de PMEs).

### 4.2 A migração estrutural

De boleto/papel para **pagamento digital orquestrado**. Vetor central: **Pix** e **Pix Automático** + Open
Finance. Demanda sustentada por uma base grande de sub-bancarizados e de baixo saldo, que precisa de split e
parcelamento. Dados de mercado na §9.6.

### 4.3 As métricas próprias do setor (e o que a Bemobi divulga de cada uma)

| Métrica                           | O que mede                                       | A Bemobi divulga?                                                               |
| ---------------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------- |
| **TPV**                      | volume transacionado                             | ✅ Sim — mas**só de Pagamentos Digitais**, não do total                |
| **Take rate**                | receita / TPV                                    | ✅ Sim (`KPIs` L12) — **2,40% no 2T26**                                |
| **Wallet penetration**       | % da carteira de pagamentos do cliente capturada | ✅**3,8%** dos clientes atuais / 1,9% dos setores (deck 2T26 s18)         |
| **Conversão de caixa**      | (EBITDA−Capex)/EBITDA                           | ✅ Sim — mas a definição**exclui giro e impostos** (ver §1, achado 1) |
| **NRR / churn / retenção** | permanência da receita                          | ❌**Nunca divulgados.** É a lacuna mais grave para uma tese de SaaS      |

> ⚠ **Armadilha de cálculo, documentada:** **nunca** divida a receita total de Pagamentos pelo TPV para obter
> o take rate. A linha de Pagamentos contém três sub-componentes e o TPV mede **apenas Digitais** — o resultado
> dá ~2,87% em vez dos 2,40% reais. *Erro cometido e corrigido durante esta análise (log §12.A, item 14).*

### 4.4 Comparáveis (XP TMT Stock Guide, 31/07/2026)

BMOB3 **P/E 11,0x (26E) / 10,0x (27E)** e **EV/EBITDA 5,7x / 4,9x**; **Paymentus** (NYSE: PAY) 39,8x / 21,4x;
*média do setor Payments* 25,4x / 13,5x. Preço R$23,76, market cap R$1,99 bi, **+89% em 12 meses**.

> ⚠ **Cuidado com a âncora Paymentus.** A comparação é imperfeita: a Paymentus é bill-pay puro nos EUA, cresce
> mais, não tem a linha de revenda de recarga de 13,5% de margem nem exposição a emergentes. Um deck que use
> "Paymentus a 21x" como âncora de re-rating **será atacado na banca**. Ângulo defensável: desconto vs. a
> **própria média histórica** (P/E 10,8x atual vs. 10,4–12,9x nas janelas anteriores → hoje está **na média**,
> não deprimido) somado à assimetria de FCF corrigida.

### 4.5 Macro (XP, jul/2026)

Selic 14,0% no fim de 2026, IPCA 5,1%, USDBRL ~5,00 — relevante porque **38,1% da receita é internacional**
na base anual de 2025 (Brasil R$449,2 mm / Internacional R$279,5 mm). *No 2T26 o Brasil sobe a 71,0% por
efeito Paytime (100% Brasil), mas a exposição cambial anual segue perto de 38%.*

### 4.6 Regulação (FRE §1.6/§4.2)

A empresa declara **não haver regulação setorial específica**, mas (i) atua como **subcredenciadora em arranjos
do SPB** (perímetro **BCB** — é o 4º risco declarado) e (ii) detém **49% da Bemobi Finance Instituição de
Pagamento Ltda.**, pré-operacional, sujeita ao BCB. Sujeita ainda a LGPD, CVM e ao regulamento do Novo Mercado.

---

## 5. Financeiro histórico e KPIs

### 5.1 A série longa

| Indicador                | 2020     | 2025                                     | CAGR 5 anos     | 2T26                                                                |
| ------------------------ | -------- | ---------------------------------------- | --------------- | ------------------------------------------------------------------- |
| Receita líquida         | R$241 mm | **R$728,8 mm**                     | **24,8%** | **R$227,3 mm**; +15% org. / +20% org. FXN / +30% rep.         |
| EBITDA ajustado          | R$93 mm  | **R$245,0 mm**                     | 21,3%           | **R$79,4 mm**; margem **34,9% rep. / 36,8% ex-Paytime** |
| Lucro líquido contábil | R$45 mm  | **R$156,7 mm** *(controladores)* | 28,3%           | **R$33,2 mm**                                                 |
| Dividendos desde o IPO   | —       | **R$467 mm**                       | —              | payout de 100% em 2026 (R$222,7 mm pagos ref. 2025)                 |
| TPV                      | —       | R$10,9 bi                                | 27% (vs. FY22)  | **R$3,9 bi** (+54% rep. / +36% org.), run-rate ~R$15,6 bi     |
| Caixa                    | —       | R$363 mm                                 | —              | **R$328 mm**                                                  |

> ⚠ **O CAGR depende da janela, e a diferença é a tese inteira.** **5 anos (2020→2025) = 24,8%**, mas
> **3 anos (2022→2025) = apenas 9,4%**. A janela de 5 anos captura a **aquisição da M4U**; a de 3 anos mostra
> o crescimento **depois** dela. Um deck que use só os 24,8% está vendendo aquisição como se fosse orgânico.
> *Ambos os números estão certos — o que importa é declarar a janela.*

### 5.2 ⭐ A prova quantitativa da alavancagem operacional

> Fonte: DRE ajustada da planilha, aba `DRE | IS`. Série completa em `DADOS_BMOB3.md` §7.7.

| Como % da receita                | 2021  | 2022  | 2023            | 2024  | 2025  | 1T26  | **2T26**  |
| -------------------------------- | ----- | ----- | --------------- | ----- | ----- | ----- | --------------- |
| Margem bruta                     | 69,2% | 72,0% | 73,2%           | 71,5% | 72,8% | 68,2% | 68,1%           |
| **SG&A / receita**         | 32,3% | 39,7% | **40,6%** | 38,6% | 39,2% | 34,6% | **33,2%** |
| CPV / receita                    | 30,8% | 28,0% | 26,8%           | 28,5% | 27,2% | 31,8% | 31,9%           |
| **Margem EBITDA ajustada** | 36,9% | 32,4% | 32,6%           | 33,0% | 33,6% | 33,6% | 34,9%           |

**O mecanismo, em uma frase:** a margem bruta **caiu 473 bps** entre 2025 e o 2T26 (mix de Paytime e Pix,
que são mais baratos de vender e mais caros de processar), mas o **SG&A diluiu 7,5 pontos percentuais desde o
pico de 40,6% em 2023** — e a diluição foi maior que a compressão. **Por isso a margem EBITDA subiu enquanto a
bruta caía.**

> **⚠ Cuidado com a janela — e este é um erro fácil de cometer.** Comparado com **2021** (SG&A de 32,3%), não
> houve diluição nenhuma: o SG&A de hoje (33,2%) está praticamente no mesmo nível. O que aconteceu foi um
> **ciclo**: o SG&A **subiu** de 32,3% (2021) para 40,6% (2023) — o custo de integrar M4U, Tiaxa, 7aZ e Agenda
> Edu — e só depois começou a diluir. A janela honesta é **do pico de 2023 até hoje: −7,5 p.p.**, ou
> **desde 2022 (primeiro ano cheio pós-M4U): −6,5 p.p.** *Usar "desde 2021" infla a história e não
> resiste a uma pergunta da banca.*

> **O contra-argumento honesto, que deve estar no deck:** o CPV subiu de 28,0% (2022) para **31,9%** da receita.
> A empresa está **trocando margem bruta por escala**. A alavancagem operacional funciona **enquanto o SG&A
> cair mais rápido que o CPV subir** — e o SG&A já está em 33,2%, próximo do nível de 2021, com menos espaço
> óbvio para diluir. **É o teste central da tese de margem e a sensibilidade obrigatória do modelo.**

### 5.3 ⚠ EBITDA normalizado — ✓ confirmado na DFP auditada: **R$213,1 mm**

EBIT R$143,7 mm + D&A R$69,4 mm = **R$213,1 mm**, contra **R$245,0 mm** ajustado. A diferença de **R$31,9 mm
(15%)** são os "ajustes não recorrentes" (reestruturação + M&A + ILP) que, num *serial acquirer* com **8
aquisições em 5 anos**, **recorrem**: R$22,5 mm (2023) · R$13,8 mm (2024) · **R$32,0 mm (2025)**. Ao múltiplo
de ~5,5x EV/EBITDA 2026E do sell-side, **o múltiplo real sobre EBITDA normalizado é ~15% mais caro**.
**Usar R$213,1 mm como base do valuation de entrada.**

### 5.4 ⚠ As duas bases de receita — a ponte da harmonização M4U

A receita **contábil** de 2025 é **R$1.696,4 mm**, não R$728,8 mm. A diferença é a **revenda de recarga
pré-paga (Multidisplay)**: R$1.119,1 mm de receita bruta com R$967,6 mm de custo → **margem de apenas
R$151,4 mm (13,5%)**. Harmonizado = 1.696,4 − 1.119,1 + 151,4 = **728,8** ✓.

**Implicações para o modelo:** (i) **nunca** usar EV/Receita sobre a base contábil; (ii) modelar a revenda
**em separado** (volume × 13,5% de margem), porque é negócio de baixa margem e em declínio dentro do legado;
(iii) a margem bruta contábil é **25,7%**, não 72,8%.

### 5.5 🚨 Minoritários — quase metade da Paytime não é do acionista da BMOB3

A participação de não controladores no lucro saltou de R$0,7 mm (2024) → R$4,6 mm (2025) → **R$5,1 mm só no
2T26 (13,2% do lucro consolidado)**. A Bemobi detém **apenas 50,1% da Paytime**. *Um modelo que consolide a
Paytime a 100% superestima o equity value — erro provável dos grupos concorrentes.* Opções de compra dos
49,9% restantes em **2029 e 2031**.

### 5.6 Estrutura de capital — e a folga que a tese usa

| Item                                                | R$ mm            | Observação                                                  |
| --------------------------------------------------- | ---------------- | ------------------------------------------------------------- |
| Caixa + aplicações                                | **328,0**  |                                                               |
| (−) Empréstimos (BNDES)                           | (41,2)           | **TR + 2,20% a.a.**, 84 parcelas a partir de 15/06/2028 |
| **= Caixa líquido clássico**                | **+286,8** |                                                               |
| (−) Contraprestações a pagar (earn-outs)         | (172,8)          | *debt-like*: **77,4% é só da Paytime**              |
| **= Caixa líquido ajustado**                 | **+114,0** |                                                               |
| **Dívida bruta / EBITDA**                    | **0,17x**  | balanço praticamente sem alavancagem                         |
| 🆕**Linha do BNDES contratada e NÃO sacada** | **46,0**   | a TR+2,20% —**dívida barata já aprovada, parada**    |

> **O item que ninguém citou:** a Bemobi contratou **R$65,7 mm** com o BNDES e sacou apenas **R$19,7 mm**.
> Restam **R$46,0 mm de linha aprovada a TR+2,20% a.a.** — custo muito abaixo de qualquer dívida de aquisição
> — **sem ser usados**. É a evidência mais direta de que a empresa **escolhe** não se alavancar; não é falta
> de acesso. *(DFP Nota 18; `DADOS_BMOB3.md` §10.4.)*

> ### 🆕 ⚠ O caixa líquido ajustado encolheu 80% em 18 meses — e isso muda o *sources & uses*
>
> A série trimestral do balanço (`DADOS_BMOB3.md` §10.2) mostra algo que o número pontual esconde:
>
> | Caixa líquido ajustado | 2023    | 2024              | 1T25    | 2T25    | 3T25    | 4T25    | 1T26    | **2T26**    |
> | ----------------------- | ------- | ----------------- | ------- | ------- | ------- | ------- | ------- | ----------------- |
> | R$ mil                  | 478.266 | **577.985** | 509.764 | 456.690 | 438.625 | 179.368 | 138.393 | **113.980** |
>
> **De R$578,0 mm (2024) para R$114,0 mm (2T26): −80%.** As causas são três, todas identificáveis: a
> distribuição de R$288,0 mm ao acionista, o earn-out da Paytime (R$164,5 mm reconhecidos no 4T25) e o
> consumo de capital de giro. **O patrimônio líquido caiu de R$1.170,0 mm para R$968,6 mm** no mesmo período.
>
> **A consequência prática, e ela é desconfortável para a tese:** o colchão de caixa que tornava a Bemobi um
> alvo confortável de LBO **já foi consumido**. Um comprador que use o balanço de 2024 como referência
> superestima a folga em quase meio bilhão de reais. **O *sources & uses* tem de partir dos R$114,0 mm, não
> dos R$578,0 mm** — e isso reduz o cheque de equity que a estrutura consegue evitar.
>
> *Isso não derruba a tese — a capacidade de dívida (0,17x) e a folga de payout continuam intactas —, mas
> **encarece a entrada** e reforça a urgência: cada trimestre de payout de 100% consome a própria folga que
> a tese quer capturar.*

### 5.7 ⭐ O *float* — a alavanca III, agora com a série completa (e um sinal amarelo)

O *float* é o dinheiro de terceiros que transita pela Bemobi entre a cobrança e o repasse. Ele aparece em
**duas linhas do balanço**, e é preciso olhar as duas: o que ela **tem a receber** dos adquirentes e o que ela
**deve repassar** aos clientes. A diferença é o capital que ela financia do próprio bolso.

| R$ mil                            | 2022               | 2023             | 2024             | 1T25             | 2T25             | 3T25              | 4T25              | 1T26              | **2T26**    |
| --------------------------------- | ------------------ | ---------------- | ---------------- | ---------------- | ---------------- | ----------------- | ----------------- | ----------------- | ----------------- |
| A receber das adquirentes (ativo) | 11.584             | 106.793          | 208.542          | 272.315          | 305.598          | 453.084           | 603.678           | 744.554           | **767.993** |
| A repassar a parceiros (passivo)  | 44.987             | 73.637           | 145.653          | 192.053          | 211.409          | 305.075           | 443.624           | 558.962           | **567.874** |
| **= *Float* líquido**    | **(33.403)** | **33.156** | **62.889** | **80.262** | **94.189** | **148.009** | **160.054** | **185.592** | **200.119** |

**Três fatos, e o terceiro é um problema:**

**1. A linha nem existia antes de 2022.** Em 2021 as duas são **zero** — o negócio de pagamentos ainda não
estava no balanço. Todo esse capital de giro apareceu em **quatro anos**.

**2. O balanço triplicou junto com o TPV.** O valor a receber das adquirentes saiu de R$208,5 mm (2024) para
**R$768,0 mm** (2T26) — **+268%**. Não é deterioração: é a operação crescendo. Mas **é balanço que alguém
precisa financiar**, e hoje quem financia é o acionista.

**3. 🚨 O *float* está crescendo MAIS RÁPIDO que o TPV — o gatilho do risco #2 disparou.**

|                            | 1T25           | 2T25 | 3T25  | 4T25  | 1T26  | **2T26**  |
| -------------------------- | -------------- | ---- | ----- | ----- | ----- | --------------- |
| *Float* líquido (R$ mm) | 80,3           | 94,2 | 148,0 | 160,1 | 185,6 | **200,1** |
| TPV do trimestre (R$ bi)   | 2,4            | 2,5  | 2,9   | 3,1   | 3,5   | **3,9**   |
| ***Float* / TPV**  | **3,3%** | 3,8% | 5,1%  | 5,2%  | 5,3%  | **5,1%**  |

> **A leitura honesta.** O critério de falsificação que nós mesmos definimos é *"float crescendo mais rápido
> que o TPV → o consumo de caixa é estrutural, não cíclico"*. **Ele ocorreu**: o *float* saiu de 3,3% para
> 5,1% do TPV entre o 1T25 e o 2T26.
>
> **Mas a forma da curva importa.** Não é uma escalada contínua: houve um **degrau** entre o 2T25 e o 3T25
> (3,8% → 5,1%) e, desde então, **três trimestres estáveis em 5,1–5,3%**. Isso é o padrão de uma **mudança de
> patamar**, não de deterioração progressiva — compatível com a entrada da Paytime e com a mudança de mix para
> Pix (que tem ciclo de liquidação diferente do cartão), e não com perda de controle sobre o giro.
>
> **O que isso faz com a tese:** *aumenta o tamanho da alavanca III e encarece o caso-base.* Se o *float*
> estabiliza em ~5% do TPV, um TPV de R$20 bi/ano implica **~R$1,0 bi de capital de giro** a financiar — muito
> acima dos R$200 mm de hoje. **Isso torna o financiamento com dívida colateralizada mais valioso, não menos.**
> Mas o modelo tem de projetar o *float* em ~5% do TPV, **não** nos 3,3% do início de 2025.
>
> **O KPI a acompanhar todo trimestre:** se o *float*/TPV **passar de 5,5%**, a hipótese de "mudança de
> patamar" cai e vira deterioração — e aí a alavanca III deixa de liberar capital e passa a consumi-lo.
> *(Série completa e cálculo em `DADOS_BMOB3.md` §11.)*

### 5.7-bis 🆕 O fluxo de caixa trimestre a trimestre — e a armadilha do acumulado

> ⚠ **Nota de método indispensável:** as colunas trimestrais da DFC da Bemobi são **acumuladas no ano (YTD)**.
> O "2T25" traz 1T+2T; o "4T25" **é o ano inteiro**. Quem ler direto, sem descumular, superestima cada
> trimestre. A série abaixo foi descumulada (`trimestre = YTD_n − YTD_n−1`) e reconciliada contra o ano.

| R$ mil          | 1T25             | 2T25             | 3T25             | 4T25             | 1T26               | **2T26**   |
| --------------- | ---------------- | ---------------- | ---------------- | ---------------- | ------------------ | ---------------- |
| FCO líquido    | 29.434           | 28.233           | 25.750           | 34.192           | **(11.341)** | 54.534           |
| (−) Capex      | (13.237)         | (14.800)         | (15.219)         | (13.355)         | (13.277)           | (14.670)         |
| **= FCF** | **16.197** | **13.433** | **10.531** | **20.837** | **(24.618)** | **39.864** |

**O 1T26 queimou R$24,6 mm de caixa.** No acumulado do semestre o número aparece positivo (R$15,2 mm) e a
leitura fica benigna — isolado, foi o pior trimestre da série. Foi o trimestre em que a Paytime entrou e o
*float* saltou. **E o FCF de 2025 inteiro (R$61,0 mm) equivale a 24,9% do EBITDA ajustado** — contra os 76,9%
de "conversão de caixa" que a empresa divulga.

**O capex, ao contrário, é estável e pequeno** (~R$14 mm/trimestre, ~90% intangível de software). **Não é o
capex que consome o caixa — é o capital de giro.** Essa distinção é a tese inteira: *capex é custo de operar;
capital de giro é investimento financiável com dívida colateralizada.*

### 5.8 O resultado financeiro tem uma perna que não é operacional

Dos **R$54,8 mm** de resultado financeiro líquido de 2025, **R$22,6 mm (28,0%) é ganho de swap** — não é caixa
operacional nem recorrente por natureza. Rendimentos de aplicações são R$50,3 mm (62,3%). Do lado da despesa,
**os juros são apenas R$1,3 mm** — coerente com uma empresa sem dívida. *(DFP Nota 28;
`DADOS_BMOB3.md` §8.)* **Para o modelo:** projetar o swap separadamente e **não** incluí-lo no EBITDA
nem no lucro normalizado.

---

## 6. Moats e vantagem competitiva

**Classificação por força da evidência** — não afirmamos moat sem dado:

| Moat candidato                             | Evidência disponível                                                                                                                                                                                        | Força                                                                                                                         |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Relações enterprise embutidas**  | Está dentro de**7/10 telcos, 8/10 utilities, 2/5 educação básica, 2/7 superior, 2/5 saúde**; 16 das 20 maiores recorrentes; 162 contas enterprise + 1.433 PMEs em 63 países (FRE §1.5, deck s18) | ✅**Forte — é fato verificável.** Reconstruir essa base levaria anos e exige credenciais setoriais                    |
| **Licença regulatória (ITP)**      | 49% da IP com licença de**Iniciador de Transação de Pagamento** (Friday, 2024), que habilitou o Pix biométrico/JSR — §9.4                                                                         | ✅**Real** — barreira regulatória concreta, adquirida antes de ser necessária                                         |
| **Orquestração multi-método**     | Primeira plataforma independente a**combinar 2+ métodos numa única transação** (incl. pontos Livelo); "capacidade que os gateways globais não oferecem no Brasil" (deck 2T26 s19)                  | ⚠**Plausível, mas é auto-declaração da empresa.** Não verificamos independentemente que concorrentes não o façam |
| **Switching costs por integração** | A plataforma integra billing, ERP/CRM, recorrência, conciliação e antifraude — troca exigiria reimplantação                                                                                             | ⚠**Lógico, mas NÃO QUANTIFICADO**                                                                                     |
| **Playbook de vertical fragmentada** | telecom→utilities→educação→saúde→ecossistemas→condomínios, com casos-âncora replicados                                                                                                              | ⚠**Médio** — a própria XP registrou no call que a APSA/condomínios é "a primeira ponte a atravessar"               |

> ### ⚠ Nota de honestidade probatória (deve constar do deck)
>
> **Não existe dado público de retenção, NRR (*net revenue retention*), churn enterprise ou custo de troca
> quantificado.** Procuramos no **FRE**, na **DFP/ITR**, nos **releases**, nas **planilhas** e na **transcrição do
> call** — a empresa **não divulga**. Portanto:
>
> - **Não podemos afirmar "moat forte por switching cost"** — só que ele é *plausível*.
> - O moat **defensável com evidência** é o de **acesso/distribuição** (estar dentro das maiores contas do país)
>   e o **regulatório (ITP)**, não o de aprisionamento contratual.
> - **Pergunta nº 1 para a companhia/sell-side:** *qual a retenção líquida de receita das contas enterprise e
>   qual a duração média dos contratos com as operadoras?* — é o dado que faltaria para fechar a tese de moat.
>
> **Contra-evidência, agora com dois indícios independentes:**
>
> 1. O **take rate caiu 25% em 3 anos** (3,2% → 2,40%). Um moat forte normalmente sustenta preço.
> 2. 🆕 **O custo de aceitação subiu 56% no mesmo período** — a linha "serviços de terceiros" do CPV, que é
>    essencialmente **MDR** pago ao adquirente, passou de ~R$28,9 mm para **R$45,1 mm** em 2025 (§2.3).
>
> **Juntando os dois: o preço que a Bemobi cobra cai e o custo que ela paga sobe.** Isso é a assinatura de uma
> empresa que **absorve** pressão de margem em vez de repassá-la — ou seja, **não tem pricing power**. *Isso
> não anula o moat de distribuição (estar dentro das maiores contas do país é um fato), mas impede chamá-lo de
> "pricing power", e obriga o modelo a projetar take rate declinante como caso-base, não como cenário bear.*

## 7. Tese de investimento

> **O raciocínio que nos levou até aqui.** A leitura ingênua da Bemobi é *"compounder barato com yield"*. Nossa
> apuração primária desmontou **as duas pernas** dessa história: (i) o payout de 100% **não** é financiado pelo
> fluxo de caixa corrente (§1, achado 1) e (ii) a ação **já negocia acima** do consenso do sell-side (§9.1). Se
> parássemos aqui, a conclusão seria "passar". **Mas a pergunta de Private Equity é outra:** não é *"a ação está
> barata para um minoritário?"*, e sim ***"existe valor que só um dono consegue destravar?"***. E aí a mesma
> evidência que refuta a tese de bolsa **constrói** a tese de PE.

### 🎯 TESE CENTRAL — "O valor está preso na estrutura de capital, não no negócio"

**Mecanismo em uma frase:** a Bemobi opera um negócio de pagamentos que acelera de verdade, mas está
**financeiramente configurada para uma audiência de bolsa** (história de dividendo), distribuindo **100% do
lucro** e mantendo o balanço **praticamente sem dívida** — enquanto o crescimento que funciona (o *float* de
pagamentos) é financiado com **equity caro**. Um dono privado inverte as três alavancas ao mesmo tempo.

| Alavanca                                | Situação hoje (fonte)                                                                                                                                                                    | O que um dono privado faz                                                                                                           | Ordem de grandeza                                                                 |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| **1. Payout**                     | **100% do lucro** distribuído; **R$288,0 mm** devolvidos em 2025 contra **FCF real de R$61,0 mm** (`fontes_bemobi/ITR_e_DFP/_RESUMO.md` §5)                                        | Suspende a distribuição e redireciona o caixa                                                                                     | **~R$220–290 mm/ano** liberados                                            |
| **2. Alavancagem**                | Dívida bruta**R$41,2 mm** = **0,17x** EBITDA; e — o dado novo — **R$46,0 mm de linha do BNDES já contratada, aprovada a TR+2,20% a.a. e NÃO sacada** (§5.6)        | Estrutura 2,0–3,0x sobre EBITDA normalizado de R$213 mm, começando pela linha barata que já existe                               | **~R$390–600 mm** de dívida disponível **+ R$46 mm já aprovados** |
| **3. Financiamento do *float*** | O*float* saltou de **R$62,9 mm (2024) para R$200,1 mm (2T26) — +218%**, e é bancado com **capital próprio**; a gestão admite no call ser "decisão da companhia" (§5.7) | Financia recebíveis com**dívida colateralizada** — é recebível de operadora e de adquirente, colateral de primeira linha | **~R$200 mm** de equity liberados, e o valor cresce com o TPV               |

> **A síntese:** juntando (1)+(2), há **~R$600 mm–R$900 mm de capacidade financeira ociosa** numa empresa de
> **~R$2,0 bi de market cap**. Não é uma tese de múltiplo — é uma tese de **realocação de capital**, que é
> exatamente o que Private Equity faz e o que um acionista minoritário **não pode** fazer.
> *⚠ Números indicativos — a estrutura precisa ser dimensionada no modelo (Fase 4).*

### 7.1 💰 A lógica de criação de valor — da situação atual à decomposição do retorno

> 🔧 **ATUALIZAÇÃO (25/09/2026, P5) — esta seção foi SUPERADA pelo `Storytelling_BMOB3.md` e pelo `Modelo_BMOB3_v0.4.xlsx`.**
> O deal passou a ser **aporte de equity, sem dívida** (decisão do grupo): as alavancas "II. Alavancagem" e "III. Float financiado com
> dívida" e a perna de "desalavancagem" abaixo **não se aplicam mais**. A ponte ilustrativa (MOIC 2,35x / TIR 18,7% com 2,5x de dívida) e
> o modelo do P3 (1,7x / 11%, que partia do EBITDA de 2025) foram substituídos pela projeção por motor com base forward (2026E = 1S26 + 2 × 2T26):
> **entrada a 6,67x o EBITDA normalizado 2026E; caso-base 2,37x / 20,1%; decomposição 55% crescimento (T1) · 15% margem (T2) · 30% caixa
> (T3) · 0% múltiplo; bloco com 10% de desconto: 2,64x / 22,8%.** O texto abaixo fica como registro do raciocínio anterior.

> **O que esta seção faz (e o que ela ainda não é).** Private Equity não é "comprar barato e torcer": é saber
> **o que se muda, quanto cada mudança gera, e de onde vem cada real de retorno**. Esta seção percorre esse
> raciocínio até o fim — **situação atual → alavancas → quanto cada uma gera → decomposição do retorno**. Onde
> ainda não há modelo, os números são marcados **`[estimativa]`** com a **conta à mostra** e as premissas
> declaradas. **Nenhum IRR nem preço de entrada é afirmado como conclusão** — isso é entregável do LBO da Fase 4
> (§11). O que se afirma aqui é a **arquitetura do retorno**: quais alavancas existem, como se ligam ao dado, e
> em que proporção estruturam o ganho. *É exatamente o conteúdo do slide-assinatura "Decomposed IRR waterfall"
> (§10.3, padrão Hologic s3) — este texto é o que aquele gráfico vai provar.*

**(1) A situação atual — o ponto de partida (tudo rastreável).**

| Dimensão                  | Onde a Bemobi está hoje                                                                                                          | Fonte            |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| Operação                 | Pagamentos +34% orgânico · EBIT 2T26 +47% YoY · margem EBITDA org. 36,8% · SG&A já diluído 7,5 p.p. desde 2023              | §5.2            |
| Base de valuation          | EBITDA**normalizado R$213,1 mm** (não R$245) · lucro controladores R$156,7 mm · FCF real R$61 mm                         | §5.3, §5.7-bis |
| Estrutura de capital       | dívida 0,17x · caixa líquido ajustado**R$114 mm** · **+R$46 mm de BNDES aprovados e não sacados** · payout 100% | §5.6            |
| Capital imobilizado        | *float* **R$200 mm** (financiado com equity) · capital de giro operacional 135% da receita trimestral                    | §5.7            |
| Rendimento do caixa ocioso | rendimentos de aplicações**R$50,3 mm** sobre R$328 mm de caixa — dinheiro parado                                         | §5.8            |

**(2) O que muda e quanto cada alavanca gera** — a conta de cada uma, com o dado por trás:

| Alavanca                            | Mecânica (o que o dono faz)                                                    | Magnitude anual — a conta                                                                                                                     | Como vira retorno                                                                                         |
| ----------------------------------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| **I. Payout**                 | suspende os 100% de distribuição e reemprega o caixa                          | R$288 mm devolvidos em 2025 vs. FCF real R$61 mm →**~R$220–290 mm/ano** deixam de sair *(§7 alavanca 1)*                            | **caixa-para-equity**: reduz a dívida líquida ano a ano ou financia o crescimento sem novo equity |
| **II. Alavancagem**           | estrutura 2–3x sobre EBITDA normalizado, começando pela linha barata do BNDES | de 0,17x para 2–3x × R$213 mm =**~R$390–600 mm** + R$46 mm já aprovados a TR+2,20%                                                   | **estrutura de entrada**: reduz o cheque de equity → eleva o MOIC sobre o equity investido         |
| **III. Float**                | financia recebíveis com dívida colateralizada em vez de equity                | libera os**~R$200 mm** de hoje, e o valor **cresce com o TPV** (a ~5%, um TPV de R$20 bi ⇒ ~R$1,0 bi) *(§5.7)*                 | **caixa-para-equity**: troca equity caro por dívida barata contra colateral de 1ª linha           |
| **IV. Margem Paytime**        | executa a convergência de ~20% para a meta de ~30%                             | sobre a receita da Paytime (~R$58 mm em 9M25 [estimativa de base]) → **+~5–6 p.p. de margem** no consolidado à medida que a Paytime cresce | **ΔEBITDA**: crescimento operacional puro                                                          |
| **V. Operação (orgânica)** | mantém o motor: cross-sell na base sub-penetrada (3,8%) + disciplina de SG&A   | Pagamentos +34%/ano; SG&A que caiu 7,5 p.p. — a alavancagem operacional medida (§5.2)                                                        | **ΔEBITDA**: o maior componente do retorno de longo prazo                                          |

> ⚠ **Leitura honesta das alavancas I–III:** elas **não criam EBITDA** — elas **liberam e realocam capital**.
> Isso importa para a decomposição: o retorno delas aparece na perna de **desalavancagem/geração de caixa para o
> equity**, não na de crescimento de EBITDA. As alavancas IV–V é que movem o EBITDA. *Confundir as duas é o erro
> clássico de quem "conta o mesmo real duas vezes".*
>
> 🚨 **A correção que a banca vai cobrar — e que precisa estar no deck.** Dizer que "suspender o payout libera
> R$220–290 mm/ano" é **impreciso se lido como caixa gerado**. A conta honesta tem duas pernas separadas:
> **(a)** a empresa **gerou** R$61,0 mm de FCF em 2025 e **distribuiu** R$288,0 mm — o excedente de **R$227,0 mm
> não veio da operação**, veio do **balanço** (resgate de aplicações, queda de caixa, BNDES); **(b)** logo,
> suspender a distribuição **não cria R$288 mm/ano de caixa novo**: ela **retém os ~R$61 mm/ano de FCF real**
> (que crescem com o EBITDA) **e interrompe a erosão de ~R$227 mm/ano do patrimônio** — a mesma erosão que é o
> risco #15. **Para o modelo:** o caixa que amortiza dívida é o **FCF**, não o dividendo; o ganho de balanço
> entra como *ativo preservado*, não como fluxo. *Confundir os dois infla o retorno e é o erro mais fácil de
> cometer nesta tese.*

**(3) 🎯 A decomposição do retorno — a ponte entrada → saída** `[arquitetura / estimativa]`

O valor do equity numa saída de LBO obedece a uma identidade simples:

```
Equity de saída = (EBITDA de saída × Múltiplo de saída) − Dívida líquida de saída
MOIC            = Equity de saída ÷ Equity investido na entrada
```

Toda a criação de valor se decompõe, então, em **três fontes** — e a força da tese Bemobi é que ela ataca as
**três ao mesmo tempo**, o que é raro:

| Fonte de retorno                                               | O que a move na Bemobi                                                                                                       | Alavancas que a alimentam                                       | Peso estrutural`[estimativa]`                                                                                                                               |
| -------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **① Crescimento de EBITDA**                             | Pagamentos +34% orgânico, cross-sell (wallet 3,8%→↑), convergência da Paytime, alavancagem operacional do SG&A           | **IV + V**                                                | **o maior** — a maior parte de um MOIC de 5 anos vem daqui num ativo que cresce dois dígitos                                                          |
| **② Expansão de múltiplo**                            | entra a ~5,7x EV/EBITDA (sell-side) / ~8–9x sobre o normalizado; sai a um múltiplo de negócio de pagamentos "arrumado"    | tese de re-rating (§9.1 alerta:**não** contar com isso) | **conservador — assumir ~flat.** É a fonte mais frágil (a ação já negocia na média histórica); qualquer expansão é *upside*, não caso-base |
| **③ Desalavancagem / geração de caixa para o equity** | o payout retido + o float financiado com dívida + o FCF que deixa de ser distribuído amortizam dívida e engordam o equity | **I + II + III**                                          | **substancial e é o diferencial da tese** — é a perna que **só um dono privado** aciona (o minoritário não)                                 |

> **A leitura que define a tese, em uma frase:** num LBO típico o retorno vem de ① (crescimento) + ② (múltiplo).
> Na Bemobi, a fonte ③ (realocação de capital) é **grande e destravável por decisão de controle** — é o que
> transforma um ativo "caro para minoritário" (a ação está acima do consenso, §9.1) num ativo "atraente para
> dono". **É por isso que a mesma evidência que refuta a tese de bolsa constrói a de PE.**

#### O ponto de partida, calculado dos nossos próprios dados (fato, não estimativa)

Antes de qualquer projeção, é preciso saber **a que múltiplo a empresa negocia hoje na nossa base**. Ninguém no
repositório tinha feito esta conta — e ela muda a conversa sobre preço de entrada:

```
Ações totais ................................ 85.608.392        (DADOS §15.1)
(−) Tesouraria ..............................  (2.180.735)
= Ações em circulação ....................... 83.427.657
× preço BMOB3 (R$23,76) ..................... R$ 1.981,7 mm     = market cap  (DADOS §17.1)
(+) Dívida bruta ............................ R$    41,2 mm     (DADOS §10.3)
(+) Earn-outs (debt-like) ................... R$   172,8 mm
(−) Caixa + aplicações ...................... (R$  328,0 mm)
= ENTERPRISE VALUE implícito ................ R$ 1.867,7 mm
```

| Múltiplo de entrada implícito (a preço de mercado) | Cálculo         | Resultado      |
| ----------------------------------------------------- | ---------------- | -------------- |
| EV / EBITDA**ajustado** 2025 (R$245,0 mm)       | 1.867,7 ÷ 245,0 | **7,6x** |
| ⭐ EV / EBITDA**normalizado** 2025 (R$213,1 mm) | 1.867,7 ÷ 213,1 | **8,8x** |

> 🚨 **O achado que decorre disso — e que derruba uma frase perigosa.** Vários materiais (inclusive o nosso
> §4.4) citam **"EV/EBITDA de 5,7x"** como *o múltiplo da Bemobi*. **Não é comparável ao nosso 8,8x:** o 5,7x do
> sell-side é **EV/EBITDA 2026E sobre o EBITDA ajustado**; o nosso é **2025 sobre o normalizado**. As duas
> diferenças — **um ano de crescimento** e os **15% de add-backs** — explicam praticamente todo o gap.
> **Num deck de PE, dizer "compramos a 5,7x" com a nossa base de valuation seria errado por ~50%.** A frase
> correta é: *"a preço de mercado, a Bemobi negocia a **8,8x** o EBITDA normalizado de 2025 — e um take-private
> ainda exige prêmio de controle sobre isso"*.

**E o tamanho do prêmio que a tese persegue, em perspectiva:** a capacidade financeira ociosa de
**R$600–900 mm** equivale a **30% a 45% de todo o market cap** (1.981,7 mm). *Não existe alavanca operacional
plausível nesta empresa que valha isso — e é por isso que a tese é de estrutura de capital.*

#### A ponte de retorno, com a aritmética à mostra `[ILUSTRATIVO]`

> ⚠ **Leia o rótulo.** O quadro abaixo **não é o valuation** e **não é uma recomendação de preço**. É a *forma*
> da ponte, preenchida com premissas explícitas para que você veja **de onde vem cada real de retorno** e possa
> testá-las. Toda premissa está declarada; toda conta está visível. **O modelo da Fase 4 (§11) substitui estes
> números** — inclusive o preço de entrada, que sai do football field (§11.4), não daqui.

**Premissas declaradas:** entrada ao EV de mercado (R$1.868 mm, **sem prêmio de controle** — simplificação
conservadora *a favor* do vendedor real) · estrutura com **2,5x** de dívida sobre o EBITDA normalizado ·
horizonte de **5 anos** · **EBITDA cresce a 12% a.a.** *(abaixo dos +32,7% do 2T26, para já embutir o declínio
do take rate)* · **múltiplo de saída = múltiplo de entrada (8,76x)**, ou seja, **zero re-rating** · amortização
de dívida de **R$387 mm** no período, coberta pelo FCF retido com o payout suspenso *(que, partindo de R$61 mm e
crescendo 12% a.a., soma ~R$434 mm em 5 anos — folga de R$47 mm)*.

```
ENTRADA                                          SAÍDA (ano 5)
  EV .................. R$ 1.867,7 mm              EBITDA .......... R$   375,6 mm   (213,1 × 1,12^5)
  (−) Dívida (2,5x) ... (R$   532,8 mm)            × múltiplo ...... 8,76x  (flat)
  = EQUITY ............ R$ 1.334,9 mm              = EV ............ R$ 3.290,3 mm
                                                   (−) Dívida ...... (R$   145,8 mm)
                                                   = EQUITY ........ R$ 3.144,5 mm

  MOIC = 3.144,5 ÷ 1.334,9 = 2,35x        TIR = 2,36^(1/5) − 1 = 18,7% a.a.
```

**A decomposição — de onde vêm os R$1.810 mm de criação de valor:**

| Fonte                                                 | Cálculo                 | R$ mm             | % do ganho      |
| ----------------------------------------------------- | ------------------------ | ----------------- | --------------- |
| **① Crescimento de EBITDA**                    | (375,6 − 213,1) × 8,76 | **1.423,5** | **78,7%** |
| **② Expansão de múltiplo**                   | (8,76 − 8,76) × 375,6  | **0,0**     | **0,0%**  |
| **③ Desalavancagem / realocação de capital** | 532,8 − 145,8           | **387,0**   | **21,4%** |
| **= Criação de valor total**                  | 3.144,5 − 1.334,9       | **≈1.810** | 100%            |

> **O que este quadro ensina, e é o argumento do deck:** mesmo com **zero re-rating** — a premissa mais
> conservadora possível, e a única honesta dado que a ação já negocia na média histórica e **acima** do consenso
> (§9.1) — a tese entrega **~2,4x / ~19%**. **Quase 80% vem da operação e ~21% da estrutura de capital.** E note
> a assimetria: a perna ③ **não depende do mercado** — depende de uma decisão de controle. *É retorno que um
> minoritário não consegue capturar.*

**As duas variáveis que realmente movem o resultado** *(sensibilidade do MOIC; equity de entrada e dívida de
saída mantidos)*:

| MOIC                                            | Saída 7,0x | Saída 8,76x*(flat)* | Saída 10,5x |
| ----------------------------------------------- | ----------- | -------------------- | ------------ |
| **EBITDA +8% a.a.**                       | 1,53x       | 1,94x                | 2,35x        |
| **EBITDA +12% a.a.** *(caso ilustrado)* | 1,86x       | **2,35x**      | 2,84x        |
| **EBITDA +16% a.a.**                      | 2,24x       | 2,83x                | 3,41x        |

> **A leitura da sensibilidade:** o resultado é **mais sensível ao crescimento do EBITDA do que ao múltiplo de
> saída** — o que reforça que a tese precisa do motor operacional funcionando (teses A e C), e não de uma aposta
> em re-rating. **O piso do quadrante conservador (1,53x) ainda é positivo**, mas abaixo do *hurdle* típico de
> PE — ou seja, **entrar sem prêmio de controle e com crescimento de 8% não é um deal**. *Isso já diz onde o
> preço máximo de oferta terá de morar — e é exatamente o que a análise "quanto posso pagar" da §11.4 resolve.*

> **Por que não há número fechado aqui e isso é correto:** o MOIC exato depende de (a) o **preço de entrada**
> (output do football field, §11.4), (b) a **estrutura de dívida** (tranches/turns, §11.3) e (c) as **premissas
> operacionais** (take rate, ramp das contas, margem Paytime). Cada uma é uma célula do modelo. Afirmar um IRR
> agora seria inventar — o que a disciplina do projeto proíbe. **O que já está provado é a *arquitetura*: as três
> fontes existem, cada uma tem dado por trás, e a fonte ③ é anormalmente grande.** O modelo da Fase 4 preenche
> os números; o §11.4 ("Quanto posso pagar?") resolve o preço de entrada a partir de uma TIR-alvo.

**(4) A decomposição inversa — "de onde NÃO vem o retorno".** Igualmente importante para a honestidade do deck:

- **Não vem de re-rating** — a ação já está na média histórica e acima do consenso (§9.1). Assumir múltiplo flat.
- **Não vem do legado** — Assinaturas e Microfinanças encolhem em reais (§3.3); o modelo projeta contração.
- **Não vem do take rate** — cai há 3 anos (§5.2); o caso-base projeta declínio, não recuperação.
- **Vem de:** ① o motor de Pagamentos + SaaS que cresce e ganha margem, e ③ a realocação de ~R$600–900 mm de
  capital ocioso que só o controle destrava. *Um deck que prometesse re-rating + legado estável seria atacado —
  o nosso promete o que os dados sustentam.*

**(5) 🆕 Dimensionando a fonte ① por vertical — o teto de mercado que ancora o crescimento** `[Bemobi Day §18.1]`

A premissa de "+12% a.a." acima é conservadora por escolha; o **Bemobi Day 2025** permite ancorá-la no dado de
penetração, vertical a vertical (base 1T25 anualizado, gestão — detalhe e contas em
[`fontes_bemobi/Outros_BMOB3/_RESUMO_Bemobi_Day_2025.md §12`](../fontes_bemobi/Outros_BMOB3/_RESUMO_Bemobi_Day_2025.md)):

| Vertical | TAM (TPV anual) | Penetração hoje | Meta gestão 3–5a | Receita Pag. hoje `[est @2,4%]` → potencial `[est @2,0%]` |
|---|---|---|---|---|
| Telco | R$182 bi | 3,6% (R$6,5 bi) | 13% (R$24 bi, 4x) | ~R$156 mm → ~R$480 mm |
| Utilities | R$212 bi | 0,9% (R$1,8 bi) | 6,8% (R$14 bi, 8x) | ~R$43 mm → ~R$280 mm |
| Educação | R$178 bi | 0,5% (R$0,7 bi) | 6,6% (R$12 bi, 15x) | ~R$17 mm → ~R$240 mm |
| **Total** | **~R$572 bi** | **~1,6% (R$9,0 bi)** | **~8,7% (R$50 bi, 5,5x)** | **~R$216 mm → ~R$1.000 mm (~4,6x)** |

> **O que isto prova (reforça a Tese A e responde à antítese do take rate):** mesmo assumindo o take rate **caindo**
> de 2,4% para 2,0%, fechar a penetração até a meta da gestão levaria a receita de Pagamentos dos 3 verticais de
> **~R$216 mm para ~R$1,0 bi (~4,6x)** — **a avenida está no TPV, não no preço**. **Para o modelo (Fase 4):** o
> caso-base deve adotar uma **fração** dessa meta (ex.: ~metade em 5 anos ⇒ ~2,5–3x de TPV) e deixar a meta cheia
> como **bull** — substituindo o "+12% a.a." genérico por uma **rampa de penetração** com teto de mercado. ⚠ Não
> somar este R$9 bi (verticais recorrentes) com o run-rate de R$15,6 bi (§5.7), que já inclui o B2B2B da Paytime.

### Teses de apoio

| #           | Tese                                                                                                                                                                                                                                                                                                                                                                                     | Evidência                                                                                                                                                                  | Confiança                                                                               |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| **A** | **Base enterprise sub-penetrada sustenta crescimento orgânico** — a Bemobi já está dentro de 7/10 telcos, 8/10 utilities e 16 das 20 maiores recorrentes, mas captura só **3,8% do TPV dos clientes atuais** e **1,9% do TPV dos setores**                                                                                                                        | deck 2T26 s18; Pagamentos orgânico**+34%**; ~2/3 do crescimento vem da base; guidance de**50–60%** do crescimento de 2027 vindo de contas já assinadas (call 2T26) | **Alta** — é a melhor tese herdada do grupo e sobreviveu à auditoria            |
| **B** | **Balanço sem alavancagem viabiliza LBO** — 0,17x dívida/EBITDA, caixa líquido de R$114 mm mesmo após tratar o earn-out como dívida; e **R$46,0 mm do BNDES já aprovados e não sacados**                                                                                                                                                                             | §5.6                                                                                                                                                                       | **Alta** (fato contábil)                                                          |
| **C** | **Motor operacional real, com alavancagem operacional medida** — EBIT do 2T26 **+47% YoY**; margem EBITDA orgânica **36,8%** (+270 bps); e a prova estrutural: **SG&A caiu 7,5 p.p. da receita desde o pico de 2023** (40,6% → 33,2%), o que sustentou a margem EBITDA **mesmo com a bruta caindo 473 bps**. Capex leve (~R$14,7 mm/tri, ~90% software) | §5.2 (DRE ajustada da planilha, reconciliada)                                                                                                                              | **Alta** — mas ver a ressalva de janela em §5.2                                  |
| **D** | **Bloco da Otello é transacionável** — 38,22% em holding **listada** (Oslo), **sem acordo de acionistas** e **sem controlador declarado**; negocia com desconto de ~10–19% sobre a própria fatia                                                                                                                                                            | §2.5, §9.5                                                                                                                                                                | **Média** — rota plausível, mas **sem evidência de intenção de venda** |
| **E** | **Licença ITP já adquirida** — a compra da Friday (2024) deu à Bemobi a licença de **Iniciador de Transação de Pagamento**, que habilitou o Pix biométrico/JSR de 2025. Posiciona a empresa **sobre** o trilho do Open Finance, não contra ele                                                                                                                | §9.4                                                                                                                                                                       | **Média-Alta**                                                                    |

| **F** | 🆕 **SaaS é o motor orgânico limpo e está subvalorizado na narrativa** — cresce **~20% ao ano de forma estável** (11,6% → 25,1% → 20,8% nos últimos 6 trimestres), **sem depender de aquisição**, e representa 20,3% da receita. É a única linha que não foi comprada nem está em declínio | §3.3 (série trimestral) | **Média-Alta** — o dado é sólido; falta NRR para valorá-la como SaaS de verdade |

### ⚖️ ANTÍTESE — o caso contra (a banca vai perguntar; melhor termos a resposta)

1. **O take rate cai estruturalmente** — de **3,2% (1T23) para 2,40% (2T26)**, −25%. Se seguir para 2,0%, o TPV
   precisa crescer ~20% **só para manter a receita**. E o **MDR subiu 56%** no mesmo período: preço caindo,
   custo subindo. *É o furo mais sério da tese de crescimento.*
2. **A qualidade do lucro é inferior à anunciada** — EBITDA normalizado **R$213,1 mm** vs. R$245,0 mm
   ajustado; add-backs valem **15%** e **subiram 132%** em 2025. Some-se que **28% do resultado financeiro é
   ganho de swap** (§5.8), que não é operacional.
3. 🆕 **O legado não está "em declínio relativo" — está encolhendo em reais.** Assinaturas: **−7,1% (4T25),
   −9,0% (1T26), −5,5% (2T26)**. Microfinanças virou no 2T26 (**−4,2%**). Transações caíram de 319,7 mi (2023)
   para um run-rate de ~210 mi em 2026. **30% da receita está em contração absoluta.**
4. 🆕 **A receita internacional (38,1% do total) também encolhe em reais** — −0,3% no 1T26 e **−5,7% no 2T26**.
   Não é só diluição pelo Brasil: são menos reais entrando do exterior (§3.3, §9.6).
5. **Metade da Paytime não é nossa** — minoritários já consomem **13,2%** do lucro consolidado e crescem.
6. **O mercado não vê upside** — consenso do sell-side em **R$22,40** vs. ação a **R$23,76**.
7. **Concentração** — Claro e Vivo, **cada uma >10%** da receita; 121 das 162 contas enterprise são telecom.
8. 🆕 **Há R$102,4 mm de contingências sem provisão** (10,5% do PL), incluindo o auto de infração de R$52,6 mm
   contra a dedução do ágio da Opera — que é **56,2% de todo o ágio da companhia** (§2.7).
9. 🆕 **A transformação do mix foi comprada, não construída** — os dois saltos de Pagamentos (2022 e 2026)
   coincidem exatamente com a consolidação da M4U e da Paytime (§3.2).

> **Como conciliamos:** a antítese ataca o *equity story* de bolsa — e nós **concordamos com ela**. A tese de PE
> não depende de o take rate parar de cair nem de re-rating de múltiplo; depende de **realocar capital ocioso**
> num ativo cujo motor operacional é real. **Se a antítese estiver certa e a tese central também, ainda ganhamos** —
> é essa assimetria que precisa aparecer no deck.

### 🔍 Condições de falsificação (o que nos faria mudar de ideia)

- Take rate **abaixo de 2,2%** por dois trimestres seguidos com TPV desacelerando → tese de crescimento cai.
- ~~**Float** crescendo mais rápido que o TPV~~ → ⚠ **ISTO OCORREU** (3,3% → 5,1% do TPV). **Reavaliação:**
  a curva mostra um degrau seguido de três trimestres estáveis, o que é mudança de patamar e não deterioração.
  **Novo critério de falsificação: *float*/TPV acima de 5,5%** por dois trimestres — aí sim o consumo é
  progressivo e a alavanca III deixa de liberar capital. *(§5.7)*
- Margem da Paytime **estagnada em ~20%** após 4 trimestres → alavanca de margem morre.
- Contas de 2026 (Aegea/Qualicorp/Vitru/APSA) **não entregando** os 50–60% do crescimento de 2027.
- Otello sinalizando **venda em mercado** (em vez de bloco) → *overhang* em vez de catalisador.

## 8. Riscos ranqueados — matriz única e final (16 riscos)

> **Ranking por materialidade para a NOSSA tese**. Os cinco primeiros podem quebrar a tese;
> os demais são monitoráveis. Cada linha traz **onde olhar** para detectar o risco cedo — sem KPI de alerta,
> uma matriz de risco é decoração.
>
> *Esta é a matriz consolidada. Ela substitui as versões preliminares de P3 e P5, que continham entradas
> duplicadas e numeração conflitante.*

| #            | Risco                                                                                                                                                                                                                                                                      | Prob.                   | Impacto              | **KPI de alerta (onde olhar)**                                                                 | Mitigante / leitura                                                                                                                                                                                                                                                                                                                                                                  |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- | -------------------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **1**  | **Compressão de take rate** — 3,2% (1T23) → **2,40% (2T26)**; e o **MDR subiu 56%** em 2025                                                                                                                                                           | **Já ocorrendo** | **Alto**       | `KPIs`!L12 trimestral; **gatilho: <2,2% por 2 trimestres**                                   | Mix Pix é estrutural e irreversível; mitigante é subir valor por transação (Credit Score, split, Livelo).**Projetar declínio como caso-base, não como bear**                                                                                                                                                                                                            |
| **2**  | 🔺**Consumo estrutural de capital de giro (*float*)** — de R$62,9 mm (2024) para **R$200,1 mm (2T26), +218%**. **O gatilho que definimos JÁ DISPAROU:** o *float* subiu de **3,3% para 5,1% do TPV**                                         | **Ocorrendo**     | **Alto**       | *float* líquido ÷ TPV, todo trimestre; **novo gatilho: >5,5%**                             | **Bilateral.** A curva mostra **degrau** (3,8%→5,1% no 3T25) e depois **3 trimestres estáveis** — padrão de mudança de patamar (Paytime + mix Pix), não de deterioração. Aumenta o tamanho da alavanca III: a ~5% do TPV, um TPV de R$20 bi implica **~R$1,0 bi** a financiar. *Torna a dívida colateralizada mais valiosa — e o caso-base mais caro* |
| **3**  | **Diluição/integração de margem da Paytime** (~20% vs. 36,8% do core)                                                                                                                                                                                            | Alta                    | Alto                 | margem EBITDA da Paytime (Anexo VI do release);**gatilho: estagnada em ~20% por 4 trimestres** | Meta da gestão: ~30% em 2–3 anos — ela mesma admite que**não** chega aos 35–36%                                                                                                                                                                                                                                                                                           |
| **4**  | **Ramp das novas contas** — 50–60% do crescimento de 2027 depende de Aegea/Qualicorp/Vitru/APSA                                                                                                                                                                    | Média                  | **Alto**       | receita das contas assinadas;**checagem: 3T26 (13/11/2026)**                                   | Contratos já assinados; o risco é de*timing*, não de origem                                                                                                                                                                                                                                                                                                                     |
| **5**  | **Qualidade do resultado** — add-backs = 15% do EBITDA (+132% em 2025); 28% do resultado financeiro é swap                                                                                                                                                         | **Certa**         | Médio-Alto          | ponte "ajustes não recorrentes" do FRE §2.5; Nota 28 da DFP                                        | Já incorporado: usamos**EBITDA normalizado de R$213,1 mm**                                                                                                                                                                                                                                                                                                                    |
| **6**  | 🆕**Contingências sem provisão** — **R$102,4 mm (+375% em 2025 = 10,5% do PL)**: auto de infração de **R$52,6 mm** contra a dedução do ágio Opera/Bemobi (11/07/2025) + **arbitragem do earn-out da M4U** (R$16,6 mm, termo de 29/07/2025) | Média                  | **Alto**       | Nota 30 da DFP a cada trimestre; desfecho da arbitragem                                              | **Sem provisão.** Em uma DD de PE vira **ajuste de preço ou escrow** — não *deal-breaker*, mas **item de negociação obrigatório**. *`DADOS_BMOB3.md` §13*                                                                                                                                                                                            |
| **7**  | **Cibersegurança / proteção de dados** — **risco nº 1 declarado pela própria empresa** (FRE §4.2)                                                                                                                                                       | Média                  | **Muito alto** | incidentes; certificações (PCI-DSS/ISO 27001); gasto em segurança                                 | Processa ~R$15,6 bi/ano de TPV — um incidente é**existencial** para a confiança enterprise                                                                                                                                                                                                                                                                                  |
| **8**  | **Concentração** — Claro e Vivo, **cada >10%** da receita; 121 das 162 contas enterprise são telecom                                                                                                                                                       | Média                  | Alto                 | % da receita do top-2; calendário de renovações                                                   | A diversificação para utilities/saúde/educação**é a mitigação em curso**                                                                                                                                                                                                                                                                                               |
| **9**  | 🆕**Contração do legado e do internacional** — Assinaturas −5,5%, Microfinanças −4,2%, Internacional −5,7% (todos YoY no 2T26)                                                                                                                                | **Já ocorrendo** | Médio-Alto          | linhas 26–29 e 20–21 da aba`KPIs`, trimestralmente                                               | Era esperado como declínio relativo;**virou declínio absoluto antes do previsto**. Força o modelo a projetar contração, não estabilidade                                                                                                                                                                                                                                 |
| **10** | **Crédito e câmbio em emergentes** — **PDD subiu 163,5%** em 2025; 38,1% da receita é internacional                                                                                                                                                        | Média                  | Médio-Alto          | linha "outras despesas" do SG&A (Nota 25); PDD / receita internacional                               | Indicador antecedente e**não mencionado em nenhum release**. *`DADOS_BMOB3.md` §4.2*                                                                                                                                                                                                                                                                                     |
| **11** | **Diluição por minoritários** — Paytime é **50,1%**; minoritários = **13,2%** do lucro do 2T26                                                                                                                                                     | **Certa**         | Médio-Alto          | linha "não controladores" na DRE                                                                    | Opções de compra dos 49,9% em**2029 e 2031** — a consolidação total é comprável                                                                                                                                                                                                                                                                                         |
| **12** | **Pix Automático** — bilateral (catalisador × desintermediação)                                                                                                                                                                                                 | Média                  | Alto                 | adoção/monetização vs. legado                                                                    | **Ainda embrionário: ~0,03% das transações Pix** (§9.6). A Bemobi tem licença **ITP** — está **sobre** o trilho                                                                                                                                                                                                                                             |
| **13** | **Governança / *overhang* da Otello** — 38,22% sem acordo de acionistas                                                                                                                                                                                          | Baixa-Média            | Alto                 | comunicados da Otello Corp ASA (Oslo)                                                                | **Bilateral:** é risco de *overhang* **e** a rota de entrada da nossa tese (§7-D)                                                                                                                                                                                                                                                                                    |
| **14** | **Regulatório como subcredenciadora no SPB** (perímetro BCB) + Bemobi Finance IP pré-operacional (49%)                                                                                                                                                            | Baixa-Média            | Médio               | mudanças normativas do BCB; status da IP                                                            | Contradiz a leitura de "não regulada" que a própria empresa apresenta                                                                                                                                                                                                                                                                                                              |

| **15** | 🆕 **Erosão do colchão de caixa** — o caixa líquido ajustado caiu **80% em 18 meses**, de R$578,0 mm (2024) para **R$114,0 mm (2T26)**; o PL caiu de R$1.170,0 mm para R$968,6 mm | **Ocorrendo** | Médio-Alto | caixa líquido ajustado no BP, trimestral | **Não é deterioração operacional** — é payout de 100% + earn-out da Paytime + giro. Mas **encarece a entrada**: o *sources & uses* parte de R$114 mm, não de R$578 mm. *Cria urgência: cada trimestre de payout consome a folga que a tese quer capturar* — §5.6 |
| **16** | 🆕 **Key-person (Pedro Ripper)** — o CEO acumula, ao mesmo tempo, a arquitetura da estratégia, o rosto perante o mercado e a posição de **2º maior acionista (6,12%)**, e ocupa **3 conselhos externos** (Iguatemi, Vibra, Mobicare); a diretoria estatutária é **enxuta (2–4 membros)** para uma companhia que integrou **8 aquisições em 5 anos**, e a profundidade da 2ª linha **não é evidenciada no FRE** | Baixa-Média | **Alto** | mudanças na composição da diretoria; existência (e divulgação) de plano de sucessão; contratações de 2ª linha | **Bilateral para a tese.** *Contra:* a saída do CEO ameaça a continuidade da execução operacional (tese C). *A favor:* com **67,8% da remuneração da diretoria em ações** e os 6,12% do próprio Ripper, o management **ganha** com um evento de liquidez (§2.6) — o que reduz o risco de resistência da administração num *take-private*. **Num LBO, *retention* e não-competição do CEO são cláusulas obrigatórias.** *FRE §7.3; `funcionamento_detalhado.md` §15.2 (R12)* |

**Monitorar sem status de headline:** macro Brasil (Selic 14,0%, IPCA 5,1%); execução de M&A (**8 aquisições em
5 anos**); diluição por ILP — e note que **42,6% do ILP é *phantom* liquidado em caixa** (§2.6), portanto é
despesa de caixa, não diluição.

### Reconciliação com o mapa de riscos do `funcionamento_detalhado.md` §15

> **Por que existem dois registros — e por que isso é uma força, não uma inconsistência.** Esta matriz (§8)
> ranqueia os riscos **por materialidade para a nossa tese**. O `funcionamento_detalhado.md` §15 organiza os
> mesmos riscos **pela origem da evidência**, separando os **5 declarados pela própria empresa** (FRE §4.2,
> p.128) dos **7 que só a fonte primária revela**. São a mesma realidade em duas lentes — e a tabela abaixo
> prova que **nenhuma linha existe em um e falta no outro**.

| `funcionamento` §15                         | Origem da evidência                               | Nesta matriz (§8)                                                                                                                          |
| ---------------------------------------------- | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| **R1** Cibersegurança                   | **declarado** — é o risco nº 1 da empresa | **#7**                                                                                                                                |
| **R2** Disrupção / Pix Automático     | **declarado**                                | **#12**                                                                                                                               |
| **R3** Concentração Claro/Vivo         | **declarado**                                | **#8**                                                                                                                                |
| **R4** Subcredenciador no SPB            | **declarado**                                | **#14**                                                                                                                               |
| **R5** Crédito e câmbio em emergentes  | **declarado**                                | **#10**                                                                                                                               |
| **R6** Contingências sem provisão      | auditoria — DFP Nota 30                           | **#6**                                                                                                                                |
| **R7** Diluição por minoritários      | auditoria — DRE consolidada                       | **#11**                                                                                                                               |
| **R8** Consumo de capital pelo *float* | auditoria — balanço trimestral                   | **#2**                                                                                                                                |
| **R9** Compressão de take rate          | auditoria — aba`KPIs` L12                       | **#1**                                                                                                                                |
| **R10** Base contábil / add-backs       | auditoria — DFP + FRE §2.5                       | **#5**                                                                                                                                |
| **R11** Erosão do colchão de caixa     | auditoria — balanço trimestral                   | **#15**                                                                                                                               |
| **R12** Key-person (Ripper)              | auditoria — FRE §7.3                             | **#16** 🆕                                                                                                                            |
| —                                             | riscos**de tese**, sem contraparte no FRE    | **#3** margem Paytime · **#4** ramp das contas novas · **#9** contração do legado · **#13** governança/Otello |

> **⭐ A leitura que a reconciliação revela — e que vale um slide.** Os riscos que a **empresa declara** são
> todos de **mercado e tecnologia** (cyber, disrupção, concentração, regulação, câmbio) — os que qualquer leitor
> de release já conhece. Os riscos que de fato **movem a tese de PE** (#1 take rate, #2 float, #5 qualidade do
> lucro, #6 contingências, #15 erosão do caixa) são **contábeis e de estrutura de capital**, e **nenhum deles
> aparece no FRE**. Não é omissão da empresa: são consequências da **política de capital** (payout de 100% +
> *float* financiado com equity), não "riscos do negócio". *É exatamente a diferença entre ler o release e ler a
> Nota 30 da DFP — e é por isso que a tese é de realocação de capital.*

### Mapeamento tese → risco (o que ataca o quê)

| Tese                                          | Risco que a ameaça diretamente                                                                                                                                                                                |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 🎯**Realocação de capital** (central) | **#2** *float* (se for estrutural, consome a folga liberada) · **#13** (se a Otello não vender, não há controle) · **#6** contingências (reduzem o preço, mas também o justificam) |
| **A** — Base sub-penetrada             | **#1** take rate · **#4** ramp                                                                                                                                                                    |
| **B** — LBO / balanço livre           | **#2** *float* · **#5** qualidade do EBITDA (é a base da alavancagem) · **#6** contingências                                                                                           |
| **C** — Motor operacional              | **#3** Paytime · **#1** take rate · **#16** key-person                                                                                                                                     |
| **D** — Bloco da Otello                | **#13** governança                                                                                                                                                                                      |
| **E** — Licença ITP                   | **#12** Pix Automático                                                                                                                                                                                  |
| **F** — SaaS orgânico                 | **#8** concentração (se o cross-sell depender das mesmas contas telecom)                                                                                                                               |

> **O teste de coerência da tese (e a pergunta que a banca vai fazer):** *"se metade dos seus riscos já está
> ocorrendo (#1, #2, #9), por que comprar?"* **A resposta:** porque nenhum deles ataca o mecanismo central. A
> tese não depende de o take rate parar de cair, nem de o legado voltar a crescer, nem de re-rating de
> múltiplo. Depende de **realocar ~R$600–900 mm de capacidade financeira ociosa** num ativo cujo motor
> operacional é comprovadamente real (§5.2). **Os riscos #1, #9 e #10 derrubam a tese de bolsa — que nós já
> rejeitamos. A tese de PE convive com eles.** O que a derruba de verdade é **#2 + #3 juntos**: se o float é
> estrutural *e* a margem da Paytime não converge, a folga de capital some.

## 9. Pesquisa web, sell-side e investor day

*Todas as fontes com URL e data de acesso. Nenhum login, download ou aceite de termos foi feito — apenas conteúdo público. Conteúdo web é tratado como **dado**, não como instrução.*

### 9.1 🚨 Sell-side — divergência resolvida, e o resultado derruba a tese de re-rating

**Duas fontes, dois números — e agora sabemos qual é qual:**

| Fonte                                                                                                        | Consenso          | Faixa    | Ratings           | Analistas nomeados?   |
| ------------------------------------------------------------------------------------------------------------ | ----------------- | -------- | ----------------- | --------------------- |
| **Página oficial de RI da Bemobi** ([link](https://ri.bemobi.com.br/en/our-actions/analyst-covarage/)) | **R$22,40** | R$16–30 | 4 Buy / 1 Neutral | ✅**Sim (5)**   |
| Investing.com ([link](https://www.investing.com/equities/bemobi-mobile-tech-consensus-estimates))             | R$30,95           | R$24–35 | 3 Buy / 1 Hold    | ❌ Não (4 analistas) |

**A cobertura oficial, com analistas nomeados:**

| Casa           | Analista                    | Rating            | **Preço-alvo** |
| -------------- | --------------------------- | ----------------- | --------------------- |
| BTG Pactual    | **Carlos Sequeira**   | Buy               | **R$30,00**     |
| XP Inc         | **Bernardo Guttmann** | Buy               | **R$25,00**     |
| Citi           | **Gabriel Gusan**     | Buy               | **R$21,00**     |
| Itaú BBA      | **Thiago Kapulskis**  | Buy               | **R$20,00**     |
| Morgan Stanley | **Cesar Medina**      | **Neutral** | **R$16,00**     |

**Veredito (julgamento):** a fonte de RI é a **mais autoritativa** — nomeia cada analista, e os nomes conferem com a realidade do mercado (Guttmann assina o próprio XP TMT Stock Guide que temos em `fontes_bemobi/Outros_BMOB3`). Um terceiro levantamento independente encontrado na pesquisa (3 analistas: média **R$20,33**, máx. R$25, mín. R$16) **corrobora o cluster baixo**. Os números do Investing.com parecem **desatualizados** (a página trouxe preço de referência R$24,77 e faixa de 52 semanas R$19,27–28,62, incompatíveis com a série atual).

> ### ⚠ Consequência direta para a tese
>
> Com a ação a **R$23,76** e consenso oficial em **R$22,40**, **a ação negocia ACIMA do consenso do sell-side.** Um preço-alvo de R$30–35, que circula em agregadores (Investing.com), **não confere com a página de cobertura do RI**, que traz R$22,40: vale o número da fonte primária.
> **Reescrever a Tese 3.** Se há um caso de re-rating, ele terá de vir de fundamento próprio (FCF normalizado, LBO, catalisador societário), **não de "o sell-side vê upside"** — porque, na média, ele não vê.

### 9.2 ✅ Investor Day — existe, e é recente

- **Bemobi Investor Day 2025 — 19/11/2025**, presencial em SP (MZ Arena, Vila Olímpia) + streaming. Tema: pagamentos com IA e SaaS, ganhos de margem e retorno ao acionista.
- **2º Investor Day — jun/2025 (2T25)**, em São Paulo, onde foi lançado o **Grace** (IA conversacional em parceria com a **Meta/WhatsApp**) — confirmado também pelo próprio release 2T25 (`fontes_bemobi/Release_de_resultados/_RESUMO.md` §1).
- ⚠ A página `investor-day` do RI está configurada como **página de inscrição de evento** (contador + formulário Zoom), **não como arquivo histórico** — por isso a busca anterior só encontrou "Bemobi Day 2022". **Ação:** pedir os materiais ao RI (`ri@bemobi.com.br`) — é a via mais rápida e o mentor valoriza contato com a companhia.

### 9.3 🔑 Transcrição do call do 2T26 (12/08/2026) — lida em fonte direta

Fonte que o grupo usou para ~70% das afirmações; agora verificada ([Investing.com](https://www.investing.com/news/transcripts/earnings-call-transcript-bemobi-tops-revenue-forecast-in-q2-2026-as-growth-accelerates-93CH-4855394)).

- **Guidance 2027 ✓ confirmado:** clientes recém-assinados devem responder por **50–60% do crescimento de 2027**; o restante vem da base. Saúde, utilities e educação ficam "mais visíveis em 2027". *(Q&A com **Leonardo Sintra, Itaú BBA**.)*
- **Paytime ✓ confirmado:** margem EBITDA **~20%** vs. **36,8% ex-Paytime**; alvo de **~30% em 2–3 anos**, e a gestão admite que **provavelmente não alcançará os 35–36%** do core.
- **Caixa:** R$328 mm no fim do trimestre ✓; FCF **−R$21 mm**; payout de **100% em 2026** reafirmado; "pequena injeção de capital de giro" no negócio de pagamentos.
- **Analistas no call:** Bernardo Guttmann (XP) — escalar condomínios sem CAC excessivo e monetização de IA; Leonardo Sintra (Itaú BBA) — ramp dos novos clientes e sinergias da Paytime.
- 🚨 **"Management says" × "data shows" — o melhor slide do nosso deck:** na call, a gestão descreve o take rate como **"healthy" e "a little bit flat year-on-year"**. Tecnicamente é verdade na comparação **anual** (2T25 2,5% → 2T26 2,4%). Mas a série da própria empresa (`DADOS_BMOB3.md` §6.1) mostra **1T26 2,8% → 2T26 2,4% (−14% no trimestre)** e **−25% desde o pico de 3,2% em 2023**. *Não é falso — é enquadramento. Mostrar as duas leituras lado a lado é honesto e devastador.*
- ⚠ **Wallet penetration de "5–10%" não aparece nesta transcrição** (verificado). O dado rastreável é o do **deck 2T26 s18: 3,8% do TPV dos clientes atuais / 1,9% do TPV dos setores**. **Usar o do deck.**

### 9.4 🔑 A aquisição "Friday" (2024) DECIFRADA — e é estrategicamente relevante

Pendência aberta desde o P3 (o valor não estava no FRE nem na DFP). **Resolvida:**

- A Bemobi adquiriu **49% da instituição de pagamento (IP) da Friday**, que detém **licença do Banco Central como Iniciador de Transação de Pagamento (ITP)** no Open Finance, **com opção de compra dos 51% restantes**. O negócio cobre **apenas a subsidiária regulada**, não a Friday inteira. **Valor não divulgado.** ([Telesíntese](https://telesintese.com.br/bemobi-faz-aquisicao-para-atuar-como-iniciador-de-pagamento/), [Finsiders](https://finsidersbrasil.com.br/negocios-em-fintechs/bemobi-faz-aquisicao-para-crescer-com-pix-e-aposentar-boleto-na-recorrencia/))
- **➡️ Isto É a "Bemobi Finance Instituição de Pagamento Ltda." (49%, pré-operacional)** que o FRE §1.6 cita. **Duas pendências resolvidas com um achado.**
- **Por que importa (julgamento):** a licença **ITP** é justamente o que habilita o **Pix por biometria / Jornada Sem Redirecionamento (Resolução BCB 406)** — produto que a Bemobi lançou no **4T25**. Ou seja, a compra da Friday em 2024 foi o **viabilizador regulatório** do produto de 2025. **Nuance importante para o risco "Pix Automático desintermedia":** a Bemobi está se posicionando **sobre o trilho**, não apenas contra ele. *Slide forte: "a Bemobi comprou a licença antes de precisar dela".*

### 9.5 🆕 ANÁLISE ORIGINAL — a Otello negocia com desconto sobre a própria fatia na Bemobi

A Otello Corporation ASA (Oslo: **OTEC**) é uma **holding cujo ativo material é a participação na Bemobi**.

**Cálculo com FX confirmado** (1 BRL = **1,8054 NOK** em 26/08/2026; 1 NOK = 0,53556 BRL em 09/08/2026):

|                                                                                                 | Valor                                              |
| ----------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| Ações da Bemobi detidas pela Otello                                                           | **32.719.588** (38,22%) ✓ FRE               |
| × preço BMOB3 (R$23,76, 31/07/2026)                                                           | **R$777,4 mm**                               |
| **= fatia convertida**                                                                    | **NOK 1.404–1.452 mm**                      |
| **Market cap da Otello** (17,06 × 73.790.829 ações = 1.259; fontes citam 1.170–1.220) | **NOK 1.170–1.259 mm**                      |
| **➡️ Desconto implícito**                                                              | **≈ 10% a 19%** (centro **~13–15%**) |

**⚠ Correção do meu próprio enquadramento inicial:** com o FX real, o desconto é de **~10–19%**, não os "17–20%" que estimei antes com uma taxa aproximada. E — mais importante — **um desconto de holding de 10–20% é NORMAL para holdings listadas de ativo único**, não uma anomalia. **Devo moderar a leitura:** isto **não** é, por si só, evidência de pressão para vender.

**O que permanece válido e útil para a tese (julgamento):**

1. A Otello é uma **holding cujo ativo material é a fatia na Bemobi** — quem quiser o bloco de 38,22% negocia com **uma contraparte listada, com acionistas próprios e um preço de mercado observável**. Isso torna o bloco **mais transacionável** do que um controlador familiar típico.
2. Combinado com o achado do P3 — **não há acordo de acionistas nem controlador declarado** — desenha-se uma **rota de entrada** para um comprador de PE: negociar o bloco com a Otello, ou adquirir a própria Otello (capturando o desconto de holding).
3. **Contraponto honesto:** a Otello vem **recomprando as próprias ações** (programa reportado em out/2025) e publica comunicados **destacando** os resultados da Bemobi (1T26 e 2T26) — comportamento de **acionista engajado, não de vendedor**. **Não há qualquer evidência de venda em 2026.**
4. **Ressalvas do cálculo:** (i) o preço da BMOB3 é de 31/07 e o da Otello de ~ago/2026 (leve descasamento de data); (ii) a Otello pode ter **caixa líquido ou outros ativos/passivos** que alteram o NAV — não verificamos o balanço dela. **Tratar como indicação direcional, não como número de deck.**

### 9.6 Setor — Pix e Pix Automático (dados de mercado)

- **Pix:** ~**170 milhões** de usuários em 5 anos; **>253 milhões** de chaves; **jan–mai/2026: R$16,6 trilhões** (+26,5% YoY); **maio/2026: >7 bilhões de transações e >R$3 trilhões** no mês; ~3.000 transações/segundo.
- **Pix Automático (1º ano):** crescimento médio mensal de **+177% em usuários ativos**; **64% dos pagadores são novos assinantes** de plataformas digitais; **~2 milhões de transações em maio/2026**; valor transacionado **+53% ao mês** em média.
- 🔍 **Insight de dimensionamento (cálculo do analista):** 2 milhões de transações/mês do Pix Automático equivalem a **~0,03%** dos >7 bilhões de transações Pix mensais. **O Pix Automático ainda é embrionário** — logo, *tanto* a oportunidade *quanto* o risco de desintermediação estão **à frente**, não precificados. Isso sustenta manter o risco #4 como **bilateral e de impacto alto**, e enfraquece qualquer tese que já conte com receita relevante de Pix Automático em 2026–27.
- ⚠ **Qualidade de fonte:** os números acima vieram de agregadores secundários; o fetch direto do BCB não retornou conteúdo. **Antes do deck, rebaixar para as estatísticas oficiais** em `bcb.gov.br/estabilidadefinanceira/estatisticaspix`.

### 9.7 Comps (XP TMT Stock Guide, 31/07/2026)

BMOB3 **P/E 11,0x/10,0x** e **EV/EBITDA 5,7x/4,9x** (26E/27E); Paymentus 39,8x/21,4x; média do setor 25,4x/13,5x. Preço R$23,76; market cap R$1,99 bi.

### 9.8 Status das pendências desta pesquisa

| # | Pendência                        | Status                                                                                                                                                                                                                                                                                                                |
| - | --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | FX NOK/BRL e market cap da Otello | ✅**RESOLVIDA** — FX confirmado (1 BRL = 1,8054 NOK, 26/08/2026); desconto recalculado para **10–19%** e **enquadramento moderado** (§9.5)                                                                                                                                                       |
| 2 | Materiais do Investor Day         | ⚠**PARCIAL** — existência e tema confirmados (Quartr: "Investor Day 2025 — AI-driven payments and SaaS"), mas **os arquivos não estão publicamente acessíveis**. **Ação: solicitar a `ri@bemobi.com.br`**                                                                                |
| 3 | Datas dos relatórios sell-side   | ❌**INDISPONÍVEL** — a página de RI não publica datas. Só se obtém pedindo ao RI ou acessando os relatórios das casas                                                                                                                                                                                    |
| 4 | Valor pago pela**Friday**   | ❌**NÃO DIVULGADO** — confirmado em múltiplas fontes que o valor não foi tornado público (só a estrutura: 49% + opção pelos 51%)                                                                                                                                                                        |
| 5 | Pix em fonte primária do BCB     | ⚠**LIMITAÇÃO TÉCNICA** — a página do BCB carrega os dados **dinamicamente** (verificado 2×); o conteúdo estático traz só o cabeçalho. **Os números da §9.6 permanecem de fontes secundárias e devem ser rotulados como tal no deck**, ou obtidos via download manual do painel do BCB |

**Calendário à frente:** resultados do **3T26 em 13/11/2026** (Quartr) — próxima janela de verificação das teses.
