# Resumo — Planilhas de Resultados (BMOB3) · P5 · **MAPA DE DADOS**

**Status:** ✅ CONCLUÍDO — análise de as 2 planilhas de resultados de RI, incluindo as abas ocultas.
**Consolidado em:** `analise/Roteiro_analise_bmob3_PEP.md` (a tese) · `DADOS_BMOB3.md` (os números — doc único, consolidado).
**Fontes:** `Planilha de Resultados 4T25.xlsx` (8 abas) · `Planilha de Resultados 2T26.xlsx` (8 abas)
**Método:** mapeamento via `openpyxl` (valores calculados), incluindo **abas ocultas**; comparação célula a célula entre os dois arquivos para detectar *restatements*. Lentes: auditoria de planilha.

> 🏆 **Estes dois arquivos são o ativo de dados mais valioso do repositório.** A aba `KPIs` entrega a **série trimestral completa de 2019 a 2T26** já harmonizada — receita por segmento **em R$**, take rate, TPV, margens e lucro contábil. As abas de demonstrações vão até **2017** (9 anos). *É a base pronta do modelo — não precisamos redigitar nada dos PDFs.*

---

## 1. Inventário de abas

### `Planilha de Resultados 2T26.xlsx`
| Aba | Estado | Conteúdo | Períodos | Uso no modelo |
|---|---|---|---|---|
| `Menu` | visível | navegação | — | — |
| **`KPIs`** | visível | **69 linhas — o painel completo**: TPV, transações, assinaturas, **take rate**, receita/transação, ARPU, receita por região e por segmento (R$ e %), EBITDA aj., lucro aj., **lucro contábil**, capex, FCO, margens | **2019 → 2T26**, trimestral + anual | ⭐ **fonte primária do modelo** |
| **`DRE \| IS`** | visível | DRE ajustada detalhada (926 linhas) | **2017 → 2T26** | ⭐ projeção de receita/custo/despesa |
| **`DRE I IS (Harm)`** | visível | **DRE com a linha "Harmonização M4U" explícita por trimestre** (910 linhas) | 1Q21 → 2T26 | ⭐ **a ponte contábil↔harmonizado** |
| **`BP \| BS`** | visível | Balanço completo (1.021 linhas) | 2017 → 2T26 | ⭐ capital de giro, float, dívida |
| **`DFC \| CFS`** | visível | Fluxo de caixa completo (1.035 linhas) | 2017 → 2T26 | ⭐ FCF real |
| `DRE Harmonizada` | **OCULTA** | ponte didática Contábil → Reclassificado → Harmoniz. M4U → Ajuste → Ajustado (2T24 e 2T23) | 2 trimestres | metodologia |
| `One Bemobi (2)` | **OCULTA** | série interna com **taxonomia antiga**: Apps · PaaS · Finance NanoCredits · Finance Payments; receita LTM e anualizada | 1Q20 → 2T26 | histórico de segmentos |

### `Planilha de Resultados 4T25.xlsx`
Mesma arquitetura, nomes anteriores: `Capa` · **`Principais Indicadores`** (=KPIs) · `Demonstração de Resultados` · `Balanço Patrimonial` · `Fluxo de Caixa` · `DRE Harmonizada_new` · + as mesmas 2 abas ocultas.
> A estrutura é **estável entre versões** — ótimo: o modelo pode ser atualizado a cada trimestre trocando a fonte.

---

## 2. ⚠ CORREÇÃO DE UM ERRO MEU NO P4 — o take rate é divulgado, e eu calculei errado

**No P4 estimei o take rate do 2T26 em ≈2,87%. Está errado. O valor real, divulgado pela própria empresa na linha 12 da aba `KPIs`, é 2,4%.**

