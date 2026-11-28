# DADOS BMOB3 — Compêndio Único Verificado

**O documento único de dados da Bemobi.** Consolida, por tópico, tudo o que antes estava espalhado em quatro
arquivos (`DADOS_BMOB3` + `PARTE2` + `PARTE3` + `PARTE4`), agora fundido num só, com a mineração do Formulário
de Referência incorporada. É **só de dados** — a tese está no [`analise/Roteiro_analise_bmob3_PEP.md`](Roteiro_analise_bmob3_PEP.md),
o mergulho técnico no [`analise/funcionamento_detalhado.md`](funcionamento_detalhado.md).

**Data-base desta consolidação:** set/2026 · **Último resultado:** 2T26 (12/08/2026) · **Último exercício
auditado:** 2025 (PwC) · **FRE:** v.4, data-base 31/12/2025 (276 p.).
**Versão final (27/11/2026):** alinhada ao `Modelo_BMOB3.xlsx` (v5) e ao deck `Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`.
Incorpora o **Bemobi Day 2025** (Investor Day, jun/2025) e o **ITR 1T26**. Retornos vigentes: standalone **17,28% / 2,43x**;
com as quatro teses **24,36% / 3,01x** (TIR nominal em R$, entrada 01/01/2027, saída 2032E a 6,67x). Números de retorno de
versões anteriores do modelo, quando aparecem abaixo, estão marcados como superados.

**Auditoria aritmética total:** **224 testes de reconciliação — 219 PASS, 5 falhas** (todas erros da planilha
da própria empresa, cada uma rastreada — ver §22 e §25). Valores em **R$ mil** salvo indicação.

### Convenções obrigatórias de base (a "regra de ouro": todo número tem uma base)

| Base | O que é | Quando usar |
|---|---|---|
| **Contábil** | visão CVM, sem harmonização | demonstrações oficiais, dívida, balanço |
| **Harmonizada** | exclui o *gross-up* da revenda de recarga da M4U | **toda análise de receita/margem** — é a base da empresa |
| **Ajustada** | harmonizada menos *add-backs* (ILP, M&A, reestruturação) | headline da empresa |
| **Normalizada** | contábil sem add-backs → **EBITDA R$213,1 mm** | ⭐ **base do valuation** |
| **Orgânica** | ex-Paytime (consolidada desde 1T26) | comparação YoY real |
| **FXN** | FX-neutro | isolar câmbio |

> **Fonte primária das séries:** planilhas de RI (abas `KPIs`, `DRE | IS`, `BP | BS`, `DFC | CFS`, inclusive as
> ocultas), conferidas contra DFP 2025 auditada, ITR 1T26, ITR 2T26, FRE 2026 e releases. Diferenças de até R$1,1 mm entre
> planilha e DFP em contas de *float* são imateriais. Onde a planilha diverge de si mesma, ver §22.

### 🧭 Sumário
1. Identificação e história · 2. Crescimento e CAGR · 3. Receita (composição, mix, trimestral, geografia) ·
4. Custos (CPV e SG&A linha a linha) · 5. Margens e rentabilidade · 6. KPIs operacionais · 7. Qualidade do
resultado (QoE) e as pontes · 8. Resultado financeiro · 9. Fluxo de caixa (divulgado × real, trimestral) ·
10. Balanço e estrutura de capital · 11. O *float* de pagamentos · 12. Intangíveis e ágio · 13. Contingências ·
14. Management, conselho e remuneração · 15. Estrutura societária e governança · 16. M&A (as 8 aquisições) ·
17. Valuation e mercado · 18. Setor · 19. Guidance, dividendos e calendário · 20. Regulação e riscos declarados ·
21. Margem por divisão (o que se pode e não se pode saber) · 22. Inconsistências detectadas · 23. Lacunas ·
24. Números-âncora para o modelo · 25. Auditoria aritmética consolidada · 26. Disponibilidade de dados para
gráficos · **Apêndice: checklist de migração dos 4 arquivos**.

---

## 1. IDENTIFICAÇÃO E HISTÓRIA

| Item | Dado |
|---|---|
| Razão social | Bemobi Mobile Tech S.A. |
| Ticker / listagem | **B3: BMOB3** — Novo Mercado (1 ação = 1 voto, tag-along 100%) |
| IPO | **fev/2021** a R$22,00/ação — captação líquida **R$850 mm** |
| Sede | Rio de Janeiro |
| Origem | *spin-off* da **Otello** (ex-Opera Software) |
| CEO | **Pedro Santos Ripper** (desde jul/2013) — ex-Oi, ex-presidente Cisco Brasil |
| CFO/DRI | **André Pinheiro Veloso** (desde 01/10/2021) — 11 anos como CFO, incl. investida de PE |
| Presidente do Conselho | **Lars Boilesen** (ex-CEO Opera) |
| Conselheiros independentes | Diego Marcelo Parente · Érica Lima Maimone |
| Outro conselheiro | Francisco Tosta Valim Filho (ex-CEO Nextel e Via Varejo) |
| Auditor | **PwC** (2025) → **EY** (a partir de 2026) |
| Ações totais | **85.608.392** ON |
| Acionistas pessoa física | 13.738 (base AGO 23/04/2026) |

**História (FRE §1, p.27 e §1.1).** A Bemobi nasceu na órbita da **Opera Software** (navegador com 350 mm+
usuários únicos/mês em 2016; a Opera Software Brasil vendia *mobile marketing*). A holding passou a chamar-se
**Otello**; antes do IPO, a Bemobi era controlada pela **Otello Technology Investment AS**, cujas ações
pertencem integralmente à **Otello Corporation ASA**, listada na **Bolsa de Oslo**. A expansão internacional
partiu de 2016–17 (47 parcerias com operadoras em 20+ países, inicialmente vendendo **Apps Club**). A
transformação "de uma empresa **com** pagamentos para uma empresa **de** pagamentos" é a própria síntese da
gestão: o negócio nasceu vendendo assinaturas de apps cobradas na conta de celular e hoje **Pagamentos + SaaS já
são ~70% da receita**.

**Escala 2025 (FRE §1.5, p.27):** operações em **63 países**; **1.595 parceiros únicos** com ao menos uma
solução integrada — **162 grandes empresas** + **1.433 PMEs**:

| 162 grandes empresas | 1.433 PMEs |
|---|---|
| 121 operadoras de telefonia móvel | 1.203 escolas privadas de ensino básico |
| 26 bancos digitais, *wallets*, e-commerces | 210 provedores de banda larga (ISPs) |
| 8 empresas de *utilities* · 4 escolas · 3 ISPs | 20 fintechs |

> **Leitura de PE:** a base é **larga mas rasa** — 121 das 162 contas *enterprise* ainda são telecom (o legado).
> A diversificação para *utilities*/educação/saúde é **recente e concentrada em poucos logos grandes**. Confirma a
> tese de *runway* (*wallet penetration* ~3,8%) e, ao mesmo tempo, o risco de **execução de ramp**.

---

## 2. CRESCIMENTO E CAGR

### 2.1 Série anual (R$ mil, base harmonizada/ajustada)

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | **2025** |
|---|---|---|---|---|---|---|---|
| **Receita líquida** | 221.742 | 241.125 | 328.213 | 556.333 | 541.202 | 607.495 | **728.770** |
| **EBITDA ajustado** | 84.501 | 93.365 | 121.164 | 179.961 | 176.457 | 200.395 | **244.968** |
| **Lucro ajustado** | 32.340 | 39.795 | 78.078 | 97.275 | 120.349 | 129.314 | **170.139** |
| **Lucro contábil** (série da planilha de RI) ⚠ | 37.190 | 45.273 | 75.349 | 85.566 | 86.932 | 120.149 | **156.665** |
| **Capex** | 31.471 | 16.571 | 26.378 | 47.327 | 48.979 | 52.302 | **56.603** |
| "FCO" (EBITDA aj − capex) | 53.030 | 76.794 | 94.787 | 132.634 | 127.478 | 148.093 | **188.365** |

*Crescimento YoY da receita: +8,7% (2020) · +36,1% (2021) · +69,5% (2022) · −2,7% (2023) · +12,2% (2024) ·
+20,0% (2025).*

### 2.2 CAGR por janela (%)

| Métrica | 2020–25 (5a) | 2019–25 (6a) | 2022–25 (3a) | 2024–25 (1a) |
|---|---|---|---|---|
| **Receita líquida** | **24,8** | 21,9 | **9,4** | 20,0 |
| **Pagamentos** | **111,4** | 98,9 | 17,2 | 35,1 |
| SaaS | 29,8 | 33,4 | 8,7 | 16,2 |
| Microfinanças | 47,7 | 48,6 | 5,6 | 9,8 |
| **Assinaturas (legado)** | **2,8** | 2,2 | 3,0 | 9,6 |
| Brasil | 24,6 | 19,5 | 9,5 | 22,0 |
| Internacional | 25,1 | 26,8 | 9,3 | 16,8 |
| **EBITDA ajustado** | **21,3** | 19,4 | 10,8 | 22,2 |
| Lucro ajustado | 33,7 | 31,9 | 20,5 | 31,6 |
| Lucro contábil | 28,2 | 27,1 | 22,3 | 30,4 |
| Capex | 27,8 | 10,3 | 6,1 | 8,2 |
| **TPV** | — | — | **22,0** | 32,9 |

> ⚠ **Leitura crítica:** o CAGR de 3 anos (**9,4%** de receita) é muito menor que o de 5 anos (**24,8%**) — o
> salto de 2021–22 veio da **consolidação da M4U**, não de crescimento orgânico. **Usar a janela de 3 anos como
> referência de crescimento orgânico recente.** (Confirmação: CAGR 2021→2025 = 22,1%; CAGR 2022→2025 = 9,4% — a
> diferença entre os dois é exatamente a M4U.)

### 2.3 ⚠ Teste das âncoras do deck (2T26, s5)

| Âncora do deck | Verificação | Veredito |
|---|---|---|
| Receita **3x** (R$241→729 mm), CAGR 25% | 241.125 → 728.770 = **3,02x**, CAGR **24,8%** | ✅ confere |
| EBITDA aj. **2,6x** (R$93→245 mm), CAGR 21% | 93.365 → 244.968 = **2,62x**, CAGR **21,3%** | ✅ confere |
| Lucro **4x** (R$40→161 mm), CAGR 32% | 39.795 → 161.262 = 4,05x, CAGR 32,3% | ⚠ **MISTURA BASES** |

**⚠ Achado:** a âncora de lucro parte do **lucro AJUSTADO de 2020 (R$39,8 mm)** e chega ao **lucro CONTÁBIL
ANTES DE MINORITÁRIOS de 2025 (R$161,3 mm)**. As leituras coerentes:
- **Ajustado → ajustado:** 39.795 → 170.139 = **4,28x**, CAGR **33,7%**
- **Contábil → contábil (controladores):** 45.273 → **156.660** *(DFP auditada)* = **3,46x**, CAGR **28,2%**

*Não é inflação deliberada — a base ajustada daria número ainda maior. É **inconsistência de base**. Ao citar,
escolher uma base e declará-la.*

---

## 3. RECEITA — COMPOSIÇÃO, MIX, SÉRIE TRIMESTRAL E GEOGRAFIA

### 3.1 Receita por segmento — série anual (R$ mil)

| Fonte | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | **2025** |
|---|---|---|---|---|---|---|---|
| **Pagamentos** | 4.612 | 6.767 | 34.590 | 177.693 | 186.094 | 211.592 | **285.920** |
| **SaaS** | 27.718 | 42.417 | 78.760 | 121.627 | 119.385 | 134.516 | **156.296** |
| **Microfinanças** | 7.362 | 11.265 | 30.328 | 67.184 | 69.333 | 72.084 | **79.162** |
| **Assinaturas** | 182.050 | 180.676 | 184.535 | 189.829 | 166.390 | 189.304 | **207.391** |
| **TOTAL** | 221.742 | 241.125 | 328.213 | 556.333 | 541.202 | 607.495 | **728.770** |

### 3.2 Receita por segmento — série trimestral (R$ mil)

| Fonte | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|
| **Pagamentos** | 62.008,0 | 63.960,6 | 73.825,0 | 86.126,7 | 109.752,5 | **111.974,3** |
| **SaaS** | 35.615,0 | 38.178,5 | 39.735,5 | 42.767,5 | 44.565,7 | **46.131,2** |
| **Microfinanças** | 16.657,8 | 21.439,1 | 20.908,0 | 20.156,7 | 19.711,4 | **20.545,1** |
| **Assinaturas** | 52.721,5 | 51.506,8 | 53.025,8 | 50.137,4 | 47.956,7 | **48.689,9** |
| **TOTAL** | 167.002,3 | 175.085,1 | 187.494,2 | 199.188,2 | 221.986,3 | **227.340,5** |

### 3.3 Mix (% da receita) — a transformação em números

| Fonte | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|---|---|
| Pagamentos | 2,1% | 2,8% | 10,5% | 31,9% | 34,4% | 34,8% | 39,2% | 49,4% | **49,3%** |
| SaaS | 12,5% | 17,6% | 24,0% | 21,9% | 22,1% | 22,1% | 21,4% | 20,1% | **20,3%** |
| Microfinanças | 3,3% | 4,7% | 9,2% | 12,1% | 12,8% | 11,9% | 10,9% | 8,9% | **9,0%** |
| Assinaturas | **82,1%** | 74,9% | 56,2% | 34,1% | 30,7% | 31,2% | 28,5% | 21,6% | **21,4%** |
| **Pagamentos + SaaS** | 14,6% | 20,4% | 34,5% | 53,8% | 56,4% | 57,0% | 60,7% | 69,5% | **69,5%** |

> **A transformação em uma tabela.** Pagamentos: **2,1% (2019) → 34,8% (2024) → 49,3% (2T26)**. Assinaturas:
> **82,1% (2019) → 21,4% (2T26)**. O ponto de virada é **2022** — o ano cheio pós-M4U, quando Pagamentos salta de
> 10,5% para 31,9% de uma vez. **Isso não foi crescimento orgânico: foi aquisição.**

### 3.4 Crescimento YoY por trimestre e por linha (%)

| | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|
| Receita total | +17,9 | +19,0 | +22,3 | +20,5 | +32,9 | **+29,8** |
| *QoQ* | — | +4,8 | +7,1 | +6,2 | +11,4 | **+2,4** |
| **Pagamentos** | +23,2 | +25,7 | +39,9 | +49,6 | +77,0 | **+75,1** |
| SaaS | +11,6 | +14,0 | +15,7 | +23,0 | +25,1 | **+20,8** |
| Microfinanças | −5,0 | +27,1 | +11,9 | +6,1 | +18,3 | **−4,2** |
| **Assinaturas** | +25,9 | +12,2 | +11,5 | **−7,1** | **−9,0** | **−5,5** |
| EBITDA aj. | +21,6 | +24,1 | +23,8 | +19,8 | +32,0 | **+32,7** |

