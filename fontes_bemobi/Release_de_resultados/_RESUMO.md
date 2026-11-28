# Resumo — Releases de Resultados (BMOB3) · P2

**Status:** ✅ CONCLUÍDO — análise de os 3 releases de resultados (2T25, 4T25, 2T26).
**Consolidado em:** `analise/Roteiro_analise_bmob3_PEP.md` (a tese) · `DADOS_BMOB3.md` (os números — doc único, consolidado).
**Fontes:** `Release de Resultados 2T25.pdf` (21 p., 15/08/2025) · `4T25.pdf` (21 p., 20/03/2026) · `2T26.pdf` (23 p., 12/08/2026), em `fontes_bemobi/Release_de_resultados/`
**Método:** leitura integral dos 3 releases (texto via `tools/extract_pdf.py`); lentes: lente quality of earnings. *[classes: fato reportado = tabelas/textos do release; cálculo = marcado; julgamento = rotulado].*
**Base de tudo abaixo:** números **harmonizados e ajustados** (a Bemobi comenta nessa base; ver §3). Verificação: ✓ textual no release · ⚠ inconsistência · ✗ não divulgado.

> **O release fecha o que o P1 (decks) deixou em aberto:** valores absolutos em R$, magnitude dos add-backs, resultado financeiro linha a linha, split regional e alocação de capital. As reconciliações com o P1 estão na §6.

---

## 1. Mensagem da gestão e prioridades (por trimestre)

- **2T25 (CEO Pedro Ripper):** trimestre do **2º Investor Day** (realizado no 2T25 — *dado que resolve parte da lacuna do P7*: houve, sim, um investor day recente além do "Bemobi Day 2022"). Lançamento do **Grace** (pagamentos conversacionais AI-first, via WhatsApp, base LLM) e da parceria **Sabesp** (1º saneamento, 1º pacote completo). Foco: crescimento de Pagamentos + nova política de dividendos + M&A. (p3)
- **4T25:** "2025 consolidou o posicionamento como provedor de **pagamentos verticais**". Pagamentos+SaaS ~65% da receita; entrada no **B2B2B via Paytime** (consolidação a partir do 1T26); integração de **NuPay** e **Pix por biometria**. Anúncio (fato relevante 08/12/2025) de **payout de 100% do lucro de 2026**. (p2-3)
- **2T26:** "de uma companhia **com** pagamentos para uma companhia **de** pagamentos" — lançamento da nova marca; Pagamentos+SaaS ~70%; novos setores (Aegea, Vitru/FMU, Qualicorp, **Hapvida**, APSA/condomínios); combinação de métodos + **Livelo**. (p2-3)

## 2. Série trimestral consolidada (R$ mm, harmonizado/ajustado) — âncoras confirmadas

| Métrica | 2T25 | 4T25 | 2T26 | Fonte |
|---|---|---|---|---|
| **Receita líquida** | **175,1** | **199,2** | **227,3** | tabela p2 de cada release |
| Receita YoY (reportada) | +19,0% | +20,5% | +29,8% | idem |
| Receita YoY (FXN) | n/d (FX +4% *tailwind*) | +23% | +36% | p8 · p9 · p2 |
| Receita **orgânica** (ex-Paytime) | — | — | **200,8** (+15%; +20% FXN) | 2T26 p9 |
| Custo serviços prestados aj | 47,0 (+13,8%) | 56,0 (+18%) | 72,5 (+54%; org +21%) | p9 · p10 · p10 |
| **Lucro bruto aj** | **128,1** (+21%) | **143,2** (+21%) | **154,8** (+21%; org +12% → R$144) | p9 · p10 · p10 |
| Margem bruta | 73,2% | 71,9% | 68,1% (**71,7% ex-Paytime**) | p2 |
| Despesa op. aj | 68,2 (+18%) | 77,4 (+23%) | 75,4 (+10%; **org +3%**) | p10 · p10 · p10 |
| **EBITDA ajustado** | **59,9** (+24%) | **65,9** (+20%) | **79,4** (+33%; **org +24%**) | p2 |
| Margem EBITDA aj | **34,2%** | 33,1% | **34,9%** (**org/ex-Paytime 36,8%**) | p2 · p2 · p11 |
| Resultado financeiro | **+16,0** | +11,0 | **−2,3** | p10 · p11 · p11 |
| **Lucro líquido ajustado** | 38,8 (incl. swap) | 61,9 (incl. swap) | **45,2** (já ex-swap, nova def.) | p2 |
| Lucro líq. aj. **ex-swap** | **33,3** (−16%) | **60,8** (+31%) | 45,2 | p2 |
| Lucro líquido **contábil** | n/d | n/d | **33,2** (estável YoY) | 2T26 p12 |
| Margem líquida aj. | 22,2% | 31,1% | 19,9% | p2 |
| **Capex** | 14,8 (+17%) | 13,3 (−2%) | 14,7 (~flat) | p12 · p12 · p13 |
| **EBITDA-Capex (OCF proxy)** | **45,1** (+27%) | **52,5** (+27%) | **64,8** (+44%; org +33% → R$59,8) | p12 · p13 · p13 |
| Conversão de caixa | 75,3% | 79,7% | 81,5% (**org 80,9%**) | p12 · p13 · p13 |
| **Posição de caixa (fim)** | **~490** | **363** | **328** | p13 · p13 · p14 |
| TPV | 2,5 bi (+29%) | 3,1 bi (+36%) | 3,9 bi (**+54%; org +36%**) | p7 · p8 · p8 |

