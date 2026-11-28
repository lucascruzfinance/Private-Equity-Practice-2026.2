# Resumo — Formulário de Referência 2026 (BMOB3) · P3

**Status:** ✅ CONCLUÍDO — análise de o Formulário de Referência 2026 (276 páginas).
**Consolidado em:** `analise/Roteiro_analise_bmob3_PEP.md` (a tese) · `DADOS_BMOB3.md` (os números — doc único, consolidado).
**Fonte:** `Formulário de Referência 2026.pdf` — FRE v.4, data-base **31/12/2025**, **276 páginas** (272 na numeração interna). Assinado por **André Pinheiro Veloso** (DRI).
**Método:** extração integral (`tools/extract_pdf.py`) + navegação dirigida por seção (documento longo demais para leitura linear). Lentes: lentes avaliação de management e revisão legal e de compliance.
**Peso probatório:** o FRE é **fonte primária oficial (CVM)** — prevalece sobre decks e releases em caso de divergência.

> **Esta etapa resolveu as 2 inconsistências abertas do P1/P2** (ver §0) e revelou **2 aquisições omitidas** dos decks.

---

## 0. ⚠ INCONSISTÊNCIAS RESOLVIDAS (o entregável mais importante desta etapa)

### 0.1 EBITDA Ajustado FY2025: **R$245,0 mm** ✓ — o release tinha um erro de digitação
O FRE §2.5 (p.76–77) traz a série oficial e a reconciliação auditada:

| (R$ mm) | 2025 | 2024 | 2023 |
|---|---|---|---|
| **EBITDA Ajustado** | **245,0** | 200,4 | 176,5 |
| Margem EBITDA Aj. | 33,6% | 33,0% | 32,6% |
| Lucro Bruto Ajustado | 530,8 | 434,6 | 396,3 |
| Margem Bruta Aj. | 72,8% | 71,5% | 73,2% |
| Geração de Caixa Aj. | 188,4 | 148,1 | 127,8 |
| Conversão de Caixa | 76,9% | 73,9% | 72,4% |

**Veredito:** os **R$250,0 mm** da tabela de destaques do release 4T25 (p.2) são **erro de digitação do release** — o texto do próprio release (p.11), o deck 2T26 (s5) e agora o FRE convergem em **R$245,0 mm**. *Usar R$245,0 mm em todo o modelo.*

### 0.2 A âncora "Lucro líquido R$161 mm" ✓ — é o lucro **antes de minoritários**
A reconciliação EBITDA do FRE (p.77) parte de **Lucro Líquido 161,3** (2025) / 120,2 (2024) / 86,9 (2023), com a nota explícita: *"(1) Lucro Líquido **antes da participação dos não-controladores**"*. Mistério resolvido — as quatro cifras coexistem e medem coisas diferentes:

| Cifra FY2025 | O que é |
|---|---|
| **R$161,3 mm** | Lucro líquido contábil **antes de minoritários** ← a âncora do deck (s5) |
| R$156,7 mm | Lucro líquido contábil **atribuível aos controladores** (guidance do release 4T25) |
| R$163,5 mm | Lucro líquido **ajustado ex-swap** |
| R$182,4 mm | Lucro líquido **ajustado** |

> **Por que isso importa para a tese:** a Bemobi **não detém 100%** de várias controladas (Paytime 50,1%), então minoritários consomem ~R$4,6 mm do lucro — e essa fatia **cresce** com a Paytime. O P/E deve usar o lucro atribuível aos controladores (R$156,7 mm), não os R$161,3 mm do slide.

### 0.3 Ponte oficial EBITDA (FRE p.77) — fecha a lacuna de QoE do P1 §4.1
| (R$ mm) | 2025 | 2024 | 2023 |
|---|---|---|---|
| Lucro Líquido (antes minoritários) | 161,3 | 120,2 | 86,9 |
| (+) IR/CS | 37,2 | 44,1 | 45,0 |
| (+) Depreciação e amortização | 69,4 | 66,6 | 59,0 |
| **(+/−) Ajustes NÃO-RECORRENTES** | **32,0** | **13,8** | **22,5** |
| **= EBITDA Ajustado** | **245,0** | 200,4 | 176,5 |

**⚠ Achado de QoE (julgamento):** os "ajustes não recorrentes" **saltaram 132%** (R$13,8 → R$32,0 mm) em 2025, puxados pelas aquisições Paytime/Celer. Compõem-se de *reestruturação + assessorias do plano de aquisições + ILP*. Como **13% do EBITDA aj.** vem de itens que a empresa chama de não recorrentes mas que **recorrem todo ano** num serial acquirer, o EBITDA normalizado defensável fica em torno de **R$213–225 mm**, não R$245 mm. *Isso muda o EV/EBITDA de entrada — testar no valuation.*