> 🚨 **O que a série trimestral revela e o anual esconde:** (1) **Assinaturas em declínio absoluto há 3
> trimestres** (−7,1% · −9,0% · −5,5%). (2) **Microfinanças virou** — de +27,1% (2T25) para −4,2% (2T26).
> (3) **Pagamentos é o único motor** (+75,1%), mas parte é Paytime, não orgânico. (4) **SaaS cresce de forma
> estável** (+20,8%), sem depender de aquisição — é a linha mais limpa.

### 3.5 As quatro leituras do 2T26

| Base | Receita total | Pagamentos | SaaS |
|---|---|---|---|
| Orgânica reportada | **+15%** | +34% | +21% |
| Orgânica FXN | **+20%** | — | — |
| Com Paytime reportada | **+30%** (R$227,3 mm) | +75% | +21% |
| Com Paytime FXN | **+36%** | — | — |

### 3.6 Geografia — Brasil × Internacional (R$ mil e %, base harmonizada)

| Ano | Brasil | % | Internacional | % | Total |
|---|---|---|---|---|---|
| 2019 | 154.554 | 69,7% | 67.188 | 30,3% | 221.742 |
| 2020 | 149.770 | 62,1% | 91.355 | 37,9% | 241.125 |
| **2021** | 180.119 | **54,9%** | 148.094 | **45,1%** | 328.213 |
| 2022 | 342.513 | 61,6% | 213.820 | 38,4% | 556.333 |
| 2023 | 333.550 | 61,6% | 207.652 | 38,4% | 541.202 |
| 2024 | 368.125 | 60,6% | 239.370 | 39,4% | 607.495 |
| **2025** | **449.245** | **61,6%** | **279.524** | **38,4%** | **728.770** |
| 1T26 | 153.799 | 69,3% | 68.187 | 30,7% | 221.986 |
| **2T26** | **161.382** | **71,0%** | **65.958** | **29,0%** | **227.341** |

**Trimestral com YoY:** Brasil YoY +9,8% (1T25) → +56,0% (1T26) → +53,5% (2T26). **Internacional YoY vira
negativo:** −2,0% (4T25) · −0,3% (1T26) · **−5,7% (2T26)**.

> **A dinâmica geográfica em três frases:** (1) o pico internacional foi **2021 (45,1%)** — quando o legado
> pesava mais (pico trimestral 48,4% no 4T21). (2) Estabilizou em **~38–39% de 2022 a 2025**. (3) **Despencou para
> 29,0% no 2T26** — efeito da **Paytime (100% Brasil)** + queda **absoluta** do internacional (R$69.069 no 4T24 →
> R$65.958 no 2T26). Duas causas: câmbio (Real mais forte) + derretimento do legado (Apps Club e microfinanças
> são os negócios internacionais).
> **FRE §1.7 (base contábil):** Brasil R$451,2 mm (61,9%) / Internacional R$277,6 mm (38,1%) — diferença de
> ~R$2 mm vs. a planilha porque esta **exclui a receita da Bemobi Ukraine** (parte relacionada). **FRE §1.7(b):**
> *"em nenhum [país estrangeiro] a receita bruta com prestação de serviços atinge 10% do total"* — nenhum país
> estrangeiro individual é material; a concentração é no Brasil.

### 3.7 Entidades e países internacionais (FRE §4.3 e Notas)
- **Bemobi International AS (Noruega)** — *"a empresa do Grupo Bemobi com maior presença internacional"*.
- **Grupo Tiaxa** — América Latina (México, Colômbia, Chile).
- **Zonamovil Inc.** — parte relacionada com empréstimo de **R$37.390** a receber (SOFR + 1,75% a.a.).
- **Apps Club de Argentina SRL** — R$120 a receber. **Bemobi Ukraine LLC** — receita **excluída** das métricas
  ajustadas (contraparte relacionada).
- Geografias nos releases: México, Nigéria, Egito, Paquistão, Bangladesh, Marrocos, Ucrânia, Chile, Colômbia.

---

## 4. CUSTOS — CPV E SG&A LINHA A LINHA

> ⚠ **Base:** o CPV e o SG&A desta seção são **CONTÁBEIS** (visão CVM, consolidado). Eles **incluem** o *gross-up*
> da revenda de recarga da M4U. A empresa comunica versões "ajustadas" muito menores (ver §4.1.2 e §7).

### 4.1 CPV — Custo dos Serviços Prestados

#### 4.1.1 Composição do CPV consolidado (DFP Nota 24)
| Componente | 2025 | **% do CPV** | 2024 | **Var. YoY** |
|---|---|---|---|---|
| **Custo de mercadorias revendidas** ⁽ⁱ⁾ | **967.639** | **76,8%** | 890.567 | +8,7% |
| Comissões, direitos autorais e aquisição de mídia | 127.141 | 10,1% | 123.307 | +3,1% |
| Depreciação e amortização | 52.224 | 4,1% | 48.081 | +8,6% |
| **Serviços de terceiros** ⁽ⁱⁱ⁾ | 45.082 | 3,6% | 28.902 | **+56,0%** |
| Custos com pessoal ⁽ⁱⁱⁱ⁾ | 44.571 | 3,5% | 41.896 | +6,4% |
| Perdas com recargas concedidas ⁽ⁱᵛ⁾ | 16.841 | 1,3% | 17.772 | −5,2% |
| Outros custos | 6.124 | 0,5% | 2.932 | +108,9% |
| **TOTAL** | **1.259.622** | **100,0%** | 1.153.457 | **+9,2%** |

✅ **Check:** soma = 1.259.622 = linha 3.02 da DRE consolidada.

**O que cada linha é (notas da empresa):** ⁽ⁱ⁾ **Custo de mercadorias revendidas** = créditos de recarga
pré-paga revendidos pela **Multidisplay** (subsidiária da M4U) — é o outro lado da revenda na receita, a origem
da harmonização. ⁽ⁱⁱ⁾ **Serviços de terceiros** = *"substancialmente, as comissões sobre transações via cartão
de crédito"* na Multidisplay, M4P e Bemobi Paytech — **é o MDR/adquirência**; cresceu **+56%** em 2025 (o custo
que escala com Pagamentos). ⁽ⁱⁱⁱ⁾ **Pessoal:** câmbio nas controladas + não opção pela CPRB na M4P. ⁽ⁱᵛ⁾ **Perdas
com recargas** = inadimplência do nanocrédito no Grupo Tiaxa.

> **🔑 A leitura que importa:** **77% do CPV contábil é a revenda de recarga** (repasse). Excluindo-a, o CPV
> "real" do negócio de tecnologia é **R$291.983** (1.259.622 − 967.639) sobre receita harmonizada de R$728.770 →
> **margem bruta "econômica" de ~60%** *(cálculo do analista — a empresa não publica esta terceira visão; fica
> entre a bruta contábil de 25,7% e a "ajustada" de 72,8%)*.

#### 4.1.2 Reconciliação: CPV contábil × CPV "ajustado" da empresa
CPV contábil 1.259.622 − revenda (967.639) − D&A (52.224) − pessoal (44.571) = **195.188** ✅ (= linha
"Comissões, direitos autorais e aquisição de mídia" da planilha `DRE | IS`). É por isso que a "margem bruta
ajustada" dá 72,8%.

### 4.2 SG&A — Despesas Gerais e Administrativas (DFP Nota 25)
| Componente | 2025 | **% do SG&A** | 2024 | **Var. YoY** |
|---|---|---|---|---|
| **Despesas com pessoal** ⁽ⁱ⁾ | **148.229** | **50,5%** | 114.373 | **+29,6%** |
| **Serviços de terceiros** ⁽ⁱⁱ⁾ | **94.653** | **32,3%** | 76.322 | +24,0% |
| Outras despesas ⁽ⁱⁱⁱ⁾ | 24.001 | 8,2% | 9.108 | **+163,5%** |
| Depreciação e amortização | 17.179 | 5,9% | 18.544 | −7,4% |
| Despesas com viagens | 6.338 | 2,2% | 5.297 | +19,7% |
| Aluguéis ⁽ⁱᵛ⁾ | 2.909 | 1,0% | 2.932 | −0,8% |
| **TOTAL** | **293.309** | **100,0%** | 226.576 | **+29,5%** |

✅ **Check:** soma = 293.309 = linha 3.04.02 da DRE consolidada.

**Notas:** ⁽ⁱ⁾ **Pessoal:** relacionado ao **ILP** (novas outorgas 2025 — ver §14.3) + câmbio + não opção pela
CPRB. ⁽ⁱⁱ⁾ **Serviços de terceiros** = *"substancialmente, despesas com **data center virtual (hosting)** do
Grupo Tiaxa, Multidisplay e M4P"* — **é a conta de nuvem/infraestrutura**, 32% do SG&A. ⁽ⁱⁱⁱ⁾ **Outras despesas:**
*"parte relevante refere-se a **provisões para perdas sobre contas a receber (PDD)"* — **+163,5%**, o maior salto
percentual do SG&A. ⁽ⁱᵛ⁾ **Aluguéis** aqui são só contratos < 12 meses (o resto está em IFRS-16).

> **🔑 Duas leituras:** (1) **metade do SG&A é gente (50,5%)** e um terço é **nuvem (32,3%)** → 83% juntos:
> estrutura típica de software. (2) **A PDD explodiu (+163,5%)**, atribuída à "dilatação dos prazos de faturas em
> aberto, predominantemente nas operações internacionais" (release 2T25 p10) — **sinal de qualidade de recebível
> a monitorar.**

### 4.3 CPV e SG&A como % da receita (a série da alavancagem operacional)
| | 2021 | 2022 | 2023 | 2024 | 2025 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|
| SG&A / receita | 32,3% | 39,7% | 40,6% | 38,6% | 39,2% | 34,6% | **33,2%** |
| CPV / receita | 30,8% | 28,0% | 26,8% | 28,5% | 27,2% | 31,8% | **31,9%** |

> **A alavancagem operacional, provada — mas cuidado com a janela.** O SG&A caiu do **pico de 40,6% (2023) para
> 33,2% (2T26)** — 7,5 p.p. de diluição. ⚠ Contra 2021 (32,3%) **não houve diluição** — houve um **ciclo**: o
> SG&A subiu para integrar M4U/Tiaxa/7aZ/Agenda Edu e só depois voltou. Janelas honestas: **do pico de 2023
> (−7,5 p.p.)** ou **desde 2022 (39,7% → 33,2% = −6,5 p.p.)**. **Contra-argumento:** o CPV subiu de 28,0% (2022)
> para 31,9% (2T26) — a alavancagem só funciona **enquanto o SG&A cair mais rápido que o CPV subir**, e o SG&A já
> voltou ao nível de 2021, com menos espaço óbvio para diluir.

---

## 5. MARGENS E RENTABILIDADE

### 5.1 Série anual (%)
| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | **2025** |
|---|---|---|---|---|---|---|---|
| Margem bruta (ajustada) | 67,4 | 66,7 | 69,2 | 72,1 | 73,2 | 71,5 | **72,8** |
| Margem EBITDA ajustada | 38,1 | 38,7 | 36,9 | 32,3 | 32,6 | 33,0 | **33,6** |
| Margem líquida | 14,6 | 16,5 | 23,8 | 17,5 | 24,1 | 21,3 | **23,3** |
| "Conversão de caixa" divulgada | 62,8 | 82,3 | 78,2 | 73,7 | 72,3 | 73,9 | **76,9** |

### 5.2 Série trimestral (%) — a compressão de 2026
| | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|
| **Margem bruta** | 72,5 | 73,2 | **73,8** | 71,9 | **68,2** | **68,1** |
| Margem EBITDA aj. | 33,9 | **34,2** | 33,4 | 33,1 | 33,6 | **34,9** |
| Margem líquida aj. | 18,5 | 19,8 | 22,7 | 31,2 | 16,8 | **19,9** |
| Margem líquida contábil | 18,7 | 19,0 | 21,9 | 25,7 | 15,4 | **14,6** |
| Conversão divulgada | 76,6 | 75,3 | 75,7 | 79,7 | **82,2** | **81,5** |

> 🚨 **Margem bruta caiu 473 bps** de 72,8% (2025) para 68,1% (2T26) — efeito **Paytime** (menor rentabilidade) +
> mix Pagamentos (carrega MDR/Pix). **Ex-Paytime no 2T26: 71,7%.** Mas a **margem EBITDA SUBIU** (33,6% → 34,9%
> reportada / **36,8% ex-Paytime**, +270 bps orgânico) porque o SG&A cresce menos que a receita. **É a definição de
> alavancagem operacional — e o argumento central da tese.** ⚠ Note que a **margem EBITDA de 2021 (36,9%) era
> MAIOR que a de 2025 (33,6%)** — a M4U trouxe escala mas diluiu margem; a recuperação para 34,9% ainda não voltou
> ao patamar pré-aquisição.

### 5.3 Margens contábeis (≠ ajustadas) — DFP/ITR
| | 2023 | 2024 | **2025** | 2T25 | **2T26** |
|---|---|---|---|---|---|
| Receita líquida contábil | 1.307.844 | 1.498.065 | **1.696.407** | 408.524 | **497.297** |
| Resultado bruto | 310.435 | 344.608 | **436.785** | 103.688 | **133.573** |
| **Margem bruta contábil** | 23,7% | 23,0% | **25,7%** | 25,4% | **26,9%** |
| EBIT | 94.832 | 120.024 | **143.651** | 36.072 | **53.014** |
| **EBITDA contábil** | — | — | **213.054** | — | — |
| Resultado financeiro | +37.071 | +44.266 | **+54.803** | +15.971 | **−2.315** |
| Alíquota efetiva de IR | 34,1% | 26,9% | **18,7%** | 33,4% | **24,5%** |

> 🚨 **Em 2025, 28% do lucro antes de impostos veio do resultado financeiro** (R$54,8 mm de R$198,5 mm) — não da
> operação. Com o caixa caindo, essa muleta desaparece: no 2T26 o financeiro já é **negativo em R$2,3 mm**
> (detalhe em §8).

---

## 6. KPIs OPERACIONAIS

### 6.1 TPV e take rate (a métrica mais sensível do modelo)
| | 2022 | 2023 | 2024 | 2025 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|
| **TPV (R$ bi)** | 6,0 | 6,3 | 8,2 | **10,9** | 3,5 | **3,9** |
| **Take rate** | 3,0% | 3,0% | 2,6% | 2,6% | 2,8% | **2,4%** |

**Take rate trimestral completo (divulgado, aba `KPIs` L12):**
| Ano | 1T | 2T | 3T | 4T | Ano |
|---|---|---|---|---|---|
| 2022 | 2,9% | 2,9% | 3,0% | 3,1% | 3,0% |
| 2023 | **3,2%** | **3,2%** | 3,0% | 2,7% | 3,0% |
| 2024 | 2,7% | 2,6% | 2,5% | 2,5% | 2,6% |
| 2025 | 2,6% | 2,5% | 2,5% | 2,8% | 2,6% |
| 2026 | 2,8% | **2,4%** | — | — | — |