**Por que errei:** usei como numerador **toda** a receita de "Pagamentos" (49,3% × R$227,3 mm = R$112,0 mm). Mas a linha de Pagamentos contém **três componentes** (release 2T26, s24): *Pagamentos Digitais* + *Paytime White Label* + *Distribuição de Recarga Física*. O TPV mede **apenas os Pagamentos Digitais**. O numerador correto é ~R$93,6 mm (0,024 × 3.900), e a diferença de ~R$18,4 mm é White Label + recarga física — receita **sem** TPV correspondente.
> **Lição para o modelo:** nunca dividir a receita agregada de Pagamentos pelo TPV. Modelar as três sub-linhas separadamente.

### 🚨 A série revela um DECLÍNIO ESTRUTURAL de take rate — não um ruído trimestral

| Ano | 1T | 2T | 3T | 4T | **Ano** |
|---|---|---|---|---|---|
| 2022 | 2,9% | 2,9% | 3,0% | 3,1% | **3,0%** |
| 2023 | **3,2%** | **3,2%** | 3,0% | 2,7% | **3,0%** |
| 2024 | 2,7% | 2,6% | 2,5% | 2,5% | **2,6%** |
| 2025 | 2,6% | 2,5% | 2,5% | 2,8% | **2,6%** |
| 2026 | 2,8% | **2,4%** | — | — | — |

**Leitura (julgamento):**
- Do pico de **3,2%** (1T/2T23) para **2,4%** (2T26): **−25% em 3 anos**. O risco "compressão de take rate" da nossa matriz **não é prospectivo — já se materializou**.
- A queda sequencial **2,8% → 2,4% no 2T26 (−40 bps, −14% QoQ)** confirma exatamente o que a gestão explicou: menor take rate da Paytime + entrada da **Hapvida** com mix concentrado em **Pix**.
- **Mecânica econômica:** o TPV cresce **+54%** enquanto o take rate cai — a receita de pagamentos cresce, mas **cada real transacionado rende menos**. Se o take rate seguir para ~2,0%, o TPV precisa crescer ~20% só para manter a receita. **Esta é a variável mais sensível do modelo — deve ser o eixo da análise de sensibilidade.**

---

## 3. 🔓 Pendência resolvida: receita por segmento **em R$** (aberta desde o P1)

| (R$ mil) | 2023 | 2024 | 1T25 | 2T25 | 3T25 | 4T25 | **2025** | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|---|---|
| **Pagamentos** | 186.094 | 211.592 | 62.008 | 63.961 | 73.825 | 86.127 | **285.920** | 109.753 | **111.974** |
| **SaaS** | 119.385 | 134.516 | 35.615 | 38.179 | 39.736 | 42.768 | **156.296** | 44.566 | **46.131** |
| **Microfinanças** | 69.333 | 72.084 | 16.658 | 21.439 | 20.908 | 20.157 | **79.162** | 19.711 | **20.545** |
| **Assinaturas** | 166.390 | 189.304 | 52.722 | 51.507 | 53.026 | 50.137 | **207.392** | 47.957 | **48.690** |
| **Receita líquida aj.** | 541.202 | 607.495 | 167.002 | 175.085 | 187.494 | 199.188 | **728.770** | 221.986 | **227.341** |
| *Pagamentos % do total* | 34,4% | 34,8% | 37,1% | 36,5% | 39,4% | 43,2% | *39,2%* | 49,4% | **49,3%** ✓ |
| *SaaS % do total* | 22,1% | 22,1% | 21,3% | 21,8% | 21,2% | 21,5% | *21,4%* | 20,1% | **20,3%** ✓ |
| *Assinaturas % do total* | 30,7% | 31,2% | 31,6% | 29,4% | 28,3% | 25,2% | *28,5%* | 21,6% | **21,4%** |

**Por região (R$ mil):** 2T26 Brasil **161.382 (71,0%)** / Internacional **65.958 (29,0%)**. FY2025 Brasil **449.246 (61,6%)** / Internacional **279.524 (38,4%)**.
> ⚠ Diferença pequena vs. FRE (451,2/277,6): a planilha **exclui a receita da Bemobi Ukraine** (nota 1: contraparte relacionada, receita originalmente intragrupo). Divergência de ~R$2 mm — imaterial, mas registrar a convenção.