### 0.4 Correções de rumo na nossa própria base
- **Geografia — a nota "~40% internacional" estava certa para o ANO:** FRE §1.7 → **FY2025 Brasil R$451,2 mm (61,9%) / Internacional R$277,6 mm (38,1%)**. O 2T26 (Brasil 72,3%) é um **trimestre** distorcido pela Paytime (100% Brasil). *Corrige a correção que eu havia feito no P2.* Série: 2023 38,4% · 2024 39,4% · 2025 38,1% internacional — estável no ano, caindo no trimestre.
- **Capex 2T26:** R$14,7 mm (release) prevalece sobre R$14,1 mm (deck) — bate com EBITDA aj. 79,4 − EBITDA-Capex 64,8 ≈ 14,6.
- **Clientes:** FRE (base 2025) diz **12 das 15** maiores; o deck 2T26 diz **16 das 20** (base 2T26, universo maior). Não são contraditórios — bases diferentes.

---

## 1. Descrição do negócio e histórico

**Origem:** a Bemobi nasceu na órbita da **Opera Software** (navegador com 350 mm+ usuários únicos/mês em 2016; a Opera Software Brasil vendia mobile marketing). A holding passou a chamar-se **Otello**; antes do IPO, a Bemobi era controlada pela **Otello Technology Investment AS**, cujas ações pertencem integralmente à **Otello Corporation ASA**, listada na **Bolsa de Oslo**. Expansão internacional a partir de 2016–17 (47 parcerias com operadoras em 20+ países, inicialmente vendendo **Apps Club**).

**Escala 2025 (FRE §1.5, p.27):** operações em **63 países**; **1.595 parceiros únicos** com ao menos uma solução integrada — **162 grandes empresas** + **1.433 PMEs**.

| 162 grandes empresas | 1.433 PMEs |
|---|---|
| 121 operadoras de telefonia móvel | 1.203 escolas privadas de ensino básico |
| 26 bancos digitais, wallets, e-commerces | 210 provedores de banda larga (ISPs) |
| 8 empresas de utilities · 4 escolas · 3 ISPs | 20 fintechs |

> **Leitura de PE:** a base é **larga mas rasa** — 121 das 162 contas enterprise ainda são telecom (o legado). A diversificação para utilities/educação/saúde é **recente e concentrada em poucos logos grandes** (8 utilities, 4 escolas). Isso confirma a tese de *runway* (wallet ~3,8%) e, ao mesmo tempo, o risco de **execução de ramp**.

## 2. Aquisições — a lista REAL é de 8, não 6 (⚠ os decks omitem duas)

| Ano | Alvo | O que trouxe | Valor |
|---|---|---|---|
| 2021 | **M4U** | motor de pagamentos em escala de telecom | (origem da harmonização contábil) |
| 2021 | **Tiaxa** | presença na América Latina | — |
| 2023 | **7aZ** | segmento ISPs + software de cobrança | — |
| 2023 | **Agenda Edu** | vertical educação (tese "entrar via SaaS, vender pagamentos") | — |
| 2024 | **Wave Tech** | camada de experiência do cliente (CX) | — |
| **2024** | **⚠ Friday** | **plataforma de gestão de pagamentos, ampliando a oferta no ecossistema do Pix** | não divulgado |
| 2025 | **Paytime** | **50,1%**; entrada no B2B2B (PaaS/embedded payments) | **R$55,1 mm** (9M25 receita líq. R$57,9 mm) |
| **2025** | **⚠ Celer** | **100%** — *Celer Processamento Comércio e Serviço Ltda.*, hoje **Bemobi Soluções de Pagamentos Ltda.**; ativos de **gateway** e plataforma de gestão de **POS** | **R$8,8 mm** |

- **Paytime — estrutura do earn-out:** opções de compra da participação remanescente em **duas etapas (2029 e 2031)**, baseadas na performance financeira **2026–2030**. Ambas via subsidiária **Bemobi Paytech**.
- **Racional declarado:** Celer dá "agilidade e redução de custos operacionais"; Paytime "acelera a diversificação e reforça a Bemobi Pay nos segmentos Enterprise e PME". Juntas formam a **nova unidade de negócio de PaaS**.
- **⚠ Implicação para a tese:** com **8 aquisições em 5 anos** (não 6), o argumento de que "custos de aquisição são não recorrentes" fica ainda mais frágil. *Reforça §0.3.*

## 3. Concentração de clientes (⚠ risco #3 da própria empresa)

**Confirmado textualmente (FRE §1.5, p.27):** *"**Claro e Vivo** foram responsáveis, **cada uma, por mais de 10%** da nossa receita líquida total contábil de 2025."* ✓

