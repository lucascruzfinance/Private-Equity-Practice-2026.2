# Resumo — Apresentações de Resultados (BMOB3) · P1

**Status:** ✅ CONCLUÍDO — análise das **4** apresentações de resultados (2T25, 4T25, **1T26**, 2T26).
**Consolidado em:** `analise/Roteiro_analise_bmob3_PEP.md` (a tese) · `DADOS_BMOB3.md` (os números — doc único, consolidado).
**Fontes:** `Apresentação de Resultados 2T25.pdf` (14 slides) · `4T25.pdf` (15) · **`1T26.pdf` (23)** · `2T26.pdf` (33), todas em `fontes_bemobi/Apresentacao_de_resultados/`
**Nota de ordem temporal:** o exercício da Bemobi tem o **1T26 entre o 4T25 e o 2T26** — a série trimestral completa (com os valores absolutos em R$ mil) está no `DADOS_BMOB3.md §3.2/§5.2`, onde a coluna **1T26 já está preenchida**. Este bloco (§4.2) traz a leitura crítica do deck do 1T26 e as **novidades estratégicas** que ele introduz.
**Método:** leitura integral dos 3 decks (texto extraído via `tools/extract_pdf.py`); lentes: lente quality of earnings sobre os *add-backs* (§4.1).
**Convenção de bases (CRÍTICA):** a Bemobi reporta em até 4 bases — **reportada** (nominal, inclui Paytime desde dez/2025) · **orgânica** (ex-Paytime) · **FXN** (FX-neutro, exclui variação cambial) · **ex-Paytime**. *Cada número abaixo indica a base.*
**Legenda de verificação:** ✓ valor textual no slide (rastreável) · ◔ só em gráfico (valor não textual — confirmar em P2/P4/P5) · ✗ não divulgado.

---

## 1. O que a Bemobi faz (linguagem simples)

A Bemobi é uma **plataforma que junta software (SaaS) e pagamentos** para ajudar **empresas de serviços recorrentes essenciais** (telecom, água/energia, educação, saúde, condomínios) a **cobrar seus clientes finais todo mês de forma digital**. Em vez de a empresa-cliente montar seu próprio checkout, régua de cobrança, Pix, cartão, conciliação e antifraude, ela contrata a Bemobi como **infraestrutura white-label** que faz a jornada ponta a ponta — do canal de cobrança (app, web, WhatsApp, central) até a liquidação e reconciliação (2T26 s10).

**A tese de posicionamento (2T26 s4, s8):** a Bemobi está deixando de ser "uma empresa **com** pagamentos" para ser "uma empresa **de** pagamentos". O rebrand de 2026 consolida ~5 anos e 6 aquisições numa **plataforma única**; segundo a gestão, "a história agora reflete o P&L" (s8) — Pagamentos + SaaS já são ~70% da receita (s6).

**Modelo B2B2C e, desde a Paytime, B2B2B (2T26 s8, 4T25 s7-s8):** o cliente direto é a empresa (B2B); o volume vem dos consumidores dela (…2C). Com a Paytime, entra também o canal B2B2B (Bemobi → software/distribuidor/banco → milhares de PMEs).

---

## 2. Segmentos / linhas de receita

A empresa comunica **duas linhas estratégicas em ascensão (Pagamentos, SaaS)** e um bloco legado em queda relativa. Peso na receita líquida consolidada do **2T26 (s6, nota 1): Pagamentos 49,3% + SaaS 20,3% ≈ 70%; Outros ~30%** ✓.

| Segmento | O que é | Como monetiza | Peso 2T26 | Crescimento (base) |
|---|---|---|---|---|
| **Pagamentos Digitais** (Bemobi Pay) | orquestração de cobrança recorrente: checkout, Pix/cartão/carteiras, multi-adquirência, captura/retentativa, recorrência, split, liquidação e conciliação (2T26 s10) | **take rate sobre o TPV** | **49,3%** ✓ | **+34% org.** / **+75% c/ Paytime**; *pagamentos digitais* +36% org. / +53% c/ Paytime (2T26 s24) ✓ |
| **SaaS** | camadas de engajamento/CX e cobrança para o backoffice (integração com ERPs/CRMs/billing); ativos: 7aZ (ISPs), Agenda Edu (educação), Wave (CX) | assinatura/licença | **20,3%** ✓ | **+21% YoY** (2T26 s24, s32) ✓ |
| **Outros / Legado** (Assinaturas Digitais/Engajamento + Microfinanças + distribuição de recarga física) | apps por assinatura, microcrédito/scoring via telecom, recarga | assinatura / por transação | **~30%** ✓ | participação em queda; Microfinanças havia repicado +27% no 2T25 (s10) |