**🚨 Achado — o legado está encolhendo em termos ABSOLUTOS, não só relativos:**
Assinaturas: 4T25 R$50.137 → 1T26 R$47.957 → 2T26 R$48.690. E as **transações** caem forte: 319,7 mm (2023) → 265,6 (2024) → 233,3 (2025) → **anualizado ~210 mm em 2026** (−34% vs. 2023). A **receita por transação** sobe (R$0,217 → R$0,340) por mix de Credit Score, mas não compensa o volume. *No modelo, projetar o legado em **declínio absoluto**, não em estabilidade.*

---

## 4. 🚨 *Restatements* detectados entre os dois arquivos (pendência #9 resolvida)

Comparando os **mesmos períodos** nas duas planilhas:

| Métrica (FY2025) | Planilha 4T25 | Planilha 2T26 | Diferença |
|---|---|---|---|
| Receita líquida aj. | 728.769,8 | 728.769,8 | 0 ✓ |
| EBITDA ajustado | 244.967,3 | 244.967,5 | 0 ✓ *(reconfirma **R$245,0 mm**, nunca 250)* |
| **Lucro Líquido Ajustado** | **182.389,4** | **170.138,9** | **−12.250,4** ⚠ |
| **Lucro Líquido Contábil** | **161.262,0** | **156.665,3** | **−4.596,7** ⚠ |

### 🔑 Isto explica a origem exata do "R$161 mm" do deck
A diferença de **−R$4.596,7** no lucro contábil é **exatamente a participação dos não controladores de 2025** (R$4.602 na DFP, dif. de arredondamento). Ou seja:
- A planilha **4T25** rotulava "Lucro Líquido Contábil" = **consolidado, antes de minoritários** (R$161.262).
- A planilha **2T26** mudou a convenção para **atribuível aos controladores** (R$156.665).
- **Mas o deck do 2T26 (slide 5) ainda exibe o R$161 mm da convenção antiga** → **o deck está internamente inconsistente com a própria planilha do mesmo trimestre**. *Achado de auditoria — nenhum outro grupo deve ter percebido.*

**Lucro Ajustado — três definições coexistentes para 2025:** R$182,4 mm (antiga, com swap) · **R$170,1 mm (nova, planilha 2T26)** · R$163,5 mm ("ex-swap" do release 4T25). **Para o modelo, padronizar na definição nova (R$170,1 mm) e recalcular toda a série a partir da planilha 2T26.**

---

## 5. 🔓 Prova documental do achado central do P4

A nota de rodapé da aba `KPIs` (célula B61) é explícita:

> **"(2) Fluxo de Caixa Operacional = EBITDA Ajustado − Capex"**

Isto **confirma por escrito** a crítica do P4 §5: o que a empresa chama de "Fluxo de Caixa Operacional" e a "Conversão de Caixa (FCO/EBITDA)" de 76,9%–81,5% **não é fluxo de caixa operacional** — é EBITDA menos capex, **sem capital de giro e sem impostos**. O FCF real (DFC auditada) foi **R$61,0 mm em 2025**, conversão real de **24,9%**.
> *Agora temos a citação da própria empresa para sustentar o ponto no deck — é um argumento factual, não uma opinião.*

**Série da "conversão de caixa" divulgada:** 2023 72,3% · 2024 73,9% · 2025 76,9% · 1T26 82,2% · 2T26 81,5%. *Tendência de alta que reflete capex controlado, não geração de caixa real.*

---

## 6. As abas ocultas

**`DRE Harmonizada` (oculta)** — ponte didática em 5 colunas para 2T24 e 2T23:
`Contábil → Reclassificado → Harmoniz. M4U → Ajuste → Ajustado`. Ex.: **2T24 receita contábil R$364,51 mm − R$217,35 mm (harmonização) = R$147,16 mm ajustada.**
A **nota (3)** confirma o que deduzi no P4 §1: *"os valores de pessoal que constam na linha de custo de serviços prestados foram reclassificados para despesas gerais e administrativas, assim como a depreciação e amortização"* — **é por isso que a margem bruta "ajustada" (72,8%) é tão maior que a contábil (25,7%)**: além da harmonização, ela **exclui pessoal e D&A do CPV**.