**Ano cheio (4T25 release):** Receita **2025 R$728,8 mm** (+20% vs R$607,5 mm 2024) ✓; Lucro bruto aj R$530,8 mm (mg 72,8%); Despesa op aj R$285,8 mm; **EBITDA aj R$245,0 mm** (mg 33,6%) ✅ *(a tabela do release traz R$250,0 mm — **erro de digitação do release**, confirmado no FRE §2.5; ver §6.3)*; Capex R$56,6 mm; OCF R$188,4 mm (conversão 76,9%); Lucro líq. aj. R$182,4 mm / ex-swap R$163,5 mm / **contábil atribuível R$156,7 mm**.

## 3. As bases de reporte e a harmonização M4U (o ponto mais técnico)

**Por que existe (Anexo IV / Disclaimer, todos os releases):** em 2021 a Bemobi comprou a **M4U**, cuja atividade de "**comércio**" (revenda de recarga) faz a empresa atuar como **principal** sob **CPC 47/IFRS 15** → contabilmente a receita e o custo entram **pelo valor bruto**, inflando receita e custo e distorcendo margem. Para comparabilidade, a Bemobi **harmoniza**: reporta apenas o **efeito líquido (a margem)** dessa operação. **Consequência prática:** os números **harmonizados** (todos os comentários dos releases) **diferem** dos entregues à CVM (visão contábil, Anexo I). *Isto é um ajuste de apresentação legítimo, mas a base contábil oficial é outra — o P4 (ITR/DFP) deve amarrar as duas.*

**Quatro bases a nunca misturar:** (1) **reportada** = harmonizada nominal; (2) **orgânica** = ex-Paytime (consolidada desde 1T26); (3) **FXN** = FX-neutro; (4) **contábil** = visão CVM (não harmonizada). Ex.: receita 2T26 = +29,8% reportada / +36% FXN / +15% orgânica / +20% orgânica FXN.

**Câmbio (⚠ corrigido no P3/FRE §1.7 — FY2025: internacional R$277,6 mm = 38,1%; o 2T26 cai a ~28% por efeito Paytime, que é 100% Brasil):** o FX **virou de vento a favor para vento contra** conforme o Real se valorizou — **2T25: +4%** (positivo); **4T25: ~−3 p.p.** (reportado +20% vs FXN +23%); **2T26: ~−6 p.p.** (reportado +30% vs FXN +36%). Geografias internacionais: México, Nigéria, Egito, Paquistão, Bangladesh, Marrocos, Ucrânia, LatAm. Split Brasil: **66% (4T25) → 72,3% (2T26)** — internacional caindo (Paytime é 100% Brasil e puxa o mix). *Corrige a nota preliminar de "~40% internacional".*

## 4. Drivers por segmento (o que puxou cada linha)

| Segmento | 2T25 | 4T25 | 2T26 | % receita (2T26) |
|---|---|---|---|---|
| **Pagamentos digitais** | +25,7% | +50% (FY +35%) | **+75%** (org +34%; digital +36% org) | **49,3%** |
| **SaaS** | +14,0% | +23% (FY +16%) | +21% | ~20,2% |
| **Microfinanças** | +27,1% | +6% (FY +10%) | +1% FXN | (em "Outros") |
| **Assinaturas Digitais** | +12,2% | −7% (FY +10%) | +5% FXN | (em "Outros") |
| Pagamentos + SaaS (combinado) | 58,3% | 64,7% | **69,5%** | — |