> 🚨 **Queda de 25% do pico** (3,2% em 1T/2T23) para **2,4%** (2T26). Queda sequencial de −40 bps (−14%) só no
> 2T26 — a gestão atribui ao menor take rate da Paytime e ao mix Pix da Hapvida; descreve como *"healthy"* e *"a
> little bit flat year-on-year"* (verdade no YoY 2,5%→2,4%; falso no sequencial). **TPV run-rate anualizado 2T26:
> ~R$15,6 bi** (2,6x vs. R$6,0 bi em FY22). ⚠ O TPV divulgado cobre **apenas Pagamentos Digitais** — por isso o
> take rate de 2,4% não bate se você dividir a receita total de Pagamentos pelo TPV.

### 6.2 Volumes do legado (queda estrutural)
| | 1T24 | 2T24 | 3T24 | 4T24 | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|---|---|---|
| **Transações (mm)** | 78,1 | 67,9 | 60,5 | 59,0 | 57,8 | 58,2 | 58,8 | 58,5 | 54,0 | **50,9** |
| Assinaturas (mm) | 24,7 | 25,5 | 26,2 | 26,2 | 25,9 | 26,7 | 27,0 | 26,4 | 26,4 | **26,8** |
| ARPU (R$) | 1,70 | 1,80 | 1,82 | 2,06 | 2,03 | 1,93 | 1,96 | 1,90 | 1,82 | **1,81** |
| Receita/transação (R$) | 0,223 | 0,248 | 0,309 | 0,322 | 0,288 | 0,368 | 0,356 | 0,345 | 0,365 | **0,340** |

> **Transações anuais: 319,7 mm (2023) → 265,6 (2024) → 233,3 (2025) → ~210 anualizado (2026) = −34% desde
> 2023.** A Bemobi está **trocando volume barato por volume caro** (receita/transação sobe de R$0,217 para
> R$0,340), mas o crescimento não vem de mais transações — vem de transações maiores. **A tese depende do TPV, não
> do número de transações.**

### 6.3 Base de clientes (FRE §1.5, FY2025)
| Item | Dado |
|---|---|
| Parceiros únicos | **1.595** em **63 países** |
| Grandes empresas | **162** — 121 operadoras móveis · 26 bancos digitais/wallets/e-commerces · 8 utilities · 4 escolas · 3 ISPs |
| PMEs | **1.433** — 1.203 escolas privadas · 210 ISPs · 20 fintechs |
| Penetração setorial | **12 das 15** maiores recorrentes (FRE, FY25) · **16 das 20** (deck, 2T26) |
| Por vertical (2T26) | **7/10** telcos · **8/10** utilities · **2/5** educação básica · **2/7** superior · **2/5** saúde/seguros |
| ⭐ **Wallet penetration** | **3,8%** do TPV dos clientes atuais · **1,9%** do TPV total dos setores |
| Bemobi Pay white-label | **659 empresas** (2025) |
| Empregados (31/12/2025) | **956** no total, **808** efetivos (846 em 2024; 869 em 2023) — FRE 2026 §10.1, p. 245 |
| Apps Club | 1.800+ títulos via 200+ parceiros |

### 6.4 Novas contas de 2026 (TPV anual do cliente)
| Cliente | Vertical | TPV anual | Escala |
|---|---|---|---|
| **Aegea** | Saneamento | **+R$16 bi** | 5 mm conexões de água |
| **Qualicorp** | Saúde | **~R$10 bi** | 800k+ beneficiários |
| **Vitru** (Uniasselvi/UniCesumar) | Educação | **+R$2,3 bi** | 900k+ alunos |
| **APSA** | Condomínios (nova vertical) | **+R$1,2 bi** | 100k+ unidades |
| **FMU** | Educação | +R$290 mm | 50k+ alunos |
| Hapvida | Saúde | — | entrou no 2T26 (mix Pix) |
| *Segmento condomínios (TAM)* | — | **+R$190 bi** | 13 mm unidades |

---

## 7. QUALIDADE DO RESULTADO (QoE) E AS PONTES

### 7.1 ⭐ Ponte EBITDA contábil → ajustado (2025)
```
EBIT (DRE 3.05)                                R$ 143.651
(+) Depreciação e amortização                      66.495
(+) Depreciação de direito de uso                   2.908
= EBITDA CONTÁBIL                              R$ 213.054   <- BASE DO VALUATION
(+) Ajustes não recorrentes                        31.946   = 15,0% do EBITDA contábil
= EBITDA AJUSTADO divulgado                    R$ 245.000
```
**Ponte oficial do FRE (p.77), 3 anos:** Lucro líquido antes de minoritários 161,3 / 120,2 / 86,9 (2025/24/23)
(+) IR/CS 37,2 / 44,1 / 45,0 (+) D&A 69,4 / 66,6 / 59,0 (+/−) **Ajustes não recorrentes 32,0 / 13,8 / 22,5** =
**EBITDA Aj. 245,0 / 200,4 / 176,5**.

### 7.2 Add-backs — composição e série
| Add-back | 2T25 | 4T25 | 2T26 | Veredito |
|---|---|---|---|---|
| **ILP** (remuneração em ações) | 6.300 | 6.000 | **7.200** | custo econômico real (tipo stock-comp) |
| **M&A / custos de aquisição** | — | **7.900** | — | ⚠ **recorrente**: 8 aquisições em 5 anos |
| Reestruturação | incluso | incluso | incluso | checar frequência |
| Swap de ações | +5.500 | +1.100 | **−5.200** | não operacional, volátil |

**Série dos "ajustes não recorrentes" (FRE §2.5, pré-imposto):** 2023 **22.500** · 2024 **13.800** · 2025
**32.000** (**+132%**). **Pós-imposto (planilha `DRE | IS`):** 2021 2.727 · 2022 11.739 · 2023 10.314 · 2024
9.165 · **2025 21.128** · 1T26 4.675 · 2T26 4.720. ✅ Check: 32.000 × (1−34%) = 21.120 ≈ 21.128.

> **⚠ Achado de QoE:** os ajustes **saltaram 132%** em 2025, puxados por Paytime/Celer. Como **13–15% do EBITDA
> ajustado** vem de itens chamados de "não recorrentes" que **recorrem todo ano** num *serial acquirer*, o EBITDA
> normalizado defensável fica em **R$213 mm**, não R$245 mm. *Sem tendência estável — o que por si só desqualifica
> o rótulo "não recorrente".*

### 7.3 ⭐ A ponte da harmonização M4U (2025)
```
Prestação de serviços                          R$   710.244
Revenda de mercadorias (recarga, Multidisplay)   1.119.050
= Receita bruta                                  1.829.294
(−) Tributos (ISS/PIS/COFINS/CPRB/ICMS)           (132.887)
= RECEITA LÍQUIDA CONTÁBIL                     R$ 1.696.407
(−) Revenda bruta                               (1.119.050)
(+) Margem da revenda (1.119.050 − 967.639)         151.411   margem de apenas 13,5%
= RECEITA LÍQUIDA HARMONIZADA                  R$   728.768  ✓
```
> **66% da receita bruta contábil vira 21% da harmonizada.** A revenda física é negócio de **13,5% de margem** →
> modelar **em separado**. **Nunca usar EV/Receita sobre a base contábil.**

### 7.4 As quatro (cinco) cifras de lucro de 2025 — não confundir
| Cifra | Valor | O que é |
|---|---|---|
| R$182.389 | ajustado (definição antiga, com swap) | planilha 4T25 |
| **R$170.139** | **ajustado (definição nova)** | planilha 2T26 — **usar esta** |
| R$163.500 | ajustado ex-swap | release 4T25 |
| **R$161.262** | contábil **antes de minoritários** | ← âncora do deck |
| **R$156.660** | contábil **atribuível aos controladores** — ⚠ valor da **DFP auditada** (3.11.01); a planilha da empresa traz R$156.665,3 (§22.1d) | ⭐ **usar para P/E e equity value** |

### 7.5 🚨 Minoritários (Paytime é 50,1%)
| | 2023 | 2024 | **2025** | 2T25 | **2T26** |
|---|---|---|---|---|---|
| Lucro consolidado | 86.889 | 120.163 | **161.262** | 34.667 | **38.286** |
| Atribuível a controladores | 86.600 | 119.467 | **156.660** | 33.233 | **33.235** |
| **Atribuível a não controladores** | 289 | 696 | **4.602** | 1.434 | **5.051** |
| **% do lucro consolidado** | 0,3% | 0,6% | **2,9%** | 4,1% | **13,2%** |

> ⚠ **Modelo que consolide a Paytime a 100% superestima o equity value.** A linha de minoritários é o item que
> mais cresce na DRE (13,2% do lucro consolidado só no 2T26).

### 7.6 ⭐ Reconciliação completa: lucro contábil ↔ ajustado ↔ EBITDA (2025)
```
LUCRO LÍQUIDO CONTÁBIL (controladores)               156.665
(+) Ajustes DRE não-recorrentes (pós-imposto)         21.128   ← ILP + M&A/reestrut.
(+) Amortização de intangíveis de M&A (pós-imposto)   11.256   ← mais-valia das aquisições
(−) Resultado do swap (pós-imposto)                  (18.910)  ← marcação a mercado BMOB3
= LUCRO LÍQUIDO AJUSTADO                             170.139
(+) Resultado atribuído a não-controladores            4.602
(+) Imposto de renda e contribuição social            50.192
(−) Resultado financeiro líquido                     (32.214)
(−) Equivalência patrimonial                             (98)
(+) Depreciações e amortizações                       52.346
= EBITDA AJUSTADO                                    244.968
```
✅ Check 1: 156.665 + 21.128 + 11.256 − 18.910 = 170.139. ✅ Check 2: 170.139 + 4.602 + 50.192 − 32.214 − 98 +
52.346 = 244.967 ≈ 244.968. ⚠ **Note a diferença de D&A:** aqui aparece **52.346** (base ajustada), mas a DFP
mostra **69.403** total (66.495 + 2.908) — a diferença de **R$17.057** é a amortização de intangíveis de M&A, que
a empresa retira da base ajustada. **É mais um lugar onde o "ajustado" some com um custo real de aquisições.**

### 7.7 DRE ajustada completa (planilha `DRE | IS`) — anual 2021–2025 e trimestral 1T25–2T26 (R$ mil)
| Linha | 2021 | 2022 | 2023 | 2024 | **2025** | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Receita líquida ajustada | 328.184 | 556.328 | 541.202 | 607.498 | **728.768** | 167.002 | 175.084 | 187.497 | 199.185 | 221.989 | **227.340** |
| (−) CPV ajustado | −100.991 | −155.559 | −144.860 | −172.913 | **−197.998** | −45.928 | −46.980 | −49.144 | −55.946 | −70.510 | **−72.514** |
| **= Lucro bruto ajustado** | 227.193 | 400.769 | 396.342 | 434.585 | **530.770** | 121.074 | 128.104 | 138.353 | 143.239 | 151.479 | **154.826** |
| (−) Despesas operacionais (SG&A) | −106.031 | −220.761 | −219.806 | −234.205 | **−285.802** | −64.514 | −68.241 | −75.675 | −77.373 | −76.820 | **−75.377** |
| **= EBITDA ajustado** | 121.162 | 180.008 | 176.536 | 200.394 | **244.968** | 56.560 | 59.863 | 62.678 | 65.866 | 74.659 | **79.449** |
| (−) D&A | −32.632 | −63.586 | −59.102 | −66.625 | −52.346 | −13.005 | −13.207 | −13.154 | −12.981 | −13.792 | −13.856 |
| Equivalência patrimonial | — | — | — | — | 98 | 24 | 28 | 21 | 25 | −40 | −71 |
| **= EBIT ajustado** | 88.530 | 116.421 | 117.435 | 133.769 | **192.719** | 43.579 | 46.684 | 49.546 | 52.910 | 60.827 | **65.522** |
| Resultado financeiro | 23.787 | 37.595 | 37.142 | 44.283 | **32.214** | 2.450 | 9.283 | 10.655 | 9.825 | 1.776 | **2.925** |
| **= Lucro operacional aj.** | 112.317 | 154.017 | 154.576 | 178.052 | **224.933** | 46.029 | 55.967 | 60.201 | 62.735 | 62.603 | **68.447** |
| (−) IR/CSLL ajustado | −34.239 | −56.710 | −52.723 | −48.752 | **−50.192** | −15.086 | −19.827 | −16.120 | 841 | −21.244 | **−18.220** |
| (−) Não-controladores | — | — | 53 | −696 | **−4.602** | −105 | −1.434 | −1.590 | −1.473 | −4.017 | **−5.051** |
| **= Lucro líquido ajustado** | 78.078 | 97.306 | 101.853 | 129.300 | **170.139** | 30.838 | 34.707 | 42.491 | 62.103 | 37.342 | **45.176** |
| Ajustes DRE (não recorrentes) | −2.727 | −11.739 | −10.314 | −9.165 | −21.128 | −3.558 | −4.163 | −4.208 | −9.198 | −4.675 | −4.720 |
| Amortização de intangíveis de M&A | — | — | — | — | −11.256 | −2.903 | −2.841 | −2.765 | −2.747 | −3.608 | −3.774 |
| Resultado do swap | — | — | — | — | 18.910 | 6.795 | 5.531 | 5.496 | 1.088 | 5.153 | −3.458 |
| **= Lucro líquido contábil** | 75.351 | 85.567 | 91.539 | 120.149 | **156.665** | 31.172 | 33.233 | 41.014 | 51.246 | 34.212 | **33.224** |

> ⚠ **Atenção de base:** a coluna de **2023** desta aba (`DRE | IS`) está em base antiga e diverge da aba `KPIs`
> em 15% no lucro ajustado (ver §22.1). **Para série histórica de lucro, use a aba `KPIs`** — é a única
> internamente consistente de 2019 a 2T26. Três leituras não publicadas: (1) IR/CS ajustado quase estável em 2025
> apesar de lucro +32% (efeito JCP + Lei do Bem, alíquota 18,7%); (2) a linha de não-controladores explodiu de +53
> (2023) para −4.602 (2025) e −5.051 só no 2T26; (3) o EBITDA de 2021 tinha margem maior que o de 2025.

---

## 8. RESULTADO FINANCEIRO (DFP Nota 26)

| | 2025 | % do bloco | 2024 | Var. |
|---|---|---|---|---|
| **RECEITAS FINANCEIRAS** | **80.719** | **100%** | 58.852 | +37,2% |
| (+) Rendimentos de aplicações financeiras | 50.279 | 62,3% | 46.600 | +7,9% |
| (+) **Ganho com contratos swap** ⁽ⁱ⁾ | **22.593** | **28,0%** | 0 | n.a. |
| (+) Outras receitas | 7.847 | 9,7% | 5.950 | +31,9% |
| (+) Variações cambiais | 0 | 0,0% | 6.302 | −100% |
| **DESPESAS FINANCEIRAS** | **(25.916)** | **100%** | (14.586) | +77,7% |
| (−) **Variações cambiais** | **(14.027)** | **54,1%** | 0 | n.a. |
| (−) Outras despesas | (7.392) | 28,5% | (6.593) | +12,1% |
| (−) Tributos sobre transações financeiras (IOF) | (3.229) | 12,5% | (2.798) | +15,4% |
| (−) Juros | (1.268) | 4,9% | (904) | +40,3% |
| **RESULTADO FINANCEIRO LÍQUIDO** | **54.803** | | 44.266 | **+23,8%** |