A empresa argumenta mitigação pela diversificação (63 países, múltiplas indústrias), **mas ela mesma lista "concentração em determinados clientes" como o 3º principal fator de risco** (§4.2). *Julgamento: a concentração é real e dupla — (i) dois clientes >10% cada, (ii) 121 das 162 contas enterprise em telecom. Quantificar o % exato de Claro+Vivo é pendência (o FRE não abre o montante, apesar de o item pedir).*

## 4. Management e Conselho (lente avaliação de management)

**Diretoria:** estatuto prevê 2 a 4 membros, mandato de 2 anos, eleitos pelo Conselho.
- **Pedro Santos Ripper — CEO (Diretor Presidente) desde julho/2013.** Engenheiro. Ex-Diretor Executivo da **Oi** (2008–13), ex-**Presidente da Cisco Systems Brasil** (2003–08). Conselheiro de **Iguatemi**, **Vibra Energia** e Mobicare. **Detém 6,12% da companhia** — alinhamento forte (pele em jogo real).
- **André Pinheiro Veloso — CFO e DRI desde 01/10/2021** (reeleito 16/03/2026). 20+ anos em finanças corporativas, M&A e mercado de capitais; **11 anos como CFO** (Time for Fun, **Halex Istar — investida de private equity**, Unipar Carbocloro, iG/Oi Internet). Economia (UnB), MBA Ibmec, GMP Harvard.

**Conselho de Administração:**
- **Lars Boilesen — Presidente do Conselho.** Dinamarquês, ex-CEO da Opera Software — **elo direto com a controladora Otello**.
- **Francisco Tosta Valim Filho** — ex-CEO da **Nextel Telecomunicações**, ex-CEO da **Via Varejo**.
- **Diego Marcelo Parente — Conselheiro Independente** (Novo Mercado). Atual CFO Brasil da **Capco** (Wipro); passagens por Raízen, **Pátria** (PE) e T4F.
- **Érica Lima Maimone — Conselheira Independente** (Novo Mercado). Perfil de controles internos, tributário e contencioso.

**Avaliação (julgamento):**
- ✅ **Forte:** CEO com 13 anos de casa, execução comprovada (3× receita em 5 anos) e 6,12% do capital. CFO com background de **private equity** — fala a nossa língua. Conselho com experiência em telecom (o setor-cliente) e independentes com perfil financeiro/controles.
- ⚠ **Key-person risk concentrado no CEO:** Ripper é simultaneamente o arquiteto da estratégia, o rosto perante o mercado e o 2º maior acionista; acumula 3 conselhos externos.
- ⚠ **Diretoria enxuta** (2–4 membros) para uma empresa que integrou 8 aquisições — profundidade da segunda linha não é evidenciada no FRE.
- ⚠ **ILP é custo real e crescente** (R$6,3→7,2 mm/tri) — ver §0.3.

## 5. Governança e estrutura acionária (FRE §6.1/2, p.152–158)

**Capital total: 85.608.392 ações ordinárias** (Novo Mercado — 1 ação = 1 voto, tag-along 100%).

| Acionista | Ações | % |
|---|---|---|
| **Otello Technology Investment AS** (→ Otello Corporation ASA, Oslo) | 32.719.588 | **38,22%** |
| **Pedro Santos Ripper** (CEO) | 5.239.323 | **6,12%** |
| **SPX Gestão de Recursos** ⚠ *novo* | 4.297.333 | **5,02%** |
| **Ações em tesouraria** (recompra) | 2.180.735 | **2,55%** |
| Outros (free float pulverizado) | 41.171.413 | **48,09%** |
| **Total** | **85.608.392** | 100,00% |

Base acionária: **13.738 acionistas pessoa física**. Última alteração: AGO de 23/04/2026.

**⚠ Achados de governança relevantes para PE:**
1. **NÃO HÁ ACORDO DE ACIONISTAS EM VIGOR.** O acordo Otello × Pedro Ripper (15/01/2021) **venceu em 30/11/2023 e não foi renovado** (§1.13). Nenhum acionista é declarado **controlador** no FRE — a Otello aparece como "Acionista controlador: **Não**".
2. **Implicação direta para a tese de PE:** a companhia é, na prática, de **controle difuso** com um bloco de 38,2% em mãos de uma holding **estrangeira e listada** (Otello, Oslo) que **não** tem acordo que a amarre. Isso abre dois cenários: (a) a Otello como **vendedor natural** de um bloco relevante (catalisador de M&A/take-private); (b) risco de *overhang* se ela vender em mercado. **É o ponto mais importante do P3 para a estrutura do deal.**
3. **SPX (5,02%)** — gestora brasileira relevante no cap table desde 2023.
4. **Tesouraria 2,55%** — consistente com a recompra de R$44 mm no 2T26.

## 6. Regulação (lente revisão legal e de compliance) — mais nuançado do que se supunha