- **Pagamentos** é o motor: puxado por **ramp de clientes recentes** (Salta, Light, Copel, Enel Chile, NeoEnergia, Equatorial, Sabesp, educação) + **penetração em contas antigas** (Claro, telecom). Migração do mix eleva Pagamentos de 36,5% → 49,3% da receita em 4 trimestres.
- **SaaS** vem das aquisições sinérgicas (**7aZ, Agenda Edu, Wave**) + setups (Wave Tech, Grace IA); tese "entrar via SaaS e vender pagamentos".
- **Legado (Microfinanças + Assinaturas)** é volátil e cambial: Credit Score (México/Colômbia) cresce; antecipação de saldo/recarga encolhe; Assinaturas dependem de FX.
- **Take rate (2T26 p4):** queda sequencial explicada pela gestão por **(i) menor take rate da Paytime** e **(ii) entrada da Hapvida com mix muito concentrado em Pix**. *Confirma a tese de compressão de take rate pelo mix Pix.* ✅ **P5:** o take rate **é divulgado** (planilha, aba `KPIs` L12) — **1T26 2,8% → 2T26 2,4%** (−40 bps), e **3,2% no pico de 2023** (−25% em 3 anos).
- **Composição do CPV (custo, todos os releases):** (i) marketing a parceiros de mídia/apps; (ii) **revenue-share** a desenvolvedores de apps/jogos (legado); (iii) **processamento de pagamentos** — MDR à adquirente, chargeback, processamento de Pix; (iv) outros custos de venda.

## 5. Qualidade dos resultados — add-backs AGORA QUANTIFICADOS (fecha a lacuna do P1 §4.1)

| Add-back | 2T25 | 4T25 | 2T26 | Veredito (julgamento) |
|---|---|---|---|---|
| **ILP** (remuneração variável em ações) | **R$6,3 mm** | **R$6,0 mm** | **R$7,2 mm** | custo econômico recorrente (tipo stock-comp); ~3–4% do EBITDA aj — considerar no EBITDA normalizado |
| **M&A / custos de aquisição** | (incluso nos ajustes) | **R$7,9 mm** (Paytime+Celer) | (incluso) | **recorrente para serial acquirer** — 6+ aquisições; FY2025 ILP+M&A = **R$32,0 mm** |
| Amortização de intangível de aquisições | excluída do lucro aj. | idem | idem | recorre enquanto houver M&A; relevante p/ P/E vs. lucro contábil |
| Marcação a mercado do **swap** de ações | +R$5,5 (efeito no LL) | +R$1,1 | −R$5,2 | não operacional; volátil com o preço BMOB3; recompra de mai/26 reduziu o tamanho do swap |

**Conclusões de QoE (julgamento — validar no P4 com o Anexo IV/V):**
1. **A magnitude dos ajustes é material:** só ILP+M&A em 2025 somaram **R$32,0 mm**, ~13% do EBITDA aj. de R$245 mm. Tratar M&A como não recorrente **infla** o resultado de um roll-up.
2. **Mudança de definição do "Lucro Líquido Ajustado"** entre 2T25 (incluía swap; linha separada "ex-swap") e 2T26 (já exclui swap + amortização de intangível + M&A, líq. de impostos). O 2T26 restata o 2T25 para **R$34,7 mm** (vs. R$33,3 mm ex-swap antigo). **Comparabilidade quebrada** — usar sempre a mesma definição ao montar a série do modelo.
3. **Lucro contábil << ajustado:** no 2T26, contábil R$33,2 mm vs. ajustado R$45,2 mm (gap de R$12 mm, ~27%). O "colchão" de ajustes é grande; o valuation deve partir do número normalizado, não do headline ajustado.

## 6. Reconciliação e divergências com o P1 (apresentações)