✅ Check: 80.719 − 25.916 = 54.803 = linha 3.06 da DRE.

> **🔑 Três leituras:** (1) **28% da receita financeira de 2025 veio do *swap* de ações** (R$22,6 mm) — não é
> caixa operacional nem juro; é **marcação a mercado** de um derivativo ligado ao preço da própria BMOB3. (2)
> **Juros pagos são irrisórios: R$1.268** — coerente com dívida de R$19,3 mm: **a empresa praticamente não paga
> juros** (base da tese de capacidade de alavancagem ociosa). (3) **O financeiro foi 27,6% do LAIR de 2025** — com
> o caixa caindo e o swap reduzido pela recompra, **essa muleta desaparece**: no 2T26 já é **negativo em
> R$2.315**.

---

## 9. FLUXO DE CAIXA — DIVULGADO × REAL, E TRIMESTRAL DESCUMULADO

### 9.1 🚨 A diferença central (2025)
| | Valor | Definição |
|---|---|---|
| "Geração de Caixa Ajustada" **divulgada** | **R$188.365** | = EBITDA aj. − Capex (nota B61 da planilha) |
| **OCF contábil (DFC auditada)** | **R$117.609** | inclui capital de giro e impostos |
| (−) Capex | (56.611) | |
| **= FCF REAL** | **R$60.998** | |
| **Gap** | **R$127.367** | capital de giro (−87.616) + impostos (−61.031) |
| Conversão **divulgada** | **76,9%** | (EBITDA−capex)/EBITDA |
| ⭐ **Conversão REAL** | **24,9%** | FCF real / EBITDA aj. |

### 9.2 DFC consolidada (R$ mil)
| | 2024 | **2025** | 6M25 | **6M26** |
|---|---|---|---|---|
| Caixa gerado nas operações | 234.917 | **266.887** | 120.823 | **153.472** |
| Variações em ativos/passivos | (22.708) | **(87.616)** | (43.214) | **(74.046)** |
| — a receber de operadoras | (101.749) | **(382.152)** | (97.056) | **(163.216)** |
| — a repassar a operadoras | +72.016 | **+285.561** | +65.756 | **+123.151** |
| IR/CS pagos | (44.306) | (61.031) | (19.568) | (35.715) |
| **OCF** | **167.143** | **117.609** | 57.667 | **43.193** |
| Capex | (52.305) | (56.611) | (28.037) | (27.947) |
| **FCF real** | **114.838** | **60.998** | 29.630 | **15.246** |
| Dividendos pagos | (40.425) | **(265.424)** | (109.256) | (14.132) |
| Recompra de ações | (16.978) | (22.578) | (22.579) | **(44.259)** |
| Aquisição de controladas | (8) | **(27.725)** | — | — |
| Captação BNDES | 0 | +19.002 | +19.002 | +21.415 |
| **Variação de caixa** | +115.637 | **(137.454)** | — | — |

### 9.3 🚨 O confronto de 2025
```
FCF real                          R$    60.998
Devolvido ao acionista           (R$   288.002)   dividendos 265.424 + recompra 22.578
= DÉFICIT                         R$  (227.004)
Financiado por:  resgate de aplicações  87.965 · queda de caixa 137.454 · BNDES 19.002
Patrimônio líquido: R$1.170.039 -> R$973.357   (-16,8%)
```

### 9.4 Fluxo de caixa **isolado por trimestre** (descumulado)
> ⚠ **A pegadinha da DFC:** as colunas trimestrais são **acumuladas no ano (YTD)**, não isoladas. O "2T25" traz
> **1T+2T**; o "4T25" **é o ano**. Tudo abaixo foi **descumulado** (`trimestre = YTD_n − YTD_n−1`) e a soma dos
> quatro reconciliada contra o ano. *Quem ler a aba direto superestima cada trimestre.*

| R$ mil | 2021 | 2022 | 2023 | 2024 | 2025 | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Caixa das atividades operacionais | 28.206 | 218.443 | 139.055 | 212.209 | 179.271 | 37.421 | 40.188 | 44.861 | 56.801 | 6.516 | 72.910 |
| (−) Juros líquidos pagos | −934 | −4.124 | −1.642 | −760 | −631 | −164 | −210 | −253 | −4 | −238 | −280 |
| (−) IR/CSLL pagos | −3.961 | −13.407 | −39.708 | −44.306 | −61.031 | −7.823 | −11.745 | −18.858 | −22.605 | −17.619 | −18.096 |
| **= FCO líquido** | 23.311 | 200.912 | 97.705 | 167.143 | 117.609 | 29.434 | 28.233 | 25.750 | 34.192 | **−11.341** | 54.534 |
| (−) Capex | −26.380 | −47.354 | −48.694 | −52.305 | −56.611 | −13.237 | −14.800 | −15.219 | −13.355 | −13.277 | −14.670 |
| **= FCF (FCO − capex)** | −3.069 | 153.558 | 49.011 | 114.838 | 60.998 | 16.197 | 13.433 | 10.531 | 20.837 | **−24.618** | **39.864** |

> **O que a série isolada mostra e o acumulado esconde:** (1) **o 1T26 teve FCF NEGATIVO de R$24.618** — no
> acumulado do semestre aparece positivo (R$15.246) e a leitura fica benigna; isolado, queimou caixa (foi o
> trimestre da entrada da Paytime e do salto do *float*). (2) **O FCF de 2025 (R$60.998) é 4,9% da receita**,
> contra R$288,0 mm devolvidos — *a conta não fecha pelo fluxo; fecha pelo balanço*. (3) **O capex é estável e
> pequeno** (~R$14 mm/tri, ~90% intangível de software) — **não é o capex que consome o caixa, é o capital de
> giro**. Essa distinção é a tese inteira: capex é custo de operar; capital de giro é **investimento financiável
> com dívida**.

---

## 10. BALANÇO E ESTRUTURA DE CAPITAL

### 10.1 Séries-chave do balanço (R$ mil)
| | 2024 | 3T25 | **2025** | 1T26 | **2T26** |
|---|---|---|---|---|---|
| Caixa e equivalentes | 378.610 | 300.522 | **241.156** | 229.828 | **297.100** |
| Aplicações financeiras | 209.965 | 174.661 | **122.000** | 119.388 | **30.865** |
| **Caixa total** | **588.575** | 475.183 | **363.156** | 349.216 | **327.965** |
| Contas a receber (clientes) | 191.402 | 179.710 | 203.353 | 231.331 | **241.062** |
| **A receber de operadoras** | 208.542 | 453.084 | **604.777** | 744.554 | **767.993** |
| **A repassar a operadoras** | (145.653) | (305.075) | **(444.723)** | (558.962) | **(567.874)** |
| ⭐ **Float líquido** | **62.889** | 148.009 | **160.054** | 185.592 | **200.119** |
| Intangível | 477.396 | 456.322 | **510.839** | 501.447 | **497.719** |
| Imobilizado | 16.393 | — | 21.434 | — | **18.772** |
| Empréstimos (BNDES) | 0 | 19.170 | **19.286** | 40.893 | **41.200** |
| **Contraprestações (earn-out)** | 10.590 | 17.388 | **164.501** | 169.930 | **172.785** |
| **Patrimônio líquido** | 1.170.039 | 1.142.604 | **973.357** | 996.982 | **968.594** |
| Ações em tesouraria | (4.233) | — | (18.502) | — | **(53.425)** |
| Participação não controladores | 3.542 | — | 18.785 | — | **27.739** |
| **Ativo total** | 1.627.212 | 1.728.851 | **1.865.280** | 2.026.429 | **2.018.599** |

### 10.2 Estrutura de capital, trimestre a trimestre (R$ mil)
| | 2021 | 2022 | 2023 | 2024 | 2025 | 2T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|---|---|
| Caixa + aplicações | 513.733 | 579.108 | 507.744 | 588.575 | 363.156 | 492.436 | 363.156 | 349.216 | **327.965** |
| (−) Empréstimos | 0 | 0 | 0 | 0 | −19.286 | −19.002 | −19.286 | −40.893 | **−41.200** |
| **= Caixa líquido clássico** | 513.733 | 579.108 | 507.744 | 588.575 | 343.870 | 473.434 | 343.870 | 308.323 | **286.765** |
| (−) Contraprestações (earn-outs) | −82.886 | −26.726 | −29.478 | −10.590 | −164.502 | −16.744 | −164.502 | −169.930 | **−172.785** |
| **= Caixa líquido ajustado** | 430.847 | 552.382 | 478.266 | 577.985 | 179.368 | 456.690 | 179.368 | 138.393 | **113.980** |
| Patrimônio líquido | 1.029.723 | 1.058.526 | 1.086.342 | 1.170.039 | 973.357 | 1.132.244 | 973.357 | 996.982 | **968.594** |
> ✏ **Correção 23/11/2026:** a coluna 2025 omitia o BNDES de R$19.286 mil (DFP 2025; `fontes_bemobi/ITR_e_DFP/_RESUMO` l. 225) e não batia com a coluna 4T25 (mesma data). Corrigida para clássico 343.870 e ajustado 179.368.

### 10.3 ⭐ Dívida líquida — duas leituras (2T26)
```
Caixa + aplicações                      R$  327.965
(−) Empréstimos (944 + 40.256)         (R$   41.200)
= CAIXA LÍQUIDO "clássico"              R$  286.765
(−) Contraprestações (46.388 + 126.397)(R$  172.785)   earn-out, debt-like
= CAIXA LÍQUIDO ajustado                R$  113.980
```
| Indicador | Valor |
|---|---|
| **Dívida bruta / EBITDA aj.** | **0,17x** |
| Dívida bruta / EBITDA normalizado | 0,19x |
| Estrutura de capital | **praticamente 100% equity** |
| Única dívida | **BNDES Mais Inovação** — R$66 mm contratados, **TR + 2,20% a.a.**, 10 anos, 3 de carência |

> **O patrimônio líquido é o termômetro da tese.** Caiu de **R$1.170.039 (2024) para R$973.357 (2025)** — queda
> de R$196.682 num ano em que a empresa deu lucro de R$156,7 mm. A conta só fecha de um jeito: **a distribuição de
> R$288,0 mm veio do balanço**, não do resultado. **Para o LBO:** o caixa líquido ajustado de **R$113.980** é o
> ponto de partida do *sources & uses* — e **encolheu** ao longo de 2025–26 não por endividamento, mas por
> distribuição e earn-outs. *Um comprador entra numa empresa com menos folga de caixa do que o balanço de 2024
> sugeria (quase meio bilhão a menos).*

### 10.4 A dívida BNDES linha a linha (DFP Nota 19)
| Item | Detalhe |
|---|---|
| Credor / programa | **BNDES** — *BNDES Mais Inovação* · contrato **16/04/2025** |
| **Crédito total contratado** | **R$65.716** (liberação parcelada) |
| **Liberado até 31/12/2025** | **R$19.700 bruto** (R$19.002 líquido), em 27/06/2025 |
| **Taxa** | **TR + 2,20% a.a.** · juros trimestrais desde 15/08/2025 |
| Amortização do principal | **84 parcelas mensais a partir de 15/06/2028** · vencimento **15/05/2035** · carência ~3 anos |

**Movimentação:** saldo 31/12/2024 = 0 (+) 19.002 (+) juros 453 (−) pagamentos 169 = **19.286** (31/12/2025) →
**41.200** (30/06/2026). ✅ Check confere. **A Bemobi não tinha dívida alguma até abril/2025.** A 1ª captação é
**subsidiada** (TR + 2,20% vs. CDI ~15%), para inovação/P&D. **Ainda há R$46,0 mm do contrato não sacados**
(65.716 − 19.700) → **base da alavanca II da tese.**

### 10.5 Earn-outs / contraprestações a pagar (DFP Nota 20) — *debt-like*
**Movimentação:** 29.478 (2023) − 7.166 pagamentos + 102 valor justo − 12.022 baixas = **10.590** (2024) (+)
**127.377 adições Paytime** (+) **26.534 valor justo** = **164.501** (2025) → **172.785** (2T26). ✅ Check confere.

**Composição por aquisição (31/12/2025) — não é só a Paytime:**
| Aquisição | Total | % |
|---|---|---|
| **Paytime** | **127.376** | **77,4%** |
| **Wave Tech** | 19.609 | 11,9% |
| **7AZ** | 17.516 | 10,6% |
| **TOTAL** | **164.501** | 100% |

**Detalhes contratuais:** **7AZ** — 51% adquiridos em 30/06/2023; opção sobre os 49% em **2027**; valor presente
subiu de R$6.122 (2024) para R$17.516 (2025), lançado **contra o PL** (não contra resultado); retenção de R$500
até abr/2029 corrigida pela **Selic**. **Paytime** — escrow de R$9.125 até 31/12/2031 corrigido pelo **CDI**;
opções sobre os 49,9% em **2029 e 2031** (performance 2026–2030). **M4U/Multidisplay** — earn-out de R$4.626 pago
em 06/12/2024, **contestado → arbitragem** (ver §13). **🔑 Para o modelo:** os R$172,8 mm são obrigação
contratual → **debt-like**; reduzem o caixa líquido de R$286,8 mm para R$114,0 mm.

### 10.6 Capital de giro operacional — o que realmente consome o caixa (R$ mil)
| | 2022 | 2023 | 2024 | 2025 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|
| (+) Contas a receber de clientes | 210.279 | 222.367 | 191.402 | 203.353 | 231.331 | 241.062 |
| (+) A receber das adquirentes | 11.584 | 106.793 | 208.542 | 603.678 | 744.554 | 767.993 |
| (+) Estoques | 42.184 | 28.191 | 15.740 | 15.539 | 18.860 | 16.388 |
| (+) Tributos a recuperar | 19.720 | 32.951 | 46.585 | 64.173 | 64.914 | 68.872 |
| (−) Contas a pagar | 110.744 | 129.694 | 122.843 | 131.627 | 112.358 | 135.400 |
| (−) A repassar a parceiros | 44.987 | 73.637 | 145.653 | 443.624 | 558.962 | 567.874 |
| (−) Obrigações com pessoal | 46.254 | 47.860 | 55.217 | 68.408 | 70.781 | 57.011 |
| (−) Tributos a recolher | 11.912 | 13.331 | 12.469 | 16.906 | 24.050 | 27.333 |
| **= Capital de giro operacional** | **69.870** | **125.780** | **126.087** | **226.178** | **293.508** | **306.697** |
| **Giro / receita trimestral** | — | — | — | — | 132% | **135%** |

> **A conclusão que fecha a alavanca III.** O capital de giro operacional passou de R$126.087 (2024) para
> **R$306.697** (2T26); como múltiplo da receita **trimestral**, de 88% (1T25) para **135%**. **A empresa imobiliza
> cada vez mais capital por real de receita** — e financia isso com patrimônio próprio enquanto distribui 100% do
> lucro. *É a contradição central que a tese de PE resolve.*

---

## 11. O *FLOAT* DE PAGAMENTOS — a alavanca III, série completa