**Herança dos segmentos (2T25 s6-s7):** o deck do 2T25 detalhava **4 soluções de negócio** — Pagamentos (Bemobi Pay), SaaS/Assinaturas Digitais, Microfinanças e Digital/Engajamento — com contagem de clientes por solução (629 / 1.462 / 34 / 117 operadoras) ◔ *(extração com colunas embaralhadas — confirmar rótulos exatos no Release 2T25, P2)*.

---

## 3. KPIs operacionais (definição + série)

> **Definições (glossário):**
> - **TPV** (*Total Payment Volume*): volume financeiro de pagamentos processado (recarga digital, contas, adiantamento de saldo/voz/dados). É o "motor" da receita de Pagamentos.
> - **Take rate**: receita de Pagamentos ÷ TPV. Mede quanto a Bemobi captura de cada R$ transacionado. *Valor absoluto não divulgado nos decks* ✗ — calcular em P4/P5.
> - **Wallet penetration** (2T26 s18): fração do TPV do cliente que a Bemobi captura hoje.
> - **Conversão de caixa**: OCF ÷ EBITDA aj., com **OCF = EBITDA aj. − Capex** (2T26 s29; asset-light).
> - **Licenças Ativas / Assinaturas pagas / Transações de Microfinanças:** KPIs de volume das linhas legadas (2T25 s7).

| KPI | 2T25 | 4T25 | 2T26 | Fonte |
|---|---|---|---|---|
| **TPV (Pagamentos Digitais)** | **R$2,5 bi** ✓ | **R$3,1 bi** ✓ | **R$3,9 bi** ✓ | 2T25 s14 · 4T25 s14 · 2T26 s22 |
| TPV — crescimento YoY | +29% (rep.) ✓ | +36% (rep./FXN) ✓ | **+54% rep.** / **+36% org.** ✓ | idem s14/s22/s32 |
| TPV run-rate anualizado | — | — | ~**R$15,6 bi** (2,6× vs R$6,0 bi FY22; CAGR 27%) ✓ | 2T26 s6 |
| Take rate | ◔ | ◔ (gráfico s3) | ◔ | não textual — calcular P4/P5 |
| Wallet penetration | ✗ | ✗ | **~3,8%** do TPV dos clientes atuais; **~1,9%** do TPV total dos setores ✓ | 2T26 s18 |
| Conversão de caixa (OCF/EBITDA aj.) | **~75%** ✓ | **~80%** ✓ | **81,5% org.** (~80,9% c/ Paytime) ✓ | 2T25 s12/s14 · 4T25 s12 · 2T26 s29 |
| Clientes ativos (base legada) | 1.589 (+75) ✓ | — | — | 2T25 s3 |
| Licenças ativas / Assinaturas pagas / Transações microfin. | 9,2 mi / 26,7 mi / 58,2 mi ✓ | ✗ | ✗ | 2T25 s7 |

> ⚠ **Não divulgados** (pendência recorrente): **churn, retention/NRR, ARPU, número de RGUs pagantes por linha nova**. Sem esses KPIs, "moat por switching cost" fica sem prova quantitativa — ver §Pendências.

---

## 4. Financeiro por trimestre (SEMPRE indicar a base)

**Crescimento de receita — quatro leituras do 2T26 (s23-s24, s32):**

| Base | Receita total | Pagamentos (total) | Pagamentos digitais | SaaS |
|---|---|---|---|---|
| **Orgânica FXN** | **+20%** ✓ | — | — | — |
| **Orgânica reportada** | **+15%** ✓ | +34% ✓ | +36% ✓ | +21% ✓ |
| **Com Paytime FXN** | **+36%** ✓ | — | — | — |
| **Com Paytime reportada** | **+30%** ✓ | +75% ✓ | +53% ✓ | +21% ✓ |

**Margens e resultado — série (valores absolutos ◔ só em gráfico; percentuais ✓):**