**`One Bemobi (2)` (oculta)** — série interna 1Q20→2T26 com a **taxonomia antiga**: `Apps` (=Assinaturas) · `PaaS` (=SaaS) · `Finance NanoCredits` (=Microfinanças) · `Finance Payments` (=Pagamentos). Traz **receita LTM e anualizada**. Mostra o salto de *Finance Payments* de R$1,93 mm (3T21) para **R$29,55 mm (4T21)** — o momento da consolidação da **M4U**.

**`DRE I IS (Harm)` (visível)** — a mais útil das três: linha **"Harmonização M4U"** explícita **para cada trimestre desde 1T21** (ex.: 4T21 −160,7; 1T22 −243,5; 2T22 −237,7). *Não precisamos mais reconstruir a ponte manualmente como fiz no P4 — ela está pronta aqui, trimestre a trimestre.*

---

## 7. 🗺️ Mapa de dados para o modelo (Fase 4)

| Necessidade do modelo | Aba | Linha | Período |
|---|---|---|---|
| Receita líquida ajustada (histórico) | `KPIs` | **18** | 2019→2T26 |
| Receita por segmento (R$) | `KPIs` | **26–29** | 2019→2T26 |
| Receita por região (R$) | `KPIs` | **20–21** | 2019→2T26 |
| **TPV** | `KPIs` | **8** | 1T22→2T26 |
| **Take rate** | `KPIs` | **12** | 1T22→2T26 |
| Transações / Assinaturas / ARPU | `KPIs` | 9, 10, 14 | 2019→2T26 |
| EBITDA ajustado + margem | `KPIs` | 36, 43 | 2019→2T26 |
| Lucro ajustado / **contábil** | `KPIs` | 37, **38** | 2019→2T26 |
| Capex | `KPIs` | 39 | 2019→2T26 |
| DRE linha a linha | `DRE \| IS` | 6–16+ | 2017→2T26 |
| **Ponte de harmonização M4U** | `DRE I IS (Harm)` | **7, 10** | 1T21→2T26 |
| Balanço (float, caixa, dívida) | `BP \| BS` | 7–17, 20+ | 2017→2T26 |
| **FCF real** | `DFC \| CFS` | 5–40+ | 2017→2T26 |

**Convenções a fixar antes de modelar:**
1. Usar **sempre a planilha 2T26** como fonte (a 4T25 tem a convenção antiga de lucro).
2. **Lucro contábil = atribuível aos controladores** (R$156,7 mm em 2025) — nunca o consolidado.
3. **Deduzir minoritários** explicitamente (Paytime é 50,1%).
4. **Não usar** "FCO" da planilha como fluxo de caixa — construir o FCF real a partir de `DFC | CFS`.
5. Modelar **quatro linhas de receita separadas** + as três sub-linhas de Pagamentos.

---

## Checklist de aceite
- [x] Todas as 16 abas (8+8) descritas, **incluindo as 2 ocultas de cada arquivo**.
- [x] Diferença reportada × harmonizada explicada — e localizada a aba que a entrega pronta.
- [x] Lista das séries prontas para o modelo com localização exata (aba!linha) — §7.
- [x] **Take rate**: série completa obtida e **erro do P4 corrigido**.
- [x] **Receita por segmento em R$**: pendência do P1/P2/P4 resolvida.
- [x] *Restatements* detectados e explicados (§4).

## Pendências (para P7/P8)
1. **Definir premissa de take rate** para o modelo — a variável mais sensível. Precisa de visão do sell-side sobre o piso (→ **P7**).
2. **Corrigir o Roteiro §5 e o P4 §7** com o take rate correto (feito nesta rodada).
3. **Segmentar a receita de Pagamentos** em Digitais / Paytime White Label / Recarga Física — os % só aparecem em gráfico no release 2T26 s24 → estimar ou buscar no 3T26.
4. **Bemobi Ukraine**: entender a exclusão (nota 1 da aba KPIs) → **P7**.