O **float** é o dinheiro de terceiros que transita pela Bemobi entre a cobrança e o repasse. Aparece em **duas
linhas do balanço**: o **ativo circulante** (*valores a receber das operadoras de meios de pagamento* — o que a
Bemobi tem a receber dos adquirentes) e o **passivo circulante** (*valores a repassar a operadoras e parceiros*).
A diferença é o ***float* líquido** — o capital de giro que a Bemobi **financia do próprio bolso**.

| R$ mil | 2021 | 2022 | 2023 | 2024 | 1T25 | 2T25 | 3T25 | **2025** | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|---|---|---|
| A receber das adquirentes (ativo) | 0 | 11.584 | 106.793 | 208.542 | 272.315 | 305.598 | 453.084 | **603.678** | 744.554 | **767.993** |
| A repassar a parceiros (passivo) | 0 | 44.987 | 73.637 | 145.653 | 192.053 | 211.409 | 305.075 | **443.624** | 558.962 | **567.874** |
| **= Float líquido** | **0** | **−33.403** | **33.156** | **62.889** | **80.262** | **94.189** | **148.009** | **160.054** | **185.592** | **200.119** |

*(A pequena diferença entre R$603.678/443.624 da aba `BP | BS` e R$604.777/444.723 do balanço da DFP em
31/12/2025 é imaterial — ambos dão float ≈ R$160 mm.)*

**Crescimento total: +218% em 6 trimestres** (62.889 → 200.119).

### 11.1 O *float* contra o TPV — o teste do risco #2
| | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|
| Float líquido (R$ mil) | 80.262 | 94.189 | 148.009 | 160.054 | 185.592 | 200.119 |
| TPV do trimestre (R$ bi) | 2,4 | 2,5 | 2,9 | 3,1 | 3,5 | 3,9 |
| **Float como % do TPV** | 3,3% | 3,8% | 5,1% | 5,2% | 5,3% | **5,1%** |