| Métrica | 2T25 | 4T25 | 2T26 | Fonte |
|---|---|---|---|---|
| Receita bruta/líq. — cresc. YoY | +19% bruta ✓ | +20% rep. / +23% FXN ✓ | +15% org. rep. / +20% org. FXN ✓ | s10/s14 · s10/s14 · s23-s24 |
| Margem bruta | +130 bps YoY ✓ (~ )◔ | +30 bps YoY ✓ | **68,1% rep. / 71,7% ex-Paytime** (vs ~73,2% 2T25) ✓ | s11 · s11 · s26 |
| Lucro bruto — cresc. | +21% YoY ✓ | +21% YoY ✓ | +12% org. / +21% c/ Paytime ✓ | s11/s11/s26 |
| OPEX aj. — cresc. | +18% YoY ✓ | +23% YoY (desp. adm.) ✓ | +3% org. / +10% c/ Paytime ✓ | s11/s11/s27 |
| **EBITDA ajustado (R$)** | **R$60 mm** ✓ | **R$66 mm** ✓ | ◔ | s14 · s14 · s28 |
| EBITDA aj. — cresc. | +24% YoY ✓ | +20% YoY ✓ | **+24% org. / +33% c/ Paytime** ✓ | s11/s14 · s11/s14 · s28 |
| **Margem EBITDA aj.** | **~34,2%** (>34%, +140 bps) ✓ | ~34% (−20 bps) ✓ | **36,8% ex-Paytime / 34,9% c/ Paytime** (+270 bps org.; +70 bps c/ Paytime) ✓ | s11 · s11 · s28 |
| **Lucro líq. aj. ex-swap (R$)** | ◔ (−16% YoY) ✓ | **R$61 mm** (+31% YoY) ✓ | ◔ (+30% YoY; margem **19,8%**) ✓ | s12 · s12/s14 · s30 |
| OCF (EBITDA−Capex) | **R$45 mm** (+27%) ✓ | **R$53 mm** (+27%) ✓ | **R$44 mm** ✓ | s12 · s12 · s31 |
| Capex | disciplinado ◔ | disciplinado ◔ | **R$14,1 mm** (~estável) ✓ | s12 · s13 · s29 |
| FCF do trimestre | **−R$28 mm** ✓ | **−R$112 mm** ✓ | **−R$21 mm** ✓ | s13 · s13 · s31 |

> **Valores absolutos de receita líquida trimestral (R$ mm) NÃO aparecem no texto dos decks** (só em gráfico) ◔ → obter em **Release (P2)** e **Planilha (P5)**.
> **Âncoras de 5 anos (2T26 s5, base FY 2020→2025):** Receita **R$241→R$728,8 mm** (3×, CAGR 25%) ✓; EBITDA aj. **R$93→R$245,0 mm** (2,6×, CAGR 21%) ✓ *(confirmado no FRE §2.5 — P3)*; Lucro líq. **R$40→R$161,3 mm** (4×, CAGR 32%) ✓ *(= lucro **antes de minoritários**; o atribuível aos controladores é R$156,7 mm — P3 §0.2)*; Dividendos **R$467 mm** desde o IPO (incl. recompra; 55% dos recursos líq. do IPO) ✓; captação líq. do IPO **R$850 mm** ✓.

**⚠ Itens de reconciliação (fechar em P2/P4):**
1. **Margem bruta caiu** de ~73,2% (2T25) para 71,7% ex-Paytime (2T26) — compressão orgânica de ~150 bps apesar de lucro bruto +12%. Confirmar o driver (mix Pagamentos, custo de adquirência) no Release 2T26.
2. **Rótulo da margem EBITDA:** 34,2% é a base **2T25**; o 2T26 é **36,8% ex-Paytime / 34,9% consolidado**. (Corrige a nota preliminar do README que trazia "34,2% +270bps".)
3. **Conversão de caixa** 2T26: **✓ P2 resolveu** — **81,5% orgânico** e **80,9% ex-Paytime** são ambos reais (não rounding): a Paytime tem conversão levemente menor. (2T25 75,3% → 4T25 79,7% → 2T26 81,5%.)
4. **Lucro líq. aj. ex-swap:** **✓ P2 resolveu** — 4T25 ex-swap **R$60,8 mm (+31%)**; o "+30%" era outra métrica. Atenção: a **definição de "Lucro Líquido Ajustado" mudou** entre 2T25 (incluía swap) e 2T26 (já exclui) — ver P2 §5.2.

---