1. **Margem EBITDA — RESOLVIDO:** confirmado que **34,2% é o 2T25**; o 2T26 é **34,9% reportado / 36,8% orgânico** (+270 bps org.; +70 bps c/ Paytime). Corrige a nota do README/Roteiro que trazia "34,2% (+270 bps)" para 2T26.
2. **Margem bruta — RESOLVIDO:** 73,2% (2T25) → 71,9% (4T25) → 68,1% reportado / **71,7% ex-Paytime** (2T26). Compressão orgânica de ~150 bps por **mix** (mais Pagamentos, que carrega MDR/Pix) + diluição da Paytime.
3. **✓ RESOLVIDO no P3 (FRE §2.5):** o FY2025 EBITDA aj. é **R$245,0 mm** — os **R$250,0 mm da tabela do release 4T25 (p2) são erro de digitação do próprio release**. Série oficial: 245,0 (2025) / 200,4 (2024) / 176,5 (2023).
4. **✓ RESOLVIDO no P3 (FRE §2.5):** os **R$161,3 mm** são o **lucro líquido contábil ANTES de minoritários** (base da reconciliação do EBITDA no FRE). Convivem: R$161,3 antes de minoritários · **R$156,7 atribuível aos controladores** · R$163,5 ajustado ex-swap · R$182,4 ajustado. *Para P/E, usar o atribuível aos controladores.*
5. **Capex 2T26:** deck s29 diz R$14,1 mm; release p13 diz **R$14,7 mm** (consistente com EBITDA aj R$79,4 − EBITDA-Capex R$64,8 = R$14,6 mm). Usar **R$14,7 mm**.
6. **✓ RESOLVIDO no P3 — "Celer" e mais uma:** a **Celer** (100%, **R$8,8 mm**, hoje *Bemobi Soluções de Pagamentos Ltda.*; gateway + gestão de POS) **e a "Friday" (2024**, gestão de pagamentos/Pix) **não constam** da lista de 6 aquisições do deck. **A lista real é de 8 aquisições** — reforça a crítica de QoE ao add-back de "custos de aquisição".

## 7. Alocação de capital e guidance

- **Dividendos/JCP:** 2T25 — R$58,5 mm (div. compl. 2024) + R$30 mm JCP; **2025 total ao acionista R$222,7 mm** (R$58,5 + R$30 JCP set + R$134,2 dez [R$42,2 JCP + R$32,2 div. intercalares + R$59,8 div. de reservas]). **2T26** — recompra **R$44 mm** + JCP **R$16 mm** (R$0,19/ação). **Política 2026: payout de 100%** (fato relevante 08/12/2025).
- **Dívida:** linha **BNDES Mais Inovação** de **R$66 mm** (1ª parcela líq. R$19 mm em jun/25); 10 anos, 3 de carência, **TR + 2,20% a.a.**, juros trimestrais.
- **Capital de giro:** consumo recorrente pela **operação de pagamento parcelado** (financiada com capital próprio; gestão alega **ROIC acima da média**) — R$24 mm no 4T25; ~R$10 mm no 2T25. Fator do FCF negativo.
- **Guidance:** lucro líquido **mínimo R$100 mm** em 2025 (para lastrear dividendos) → realizado **R$156,7 mm (156,7%)**. 2026 = payout 100%. Crescimento orgânico: **10 trimestres consecutivos** de alta anual de receita (2T26).

## Checklist de aceite
- [x] Ponte reportado → orgânico → FXN → ex-Paytime feita e explicada (§2, §3).
- [x] Harmonização M4U (Anexo IV) explicada (§3).
- [x] Impacto de FX quantificado por trimestre (§3).
- [x] Add-backs quantificados (ILP 6,3/6,0/7,2; ILP+M&A FY R$32 mm) — fecha lacuna do P1 (§5).
- [x] Divergências com P1 listadas e, onde possível, resolvidas (§6).
- [x] Valores absolutos de receita/EBITDA/lucro/caixa por trimestre (§2) — fecha lacuna do P1.

## Pendências (para P3/P4)
1. ~~Inconsistência FY2025 EBITDA aj e âncora lucro R$161 mm~~ → ✅ **RESOLVIDAS no P3/P4**: EBITDA aj. = **R$245,0 mm** (o R$250 é erro de digitação do release); R$161,3 mm = lucro **antes de minoritários** (controladores = R$156,7 mm).
2. **Take rate absoluto** (receita Pagamentos ÷ TPV) por trimestre → **P4/P5** (receita de Pagamentos em R$ está no Anexo IV, não no corpo).
3. **Aquisição Celer** (4T25) — o que é, tamanho, vertical → **P3/P4** (nota de combinação de negócios).
4. **Ponte contábil ↔ harmonizado ↔ ajustado** (magnitude do efeito M4U na receita/margem) → **P4 (Anexo IV/V)**.
5. **Receita por segmento em R$** (só temos %) e **receita internacional em R$** → **P4/P5**.
6. **Reconciliar posição de caixa** (R$490 → R$363 → R$328) com dívida bruta/líquida e earn-out da Paytime → **P4 (balanço)**.