> **Três leituras, e a terceira sustenta a alavanca III:** (1) **o balanço triplicou junto com o TPV** — o a
> receber das adquirentes saiu de R$208.542 (2024) para R$767.993 (2T26), +268%; não é deterioração, é a operação
> crescendo — mas é balanço que **alguém precisa financiar**. (2) **O float líquido saiu de R$62.889 para
> R$200.119, +218%** — é o número da alavanca III. (3) **A linha nem existia antes de 2022** (era zero em 2021):
> todo esse capital de giro apareceu em 4 anos e a empresa optou por bancá-lo com equity — *é uma escolha, não uma
> imposição, e é reversível.*
>
> **🚨 O sinal amarelo (KPI de alerta do risco #2).** O float como % do TPV subiu de **3,3% para ~5,1%**. A forma
> da curva importa: é um **degrau** (3,8%→5,1% no 3T25) seguido de estabilidade — mudança de patamar, não
> deterioração contínua. Critério de falsificação reformulado: **>5,5% por dois trimestres** indicaria que cada
> real de TPV novo custa mais capital que o anterior (consumo estrutural). **É o número a acompanhar todo
> trimestre.** Para o modelo: em 2025 o float consumiu **R$96,6 mm** de caixa (variação de −382.152 a receber +
> 285.561 a repassar na DFC). A alavanca III é **financiá-lo com dívida colateralizada em vez de equity**.

---

## 12. ATIVOS INTANGÍVEIS E ÁGIO (DFP Nota 14)

### 12.1 Composição do intangível consolidado (R$ mil)
| Componente | 31/12/2025 | % | 31/12/2024 |
|---|---|---|---|
| **Ágio por rentabilidade futura** | **275.886** | **54,0%** | 257.568 |
| **Plataformas desenvolvidas** ⁽ⁱⁱⁱ⁾ | **138.402** | **27,1%** | 132.662 |
| Mais-valia — Carteira de clientes | 65.675 | 12,9% | 53.124 |
| Mais-valia — Tecnologia | 24.435 | 4,8% | 20.460 |
| Mais-valia — Marca | 4.017 | 0,8% | 10.652 |
| Softwares adquiridos de terceiros | 2.424 | 0,5% | 2.930 |
| **TOTAL** | **510.839** | **100%** | 477.396 |

✅ Check: soma = 510.839 = linha 1.02.04 do balanço. ⁽ⁱⁱⁱ⁾ **"Plataformas desenvolvidas" = o software feito em
casa**, capitalizado (custos com empregados alocados no desenvolvimento), vida útil **3 a 5 anos** — **é o "ativo"
real de uma empresa de tecnologia**; impairment testado em 31/12/2025 sem ajuste.

### 12.2 🔑 Ágio decomposto por aquisição (R$ mil)
| Origem do ágio | Valor | % |
|---|---|---|
| **Opera / Bemobi (2015)** ⚠ *sob disputa fiscal* | **154.933** | **56,2%** |
| Grupo Tiaxa | 40.459 | 14,7% |
| Agenda Edu | 24.999 | 9,1% |
| M4P | 22.755 | 8,2% |
| **Paytime** (2025) | 18.187 | 6,6% |
| 7AZ | 6.082 | 2,2% |
| **Celer** (2025) | 5.203 | 1,9% |
| Wave Tech | 3.260 | 1,2% |
| **Bemobi Finance** *(= a "Friday")* | 8 | 0,0% |
| **TOTAL** | **275.886** | **100%** |

✅ Check: soma = 275.886 = Nota 14.

> 🔎 **Três achados:** (1) **mais da metade do ágio (56%) não veio de aquisição de negócio — veio da
> reorganização societária Opera↔Bemobi de 2015**, e é justamente o que está sob **auto de infração** (§13). (2) A
> **"Bemobi Finance" aparece com ágio de R$8**, confirmando contabilmente que a aquisição da **Friday** (a IP com
> licença ITP) está consolidada. (3) **Vida útil da mais-valia: 5 a 30 anos** — carteira da Multidisplay
> amortizada em 30 anos, do Tiaxa em 10,3 anos, marcas em 3–5 anos. **Tributos diferidos registram ágio de
> R$52.677** — a empresa espera dedutibilidade fiscal (o item sob disputa).

---

## 13. CONTINGÊNCIAS (DFP Nota 30) — o risco que não estava na matriz

### 13.1 Passivos contingentes "POSSÍVEIS" — **sem provisão constituída**
| Natureza | 31/12/2025 | 31/12/2024 | Var. |
|---|---|---|---|
| **Tributários** | **84.506** | 21.142 | **+299,7%** |
| **Cíveis** | **17.598** | 405 | **+4.245%** |
| Trabalhistas | 331 | 0 | n.a. |
| **TOTAL** | **102.435** | **21.547** | **+375,4%** |

✅ Check: 84.506 + 17.598 + 331 = 102.435.

**O que são:** **Cível — Arbitragem M4U (R$16.578):** disputa sobre o **earn-out** da M4U; Termo de Arbitragem
assinado em 29/07/2025; perda avaliada como "possível", impacto ainda não estimável. **Tributário (R$84.506):**
R$25.439 (IR/CS na Multidisplay) + **R$58.557 — dedução fiscal do ágio da combinação Opera↔Bemobi**. Contexto: em
ago/2015 a Opera adquiriu a Bemobi; em 31/01/2018 a Bemobi incorporou a Opera e passou a amortizar fiscalmente o
ágio por 5 anos. **Em 11/07/2025 foi lavrado AUTO DE INFRAÇÃO de R$52.616** referente às deduções de 2021–2022. A
empresa entende, com base em pareceres, que é "provável que a autoridade fiscal aceite".

> **🔑 Por que importa para a tese:** **R$102,4 mm de contingências possíveis = 10,5% do patrimônio líquido**, sem
> provisão. O ágio sob disputa (R$154.933, o da Opera) é **56,2% de todo o ágio** — se a dedução cair, há impacto
> de caixa (tributo + multa + juros). Em **due diligence de PE**, contingências fiscais/arbitrais são item padrão
> de **ajuste de preço ou escrow**. Incorporado à matriz do Roteiro §8. **Está na Nota 30 da DFP e em nenhum
> release, ou relatório de sell-side.**

---

## 14. MANAGEMENT, CONSELHO E REMUNERAÇÃO

### 14.1 Diretoria e Conselho — quem são (FRE §7.3 e §4)
**Diretoria** (estatuto: 2 a 4 membros, mandato 2 anos, eleitos pelo Conselho):
- **Pedro Santos Ripper — CEO desde jul/2013.** Engenheiro. Ex-Diretor Executivo da **Oi** (2008–13), ex-**
  Presidente da Cisco Systems Brasil** (2003–08). Conselheiro de **Iguatemi**, **Vibra Energia** e Mobicare.
  **Detém 6,12% da companhia** — pele em jogo real.
- **André Pinheiro Veloso — CFO e DRI desde 01/10/2021** (reeleito 16/03/2026). 20+ anos em finanças, M&A e
  mercado de capitais; **11 anos como CFO** (Time for Fun, **Halex Istar — investida de private equity**, Unipar
  Carbocloro, iG/Oi Internet). Economia (UnB), MBA Ibmec, GMP Harvard.

**Conselho de Administração:** **Lars Boilesen** (Presidente; dinamarquês, ex-CEO Opera — elo direto com a Otello)
· **Francisco Tosta Valim Filho** (ex-CEO Nextel, ex-CEO Via Varejo) · **Diego Marcelo Parente** (independente;
CFO Brasil da Capco/Wipro; passagens por Raízen, **Pátria/PE** e T4F) · **Érica Lima Maimone** (independente;
perfil de controles internos, tributário e contencioso).

> **Avaliação (avaliação de management):** ✅ **Forte** — CEO com 13 anos de casa, execução comprovada (3× receita
> em 5 anos) e 6,12% do capital; CFO com background de **private equity** (fala a nossa língua); conselho com
> experiência em telecom (o setor-cliente) e independentes com perfil financeiro. ⚠ **Key-person risk no CEO** —
> Ripper é arquiteto da estratégia, rosto do mercado e 2º maior acionista, e acumula 3 conselhos externos. ⚠
> **Diretoria enxuta** (2–4) para quem integrou 8 aquisições — a profundidade da 2ª linha não aparece no FRE.

### 14.2 Remuneração da administração (FRE §8.2/§8.15; DFP Nota 27.1)
**Diretoria Estatutária (3 membros) — composição:**
| Componente | 2024 | % | 2025 | % | 2026 (prev.) | % |
|---|---|---|---|---|---|---|
| Salário / pró-labore | 2.946.742 | 17,2% | 3.082.638 | 15,9% | 3.181.081 | 13,0% |
| Benefícios | 412.505 | 2,4% | 482.807 | 2,5% | 524.756 | 2,1% |
| Bônus | **0** | 0% | **0** | 0% | **0** | 0% |
| **Participação nos resultados** | 2.006.251 | 11,7% | 2.692.527 | 13,9% | **4.893.971** | 19,9% |
| **Remuneração baseada em AÇÕES** | **11.798.034** | **68,7%** | **13.179.712** | **67,8%** | **15.957.806** | **65,0%** |
| **TOTAL** | **17.163.533** | 100% | **19.437.683** | 100% | **24.557.614** | 100% |

✅ Check cruzado com DFP Nota 27.1: fixa+variável 6.257.972 ≈ 6.258 + ações 13.180 = **19.438 mil**.

**Conselhos:** CA 704.000 (2024) → **863.000** (2025) → 1.122.150 (2026) — **100% salário/pró-labore, zero
variável, zero ações**. Conselho Fiscal 184.080 → 284.544 → 293.638, 100% fixo. Nº de membros do CA
(remunerados): 7 (3) em 2024 · 8 (3) em 2025 · 7 (4) em 2026.

**Remuneração mínima, média e máxima por órgão (FRE §8.15) — R$/ano:**
| Órgão | | 2023 | 2024 | **2025** |
|---|---|---|---|---|
| **Diretoria Estatutária** | **maior** | 7.243.207 | 10.522.220 | **11.562.876** |
| | menor | 2.390.651 | 3.316.914 | 3.777.940 |
| | média | 4.103.176 | 5.721.178 | 6.479.228 |
| **Conselho de Administração** | maior | 182.000 | 276.000 | 303.000 |
| | menor | 162.000 | 214.000 | 80.000 |
| | média | 167.000 | 234.667 | 259.159 |
| **Conselho Fiscal** | (todos) | 0 | 61.360 | 94.848 |

> **🔑 Quatro leituras:** (1) **~68% da remuneração da diretoria é em ações** — alinhamento forte, mas **explica
> por que o ILP (excluído do EBITDA "ajustado") é grande e recorrente**. (2) A maior remuneração individual da
> Diretoria cresceu **+59,6% em 2 anos** (o lucro dos controladores cresceu +80% no mesmo período). (3) **O
> Conselho não tem NENHUMA remuneração variável nem em ações** — o alinhamento do bloco vem da participação
> direta (Ripper 6,12%), não do pacote de conselheiro. (4) A previsão 2026 sobe +26,3%, com a participação nos
> resultados quase dobrando (+81,7%).

### 14.3 Plano de Incentivo de Longo Prazo — ILP (DFP Nota 31)
**São TRÊS planos distintos — despesa de 2025:**
| Plano | Liquidação | Despesa 2025 | % | Mecânica |
|---|---|---|---|---|
| **Ações restritas** | **em ações** | **7.475** | 38,6% | ações por permanência; entrega anual |
| **Ações restritas (*phantom*)** | **em CAIXA** | **8.239** | 42,6% | bônus vira "ações virtuais"; recebe **em dinheiro** o valor no vesting |
| **Matching de ações** | **em ações** | **3.633** | 18,8% | compra ações e recebe **1 a cada 2 compradas** (vesting 3 anos) |
| **TOTAL ILP 2025** | | **19.347** | 100% | |

**Parâmetros:** 02/01/2025 outorgadas 492.500 ações a R$13,09 + 21.750 a R$13,60; matching a R$13,60 (lock-up 3
anos); phantom a R$14,91/R$13,77/R$13,61. Saldo disponível para outorga em 31/12/2025: **169 mil ações**. Planos
aprovados em 11/03/2022 (1º) e 26/04/2024 (2º).

> **Reconciliação ILP → ajustes:** dos R$32,0 mm que a empresa exclui do EBITDA, **~60% é ILP** (R$19,3 mm —
> custo econômico recorrente) e **~40% é M&A/reestruturação** (≈R$12,7 mm — que também recorre num *serial
> acquirer*). ⚠ **Um dos três planos (R$8,2 mm, 42,6%) é liquidado EM CAIXA** — não é apenas "não-caixa"; é
> desembolso real futuro.

---

## 15. ESTRUTURA SOCIETÁRIA E GOVERNANÇA

### 15.1 Cap table (FRE §6.1/2 — 85.608.392 ações ON)
| Acionista | Ações | **%** |
|---|---|---|
| **Otello Technology Investment AS** (→ Otello Corporation ASA, Oslo: OTEC) | 32.719.588 | **38,22%** |
| **Pedro Santos Ripper** (CEO) | 5.239.323 | **6,12%** |
| **SPX Gestão de Recursos** *(nova, desde 2023)* | 4.297.333 | **5,02%** |
| Ações em tesouraria | 2.180.735 | **2,55%** |
| Outros (free float) | 41.171.413 | **48,09%** |
| **Total** | **85.608.392** | **100,00%** ✓ |

> **🆕 Evolução da base acionária (RI, *Stock Information*):** capital social **R$1.277.508.722,55**; **grupamento aprovado na AGE de 13/10/2020** (razão ~**445,378:1**), consolidando para **41.176.470 ações** à época → **85.608.392** hoje (emissões posteriores, sobretudo o IPO de fev/2021). Útil para métricas por ação históricas. ⚠ **Reconcilia com a recompra:** o Bemobi Day cita **8,0 mm ações recompradas** (~9%), mas a **tesouraria atual é 2,18 mm (2,55%)** — a diferença foi **cancelada / está no swap** (§19).

### 15.2 🚨 Governança — o achado estrutural (FRE §1.13)
- **NÃO HÁ ACORDO DE ACIONISTAS EM VIGOR.** O acordo Otello × Ripper (15/01/2021) **venceu em 30/11/2023 e não
  foi renovado**.
- **Nenhum acionista é declarado controlador** — a Otello aparece como *"Acionista controlador: Não"*.
- Na prática: **controle difuso** com bloco de 38,22% numa **holding estrangeira listada**.

> **Implicação para a tese de PE:** o bloco é **transacionável**. Dois cenários: (a) a Otello como **vendedor
> natural** de um bloco relevante (catalisador de M&A/take-private); (b) risco de *overhang* se vender em mercado.
> **É a porta de entrada da tese** — e o ponto mais importante do FRE para a estrutura do deal.

### 15.3 A Otello (holding de ativo único)
| Item | Dado |
|---|---|
| Ticker | Oslo: **OTEC** · ISIN NO0010040611 |
| Ações | 73.790.829 (par NOK 0,02) · cotação NOK 17,06 |
| **Market cap** | **NOK 1,17–1,26 bn** |
| Fatia na Bemobi | 32.719.588 × R$23,76 = **R$777,4 mm** = **NOK 1.404–1.452 mm** (1 BRL = 1,8054 NOK, 26/08/2026) |
| **Desconto implícito** | **~10% a 19%** (centro ~13–15%) |
| Comportamento recente | **recompra de ações** (out/2025) + comunicados destacando resultados da Bemobi |

> ⚠ **Desconto de holding de 10–20% é NORMAL** para holdings de ativo único — **não é evidência de venda**. Não há
> qualquer sinal de venda em 2026. O balanço da Otello não foi verificado (pode ter caixa/outros ativos que alteram
> o NAV).

---

## 16. M&A — A LISTA REAL É DE 8 (o deck lista 6)

| Ano | Alvo | O que trouxe | Valor |
|---|---|---|---|
| 2021 | **M4U** | motor de pagamentos em escala telecom | — (origem da harmonização) |
| 2021 | **Tiaxa** | presença LatAm | — |
| 2023 | **7aZ** | ISPs + software de cobrança | — |
| 2023 | **Agenda Edu** | vertical educação | — |
| 2024 | **Wave Tech** | camada de CX | — |
| **2024** | ⚠ **Friday** | **49% da IP com licença ITP** (Open Finance / gestão de pagamentos no Pix) | **não divulgado** |
| 2025 | **Paytime** (50,1%) | entrada B2B2B / PaaS | **R$55,1 mm** |
| **2025** | ⚠ **Celer** (100%) | gateway + gestão de POS | **R$8,8 mm** |

**Paytime (DFP Nota 1.1):** ativos líquidos (50,1%) 10.702 · tecnologia 9.438 (60m) · carteira de clientes 18.457
(84m) · **ágio 18.187** · **total 56.784**. Pago em caixa no fechamento **R$18.971** (30/12/2025) + **escrow
R$9.125 até 31/12/2031** (CDI); **opções sobre os 49,9% em 2029 e 2031** (performance 2026–2030). Paytime 9M25:
receita líq. **R$57,9 mm** · margem EBITDA **~20%** (vs. 36,8% core) · meta **~30% em 2–3 anos**. Escala: 700+
clientes · 300k+ merchants · ~R$15 bi TPV run-rate · 260+ parceiros. CEO **Leonardo Gomes** comanda a unidade
**Bemobi PaaS**.

**Celer (DFP Nota 1.2):** ativos líquidos 608 · tecnologia 2.943 (36m) · **ágio 5.203** · **total 8.754**. Pago
R$8.840 em 29/12/2025. Hoje **Bemobi Soluções de Pagamentos Ltda.** **Ágio total Paytime + Celer: R$23.390.**

> **⚠ Implicação:** com **8 aquisições em 5 anos** (não 6), o argumento de que "custos de aquisição são não
> recorrentes" fica ainda mais frágil (reforça §7.2). Racional declarado: Celer dá "agilidade e redução de custos
> operacionais"; Paytime "acelera a diversificação e reforça a Bemobi Pay nos segmentos Enterprise e PME".

---

## 17. VALUATION E MERCADO

### 17.1 Múltiplos (XP TMT Stock Guide, 31/07/2026 — US$ mm)
> Conversão para R$ (regra do método): **PTAX venda 31/07/2026 = 5,0773 R$/US$** (BCB, API Olinda PTAX, extraída em 20/11/2026). Em R$ mm: Paymentus 20.106 · Intelbras 4.438 · Locaweb 2.092 · Bemobi 1.970 (XP) contra 1.990 no preço B3.
| Empresa | Mkt cap | Rec 26E | EBITDA 26E | **P/E 26E** | **P/E 27E** | **EV/EBITDA 26E** | **EV/EBITDA 27E** |
|---|---|---|---|---|---|---|---|
| **Bemobi** | **388** | 176 | 59 | **11,0x** | **10,0x** | **5,7x** | **4,9x** |
| **Paymentus** (NYSE: PAY) | 3.960 | 1.434 | 170 | 39,8x | 31,8x | 21,4x | 17,5x |
| *Média setor Payments* | — | — | — | *25,4x* | *20,9x* | *13,5x* | *11,2x* |
| Locaweb | 412 | 308 | 74 | 13,0x | 10,5x | 4,8x | 4,2x |
| Intelbras | 874 | 907 | 123 | 7,5x | 6,8x | 6,7x | 6,2x |

**Preço e performance:** BMOB3 **R$23,76** · market cap **R$1,99 bi** · **+89% em 12 meses**. **P/E histórico:**
10,8x atual vs. 11,6x / 12,9x / 11,7x / 10,6x / 10,4x → **negocia NA média histórica, não deprimida.**

> ⚠ **A âncora Paymentus é frágil:** bill-pay puro nos EUA, cresce mais, sem a linha de revenda de 13,5% de margem
> nem exposição a emergentes. Um deck que use "Paymentus a 21x" para justificar re-rating **será atacado**.

### 17.2 🚨 Cobertura sell-side (página oficial de RI — analistas nomeados)
| Casa | Analista | Rating | **Preço-alvo** | vs. R$23,76 |
|---|---|---|---|---|
| BTG Pactual | Carlos Sequeira | Buy | **R$30,00** | +26% |
| XP Inc | Bernardo Guttmann | Buy | **R$25,00** | +5% |
| Citi | Gabriel Gusan | Buy | **R$21,00** | −12% |
| Itaú BBA | Thiago Kapulskis | Buy | **R$20,00** | −16% |
| Morgan Stanley | Cesar Medina | **Neutral** | **R$16,00** | −33% |
| **Consenso** | — | 4 Buy / 1 Neutral | **R$22,40** | **−5,7%** |

> 🚨 **A ação negocia ACIMA do consenso.** O consenso de R$30,95 que circula no
> **Investing.com** está desatualizado; a página de cobertura do RI traz **R$22,40**.

### 17.3 🆕 Snapshot de mai/2025 (Bemobi Day) — o ponto anterior da trajetória de re-rating
> **Fonte:** `fontes_bemobi/Outros_BMOB3/Bemobi Day 2025 - Apresentação.pdf` s93–94 · **base 31/mai/2025, consenso 2025E**. Serve para **medir o re-rating** contra a foto de 31/07/2026 (§17.1). *Não usar como valuation atual.*

| Métrica | **31/mai/2025** (Bemobi Day) | **31/07/2026** (XP, §17.1) | Δ |
|---|---|---|---|
| EV/Sales | **1,6x** (25E) | ~2,2x (impl.) | ↑ |
| **EV/EBITDA** | **4,8x** (25E) | **5,7x** (26E) | ↑ re-rating |
| P/E | **12,0x** (25E) | 11,0x (26E) | ~estável |
| Preço BMOB3 | **R$19,06** | R$23,76 | +25% |

- **Desempenho:** BMOB3 **+46% em 2025** (até 31/mai), superando IBOV e SMLL em **+20 p.p.** ✓ (s94).
- **Liquidez (ADTV):** **+123% desde a divulgação do 4T24** (21/mar/2025), **dobrando para R$6,4 mm**; SMLL **+24%** no mesmo período ✓ (s93). *(Corrobora a tese de liquidez crescente — free float ganhando profundidade.)*

---

## 18. SETOR

| Métrica | Dado |
|---|---|
| Usuários Pix | **~170 milhões** (5 anos) |
| Chaves Pix | **253 milhões+** |
| Volume jan–mai/2026 | **R$16,6 trilhões** (+26,5% YoY) |
| Maio/2026 | **>7 bi transações** e **>R$3 tri** no mês |
| Velocidade | ~3.000 transações/segundo |
| **Pix Automático (1º ano)** | +177%/mês em usuários ativos · 64% dos pagadores são novos assinantes · **~2 mm transações em mai/26** · valor +53%/mês |
| ⭐ **Dimensionamento** | 2 mm ÷ 7 bi = **~0,03% das transações Pix** → **ainda embrionário** |
| Open Finance | iniciação de pagamentos **R$15,3 bi em 2025** (+5x vs. 2024) |
| NuPay / Nubank | 113 mm clientes = 61% dos adultos; verticais digitais +58% YoY |

> ⚠ Dados de Pix vieram de **agregadores secundários** — a página do BCB carrega dinamicamente. **Rotular como tal
> no deck** ou baixar manualmente do painel oficial.

### 18.0 🆕 Pix no Brasil — volume transacionado (BCB, fonte primária)
Fonte: BCB, dados abertos do Pix (API Olinda `Pix_DadosAbertos/EstatisticasTransacoesPix`), soma de `VALOR` e `QUANTIDADE` por mês, total Brasil, todas as naturezas; extraído em 20/11/2026 (base iniciada em 202401). R$ nominais.

| Período | Valor (R$ tri) | Transações (bi) | Δ valor a/a |
|---|---|---|---|
| 1S24 | 9,78 | 25,6 | — |
| 1S25 | 13,32 | 32,9 | +36,2% |
| 1S26 | 17,17 | 39,9 | +28,9% |
| FY24 | 22,12 | 56,3 | — |
| FY25 | 29,61 | 71,3 | +33,8% |

> ⚠ A base é revisada pelo BCB: 1S25 = 13,323 na consulta a partir de 202401 e 13,321 a partir de 202501 (diferença < 0,1%). Volume é majoritariamente P2P: mede o trilho, não a fatia de contas capturável pela Bemobi.

### 18.1 ⭐🆕 TAM / SAM / penetração por vertical (Bemobi Day 2025)
> **Fonte:** `fontes_bemobi/Outros_BMOB3/Bemobi Day 2025 - Apresentação.pdf` s76–82 · **TPV anualizado com base no 1T25** · **números da gestão** (não auditados). **Preenche a lacuna** antes registrada em §23 ("wallet penetration / TAM"). ⚠ **Regra dos gráficos:** TAM/SAM/penetração atual = dado divulgado → plotável **com fonte e base declaradas**; o "**potencial 3–5 anos (Nx)**" é **meta da administração [est]** → tabela rotulada / fala, **nunca barra factual**.

**Consolidado por vertical (s80) — a foto que vira o gráfico de alavanca:**

| Vertical | TAM (TPV anual) | TPV atual (penetração) | TPV potencial 3–5a (penetração) | Múltiplo (meta) |
|---|---|---|---|---|
| **Telco** | **R$182 bi** | R$6,5 bi (**3,6%**) | R$24 bi (**13%**) | **4x** |
| **Utilities** | **R$212 bi** | R$1,8 bi (**0,9%**) | R$14 bi (**6,8%**) | **8x** |
| **Educação** | **R$178 bi** | R$0,7 bi (**0,5%**) | R$12 bi (**6,6%**) | **15x** |
| **Total (3 verticais atuais)** | **~R$572 bi** | **~R$9,0 bi (~1,6%)** | **~R$50 bi (~8,7%)** | **~5,5x** *(derivado — soma própria)* |

**Detalhe por subsegmento (s77–79) — TPV atual = penetração × SAM:**

| Subsegmento | TAM (TPV anual) | TAM clientes (%TAM) | SAM (%TAM cli.) | Penetr. atual (%SAM) | TPV atual | Potencial 3–5a |
|---|---|---|---|---|---|---|
| Telecom Móvel Pré-pago | R$20 bi | 100% | 25% | 46% | R$2,4 bi | 2x |
| Telecom Móvel Pós-pago | R$84 bi | 98% | 15% | 32% | R$3,9 bi | 3x |
| Telecom Banda Larga Fixa | R$76 bi | 16% | 20% | 8% | R$0,2 bi | 30x |
| **Utilities — Dist. Energia** | R$212 bi | 68% | 8% | 16% | R$1,8 bi | 8x |
| Educação — K12 privado | R$120 bi | 7% | 35% | 26% | R$0,8 bi | 7x |
| Educação — Superior | R$58 bi | 9% | 35% | — | — | — *(YDUQS 1º cliente, jun/25)* |

**H2 — novos segmentos e mercados (s81–82):**
| Alvo | TAM (TPV anual) | Situação |
|---|---|---|
| Utilities — Distribuição de **Água** | **R$59 bi** | em avaliação (Aegea/Sabesp já clientes) |
| **Seguros / Saúde Privada** | **R$316 bi** | penetração 0%, SAM-alvo 10% |
| Sob avaliação | — | seguro de vida, seguro automotivo, **condomínios** (§6.3: TAM +R$190 bi) |
| **LatAm** (México, Colômbia, Chile) | *"equivalente ao Brasil"* | telco + utilities; México 132 mm hab/35 mm domic., Colômbia 53/18, Chile 19/6,6 |

> ⭐ **Leitura crítica (a alavanca central da tese):** penetração atual **0,5–3,6%** num TAM combinado de **~R$572 bi** só nos 3 verticais atuais. É o funil **macro→micro** que o método InFinance exige: mercado → SAM → penetração → potencial. **A avenida está no TPV, não no take rate.** ⚠ Os múltiplos "Nx" são **metas da gestão** — no modelo, tratar como cenário, não como base. Cruzar com o TPV real (§6.1) para aferir o ponto de partida efetivo.

---

## 19. GUIDANCE, DIVIDENDOS E CALENDÁRIO

| Item | Dado |
|---|---|
| **Guidance 2025** | lucro líquido **mínimo R$100 mm** → realizado **R$156,7 mm (156,7%)** |
| **Política 2026** | **payout de 100%** do lucro (fato relevante 08/12/2025) |
| Total ao acionista 2025 | **R$222,7 mm** (R$58,5 div. compl. 2024 + R$30 JCP set + R$134,2 dez) |
| Dividendos desde o IPO | **R$467 mm** (incl. recompra) = **55%** dos recursos líquidos do IPO |
| 2T26 | recompra **R$44 mm** + JCP **R$16 mm** (R$0,19/ação) |
| Dividendo mínimo estatutário | 25% do lucro após reserva legal |
| **Guidance 2027 (call 2T26)** | contas recém-assinadas = **50–60% do crescimento**; resto da base |
| Crescimento consecutivo | **10 trimestres** de alta anual de receita (2T26) |
| ⭐ **Próximo resultado** | **3T26 em 13/11/2026** |

**🆕 Recompra e série de dividendos (Bemobi Day 2025, s91–92 · base mai/2025 — *snapshot anterior ao R$467 mm de §19; usar para série histórica, não como total atual*):**
| Item | Dado |
|---|---|
| Total retornado (até mai/25) | **R$320 mm** (≈R$200 mm dividendos desde o IPO + recompra) |
| **Recompra acumulada** | **8,0 mm ações em 4 anos** = **~9%** do total · **R$121 mm**; série (mm ações): 2,3 (21) · 4,2 (22) · 5,1 (23) · 6,4 (24) · **8,0 (25)** |
| Swap a reverter | **+2,3 mm ações** (3% do total) · **~R$44 mm** |
| A declarar (guidance, mai/25) | +R$142 mm → total **R$500 mm** (leitura alternativa do mesmo slide: +~R$180 mm) |
| **Série de dividendos** (R$ mm) | 2021 **18** · 2022 **20** · 2023 **45** · 2024 **114** · 2025E **142** |
| Dividend yield | 1,2% (21) · 1,7% (22) · 3,7% (23) · **8,8% (24)** · ~9,8% (25E) *(yield 24 @ R$19,06)* |
| Pay-out | 25% · 25% · 50% · **100% (24)** · **100%+ (25E)** |

> ⚠ **Reconciliação:** o **R$467 mm "desde o IPO" de §19 (dado de 2T26)** é mais recente e supera o "R$320 mm" e o "R$500 mm projetado" do Bemobi Day (mai/25). **Usar §19 como total corrente**; esta tabela serve para a **série anual** (dividendos, recompra, yield, pay-out) que §19 não detalha.

---

## 20. REGULAÇÃO E RISCOS DECLARADOS

**Posição oficial (FRE §1.6, p.28):** *"As atividades... **não estão sujeitas a regulamentação setorial
específica**, tampouco à supervisão de agência reguladora própria."* Sujeita-se à legislação geral (trabalhista,
consumerista, tributária, anticorrupção, **LGPD**, PI) + CVM/B3 (Novo Mercado). **⚠ Mas há duas exposições
regulatórias reais:**
1. **Subcredenciador no SPB:** o **4º principal fator de risco** — atua como *subcredenciador em arranjos de
   pagamento* do **Sistema de Pagamentos Brasileiro**, dentro do perímetro do **Banco Central**.