## 4.1 Qualidade dos Resultados — registro de *add-backs* (lente quality of earnings)

> **Por que esta seção existe:** a Bemobi comunica **EBITDA Ajustado** e **Lucro Líquido Ajustado ex-swap**, não os números contábeis. Um analista de PE precisa saber **o que foi excluído** e se cada ajuste é de fato não recorrente — porque "ajustado" pode inflar o resultado. Fonte: notas de rodapé de todos os 3 decks (2T25 s11/s12; 4T25 s11/s12; **2T26 s28 e s30**). *[classe: fato reportado = a definição; julgamento do analista = o veredito].*

**O que a empresa exclui, e o veredito crítico:**

| Add-back | Excluído de | O que é | Recorrente? — veredito | Magnitude em R$ |
|---|---|---|---|---|
| **Reestruturação** | EBITDA aj. e Lucro aj. | despesas de reorganização | Geralmente não recorrente — **mas** reestruturação repetida ano após ano vira bandeira amarela; checar frequência | ◔ não no deck → **P4/P2** |
| **Custos de novas aquisições** | EBITDA aj. e Lucro aj. | advogados, banqueiros, integração de M&A | **⚠ Recorrente disfarçado:** a Bemobi fez **6 aquisições** (2T26 s7) e é *serial acquirer* — para uma tese de roll-up, esse custo é parte do modelo, não um one-off | **✓ P2:** M&A 4T25 R$7,9 mm; **ILP+M&A FY2025 R$32 mm** (~13% do EBITDA aj.) |
| **Plano de Incentivo de Longo Prazo (ILP)** | EBITDA aj. e Lucro aj. | remuneração de longo prazo de executivos (tipo *stock-comp*) | **⚠ Custo econômico real:** muitos analistas o mantêm no EBITDA normalizado; excluí-lo favorece a margem | **✓ P2:** 2T25 R$6,3 · 4T25 R$6,0 · 2T26 R$7,2 mm |
| **Amortização de intangível de aquisições** | Lucro aj. (não do EBITDA) | amortização não caixa do preço pago acima do valor contábil | Não caixa e padrão excluir — **mas**, como *serial acquirer*, recorre; relevante para P/E vs. lucro contábil | ◔ → **P4** |
| **Resultado do *swap* de ações (ex-swap)** | Lucro aj. | efeito não operacional da operação de *swap* de ações | Financeiro/não operacional; a **recompra de R$44 mm no 2T26 "reduziu materialmente" o swap** (s31) — entender a mecânica | ◔ → **P2/P4** |
| **Harmonização M4U (desde 2021)** | Margem bruta, EBITDA e Lucro | ajuste contábil de harmonização pós-aquisição da M4U (Anexo IV do Relatório) | Muda a **base de comparabilidade** desde 2021 — não é add-back de "qualidade", mas afeta toda série; entender direção/magnitude | ◔ → **P2 (Anexo IV) / P4** |

**Conclusões de QoE (julgamento do analista — validar em P4):**
1. **Os decks divulgam apenas os números *ajustados*** — EBITDA e lucro **contábeis** não aparecem no texto dos decks ◔. **✓ Parcialmente resolvido no P2:** o release 2T26 revela lucro **contábil R$33,2 mm** vs. ajustado R$45,2 mm (gap ~27%) e a magnitude dos ajustes (ILP+M&A FY2025 R$32 mm, ~13% do EBITDA aj.). Falta a ponte completa contábil→harmonizado→ajustado por trimestre → **P4 (Anexo IV/V)**.
2. **O maior risco de qualidade é o par "custos de aquisição" + "amortização de intangível de aquisições"**: numa empresa que cresce comprando, tratá-los como não recorrentes **superestima** a lucratividade recorrente. Teste no P4: recalcular margem EBITDA e lucro **incluindo** esses itens e ver quanto a tese perde.
3. **ILP** deve entrar no EBITDA "econômico" de referência para valuation (evita comprar barato uma margem que ignora custo de pessoal de verdade).
4. Nada disso invalida a tese — apenas **calibra** os números que vão para o modelo. É exatamente o tipo de rigor que separa a nossa análise das demais.

---

## 4.2 🆕 1T26 — leitura crítica do deck (23 slides)

> **Onde encaixa:** trimestre **entre 4T25 e 2T26**. Confirma a tese de aceleração e **introduz uma unidade de negócio nova**. Base declarada em cada número (a Bemobi mantém as 4 leituras: orgânica / com Paytime / FXN / ex-Paytime).