**Posição oficial (FRE §1.6, p.28):** *"As atividades atualmente desenvolvidas pela Companhia **não estão sujeitas a regulamentação setorial específica**, tampouco à supervisão de agência reguladora própria, no Brasil ou no exterior."* Sujeita-se apenas à legislação geral (trabalhista, consumerista, tributária, anticorrupção, **proteção de dados/LGPD**, PI) + CVM/B3 (Novo Mercado).

**⚠ Mas há duas exposições regulatórias reais que contradizem a leitura simplista:**
1. **Subcredenciador no SPB:** o **4º principal fator de risco** da empresa é *"riscos regulatórios específicos decorrentes da atuação como **subcredenciador em arranjos de pagamento** integrantes do **Sistema de Pagamentos Brasileiro**"*. Ou seja, a Bemobi **está** dentro do perímetro do **Banco Central** enquanto subcredenciadora.
2. **Bemobi Finance Instituição de Pagamento Ltda.:** a Companhia detém **49%** do capital — **sociedade em fase pré-operacional, sujeita à regulamentação do BCB** aplicável a instituições de pagamento. *Opção estratégica ainda não exercida — vale monitorar: uma IP licenciada mudaria o modelo (float, crédito, take rate).*
3. **Regulação indireta:** os negócios são impactados por normas dos **setores dos clientes** — telecom, energia, saneamento, educação, serviços financeiros e meios de pagamento.
4. **ASG:** sem impactos ambientais relevantes, **sem política ambiental** e **sem ISO 14001**.

## 7. Os 5 principais fatores de risco (declarados pela própria empresa — FRE §4.2, p.128)

| # | Risco (palavras da empresa) | Categoria | Comentário nosso |
|---|---|---|---|
| **1** | Segurança da informação, **ataques cibernéticos**, proteção de dados pessoais, imagem/reputação | Operacional/Tec | Nº 1 da empresa — **não estava na nossa matriz de riscos**; processa TPV de R$15,6 bi/ano run-rate |
| **2** | Capacidade de **inovação tecnológica**, competitividade e **disrupção nos meios de pagamento** | Mercado/Tec | casa com nosso risco de Pix Automático/desintermediação |
| **3** | **Concentração em determinados clientes** | Concentração | Claro e Vivo, cada >10% (§3) |
| **4** | Regulatório como **subcredenciador** no SPB | Regulatório | ver §6 |
| **5** | **Risco de crédito e controle de remessa de divisas** em mercados emergentes; perdas por **variação cambial**/inadimplência de parceiro | Financeiro/FX | 38,1% da receita é internacional; casa com o aumento de PDD citado nos releases |

**Risco de mercado (§4.3):** exposição cambial vem **apenas da operação internacional**; a **Bemobi International AS (Noruega)** é a entidade com maior presença internacional, faturando em diversas moedas.

> **⚠ Lacuna da nossa matriz de riscos:** **cibersegurança** é o risco nº 1 da empresa e **não constava** na primeira matriz de riscos. Deve entrar no Roteiro §8 com KPI de alerta (incidentes, certificações, gasto em segurança).

## Checklist de aceite
- [x] As 4 verticais e o negócio descritos conforme o FRE.
- [x] Concentração **Claro/Vivo >10% cada** confirmada com página (§1.5, p.27).
- [x] Estrutura acionária com percentuais exatos e fonte (§6.1/2) — **e a ausência de acordo de acionistas**.
- [x] Fatores de risco agrupados + os 5 principais declarados pela empresa.
- [x] Base regulatória mapeada (subcredenciador/BCB, IP 49%, LGPD, Novo Mercado).
- [x] **Inconsistências do P1/P2 resolvidas na fonte primária** (§0).
- [x] Management avaliado (capacidade, alinhamento, key-person).

## Pendências (para P4/P5/P7)
1. **% exato de Claro + Vivo** na receita — o FRE não abre o montante → tentar nota de segmento no **ITR/DFP (P4)**.
2. **Valor da aquisição Friday (2024)** — não divulgado no FRE → **P4** (nota de combinação de negócios) ou **P7** (imprensa).
3. **Passivo do earn-out da Paytime** (opções 2029/2031) — valor justo no balanço → **P4**.
4. **Bemobi Finance IP (49%)** — status, plano, quem detém os outros 51% → **P7/P4**.
5. **Contratos com Claro/Vivo:** prazo, exclusividade, change-of-control → §1.15 do FRE (não lido em detalhe) — reler se a tese depender disso.
6. **Remuneração e ILP em detalhe** (§8.1–8.17, p.195–231) — diluição potencial por outorga → **P4/P8**.
7. **EBITDA normalizado** (R$213–225 mm?) — recalcular formalmente incluindo ILP e custos de M&A → **P4**.