2. **Bemobi Finance Instituição de Pagamento Ltda.:** detém **49%** do capital — **sociedade pré-operacional,
   sujeita ao BCB** (é a "Friday" de 2024, licenciada como **ITP**, habilita o **Pix por biometria/JSR**, Res. BCB
   406, lançado no 4T25). *Uma IP licenciada mudaria o modelo (float, crédito, take rate) — monitorar.*
3. **Regulação indireta:** normas dos **setores dos clientes** (telecom/Anatel, energia, saneamento, educação,
   serviços financeiros). **ASG:** sem impactos ambientais relevantes, **sem política ambiental**, sem ISO 14001.

### 20.1 Os 5 principais riscos declarados pela empresa (FRE §4.2, p.128)
1. **Cibersegurança**, proteção de dados, imagem/reputação — *o nº 1 da empresa; processa TPV de R$15,6 bi/ano
   run-rate.*
2. Capacidade de **inovação tecnológica** e disrupção nos meios de pagamento — *casa com Pix Automático/
   desintermediação.*
3. **Concentração em determinados clientes** — Claro e Vivo, cada >10%.
4. Regulatório como **subcredenciador no SPB**.
5. **Crédito e remessa de divisas** em emergentes + variação cambial — *38,1% da receita é internacional; casa com
   o aumento de PDD.*

### 20.2 Concentração
> **"Claro e Vivo foram responsáveis, cada uma, por mais de 10% da nossa receita líquida total contábil de 2025."**
> (FRE §1.5, p.27). O montante exato **não é divulgado**. 121 das 162 contas *enterprise* ainda são **telecom**. A
> concentração é **dupla**: (i) dois clientes >10% cada; (ii) 121/162 contas em telecom.

---

## 21. MARGEM POR DIVISÃO — o que se pode e o que NÃO se pode saber

**A Bemobi NÃO divulga margem por segmento.** A DFP declara **segmento único** (*"Toda a receita da Companhia é
proveniente do mesmo segmento"* — FRE §1.5(b)). Portanto: ✅ **temos** receita por linha (Pagamentos, SaaS,
Microfinanças, Assinaturas) em R$ e %; ❌ **não temos** CPV, SG&A, EBITDA ou margem **por linha**. **Qualquer
"margem por divisão" no deck seria invenção — não fazer.**

**As pistas que a empresa dá (podem ser citadas, com fonte):** margem EBITDA da **Paytime ~20%** (call 2T26) ·
margem EBITDA do **núcleo ex-Paytime ~36,8%** (release 2T26 p11) · meta Paytime **~30% em 2–3 anos** · margem da
**revenda de recarga 13,5%** (cálculo do analista) · crescimento de Pagamentos *"~35% a.a."* · legado *"single/low
double digits"*.

**A única decomposição de margem defensável:** margem bruta 2T26 68,1% consolidada / **71,7% ex-Paytime** → impacto
Paytime **−3,6 p.p.**; margem EBITDA 34,9% / **36,8% ex-Paytime** → impacto **−1,9 p.p.** *Tudo além disso é
estimativa e deve ser rotulado.*

---

## 22. ⚠ INCONSISTÊNCIAS DETECTADAS (registro de auditoria — 19 rastreadas)

> ℹ️ **Escopo, para não confundir com o log do Roteiro.** Esta seção lista as **19 inconsistências de DADO**:
> **4 da planilha da própria empresa** (§22.1) + 15 de comunicação, deck/release × fonte (§22.2). O
> `analise/Roteiro_analise_bmob3_PEP.md` §12.A lista **21 itens de auditoria** — estas 19 mais duas pendências que foram
> *decifradas* e não eram inconsistências (a aquisição Friday e o Investor Day). **Os escopos são distintos de
> propósito; nenhum item se perde entre os dois.**

### 22.1 As quatro inconsistências da planilha da própria empresa (as mais graves)
**(a) 🔴 2023 aparece em DUAS bases no mesmo arquivo.** Lucro líquido ajustado 2023: **120.348,7** (aba `KPIs`
L37) vs. **101.853,4** (aba `DRE | IS` L22) — **−15,4%**, um gap de **R$18.495,3 mil**.
✅ *Reverificado célula a célula na planilha 2T26.*

**A causa, reconstruída na fonte — e ela é diferente da explicação intuitiva:**
- A linha `Resultado atribuído aos não-controladores` (L21) **existe e está preenchida desde 2023** (+53 em 2023 ·
  −696 em 2024 · −4.602 em 2025). **Não é uma linha nova em branco.**
- As linhas `Amortização de Intangíveis de M&A` (L26) e `Resultado do swap` (L27) estão **vazias em 2023 E em
  2024** — só passam a ser preenchidas em **2025**.
- 🚨 **O gap de R$18.495,3 não é reconstruível pelas células visíveis.** As linhas de ajuste da própria aba
  (L23+L24+L25 = −10.314,4) levam do ajustado ao **contábil** (101.853,4 − 10.314,4 = **91.539,0** ✓), e **não**
  ao valor da aba `KPIs`. Ou seja: **a aba `KPIs` usa uma definição mais ampla de "Lucro Líquido Ajustado" cujos
  componentes não aparecem em lugar nenhum da planilha.** *Isso torna o achado mais grave, não menos.*
- **Confirmação cruzada:** a planilha do **4T25** traz o mesmo **101.853,4** para 2023 — porém na aba
  **`DRE Harmonizada_new`**, porque a empresa renomeou todas as abas entre os trimestres (ver §22.3).

**Perigo:** puxar 2023 da aba `DRE | IS` e 2024–25 da mesma aba infla o CAGR de 2 anos de **18,9% para 29,2%**
(+10,3 p.p.). **Regra: para série de lucro, use a aba `KPIs`** — é a única internamente consistente 2019→2T26.

**(b) 🟠 A dedução de minoritários só entra na fórmula a partir de 2025 — 2023 e 2024 ficam de fora.**
✅ *Reverificado; e a reverificação AMPLIOU o achado.* A linha do lucro ajustado (L22) é calculada como L19+L20:
- **2023:** 154.576,3 − 52.722,9 = **101.853,4** — ignora os **+53** de L21;
- **2024:** 178.051,6 − 48.752,0 = **129.300,0** — ignora os **−696** de L21;
- **2025:** 224.932,8 − 50.191,9 **− 4.602** = **170.138,9** ✓ — aqui L21 **entra**.

*A versão anterior desta análise registrava apenas o caso de 2024; a reverificação na fonte mostrou que **2023
tem o mesmo defeito**.* Efeito no crescimento reportado 2024→2025: **0,7 p.p.**

**(c) 🟡 CPV do 4T25: R$2,8 mm que somam no total mas não aparecem em nenhuma linha.** L7 (CPV total) − L8
(comissões) − L9 (outros, zerada) = **−2.810** só no 4T25; os demais trimestres de 2025 fecham em 0,0.
✅ *Reverificado: 1T25 = 0,0 · 2T25 = 0,0 · 3T25 = 0,0 · **4T25 = −2.810,0** · ano = −2.810,0.* É 4,3% do EBITDA
do trimestre — **pergunta direta ao RI.**

**(d) 🔴 🆕 O "Lucro Líquido Contábil" da planilha NÃO bate com a DFP auditada em nenhum ano — e a base muda
em 2025.** ✅ *Achado da reverificação contra a DFP 4T25 auditada (linha 3.11 da DRE consolidada).*

| R$ mil | 2023 | 2024 | **2025** |
|---|---|---|---|
| **Planilha** — "Lucro Líquido Contábil" (abas `KPIs` L38 e `DRE \| IS` L28) | 86.932,4 | 120.149,0 | **156.665,3** |
| **DFP auditada** 3.11 — lucro **consolidado** do período | 86.889 | 120.163 | 161.262 |
| **DFP auditada** 3.11.01 — atribuído aos **controladores** | 86.600 | 119.467 | **156.660** |
| *A planilha se aproxima de…* | do **consolidado** (+43) | do **consolidado** (−14) | dos **controladores** (+5,3) |

**As duas conclusões, e a segunda é a que importa:**
1. **A planilha não reconcilia exatamente com a DFP em nenhum dos três anos.** Em 2025 a diferença é de apenas
   **R$5,3 mil** (0,003% — imaterial em valor), mas **existe**, e o número **`156.665` não aparece nenhuma vez**
   nas 119 páginas da DFP auditada, enquanto **`156.660` aparece 17 vezes**.
2. ⭐ **A linha troca de base em 2025.** Em 2023–2024 ela segue o **lucro consolidado** (antes de minoritários);
   em 2025 passa a seguir o **atribuível aos controladores**. *Isto é a mesma troca de base do item (b)* — e
   explica **por que** a dedução de minoritários só "entra" na fórmula a partir de 2025: **a linha inteira mudou
   de conceito naquele ano.** Os dois achados são o mesmo fenômeno visto de dois ângulos.

> **Regra prática:** para **P/E e equity value**, usar o número **auditado — R$156.660 mil** (DFP 3.11.01).
> A série da planilha continua útil para *tendência*, mas **rotulá-la como "controladores" é incorreto para
> 2019–2024**, onde ela é, na prática, o **consolidado**. *Como os minoritários eram irrisórios até 2024
> (R$289 mil em 2023, R$696 mil em 2024), o efeito sobre CAGRs é imaterial — mas a rotulagem tem de ser honesta.*

### 22.3 🆕 Armadilhas estruturais da planilha (não são divergências de valor, mas quebram modelos)

**(d) 🟠 A empresa RENOMEIA todas as abas entre trimestres.** ✅ *Achado da reverificação contra a fonte.*

| Planilha | Nomes das abas |
|---|---|
| **2T26** | `Menu` · `KPIs` · `DRE \| IS` · `DRE I IS (Harm)` · `BP \| BS` · `DFC \| CFS` + 2 ocultas |
| **4T25** | `Capa` · `Principais Indicadores` · `Demonstração de Resultados` · `Balanço Patrimonial` · `Fluxo de Caixa` · `DRE Harmonizada_new` + 2 ocultas |

São **os mesmos dados com nomes completamente diferentes**. As **2 abas ocultas** (`DRE Harmonizada` e
`One Bemobi (2)`) são as únicas que mantêm o nome nas duas versões.

> **Regra para a Fase 4:** resolver a aba **por conteúdo** (procurar o rótulo da linha), **nunca por nome fixo**.
> Um script que fixa `wb['KPIs']` funciona na planilha 2T26 e **quebra na 4T25** — e, pior, quebraria em
> **silêncio** se um nome novo passasse a existir com outro conteúdo.

**(e) 🟡 A contagem de abas ocultas é 2 por arquivo, não 3.** Verificado via `ws.sheet_state` nas duas planilhas:
`DRE Harmonizada` e `One Bemobi (2)`. *(Uma versão anterior do `README.md` dizia "3 abas ocultas" — corrigido.)*

### 22.2 As 15 inconsistências de comunicação (deck/release/material secundário × fonte)
| # | Inconsistência | Status |
|---|---|---|
| 1 | FY25 EBITDA aj. R$245,0 (texto/FRE) vs. R$250,0 (tabela release 4T25) | ✅ **R$245,0** — erro de digitação |
| 2 | Âncora "lucro R$161 mm" | ✅ é o lucro **antes de minoritários**; controladores = R$156,7 mm |
| 3 | Margem EBITDA 2T26 "34,2%" | ✅ 34,2% é o **2T25**; 2T26 = 34,9% rep. / 36,8% ex-Paytime |
| 4 | Internacional ~40% vs. ~28% | ✅ ambos: 38,4% FY2025 / 29,0% no 2T26 |
| 5 | Capex 2T26: R$14,1 vs. R$14,7 mm | ✅ **R$14,7 mm** (release) |
| 6 | Aquisições: deck lista 6 | ✅ são **8** (faltam Friday e Celer) |
| 7 | Clientes 12/15 vs. 16/20 | ✅ bases diferentes (FY25 vs. 2T26) |
| 8 | Conversão 81,5% vs. 80,9% | ✅ orgânico vs. com Paytime |
| 9 | 3 definições de "Lucro Ajustado" 2025 | ✅ padronizar em **R$170,1 mm** (definição nova) |
| 10 | Preços-alvo: R$30,95 vs. R$22,40 | ✅ **R$22,40** (RI oficial); R$30,95 é Investing.com desatualizado |
| 11 | Receita R$728,8 mm vs. R$1.696,4 mm | ✅ harmonizada vs. **contábil** |
| 12 | "Conversão 76,9%" | ✅ exclui giro e impostos → **real 24,9%** |
| 13 | Take rate "não divulgado" | ✅ **é divulgado** (aba `KPIs` L12); 3,2%→2,4% |
| 14 | Âncora "lucro 4x/32%" mistura bases | ⚠ aj. 2020 → contábil-pré-minoritários 2025. Coerente: 4,3x (aj.) ou 3,5x (contábil) |
| 15 | Deck 2T26 s5 exibe R$161 mm, planilha do mesmo tri mudou p/ R$156,7 mm | ⚠ deck inconsistente com a própria planilha |