**Financeiro — as leituras do 1T26 (todas YoY):**

| Métrica | Orgânico | Com Paytime | Margem (ex-Paytime / reportada) | Fonte |
|---|---|---|---|---|
| **Receita líquida** | **+20%** (FXN +22%) ✓ | **+33%** (FXN +35%) ✓ | — | s13, s14 |
| Pagamentos (total) | **+41%/+42%** ✓ | — | — | s14, s22 |
| *Pagamentos digitais* | **+60%** (ex-recargas físicas e white-label Paytime) ✓ | — | — | s14 |
| SaaS | **+24%** ✓ | — | — | s14 |
| **Margem bruta** | **+18%** (lucro bruto) ✓ | +25% ✓ | **71,2% ex-P / 68,2% rep.** (vs 72,5% 1T25) ✓ | s16 |
| OPEX ajustado | **+12%** ✓ | +19% ✓ | — | s17 |
| **EBITDA ajustado** | **+24%** (+110 bps) ✓ | +32% (−30 bps) ✓ | **35,0% ex-P / 33,6% rep.** (vs 33,9% 1T25) ✓ | s18 |
| Lucro líquido ajustado | **+21%** ✓ | — | **18,5% ex-P / 16,8% rep.** ✓ | s19 |
| **OCF** (EBITDA aj − capex) | **+31%** ✓ | +42% ✓ | conv. caixa **82,2% rep. / 81,3% ex-P** (vs 76,6% 1T25) ✓ | s20 |
| Capex | R$13,3 mm (~estável) ✓ | — | — | s20 |

- **TPV:** **R$3,5 bi, +49% YoY** reportado ✓ (s4); **+34% YoY orgânico** ✓ (s22). *(sequência TPV: 2T25 R$2,5 → 4T25 R$3,1 → **1T26 R$3,5** → 2T26 R$3,9 bi.)*
- **Composição:** Pagamentos + SaaS ≈ **70%** da receita com Paytime ✓ (s15).
- **Caixa (s21):** posição final **R$349 mm**, ~estável QoQ; o OCF forte foi **pressionado por um recebível atrasado de R$33 mm** (recebido em abril) — ajustado, o fluxo das operações foi **+R$6 mm**; **2ª tranche do BNDES desembolsada** no trimestre.
- **Novos clientes-âncora (s22):** **Algar** (telecom), **Chilquinta** (utilities — ativo LatAm/Chile), **Grau Técnico** (educação).

**🆕 Novidades estratégicas (não estavam nos decks anteriores):**
1. **Nova unidade de negócio — Marketplaces & Ecosystems (B2B2B) (s3):** expansão formal para **fornecedores de software, franquias, distribuidores e marketplaces verticais**, segmentada em **Enterprise (faturamento anual > R$500 M)** e **Médias empresas (< R$500 M)**. É a institucionalização do canal aberto pela **Paytime** — dá a essa frente um *nome de unidade*, sinal de que o B2B2B deixou de ser "efeito Paytime" e virou vetor próprio.
2. **Pix Automático em produção (s7, s22):** **5 grandes bancos integrados, 16 clientes em produção**; orquestração completa da adesão à recuperação de falhas, com *fallback* transparente.
3. **Wallets em pagamentos recorrentes (s6, s22):** entre as **primeiras fintechs a habilitar pagamentos recorrentes com Apple Pay e Google Pay**.
4. **Infraestrutura de pagamentos "IA-nativa" (s10-11):** duas frentes — (i) *pagamentos potencializados por IA* e (ii) *agentes de pagamento* (A2A) — apoiadas no "maior dataset de pagamentos de contas recorrentes da LatAm". É a **continuação operacional das Ondas 2 e 3 do Bemobi Day** (ver `fontes_bemobi/Outros_BMOB3/_RESUMO_Bemobi_Day_2025.md §6`).

> **Leitura crítica:** o 1T26 é o trimestre em que **Pagamentos digitais +60% orgânico** aparece isolado (limpo de recargas físicas e do white-label da Paytime) — o número mais "puro" de aceleração do core. A margem EBITDA ex-Paytime **sobe** (+110 bps para 35,0%) enquanto a consolidada **cai** (−30 bps para 33,6%): a **Paytime dilui margem** (padrão que se repete no 2T26). O recebível de R$33 mm mostra que o **capital de giro do produto de pagamentos** é a variável a monitorar no caixa (mesma bandeira do §6). ⚠ Valores absolutos de receita/EBITDA (R$ mm) do 1T26 são só rótulo de gráfico aqui → **estão auditados no `DADOS_BMOB3.md`** (colunas 1T26).

---

## 5. Estratégia, inovação e M&A

**Plataforma por aquisições (2T26 s7) — "cada aquisição somou um setor ou capacidade, nunca um negócio separado":**
> ⚠ **P3 revelou que o deck OMITE duas aquisições:** **Friday (2024**, gestão de pagamentos/Pix) e **Celer (2025**, 100%, R$8,8 mm, gateway + POS). **A lista real é de 8, não 6** — reforça a crítica de QoE aos "custos de aquisição" como não recorrentes.
- **M4U (2021):** o motor de pagamentos, em escala de telecom (base da linha Pagamentos).
- **Tiaxa (2021):** presença na América Latina.
- **7aZ (2023):** segmento de ISPs + software de cobrança.
- **Agenda Edu (2023):** vertical de educação, via SaaS.
- **Wave (2024):** camada de experiência do cliente (CX).
- **Paytime (2025):** porta de entrada para ecossistemas **B2B2B** (adquirência + BaaS + gestão de sellers, white-label; 260+ parceiros, 16k+ estabelecimentos, ~R$1 bi TPV médio anual do subadquirente — 4T25 s7).

**Quatro diferenciais (2T26 s10):** Especialização Setorial · Pagamentos Inteligentes (orquestração multi-método) · Jornada Completa (omnichannel + pós-pagamento) · Plataforma Nativa em IA.

**Inovação de produto:**
- **Combinação de métodos numa única transação (2T26 s19):** uma conta paga com 2+ métodos; elimina falhas por saldo/limite; "capacidade que os gateways globais não oferecem no Brasil". Impacto direto em conversão/arrecadação.
- **Livelo (2T26 s20):** pontos de fidelidade viram método de pagamento, nativo no Smart Checkout.
- **NuPay (4T25 s5):** checkout 1-clique dentro do Nubank (base de 113 mi clientes, 61% dos adultos); verticais digitais Nubank +58% YoY, 12 mi clientes em 2025.
- **Pix por biometria / JSR (4T25 s6):** Open Finance, Resolução 406 do Bacen; iniciação de pagamentos Open Finance **R$15,3 bi em 2025 (+5× vs 2024)**.
- **Grace / Pagamentos Conversacionais com IA (2T25 s4-s5):** cobrança e autoatendimento via WhatsApp (95% dos celulares no Brasil têm WhatsApp).

**Ganhos de clientes por vertical (2T26 s14-s18):** Educação — **Vitru/Uniasselvi-UniCesumar** (TPV anual +R$2,3 bi, +900k alunos) e **FMU** (+R$290 mm, +50k); Utilities — **Aegea** (+R$16 bi TPV anual, +5 mm conexões de água; com a Sabesp, as 2 maiores privadas de água); Saúde — **Qualicorp** (~R$10 bi TPV anual, +800k beneficiários); **Condomínios (nova vertical) — APSA** (+R$1,2 bi TPV, +100k unidades; segmento total +R$190 bi, +13 mm unidades). Base 2T26: **7/10 telcos, 8/10 utilities, 2/5 educação básica + 2/7 superior, 2/5 saúde/seguros; 16 das 20 maiores recorrentes** (s18).

**Alocação de capital (2T25 s13, 4T25 s13-s14, 2T26 s31):** dividendos R$58 mm (2T25) e **R$130 mm (4T25, yield 6,1%)**; JCP R$30 mm (2T25) e R$16 mm (2T26); **recompra R$44 mm (2T26)**; financiamento **BNDES R$66 mm** (linha subsidiada tec/inovação, 2T25); desembolso M&A R$28 mm (4T25, Paytime). Caixa ~R$490 mm no fim do 2T25 (s14).

---

## 6. Evolução 2T25 → 4T25 → 2T26 (a história em 3 fotos)