> **As três perguntas para o RI que saem da §22.1:** (1) *"KPIs e DRE trazem lucro de 2023 diferente em 15% — qual
> a base correta e vão reapresentar?"* (2) *"O lucro ajustado de 2024 parece não deduzir os R$696 mil de
> minoritários; as séries são comparáveis?"* (3) *"No 4T25 há R$2,8 mm de CPV no total sem componente — o que
> compõe?"*

---

## 23. 🚫 O QUE NÃO SE SABE (lacunas — não inventar)

| Lacuna | Status |
|---|---|
| **Retenção / NRR / churn enterprise** | ❌ **não divulgado** em nenhuma fonte (FRE, DFP, ITR, releases, planilhas, call) — impede afirmar "moat por switching cost"; é a lacuna mais relevante para uma tese de SaaS |
| **% exato de Claro + Vivo** | ❌ só ">10% cada" (FRE §1.5) |
| **Valor pago pela Friday (2024)** | ❌ nunca divulgado |
| **Margem / EBITDA por linha de receita** | ❌ a empresa declara **segmento único** (§21) |
| SG&A e CPV abertos **trimestralmente** | ❌ só a linha agregada por trimestre; abertura só anual (§4) |
| Receita por vertical (telecom, utilities…) | ❌ nunca divulgada; só o nº de clientes por vertical (FRE) |
| TPV por linha de negócio | ❌ o TPV divulgado cobre **apenas Pagamentos Digitais** |
| Split de Pagamentos (Digitais / White Label / Recarga) | ⚠ só em gráfico, sem números (release 2T26 s24) |
| Materiais do **Investor Day** | ✅ **Bemobi Day 2025 (jun) OBTIDO** → deep-dive em `fontes_bemobi/Outros_BMOB3/_RESUMO_Bemobi_Day_2025.md`; âncoras migradas p/ §17.3, §18.1, §19. ⚠ falta o **update de 19/11/2025** (se existir) → pedir a `ri@bemobi.com.br` |
| Datas dos relatórios sell-side | ❌ não publicadas |
| Balanço da Otello (caixa/outros ativos) | ❌ não verificado — afeta o cálculo de desconto |
| Contratos Claro/Vivo (prazo, exclusividade, change-of-control) | ⚠ FRE §1.15 não lido em detalhe — reler se a tese depender disso |

> **Regra:** nunca preencher nenhuma dessas linhas com estimativa sem marcar como estimativa.

---

## 24. NÚMEROS-ÂNCORA PARA O MODELO (Fase 4)

```
BASE DE VALUATION
  EBITDA normalizado 2025 ............... R$   213.054   (contábil, sem add-backs)
  EBITDA ajustado 2025 .................. R$   244.968   (headline da empresa)
  Receita harmonizada 2025 .............. R$   728.770
  Lucro p/ P/E (controladores) .......... R$   156.660    <- DFP AUDITADA (planilha: 156.665,3, ver 22.1d)
  FCF real 2025 ......................... R$    60.998

ESTRUTURA DE CAPITAL (2T26)
  Caixa + aplicações .................... R$   327.965
  Dívida bruta (BNDES) .................. R$    41.200    -> 0,17x EBITDA aj.  (+R$46 mm não sacados)
  Earn-out (debt-like) .................. R$   172.785
  Caixa líquido ajustado ................ R$   113.980
  Market cap ............................ R$ 1.990.000    (R$23,76/ação)
  Float de pagamentos (capital empregado) R$   200.119
  Capital de giro operacional ........... R$   306.697

DRIVERS
  TPV 2T26 .............................. R$ 3,9 bi       (run-rate ~R$15,6 bi)
  Take rate 2T26 ........................ 2,4%            <- VARIAVEL MAIS SENSIVEL
  Wallet penetration .................... 3,8% dos clientes / 1,9% dos setores
  Float / TPV ........................... ~5,1%           <- KPI de alerta do risco #2
  Minoritarios (Paytime 50,1%) .......... 13,2% do lucro consolidado (2T26)
  CAGR receita 3 anos (organico) ........ 9,4%
  CAGR receita 5 anos (com M&A) ......... 24,8%

MACRO (XP, jul/2026)
  Selic fim 2026 ........................ 14,0%   ·   IPCA 2026 ... 5,1%   ·   USDBRL ... ~5,00
  Receita internacional ................. 38,4% (FY25) / 29,0% (2T26)
```

### 24.1 🆕 EQUITY BRIDGE (take-private) — consolidação de ITR/DFP/FRE para o modelo

> **Por que este bloco existe:** os itens que movem **EV → equity do controlador** num take-private brasileiro
> estavam dispersos (dívida §10, earn-outs §10.5, contingências §13, ILP §14.3, minoritários §7.5). Aqui viram
> **um único input estruturado** para as abas `08_LBO`/`11_Returns` (Roteiro §11.6). Cada linha: valor · fonte ·
> tratamento no modelo · timing/status. Base: **2T26** (R$ mil salvo indicação em mm).

**(A) Ponte de dívida líquida — FATO (2T26):**
| Item | R$ mm | Fonte | Tratamento no modelo |
|---|---|---|---|
| (−) Dívida bruta (BNDES) | **41,2** | §10.3/§10.4 | dívida pré-existente; +R$46 mm **aprovados e não sacados** (tranche barata TR+2,20% p/ o S&U) |
| (−) Earn-outs (debt-like) | **172,8** | §10.5 | **passivo contratual** → dívida no *equity bridge* (Paytime 127,4 · Wave 19,6 · 7AZ 17,5) |
| (+) Caixa + aplicações | **328,0** | §10.1 | ⚠ partir de **R$114 mm de caixa líquido ajustado**, não R$328 bruto (regra de higiene §22/regra do método) |
| **= Caixa líquido AJUSTADO** | **≈114,0** | §10.3 | 328,0 − 41,2 − 172,8. **É o número que entra no S&U**, não o caixa bruto |

**(B) Ajustes específicos de take-private — entram no PREÇO / ESCROW (o que os modelos-referência não têm):**
| Ajuste | R$ mm | Fonte | Tratamento | Status |
|---|---|---|---|---|
| **Contingências possíveis (sem provisão)** | **102,4** | §13 (trib. 84,5 + cível 17,6 + trab. 0,3) | **escrow / ajuste de preço** em DD | fato (Nota 30 DFP) |
| ↳ das quais **auto de infração ágio Opera (2021–22)** | **52,6** | §13 | risco de caixa de curto prazo (tributo+multa+juros) | lavrado 11/07/2025 |
| **ILP liquidado em CAIXA (phantom)** | **8,2/ano** | §14.3 | desembolso real recorrente. **Planos em ações (2022 e 2024): sem aceleração automática** na mudança de controle; em reorganização, OPA ou fechamento de capital o Conselho ajusta "a seu livre critério"; desligamento sem justa causa = pro rata (FRE 2026 §8.4 (j)–(k), págs. 208–212 de 272) | **parcial:** o phantom em caixa não está no §8.4 do FRE. **[A PRODUZIR: contrato do programa phantom, DFP 2025 Nota 31 ou data room]** |
| **Minoritários Paytime (50,1% Bemobi)** | **13,2% do lucro** | §7.5 | linha obrigatória no *equity bridge* (consolidar a 50,1%, não 100%) | fato |
| **Prêmio de controle** | a definir | — | *output* do modelo (§11.4 "quanto posso pagar") | **[modelo — Fase 4]** |

> **🔑 Leitura para a tese:** o *equity bridge* da Bemobi tem **3 itens que um comprador de bolsa ignora e um dono
> privado precifica**: (i) os **R$172,8 mm de earn-outs** (que reduzem o caixa líquido de R$287 mm para R$114 mm);
> (ii) os **R$102,4 mm de contingências** sem provisão (escrow); (iii) o **ILP que acelera no controle**. Somados,
> são **~R$280 mm** de ajustes de preço — **~14% do market cap** — que o consenso de sell-side não desconta.
> **Está tudo na DFP/FRE e em nenhum relatório de bolsa.** Alimenta os slides da Tese 4 (estrutura do deal).

---

## 25. AUDITORIA ARITMÉTICA CONSOLIDADA — 224 testes

| Bloco (origem) | Testes | Resultado |
|---|---|---|
| Compêndio de agregados anuais (âncoras, CAGRs, margens, balanço, pontes) | 40 | ✅ 40 PASS |
| Abertura granular (CPV, SG&A, financeiro, dívida, earn-outs, ágio, contingências, remuneração, ILP, pontes, geografia, float) | 16 | ✅ 16 PASS |
| Séries trimestrais (segmentos, geografia, %, margens, DRE ajustada, CPV) | 150 | ⚠ **145 PASS / 5 falhas** (§22.1) |
| Balanço e fluxo de caixa trimestrais (float, DFC descumulada, ativo=passivo+PL) | 18 | ✅ 18 PASS |
| **TOTAL** | **224** | **219 PASS · 5 falhas documentadas** |

> **As 5 falhas não são erros deste documento — são erros da planilha da empresa** (§22.1): 4 no encadeamento da
> DRE de 2023/2024 e 1 no CPV do 4T25. Cada uma rastreada até a célula e virou pergunta para o RI. *Um teste que
> ninguém pode ver não vale nada.* Método da DFC descumulada (`trimestre = YTD_n − YTD_n−1`) validado somando os
> quatro trimestres de 2025 de volta e conferindo contra a coluna anual, linha por linha.

---

## 26. DISPONIBILIDADE DE DADOS PARA GRÁFICOS

*Mapa do que temos, do que precisa ser construído no modelo (Fase 4) e do que não existe. É insumo de dados — o
**plano de gráficos por função** (quais fazer e por quê) foi feito cruzando este mapa com os
`_RESUMO.md` das apresentações.*

**✅ Temos — dá para plotar hoje:** receita por segmento (empilhado, 2019–2T26, R$ e %) · receita por região ·
EBITDA + margem (barras + linha) · DRE ajustada completa com CAGR em 4 janelas · capex · timeline de 8 aquisições
+ IPO · cards de management · donut de estrutura acionária · trading comps · múltiplo histórico da própria ação ·
TPV e take rate trimestral · **TAM/SAM/penetração por vertical (§18.1 — Telco R$182 bi, Utilities R$212 bi, Educação R$178 bi)** · wallet penetration · landscape competitivo (7/10, 8/10) · **múltiplo mai/25 → jul/26 (re-rating, §17.3)** · preço vs. alvos
sell-side · estrutura de dívida BNDES · **composição de custos (CPV/SG&A linha a linha)** · remuneração da
administração · contingências · **float / capital de giro trimestral**.

**🔧 Precisa construir no modelo (Fase 4):** waterfall de decomposição da TIR · deal on a page · sources & uses ·
cap table pré/pós · entry × exit · matrizes de sensibilidade · cenários bear/base/bull · football field · fluxo
de caixa do vendedor (Otello) · unit economics por cliente.

**❌ Não existe — não plotar:** margem EBITDA por segmento (segmento único) · ROIC vs. peers · retenção/NRR/churn ·
curva de maturação de cliente · % exato de Claro+Vivo · split de Pagamentos com números · comps de transações no
setor. *Regra: nunca criar gráfico desta lista; se o formato exigir (ex.: margem por segmento), usar a única
abertura publicada (consolidado vs. ex-Paytime) e dizer que é a única disponível.*

---

## Apêndice — Checklist de migração (prova de que nada dos 4 arquivos se perdeu)

| Origem | Conteúdo | Onde ficou neste documento |
|---|---|---|
| `DADOS_BMOB3` §1 | Identificação | §1 (+ história do FRE) |
| `DADOS_BMOB3` §2 · `PARTE3` §34 | Crescimento e CAGR | §2 |
| `DADOS_BMOB3` §3 · `PARTE3` §35 · `PARTE2` §30 · `PARTE3` §36 | Receita, mix, trimestral, geografia | §3 |
| `PARTE2` §18-19 · `DADOS` §3.6 · `PARTE3` §39.1 | CPV e SG&A linha a linha, % da receita | §4 |
| `DADOS_BMOB3` §4 · `PARTE3` §37 | Margens e rentabilidade | §5 |
| `DADOS_BMOB3` §5 · `PARTE3` §38 | KPIs operacionais | §6 |
| `DADOS_BMOB3` §8 · `PARTE2` §27-28 · `PARTE3` §39 | QoE, pontes, DRE ajustada, minoritários, 4 cifras de lucro | §7 |
| `PARTE2` §20 | Resultado financeiro | §8 |
| `DADOS_BMOB3` §6 · `PARTE4` §44 | Fluxo de caixa divulgado × real, trimestral descumulado | §9 |
| `DADOS_BMOB3` §7 · `PARTE4` §45-46 · `PARTE2` §21-22 | Balanço, estrutura de capital, dívida, earn-outs, capital de giro | §10 |
| `DADOS_BMOB3` §7.3 · `PARTE2` §31 · `PARTE4` §43 | O *float* de pagamentos | §11 |
| `PARTE2` §24 | Intangíveis e ágio | §12 |
| `PARTE2` §23 | Contingências | §13 |
| `PARTE2` §25-26 · FRE §4/§8 | Management, conselho, remuneração, ILP | §14 |
| `DADOS_BMOB3` §9 · FRE §5-6 | Estrutura societária e governança, Otello | §15 |
| `DADOS_BMOB3` §10 · FRE §2 | M&A (8 aquisições) | §16 |
| `DADOS_BMOB3` §11 | Valuation e mercado | §17 |
| `DADOS_BMOB3` §12 | Setor | §18 |
| `DADOS_BMOB3` §13 | Guidance, dividendos, calendário | §19 |
| `DADOS_BMOB3` §14 · FRE §6-7 | Regulação e riscos declarados | §20 |
| `PARTE2` §29 | Margem por divisão (limites) | §21 |
| `DADOS_BMOB3` §15 · `PARTE3` §40 | Inconsistências (18) | §22 |
| `DADOS_BMOB3` §16 · `PARTE3` §42 | Lacunas | §23 |
| `DADOS_BMOB3` §17 | Números-âncora para o modelo | §24 |
| `DADOS` (40) · `PARTE2` §32 (16) · `PARTE3` §41 (150) · `PARTE4` §47 (18) | Auditoria (224 testes) | §25 |
| `PARTE2` §33 | Disponibilidade de dados para gráficos | §26 |