- **2T25 — aceleração e primeira jornada 100% digital.** Receita bruta +19% YoY, 4 verticais em dois dígitos (Microfinanças +27%, Pagamentos +26%); TPV R$2,5 bi (+29%); EBITDA aj. R$60 mm (+24%, margem >34%); conversão 75%; caixa ~R$490 mm. Marcos: **Grace (IA)** e **Sabesp** (saneamento).
- **4T25 — Pagamentos vira protagonista e entra o B2B2B.** Receita +20% rep./+23% FXN; **Pagamentos +50%, SaaS +23% = 65% da receita**; TPV R$3,1 bi (+36%); EBITDA aj. R$66 mm (+20%); conversão ~80%; lucro líq. aj. ex-swap R$61 mm (+31%); dividendos R$130 mm (yield 6,1%). Marcos: **NuPay, Pix Biométrico, aquisição da Paytime**.
- **1T26 — o core "puro" acelera e nasce a unidade B2B2B.** Receita +20% org. (+33% c/ Paytime); **pagamentos digitais +60% org.** (limpo de recargas/white-label); TPV R$3,5 bi (+49% rep./+34% org.); EBITDA aj. +24% org. (margem ex-Paytime 35,0%, +110 bps); conversão de caixa 82,2%; caixa R$349 mm (recebível de R$33 mm atrasado). Marcos: **unidade Marketplaces & Ecosystems (B2B2B)**, **Pix Automático (5 bancos, 16 clientes)**, **recorrência via Apple/Google Pay**, clientes Algar/Chilquinta/Grau Técnico.
- **2T26 — rebrand e consolidação "empresa de pagamentos".** Receita +20% org. FXN (+36% c/ Paytime); Pagamentos+SaaS ~70%; TPV R$3,9 bi (+54% rep./+36% org.); EBITDA aj. +24% org. (margem 36,8% ex-Paytime); conversão 81,5%; lucro líq. aj. +30% (margem 19,8%). Marcos: **Aegea, Qualicorp, Vitru, FMU, APSA (condomínios)**; combinação de métodos + **Livelo**; nova marca.

**Fio condutor:** mix migrando para Pagamentos+SaaS (de <70% para ~70%), TPV acelerando (R$2,5→3,1→3,5→3,9 bi nos 4 tris), margem EBITDA resiliente/expandindo no orgânico (+110 bps no 1T26 ex-Paytime), mas **diluída pela Paytime** (menor rentabilidade) e por **maior intensidade de capital de giro** no produto de parcelamento (FCF negativo/pressionado nos trimestres por dividendos + M&A + WC — no 1T26, um recebível de R$33 mm).

---

## Checklist de aceite
- [x] Toda linha de tabela com fonte + slide.
- [x] 3–4 bases de receita distinguidas (reportada/orgânica/FXN/ex-Paytime).
- [x] Cada número-âncora marcado ✓/◔/✗.
- [x] Siglas definidas: TPV, take rate, FXN, conversão de caixa, OCF/FCF, JCP/PLR, ex-swap, B2B2B/B2B2C.
- [x] Itens de reconciliação e pendências listados.
- [x] **Registro de add-backs (QoE) com veredito de recorrência** — §4.1 (magnitudes em R$ → P4).

## Pendências / a resolver nas próximas etapas
1. **Valores absolutos de receita líquida trimestral (R$ mm)** por trimestre e por segmento → **P2 (Release)** e **P5 (Planilha)**.
2. **Take rate** implícito (receita Pagamentos ÷ TPV) por trimestre → calcular em **P4/P5**.
3. **Churn, NRR/retention, ARPU** — não divulgados nos decks; buscar no FR (P3), Release (P2) ou sell-side (P7). Impacta a prova do moat (§6 do Roteiro).
4. **Rótulos de clientes por solução (2T25 s6)** embaralhados na extração → confirmar no Release 2T25 (P2).
5. **Reconciliar margens** (bruta 71,7% ex-Paytime vs 73,2%; EBITDA 36,8%/34,9%; conversão 81,5%/80,9%) com o Release (P2) e o ITR (P4).
6. **Composição de receita por região (Brasil × Internacional)** — % exato só em gráfico (2T25 s10, 4T25 s10, 2T26 s25) → obter em P2/P4 (relevante: ~40% internacional → exposição cambial).
7. **Ponte EBITDA/lucro contábil → ajustado e magnitude de cada add-back (R$)** — não divulgada nos decks (§4.1) → **prioridade do P4** (ITR/DFP, Anexo IV) e P2 (Release). É o que permite medir a qualidade do resultado e normalizar o EBITDA para o valuation.
