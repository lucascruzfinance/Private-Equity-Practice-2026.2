# Tese aprofundada — Bemobi (BMOB3)

> **O que é:** a tese inteira em profundidade, além do que cabe em 19 slides: setor, empresa, posicionamento competitivo, as
> quatro teses (o que dizem, por que funcionam, como foram calculadas e o que as mata), o deal, a decomposição da TIR, as
> sensibilidades, a construção do Excel e as perguntas mais difíceis com resposta.
> **Base:** deck final [`Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`](../Apresentacao_BEMOBI_PEP_2026_vFinal.pdf) e modelo final
> [`Modelo_BMOB3.xlsx`](../Modelo_BMOB3.xlsx) (v5, 27/11/2026). Dados da empresa em [`DADOS_BMOB3.md`](DADOS_BMOB3.md) (data-corte 2T26;
> alguns números do deck já são do 3T26).
> **Convenções:** R$ nominal; TIR nominal em R$; "p.p." = ponto percentual. Cada número traz a célula do Excel ou a fonte.
> Rótulos: **[fato]** reportado pela empresa ou pelo BCB · **[cálculo]** conta nossa a partir de fato · **[premissa]** escolha do
> modelo · **[est]** estimativa · **[inferência]** leitura nossa · **[lacuna]** o dado não existe em fonte pública.

---

## Sumário

0. A tese em uma página
1. Como funciona o setor
2. Como funciona a Bemobi
3. Posicionamento competitivo
4. As quatro teses: o que dizem, por que funcionam, como foram calculadas, riscos
5. O deal
6. Os retornos e de onde vem cada ponto da TIR
7. A sensibilidade de cada retorno
8. Como o Excel foi construído
9. Perguntas difíceis, com resposta
10. Lacunas e o que a diligência precisa provar
11. Os doze achados que sustentam a tese (brainstorm crítico)

---

## 0. A tese em uma página

**A frase:** a Bemobi é um motor de pagamentos recorrentes que cresce acima de 30% dentro das maiores contas do país, mas com uma
política de capital que distribui mais caixa do que o negócio gera; um bloco de 38% sem dono declarado (Otello) é a porta para um
acionista que muda essa política e acelera a monetização da base.

| Item | Valor | Fonte |
|---|---|---|
| O que compramos | bloco da Otello, 32.719.588 ações = 38,22% legal, 39,22% econômico (ex-tesouraria) | FRE 2026 §6.1; `Deal!F20:F21` |
| Preço | R$23,76/ação (31/07/2026), sem prêmio | `Deal!F8:F10` |
| Cheque | R$789,1 mm = R$777,4 mm do bloco + R$11,7 mm de taxas (1,5%), 100% equity, sem dívida | `Deal!F40:F47` |
| Valuation de entrada | EV R$1.868 mm = 6,67x o EBITDA normalizado 2026E (R$280,2 mm) | `Deal!F17:F19` |
| Saída | 31/12/2032 a 6,67x (mesmo múltiplo, sem re-rating) | `Scenarios!F18:F19` |
| **Retorno, caso com as quatro teses** | **24,36% / 3,01x** (ganho de ~R$1,59 bi) | `Teses!I34:I35` |
| Retorno standalone (sem nós) | 17,28% / 2,43x | `Atribuição TIR!F9:F10` |
| Bear / bull (com as teses) | 22,01% / 2,72x · 31,81% / 3,99x | `Returns!H25:I27` |
| De onde vem a TIR | 71% do standalone (17,28 p.p.) e 29% das teses (+7,08 p.p.) | `Returns!E106:F106` |

**O que precisa ser verdade:** (1) o TPV nas contas atuais cresce de R$15,2 bi para R$44,5 bi até 2032E; (2) o take rate cai devagar
(2,3% → 2,15%), não rápido; (3) a margem EBITDA normalizada sobe de 31% para 42%; (4) conseguimos direitos de governança para mudar a
política de capital; (5) a OPA obrigatória do Estatuto (Art. 42) é dispensada, ou a compra muda de forma.

**O que mata a tese:** margem bruta que não volta (TIR 21,3%), prêmio de 20% para a Otello (19,7%), saída a 5,0x (19,6%), OPA
obrigatória por todas as ações (14,9% a 18,1%), ou nenhum direito de governança (a tese 4 vale zero e o caso volta a 22,5%).

---

## 1. Como funciona o setor

### 1.1 O que é o mercado
Todo mês, dezenas de milhões de brasileiros pagam contas recorrentes: celular, internet, luz, água, escola, plano de saúde, condomínio.
Quem emite a conta é o **biller** (a telco, a distribuidora de energia, a escola). O biller quer receber **em dia** e **barato**; o pagador
quer pagar **sem esforço**. Entre os dois existe o **trilho** (boleto, débito automático, cartão, Pix, Pix Automático) e quem **orquestra**
esses trilhos.

| Fato do setor | Valor | Fonte |
|---|---|---|
| Receita bruta de telecom | R$238 bi (2019) → R$338 bi (2025), ~6% a.a. | Conexis (deck pág. 8) |
| Pagamento de contas via bancos | R$2,28 tri (2015) → R$4,41 tri (2025) | BCB, Estatísticas de Meios de Pagamento (deck pág. 8) |
| Trilhos legados (cheque + convênio + boleto) | 49% → 12% das transações em dez anos | BCB (deck pág. 8) |
| Pix | 55,5% das transações em 2025; R$29,6 tri em 2025 (+33,8%) | BCB (deck pág. 8; `DADOS §18.0`) |
| Pix Automático | 0,1 mm (set/25) → 8,9 mm transações/mês (set/26); ~1 mil → 14 mil empresas cobrando; 0,12% do Pix | BCB (deck pág. 12) |
| Contas essenciais recorrentes | ~R$1,0 tri/ano (telecom ~318 + energia ~275 + água ~80 + educação, saúde e outros ~330) | cálculo do grupo, deck pág. 9 `[est]` |

### 1.2 A dinâmica que importa
1. **As contas crescem devagar e com a inflação** (tarifa reajustada, base de clientes estável). É volume previsível: o biller não deixa
   de cobrar numa recessão.
2. **O trilho muda rápido.** Boleto e convênio bancário estão morrendo; Pix, cartão recorrente e Pix Automático estão crescendo. Cada
   trilho novo tem regra própria, banco próprio, taxa de falha própria.
3. **Mais trilhos = mais complexidade para o biller.** Uma distribuidora de energia que quer aceitar Pix Automático, cartão, carteira
   digital e débito precisa integrar cada um, conciliar cada um, retentar cada falha. É isso que ela terceiriza.
4. **O trilho mais barato derruba o preço por transação.** Pix custa frações do MDR de cartão; quem vive de percentual sobre a conta vê o
   take rate cair. O valor migra de "cobrar pelo trilho" para "cobrar pela orquestração e pela conversão".

**[inferência] Leitura para a tese:** o mercado é atraente porque o volume é grande, recorrente e está migrando para trilhos digitais
que exigem orquestração; o risco é que a mesma migração comprime o preço por transação.

---

## 2. Como funciona a Bemobi

### 2.1 As linhas de receita (2025, R$728,8 mm de receita líquida harmonizada)

| Linha | % receita 2025 | O que vende | Como cobra | Tendência |
|---|---|---|---|---|
| **Pagamentos** (Bemobi Pay) | 39,2% | checkout em todos os trilhos, roteamento, retentativa, conciliação | % do TPV (take rate) + rendimento do float | motor de crescimento: TPV +32,9% em 2025 |
| **SaaS** | 21,4% | apps white-label, bots de WhatsApp (Grace), jornadas de cobrança | taxa fixa recorrente por cliente | ~20% a.a. orgânico, previsível |
| **Assinaturas** (Apps Club) | 28,5% | apps cobrados na conta do celular (DCB) | receita por assinatura | legado em queda (transações −34% desde 2023) |
| **Microfinanças** | 10,9% | nanocrédito de recarga | taxa por adiantamento | legado estável/em queda |
| **Paytime** (desde 2026) | — (R$101 mm 2026E) | adquirência white-label e BaaS para redes | % do volume | cresce, margem ~25% vs 37% do core |

Fonte: `DADOS §3`; `Build-Up!F18:G22`; deck pág. 5–6.

### 2.2 A jornada de uma conta de R$100 (deck pág. 6)
1. A conta chega pelo app ou WhatsApp do biller, construído pela Bemobi (**SaaS**).
2. O cliente paga por Pix Automático, cartão, carteira ou Pix biométrico (**SaaS + Pagamentos**).
3. A Bemobi roteia para o melhor banco, retenta se falhar (**Pagamentos**).
4. O biller recebe R$97,60 com a marca dele; a Bemobi fica com R$2,40 (take rate de 2,4% no 3T26) e com o float de ~5 dias.

**O flywheel:** o SaaS põe a Bemobi dentro do canal do biller → mais contas pagas no canal → mais TPV → mais receita de take rate →
melhor conversão → o biller compra mais jornadas. Pagamentos + SaaS foram de 60% para 70% da receita (2025 → 3T26).

### 2.3 Os números que contam a história

| KPI | Série | Fonte |
|---|---|---|
| Receita líquida | 328 (2021) → 729 (2025) R$ mm; CAGR 24,8% em 5 anos com M&A, 9,4% em 3 anos orgânico | `DADOS §2` |
| TPV | 6,0 (2022) → 10,9 (2025) R$ bi; 3,9 no 2T26 (run-rate ~15,6); 4,6 no 3T26 | `DADOS §6.1`; release 3T26 |
| Take rate | 3,2% (pico 1T23) → 2,6% (2025) → 2,4% (2T26) | `DADOS §6.1` |
| SG&A / receita | 40,6% (2023) → 33,2% (2T26): −7,5 p.p. | `funcionamento_detalhado.md §10.3` |
| CPV / receita | 26,8% (2023) → 31,9% (2T26): +5,1 p.p. (mix Pix e Paytime) | idem |
| EBITDA normalizado 2025 | R$213,0 mm (29,2%); ajustado R$245,0 mm (33,6%) | `Build-Up!F38:F43` |
| Capital devolvido × FCF real (2025) | R$288 mm × R$61 mm | `DADOS §9` |
| Caixa líquido ajustado | R$578 mm (2024) → R$179 mm (4T25) → R$114 mm (2T26) | `DADOS §10.2` |
| Float líquido | R$63 mm (2024) → R$200 mm (2T26), ~5% do TPV trimestral | `DADOS §11` |

**Duas verdades incômodas que a banca pode usar:** (1) a transformação do mix foi **comprada** (M4U em 2021, Paytime em 2025), não
construída; entre 2022 e 2024 o peso de Pagamentos ficou parado em ~32–35% (`funcionamento_detalhado.md §10.4`). (2) A alavancagem operacional é real
**desde 2023**; contra 2021 o SG&A é praticamente o mesmo.

### 2.4 Governança e acionistas
- Cap table (FRE §6.1): Otello 38,22% · Pedro Ripper (CEO) 6,12% · SPX 5,02% · tesouraria 2,55% · free float 48,09%.
- **Não há acordo de acionistas** desde 30/11/2023; ninguém é controlador declarado. Novo Mercado (1 ação = 1 voto, tag-along 100%).
- Otello: holding de ativo único listada em Oslo; negocia com ~10–19% de desconto sobre o valor da fatia na Bemobi (`DADOS §15.3`).
- Conselho presidido por Lars Boilesen (ex-CEO da Opera, ligado à Otello); CFO André Veloso tem passagem por investida de PE.
- **Estatuto, Art. 42:** quem atinge 25% das ações tem de lançar OPA por todas as demais (ver §5.5).

---

## 3. Posicionamento competitivo

### 3.1 Por que os grandes billers contratam a Bemobi
1. **Um contrato, todos os trilhos.** O biller integra uma vez e aceita Pix, Pix Automático, cartão recorrente, carteiras, débito,
   NuPay e Pix biométrico. Sem isso, teria um contrato e uma integração por banco/adquirente (deck pág. 13). **[fato: oferta da empresa]**
2. **Conversão de cobrança.** Roteamento multibanco, retentativa e fallback por WhatsApp aumentam a taxa de contas pagas em dia; a
   empresa fala em +10–20 p.p. de eficiência de cobrança **[fato: declaração da gestão, sem base auditada]**.
3. **O canal é dela.** O SaaS (app white-label, Grace no WhatsApp) é onde a conta é entregue. Quem controla o canal decide o trilho.
4. **Especialização setorial e referências.** Já atende 7 de 10 telcos e 8 de 10 utilities; ganhou Sabesp, Enel Chile, Hapvida, YDUQS em
   2025 (deck pág. 7, 17). Venda B2B para billers grandes depende de referência.
5. **Licença regulatória.** Via Friday (2024), detém participação em uma ITP (Iniciador de Transação de Pagamento) que habilita o Pix
   biométrico e jornadas sem redirecionamento (`DADOS §16`; `funcionamento_detalhado.md §7.2`).

### 3.2 As alternativas do biller

| Alternativa | O que oferece | Por que perde para a Bemobi | Por que pode ganhar |
|---|---|---|---|
| Fazer em casa (in-house) | controle total, sem fee | precisa integrar e manter cada trilho; não é o core de uma distribuidora | telcos grandes têm TI para isso; risco de insourcing (deck pág. 4) |
| Bancos (boleto, débito, convênio, Pix Automático direto) | trilho barato, já contratado | um contrato por banco; sem orquestração entre bancos; sem canal | Pix Automático nativo no app do banco pode dispensar o orquestrador |
| Adquirentes / gateways / PSPs | cartão e Pix com escala | focados em varejo; menos especializados em conta recorrente e em canal do biller | preço e balanço maiores |
| Outros orquestradores e plataformas de cobrança | software de cobrança | **[lacuna]** não temos mapa de concorrentes com share | — |

**[lacuna]** O repositório não tem um mapa de concorrentes com nomes, share e preço. Nomear concorrentes sem fonte seria inventar. Para a
banca: "não há dado público de share em orquestração de contas recorrentes; a evidência de posição é a lista de clientes Tier-1".

### 3.3 Barreiras de entrada e switching costs (com honestidade probatória)

| Barreira | Força | Evidência |
|---|---|---|
| Acesso / relacionamento nas maiores contas | **forte** | 7/10 telcos, 8/10 utilities, 162 contas enterprise, 1.433 PMEs (FRE §1.5) |
| Licença ITP (Open Finance) | **real** | Friday 2024 (`DADOS §16`) |
| Integração profunda (ERP, billing, tokens de recorrência, conciliação, canais) | **provável, não provada** | descrição da empresa; nenhum dado de retenção, NRR ou churn divulgado (`Roteiro §6`) |
| Orquestração multimétodo | **plausível** | autodeclaração da empresa (deck 2T26 s19) |

**Contraevidência:** o take rate caiu 25% em três anos e o custo de aceitação (MDR pago) subiu 56% em 2025. Um fosso forte sustentaria
preço. **Leitura honesta:** switching cost provável, poder de preço fraco. Por isso a tese é de **volume e margem**, não de preço.

### 3.4 Por que a evolução dos meios de pagamento beneficia a Bemobi, e não necessariamente os concorrentes
- **Mais trilhos aumentam o valor de quem orquestra.** Com um trilho só (boleto), não há o que orquestrar. Com seis, o biller precisa de
  alguém que escolha, roteie, retente e concilie. A Bemobi é *rail-agnostic*: ganha qualquer que seja o trilho escolhido.
- **Pix e Pix Automático reduzem o custo do biller e aceleram a migração do boleto para o digital**, e o digital passa pelo canal que a
  Bemobi opera.
- **O mandato de Pix Automático renova sozinho todo mês** depois de cadastrado: quem cadastra fica com a recorrência.
- **O lado ruim:** trilho barato limita o fee; Pix Automático direto banco–biller pode desintermediar. A defesa é estar **sobre** o trilho
  (canal, conversão, retentativa, ITP), não **ser** o trilho. **[inferência]**

---

## 4. As quatro teses

### 4.0 A arquitetura
Cada tese move **uma linha do modelo**, para não contar o mesmo real duas vezes:

| Deck | Tese | Mexe em | Linha do `Build-Up` | +TIR | % das teses |
|---|---|---|---|---|---|
| 4 | **Tier-1 Wallet Share** | volume (crescimento do TPV) | linha 11 | **+1,43 p.p.** | 20% |
| 2 | **Recurring Payments** | preço/mix (take rate) | linha 12 | **+1,09 p.p.** | 15% |
| 3 | **Cross-Selling** | margem (CPV e SG&A / receita) | linhas 30 e 35 | **+2,70 p.p.** | 38% |
| 1 | **Consolidation Platform** | capital (caixa ocioso, cessão do float, BNDES) | aba `Teses` | **+1,86 p.p.** | 26% |
| | **Total** | | | **+7,08 p.p.** (17,28% → 24,36%) | 100% |

Escada (ordem do modelo: volume → preço → margem → capital): 17,28% → 18,71% → 19,80% → 22,50% → 24,36% (`Atribuição TIR!F9:I9`,
`Teses!I34`). Outra ordem muda o tamanho de cada barra, não o total.

**Autocrítica de método:** desenhar cada tese a partir de uma linha do modelo (TPV, take rate, custo) evita contar o mesmo real duas
vezes, mas a história para um comitê deve partir do mercado: (i) mercado → (ii) por que a Bemobi → (iii) monetização e alavancagem
operacional → (iv) o que o fundo faz. Os números abaixo não mudam com a forma de contar.

**O que o caso "com teses" é tecnicamente:** os drivers de TPV, take rate, CPV e SG&A do caso do fundo são os do cenário **bull**
(`Scenarios!E88:I95`; `Build-Up!H11:H12`), enquanto Paytime, SaaS, Microfinanças e Assinaturas usam os do **base**. O standalone usa os
drivers **base** (`Scenarios!E67:I75`). Um comitê pode dizer "vocês chamaram o bull de base"; a resposta tem de ser que cada diferença
bull − base corresponde a uma iniciativa nossa, com evidência (§4.1 a §4.4).

| Driver | Standalone (base) 2027E → 2031E | Caso com teses 2027E → 2031E |
|---|---|---|
| Crescimento do TPV | 22% → 18% → 16% → 14% → 12% | 28% → 24% → 20% → 18% → 15% |
| Take rate digital | 2,20% → 2,00% (1,95% em 2032E) | 2,30% → 2,20% (2,15% em 2032E) |
| CPV / receita | 31,5% → 29,5% | 30,0% → 27,5% |
| SG&A / receita | 32,5% → 29,5% | 31,0% → 27,5% |
| Capital de giro / receita | 34% → 30% | 32% → 28% |

### 4.1 Tier-1 Wallet Share (deck tese 4) — volume

**Afirmação.** A Bemobi já está dentro das maiores contas e processa uma fração pequena do que elas cobram. Crescer é aumentar a fatia de
cada conta, não caçar logo novo.

**Evidência [fato]:**
- Wallet penetration de **3,8%** do TPV dos clientes atuais e 1,9% do TPV total dos setores (apresentação 2T26; `DADOS §6.3`).
- TPV trimestral 2,4 → 3,9 R$ bi entre 1T25 e 2T26; 4,6 no 3T26; utilities ~5x em dois anos (deck pág. 16–17).
- Contas novas de 2026 com faturamento anual grande: Aegea +R$16 bi, Qualicorp ~R$10 bi, Vitru +R$2,3 bi, APSA +R$1,2 bi (`DADOS §6.4`);
  Afya + Cruzeiro do Sul R$6,7 bi (3T26, deck pág. 16).
- **Onde a Bemobi já é madura, a fatia é alta:** no Bemobi Day (base 1T25, números da gestão), a penetração sobre o SAM era 46% no
  pré-pago e 32% no pós-pago móvel, contra 16% em energia e 8% em banda larga (`DADOS §18.1`). Isso é o melhor argumento de ramp-up: as
  contas mais antigas (telecom móvel) mostram onde as novas podem chegar.

**Por que a penetração é baixa e onde está o resto do volume.** **[inferência a partir do Bemobi Day]** O SAM digital é uma fração do
faturamento do cliente (8% a 35% conforme o subsegmento): o resto ainda é pago por boleto, débito em conta, convênio bancário,
lotérica e agência, fora do canal que a Bemobi opera. Além disso, billers grandes usam **mais de um provedor** (multi-sourcing). A
capturável é a parte que migra para o digital **e** passa pelo canal da Bemobi.

**A conta (gravada em `Build-Up!G54:M59`):** SAM = TPV 2026E ÷ 3,8% = R$15,2 bi ÷ 0,038 ≈ R$400 bi (congelado). TPV 2032E com tese
R$44,5 bi = 11,1% do SAM; standalone R$35,9 bi = 9,0%. +1 p.p. de wallet share ≈ R$4,0 bi de TPV × 2,15% ≈ R$86 mm de receita em 2032E.
Cruzamento: a meta de 3–5 anos da gestão para as três verticais atuais é ~R$50 bi de TPV (Bemobi Day, **meta, não base**); nosso
2032E (R$44,5 bi) fica abaixo dela.

**Contribuição:** +1,43 p.p. (17,28% → 18,71%); EBITDA de saída R$551 → R$620 mm. Por fonte: EBITDA +2,14 p.p., dividendos −0,62 p.p.
(crescer consome capital de giro e reduz o FCFE distribuído), desalavancagem −0,08 p.p. (`Returns!F89:F91`).

**Riscos e quebra.** Ramp das contas novas (o +39% de 2026E depende delas); concentração (Claro e Vivo > 10% da receita cada, FRE §1.5);
insourcing. **Quebra:** TPV de 2027 crescendo abaixo de +22% (o standalone). Limitação: o SAM congelado superestima a fatia; com as contas
crescendo 5% a.a., a fatia de 2032E seria ~8,3% `[est]`.

**[lacuna] o que falta provar:** curva de ramp por cliente (TPV de uma conta desde o onboarding). Pedir ao RI uma coorte (ex.:
Light, Enel, Sabesp).

### 4.2 Recurring Payments (deck tese 2) — preço/mix

**Afirmação.** O mix migra para recorrência (Pix Automático, cartão recorrente, carteira cadastrada), que segura o take rate melhor do
que o pagamento avulso. **A tese não diz que o take rate sobe; diz que cai menos.**

**Evidência [fato]:** Pagamentos + SaaS de 14,6% (2019) para 69,5% (2T26) da receita; Pix Automático 8,9 mm transações/mês em set/26,
9,7x jan/26, ainda 0,12% do Pix (BCB); mandato de Pix Automático renova sozinho; tabela de trilhos do deck pág. 13.

**A conta:** take rate 2,30% (2027E) → 2,15% (2032E) na tese, contra 2,20% → 1,95% no standalone (`Build-Up!H12:M12`;
`Scenarios!E68:I68`). Receita de Pagamentos R$286 mm (2025) → R$957 mm (2032E), CAGR 18,8% (`Build-Up!F13:M13`).

**Contribuição:** +1,09 p.p. (18,71% → 19,80%); EBITDA de saída R$620 → R$657 mm.

**Riscos e quebra.** Compressão mais rápida (Pix, bancos, MDR +56% em 2025); desintermediação pelo Pix Automático direto banco–biller.
**Quebra:** take rate abaixo de 2,0% antes de 2029.
⚠ O deck (pág. 4) diz "a bear take rate alone cuts standalone IRR to 16.2%". No v5 o take rate bear (2,28% → 2,15%) é **maior** que o base,
e o teste isolado dá 18,0% (`Scenarios!E129`, recalculado em 27/11). Trocar o número no slide.

**Sobreposição com Wallet Share (risco de dupla contagem):** volume e preço estão em linhas diferentes, mas a narrativa é a mesma ("mais contas
digitais recorrentes"). Alternativa de apresentação: juntar 4.1 e 4.2 em **uma** tese de monetização da base, com duas alavancas medidas à parte.

### 4.3 Cross-Selling (deck tese 3) — margem

**Afirmação.** SaaS, Paytime e crédito vendidos à mesma conta Tier-1 custam pouco SG&A incremental; a receita nova chega por um canal
que já existe.

**A ponte de margem** (EBITDA normalizado / receita, caso com teses, `Build-Up!G30:M43`) **[cálculo]**:

| Componente | 2026E | 2032E | Ganho de margem |
|---|---|---|---|
| CPV / receita (margem bruta) | 31,9% | 27,5% | **+4,4 p.p.** |
| SG&A / receita | 33,4% | 27,5% | **+5,9 p.p.** |
| Add-backs / receita (R$33 → R$44 mm) | 3,6% | 2,6% | **+1,1 p.p.** |
| **Margem EBITDA normalizada** | **31,0%** | **42,4%** | **+11,4 p.p.** |

E quanto disso já está no standalone **[cálculo aproximado]**: o standalone chega a CPV 29,5% e SG&A 29,5%, com EBITDA de R$551 mm sobre
receita de ~R$1.452 mm (TPV 35,9 × 1,95% + Paytime, SaaS e legado iguais ao base) = **~38%**. Ou seja, **~7 dos 11 p.p. acontecem sem
nós**; a tese de Cross-Selling reivindica ~4 p.p. (2 de CPV e 2 de SG&A).

**Separando mix, alavancagem operacional e eficiência comercial:**
- **Alavancagem operacional (SG&A fixo diluído):** SG&A de R$286 mm (2025) para R$470 mm (2032E) contra receita de R$729 → R$1.709 mm:
  cada R$100 de receita nova custa R$19 de SG&A, contra R$39 hoje (deck pág. 15). **Evidência histórica:** −7,5 p.p. de SG&A entre 2023 e
  2T26, com a receita crescendo. **É a parte mais defensável.**
- **Mix (margem bruta):** Paytime roda a ~40% de margem bruta e ~25% de EBITDA contra 72% e 37% do core (3T26, deck pág. 10); meta da gestão
  ~30% de EBITDA em 2–3 anos (`DADOS §16`). SaaS tem margem alta. **Contraevidência:** o CPV **subiu** de 26,8% para 31,9% (2023 → 2T26)
  justamente pelo mix Pix e Paytime. **É a parte menos provada.**
- **Eficiência comercial (cross-sell):** vender produto novo a cliente existente dispensa CAC de aquisição de logo. **[lacuna]** a empresa
  não divulga CAC, receita por cliente, número de produtos por cliente nem NRR. A matriz "11 de 25 células vendidas" (deck pág. 14) é
  mapeamento do grupo.

**Teste feito agora (Excel, 27/11):** se a margem bruta da tese ficar parada em 31,9% (2026E), a TIR com as teses cai de 24,36% para
**21,33% / 2,66x** (EBITDA 2032E R$650 mm, margem 38,0%). Se só o SG&A da tese for igual ao standalone, cai para **22,94% / 2,85x**.
**Leitura:** a melhora de margem bruta vale ~3 p.p. de TIR e é a premissa mais fraca; a de SG&A vale ~1,4 p.p. e tem histórico.

**Contribuição:** +2,70 p.p. (19,80% → 22,50%), a maior. Por fonte: EBITDA +1,86, dividendos +0,91 (margem vira caixa), desalavancagem
−0,06 (`Returns!H89:H91`). Ganho do fundo R$259,5 mm (`Atribuição TIR!H139`). ⚠ O "R$510 mm, 31% do ganho" do deck pág. 15 é **toda** a
expansão de margem, inclusive a do standalone (`Returns!D35`); o incremental da tese é R$259,5 mm.

**Riscos e quebra.** Margem normalizada abaixo de 35% em 2028E; Paytime sem convergência; legado caindo mais rápido.

### 4.4 Consolidation Platform (deck tese 1) — capital

**O que o deck diz:** "comprar a consolidadora abaixo do que ela paga pelos ativos" (6,7x contra ~10,1x da Paytime).
**Ponto crítico:** isso, sozinho, **não** é criação de valor. Comprar a plataforma barata e vê-la pagar caro por aquisições **destrói** valor,
a menos que as aquisições gerem crescimento ou sinergia acima do preço. O nosso próprio teste confirma (`Teses!C176:J214`): investir
R$200 mm em aquisições no fim de 2028, sem sinergia, **reduz** a TIR em todos os preços testados; o múltiplo que não dilui é **4,65x**.

| Múltiplo pago | 5,0x | 6,0x | 6,67x | 8,0x | 10,1x (Paytime) |
|---|---|---|---|---|---|
| ΔTIR, R$100 mm | −0,06 | −0,19 | −0,25 | −0,35 | −0,45 p.p. |
| ΔTIR, R$200 mm | −0,12 | −0,37 | −0,50 | −0,69 | −0,89 p.p. |
| ΔTIR, R$300 mm | −0,17 | −0,54 | −0,73 | −1,02 | −1,31 p.p. |

**O que a tese 4 realmente mede (e deve passar a se chamar):** **Capital Allocation & Capital Structure.** Com assento no conselho e uma
política de capital vinculante, o fundo:
1. distribui o **caixa ocioso** (R$114 mm de caixa líquido ajustado em 2027): **+0,44 p.p.**;
2. financia o **float** (R$200 mm no 2T26, ~5% do TPV trimestral) com **cessão de recebíveis** (80% do float, custo 11% pré-IR) em vez de
   equity: **+1,09 p.p.**;
3. saca o **BNDES** já aprovado e não sacado (R$46 mm, TR + 2,20%, ~5% pré-IR): **+0,22 p.p.**;
4. interação: +0,11 p.p. → total **+1,86 p.p.**, 24,36% / 3,01x (`Teses!F36:I36`).

**Por fonte:** dividendo incremental **+4,38 p.p.** (R$177 mm a mais ao fundo, `Teses!E151`) e alavancagem na saída **−2,51 p.p.** (a
cessão e o BNDES são passivo na saída: −R$247 mm no valor de saída ao fundo, `Teses!E152`). O dinheiro volta antes (TIR sobe), o múltiplo
sobre o capital cai (3,10x → 3,01x).

**M&A vira opcionalidade, com regra:** aquisição só acima de um hurdle (preço abaixo de ~4,65x ou sinergia demonstrada). Para mostrar que
as aquisições passadas criaram valor, a evidência possível: M4U criou a linha de Pagamentos (31,9% da receita em 2022); Paytime soma
crescimento (3T26: receita +15% orgânico → +31% com Paytime; TPV +41% → +58%, deck pág. 10). **[lacuna]** ROIC por aquisição não é
divulgado; o ágio por aquisição está em `DADOS §12.2`.

**Riscos e quebra.** Sem assento no conselho e sem política vinculante, vale zero (o caso volta a 22,50%). Cessão e BNDES são dívida na
companhia (o deal segue sem dívida de aquisição). Spread da cessão: 0% → 24,50%; 1% → 24,43%; 2% → 24,36% (`Teses!E167:F170`).

---

## 5. O deal

### 5.1 Estrutura
- **Compra secundária** do bloco da Otello: 32.719.588 ações a R$23,76 = R$777,4 mm; taxas de 1,5% = R$11,7 mm; cheque R$789,1 mm.
- **Fontes:** 100% equity do fundo; **dívida de aquisição = 0** (decisão do grupo: aporte de equity, não LBO). Sem capital primário.
- **Participação:** 38,22% legal; 39,22% econômica (ações ex-tesouraria: 83.427.657).
- **Entrada:** 01/01/2027. **Saída:** 31/12/2032 (janela testada 2030–2037).

### 5.2 Valuation de entrada (equity bridge, `Deal!F27:F34`)

| Item | R$ mm |
|---|---|
| Market cap (83,4 mm ações × R$23,76) | 1.982,2 |
| (−) Caixa bruto (2T26) | −328,0 |
| (+) Dívida BNDES | +41,2 |
| (+) Earn-outs (dívida contratual: Paytime 127,4, Wave 19,6, 7AZ 17,5) | +172,8 |
| **= Enterprise value** | **1.868,3** |
| EBITDA normalizado 2026E | 280,2 |
| **EV / EBITDA normalizado 2026E** | **6,67x** |
| Memo: contingências sem provisão + ILP em caixa (vão para escrow/ajuste de preço na diligência) | 102,4 + 8,2 = 110,6 → EV ajustado 1.978,9 |

Outras bases do mesmo EV (declarar sempre): 7,6x EBITDA LTM 2T26; 8,8x EBITDA normalizado 2025; 5,96x EBITDA ajustado 2026E.
DCF FCFF (`Valuation!E51`): R$33,49/ação com valor terminal a 6,67x em 2032 e WACC 17,7%; a entrada fica 29% abaixo. Ressalva: como o
terminal usa o mesmo múltiplo, o DCF não é um teste independente do preço.

### 5.3 Governança e direitos necessários (condições precedentes)
1. **Assentos no conselho** proporcionais ao bloco **[premissa: 2 de 5 a 7; A PRODUZIR: decisão do grupo]**. Instrumento legal: voto
   múltiplo (Lei 6.404, art. 141) **[A VERIFICAR com jurídico]**.
2. **Política de capital vinculante** aprovada em assembleia: payout sobre caixa gerado, não sobre lucro contábil; float financiado
   por cessão; caixa ocioso devolvido; M&A só acima de um hurdle.
3. **Comitê de alocação de capital** presidido pelo fundo; direito de informação.
4. **Remuneração da diretoria** redesenhada para FCF por ação e ROIC (hoje ~68% da remuneração executiva é baseada em ações, FRE §8.2).
5. **Dispensa da OPA do Art. 42** em assembleia (§5.5).
6. **[inferência]** Acordo de voto com o CEO (6,12%) levaria o bloco a ~44%; atenção: acordo de acionistas forma "Grupo de Acionistas"
   e também conta para o gatilho do Art. 42.

**Como influenciar com 38%:** com o restante pulverizado (maior outro acionista 6,12%), 38% tende a ser maioria dos votos **presentes** em
assembleia **[inferência; A PRODUZIR: quórum histórico das AGOs da Bemobi]**. Ainda assim, a tese não conta com isso sozinha: os direitos
acima são condição de entrada.

### 5.4 Fluxo do fundo (caso com as quatro teses, `Deal e Retornos!G38:M38`)

| | Entrada | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 |
|---|---|---|---|---|---|---|---|
| R$ mm | −789,1 | 162,8 | 67,7 | 53,2 | 99,7 | 98,5 | 125,0 + saída 1.769,5 |

Recebido: R$607 mm de dividendos + R$1.770 mm na saída = R$2.377 mm = 3,01x. O 2027 alto é o caixa ocioso devolvido.

### 5.5 A OPA do Estatuto e o take-private
**Fato (Estatuto, Arts. 42–43):** quem atinge 25% tem 30 dias para lançar OPA por todas as ações, ao maior entre a cotação máxima dos 12
meses anteriores e 120% do maior preço pago em 6 meses; se passar de 50%, compra as sobras em 30 dias. As exceções (§5º) não cobrem a compra
privada do bloco.

| Estrutura (módulo `Deal!C63:F95`, recalculado em 27/11) | Preço | Custo OPA | Cheque | TIR / MOIC com as teses |
|---|---|---|---|---|
| Bloco sem OPA (caso base, OPA dispensada) | R$23,76 | — | R$789 mm | **24,36% / 3,01x** |
| Bloco + OPA do Art. 42, adesão 100% (take-private de fato) | R$34,80 | R$1.765 mm | R$2.580 mm | **18,08% / 2,35x** |
| OPA voluntária por tudo, adesão 100% | R$34,80 | R$1.765 mm | R$2.947 mm | **14,94% / 2,06x** |

**Por que não um take-private?** um take-private é a estrutura mais PE (controle total, política de capital
sem negociação, possibilidade de alavancar), mas o Estatuto põe o preço na máxima de 12 meses (R$34,80 no input do modelo, 46% acima da
referência) e, sem dívida, o cheque passa de R$2,6 bi para uma TIR de 18% ou menos. Com dívida de aquisição a TIR subiria, mas isso
contraria a decisão de estrutura 100% equity. O cancelamento de registro também exige OPA a preço justo com adesão qualificada do free
float (Resolução CVM 85/2022) **[A VERIFICAR com jurídico]**. **Recomendação:** apresentar o take-private como alternativa avaliada e
descartada no caso base, com a tabela acima, e manter o bloco minoritário condicionado à dispensa da OPA.

---

## 6. Os retornos e de onde vem cada ponto da TIR

### 6.1 Os casos

| Caso | TIR | MOIC | EBITDA de saída | Múltiplo de saída | Célula |
|---|---|---|---|---|---|
| Standalone (sem nós) | 17,28% | 2,43x | 551 | 6,67x | `Atribuição TIR!F9:F11` |
| + Tier-1 Wallet Share | 18,71% | 2,63x | 620 | 6,67x | `G9:G11` |
| + Recurring Payments | 19,80% | 2,77x | 657 | 6,67x | `H9:H11` |
| + Cross-Selling = teses operacionais | 22,50% | 3,10x | 725 | 6,67x | `I9:I11`; `Returns!F15:F16` |
| **+ Consolidation Platform = todas as teses** | **24,36%** | **3,01x** | 725 | 6,67x | `Teses!I34:I35` |
| Bear (sem prêmio, drivers bear, saída −5%) | 22,01% (operacional 20,36%) | 2,72x (2,80x) | 677 | 6,33x | `Returns!D25:I25` |
| Bull (desconto 10%, saída +10%) | 31,81% (operacional 29,22%) | 3,99x (4,09x) | 786 | 7,33x | `Returns!D27:I27` |
| TIR real (caso operacional, IPCA médio 3,97%) | 17,8% | — | — | — | `Deal e Retornos!K26:K27` |

### 6.2 A decomposição da TIR (em p.p., `Returns!C88:K107`)

"Desalavancagem" aqui é o caixa líquido que se acumula na companhia até a saída (não há dívida de aquisição): o caixa líquido ajustado
vai de R$114 mm para R$308 mm porque os earn-outs (R$173 mm) e o BNDES são pagos com a geração de caixa. Na tese 4 o sinal inverte: a
cessão e o BNDES sacado são passivo na saída.

| Fonte | Standalone | Tier-1 | Recurring | Cross-Selling | Consolidation | **Total** |
|---|---|---|---|---|---|---|
| Geração de EBITDA (ao múltiplo de entrada) | **11,37** | 2,14 | 1,06 | 1,86 | 0,00 | **16,42** |
| Expansão / retração de múltiplo | **0,00** | 0,00 | 0,00 | 0,00 | 0,00 | **0,00** |
| Desalavancagem (caixa retido) / alavancagem | **0,93** | −0,08 | −0,04 | −0,06 | −2,51 | **−1,77** |
| Dividendos | **5,24** | −0,62 | +0,07 | +0,91 | +4,38 | **9,96** |
| Custo de entrada e taxas | **−0,25** | 0 | 0 | 0 | 0 | **−0,25** |
| **TIR** | **17,28** | **+1,43** | **+1,09** | **+2,70** | **+1,86** | **24,36** |

**As cinco linhas, em uma frase cada:**
- **EBITDA standalone: 11,37 p.p.** (o EBITDA normalizado vai de R$280 para R$551 mm sem nós).
- **EBITDA incremental: +5,05 p.p.** (Tier-1 2,14 + Recurring 1,06 + Cross-Selling 1,86; EBITDA de saída R$551 → R$725 mm).
- **Desalavancagem standalone: +0,93 p.p.** (caixa líquido de R$114 → R$308 mm; R$76 mm na fração do fundo).
- **Desalavancagem incremental: −2,70 p.p.** (−0,18 das teses operacionais, porque crescer consome giro; −2,51 da cessão e do BNDES na saída).
- **Dividendos: 5,24 p.p. standalone e +4,73 p.p. incrementais** (+4,38 da tese 4).
- **Múltiplo: 0 p.p.** Entrada e saída a 6,67x: não há expansão nem retração (check `Returns!D81` = 0).
- **Taxas: −0,25 p.p.**
- **Ponte resumida (`Returns!E100:G106`):** standalone 17,28 p.p. (**71%** da TIR) + teses 7,08 p.p. (**29%**) = 24,36%.

**Como o Excel faz essa conta** (`Atribuição TIR!C58:H118`): para cada etapa ele monta fluxos acumulativos — (1) só entrada e devolução
do custo na saída; (2) + o ganho de EBITDA ao múltiplo de entrada; (3) + o efeito de múltiplo; (4) + a variação do caixa líquido; (5) + os
dividendos — e calcula a XIRR de cada camada. A diferença entre camadas é a contribuição da fonte. A soma fecha com a TIR do modelo (check
`Returns!I96:K96` = 0). Por que o Tier-1 tem dividendo negativo: crescer o TPV exige capital de giro (float e recebíveis), que sai do FCFE.

### 6.3 Em reais (fração do fundo, sem desconto, `Atribuição TIR!E134:I139` e `Teses!E151:E152`)

| Fonte | Standalone | Tier-1 | Recurring | Cross-Selling | Operacional | Consolidation | Todas |
|---|---|---|---|---|---|---|---|
| Geração de EBITDA | 708,6 | 179,9 | 95,5 | 178,8 | 1.162,7 | — | 1.162,7 |
| Desalavancagem | 76,0 | 0 | 0 | 0 | 76,0 | −246,7 (saída) | −170,7 |
| Dividendos | 352,8 | −19,6 | 16,3 | 80,8 | 430,3 | +177,0 | 607,3 |
| Taxas | −11,7 | | | | −11,7 | | −11,7 |
| **Ganho** | **1.125,8** | **160,3** | **111,8** | **259,5** | **1.657,4** | **−69,7** | **1.587,7** |

O "ganho de EBITDA" é (EBITDA de saída − EBITDA de entrada) × 6,67x × 39,22%: (551,3 − 280,2) × 6,667 × 0,3922 = R$708,8 mm ✓.
Repare: a tese 4 **reduz** o ganho em reais (−R$70 mm) e **aumenta** a TIR (+1,86 p.p.), porque antecipa caixa.

---

## 7. A sensibilidade de cada retorno

### 7.1 Prêmio de entrada × múltiplo de saída — todas as teses (`Returns!M56:S61`, tabela viva)

| Prêmio \ saída | 5,0x | 5,5x | 6,0x | **6,67x** | 7,5x | 8,5x |
|---|---|---|---|---|---|---|
| −10% | 22,4% | 24,0% | 25,4% | 27,2% | 29,3% | 31,6% |
| **0%** | 19,6% | 21,1% | 22,6% | **24,4%** | 26,4% | 28,7% |
| +10% | 17,2% | 18,7% | 20,1% | 21,9% | 23,9% | 26,1% |
| +20% | 15,0% | 16,5% | 18,0% | 19,7% | 21,7% | 23,9% |
| +30% | 13,1% | 14,6% | 16,0% | 17,8% | 19,7% | 21,9% |

### 7.2 Mesma grade — teses operacionais (`Returns!C56:I61`)

| Prêmio \ saída | 5,0x | 5,5x | 6,0x | **6,67x** | 7,5x | 8,5x |
|---|---|---|---|---|---|---|
| −10% | 20,4% | 21,9% | 23,2% | 24,9% | 26,9% | 29,0% |
| **0%** | 18,1% | 19,5% | 20,8% | **22,5%** | 24,4% | 26,5% |
| +10% | 16,0% | 17,4% | 18,7% | 20,4% | 22,3% | 24,4% |
| +20% | 14,2% | 15,6% | 16,9% | 18,5% | 20,4% | 22,4% |
| +30% | 12,5% | 13,9% | 15,2% | 16,8% | 18,6% | 20,7% |

MOIC operacional na mesma grade (`Returns!C45:I50`): de 1,92x (prêmio 30%, saída 5,0x) a 4,18x (desconto 10%, saída 8,5x).

### 7.3 Caso operacional × múltiplo de saída (`Returns!C67:H70`, TIR operacional)

| Caso \ saída | 5,0x | 5,5x | 6,0x | 6,67x | 7,5x |
|---|---|---|---|---|---|
| Bear (drivers bear, preço de mercado) | 16,8% | 18,2% | 19,5% | 21,2% | 23,1% |
| Base | 18,1% | 19,5% | 20,8% | 22,5% | 24,4% |
| Bull | 23,2% | 24,6% | 26,0% | 27,6% | 29,6% |

### 7.4 Ano de saída
Todas as teses (`Atribuição TIR!F200:G207`): 2030 27,6% / 2,35x · 2031 26,0% / 2,71x · **2032 24,4% / 3,01x** · 2033 23,1% / 3,32x ·
2034 22,1% / 3,63x · 2035 21,3% / 3,93x · 2036 20,6% / 4,22x · 2037 19,9% / 4,49x.
Standalone (`Atribuição TIR!F38:F45`): 2030 18,9% · 2032 17,3% · 2037 14,6%. Teses operacionais: 2030 25,7% · 2032 22,5% · 2037 18,2%.
**Leitura:** TIR cai e MOIC sobe com o tempo; 2032 equilibra os dois.

### 7.5 Red team (Excel, recalculado em 27/11, `Scenarios!C123:J134`)

| Teste | Standalone | Operacional | Todas as teses |
|---|---|---|---|
| Base | 17,28% | 22,50% | 24,36% |
| Operação bear, preço de mercado, saída flat | 17,28% | 21,16% | 22,88% |
| TPV bear isolado | 18,35% | — | — |
| Take rate bear isolado | 18,01% | — | — |
| CPV e SG&A bear isolados | 19,25% | — | — |
| Prêmio de 20% | 13,44% | 18,48% | 19,70% |
| Saída a 5,0x | 13,14% | 18,10% | 19,59% |
| **Margem bruta da tese parada em 31,9%** (novo) | 17,28% | 19,72% | **21,33%** |
| **SG&A da tese igual ao standalone** (novo) | 17,28% | 21,19% | **22,94%** |
| **Margem bruta parada também no standalone** (novo) | 15,86% | 19,72% | 21,33% |
| **OPA do Art. 42, adesão 100%** (novo) | — | 17,06% | **18,08%** |

⚠ **Calibração do bear:** no v5 os drivers bear de TPV, take rate e custos são **melhores** que os do standalone base; por isso os
testes "bear isolado" sobem o standalone. O bear virou "as teses entregam menos". Os riscos que de fato doem são **preço, múltiplo,
margem bruta e OPA**. Recomendação: recalibrar o bear para ficar abaixo do standalone (ex.: TPV +15% a.a., take rate 1,9%, margem bruta
parada) antes da banca, se der tempo; se não der, dizer isso abertamente.

### 7.6 Tese 4: spread da cessão e bolt-on
Spread da cessão 0% / 1% / 2%: 24,50% / 24,43% / 24,36% (`Teses!E168:E170`). Bolt-on: ver tabela do §4.4.

---

## 8. Como o Excel foi construído

### 8.1 Abas e fluxo
`Cover` → `Control Panel` (seletor de cenário 1/2/3) → `Scenarios` (todas as premissas: comuns em `E10:H25`; drivers bear `E46:I56`,
base `E67:I77`, bull `E88:I98`; tabela de saída `C103:I116`; red team `C123:J134`) → `Historical` (2021–2025 da planilha de RI) →
`Build-Up` (motores de receita, custos e EBITDA normalizado, 2024–2037) → `BMOB Standalone Model` (DRE, FCFE, capital de giro, float,
caixa) → `Valuation` (DCF FCFF) → `WACC` → `Macro` (IPCA, Selic, PIB) → `Deal e Retornos` (resumo em português) → `Deal` (entrada, equity
bridge, S&U, OPA) → `Returns` (livro-caixa do fundo, XIRR, sensibilidades, decomposição) → `Atribuição TIR` (escada das teses 1–3 e
decomposição por fonte) → `Teses` (tese 4, escada total, bolt-on).

### 8.2 As contas, passo a passo
1. **TPV**: TPV_t = TPV_{t−1} × (1 + g_t). 2026E = R$15,2 bi (run-rate do 2T26). g vem do base (standalone) ou do bull (tese 1, chave
   `Atribuição TIR!F4 ≥ 1`). Depois de 2031, o crescimento converge para 5% em 2037 (`Build-Up!M11:R11`).
2. **Receita de Pagamentos** = TPV × take rate (`Build-Up!13`). Take rate do base ou do bull (tese 2, `F4 ≥ 2`). Regra: nunca dividir a
   receita total de Pagamentos pelo TPV (o TPV só mede Pagamentos Digitais).
3. **Paytime, SaaS, Microfinanças, Assinaturas**: receita anterior × (1 + crescimento do cenário). Iguais no standalone e na tese.
4. **Receita líquida** = soma dos cinco motores (`Build-Up!24`).
5. **CPV e SG&A** = receita × % do cenário (tese 3, `F4 ≥ 3`, usa o bull). **EBITDA ajustado** = receita − CPV − SG&A.
6. **EBITDA normalizado** = ajustado − add-backs (R$33 mm em 2026E, +5% a.a.), porque num consolidador os add-backs recorrem (`Build-Up!41:43`).
7. **FCFE** = EBITDA normalizado − impostos (34%) − capex (6,5% da receita) − Δcapital de giro (% da receita) − Δfloat (~1,3% do TPV anual)
   ± resultado financeiro − earn-outs − minoritários da Paytime (50,1% até as opções de 2029 e 2031).
8. **Dividendo** = 100% do FCFE positivo, limitado ao caixa gerado (`Scenarios!F21`); fração do fundo = 39,22%.
9. **Saída**: EV = EBITDA normalizado 2032E × 6,67x; equity = EV + caixa líquido ajustado; fração do fundo × equity.
10. **TIR**: XIRR sobre as datas reais (01/01/2027 a 31/12/2032); **MOIC** = recebido ÷ investido.
11. **Tese 4** (`Teses`): liga três chaves (caixa ocioso distribuído em 2027; cessão de 80% do float a 11% pré-IR; BNDES de R$46 mm a 5%
    pré-IR) e recalcula o fluxo do fundo com juros após IR e o saldo das dívidas descontado na saída.
12. **Escada**: a chave `Atribuição TIR!F4` (0 a 3) liga as teses em ordem; tabelas de dados vivas registram a TIR de cada etapa.

### 8.3 Higiene de dados que sustenta o modelo
EBITDA normalizado (R$213 mm), não o ajustado (R$245 mm); Paytime consolidada a 50,1% com minoritários; take rate declinante no base;
caixa líquido ajustado (R$114 mm) depois de earn-outs, não caixa bruto; contingências e ILP fora do EV, para escrow (`regra do método`).

---

## 9. Perguntas difíceis, com resposta

**1. Por que a Otello venderia, e sem prêmio?**
Conclusão: é hipótese não provada, e o retorno aguenta um prêmio moderado. Fatos: a Otello é holding de ativo único, negocia com
10–19% de desconto sobre o valor da fatia, não tem acordo de acionistas desde 2023 e vem recomprando ações (`DADOS §15.3`). Vender o bloco
a mercado cristaliza o NAV e permite devolver caixa aos acionistas dela. A alternativa (vender em bolsa) traria desconto de bloco e pressão
de oferta. **[inferência]** Não há sinal público de venda. Sensibilidade: prêmio de 10% → 21,9%; 20% → 19,7% (todas as teses).

**2. Por que a empresa não faz isso sozinha?**
Conclusão: tecnicamente pode; na prática, a estrutura acionária atual não tem incentivo. A base pulverizada compra a ação pelo dividendo
(yield de 7,7%, deck pág. 5); cortar o payout derruba a ação no curto prazo e nenhum acionista sozinho banca essa decisão; a Otello, como
holding, se beneficia do dividendo que sobe para ela **[inferência]**. As teses operacionais (1–3) dependem de execução que a gestão já
persegue; o que muda com o fundo é disciplina (metas, remuneração por FCF e ROIC, programa de key accounts) e a política de capital (tese 4).
**Seja honesto:** 71% da TIR vem do standalone; o fundo acrescenta 7 p.p., não cria o negócio.

**3. Por que 6,67x na entrada?**
É o preço de mercado (R$23,76) sem prêmio: EV R$1.868 mm ÷ EBITDA normalizado 2026E R$280 mm. Usamos o EBITDA normalizado porque os
add-backs recorrem num consolidador. A mesma transação é 5,96x no EBITDA ajustado e 7,6x no LTM do 2T26.

**4. Por que sair ao mesmo múltiplo?**
Para que nenhum ponto da TIR dependa de re-rating (check `Returns!D81` = 0). A empresa de 2032 é maior, com mais Pagamentos e margem de
42%, o que poderia justificar múltiplo maior, mas isso fica como *upside*. Saída a 5,0x ainda dá 19,6%; a 7,5x, 26,4%.

**5. Quem compraria na saída?**
Quatro rotas: (a) **venda do bloco em bolsa** (block trade ou follow-on), a mais provável numa companhia listada; (b) **estratégico** de
pagamentos ou banco que queira a camada de cobrança recorrente e o canal nos billers **[inferência, sem nomes]**; (c) **outro fundo**, maior,
para um take-private; (d) **a própria companhia** via recompra. A atratividade na saída vem de EBITDA de R$725 mm, 68% da receita em
Pagamentos + Paytime e caixa líquido positivo.

**6. Por que agora?**
O float triplicou (R$63 → R$200 mm) e o caixa líquido caiu 80% em 18 meses enquanto o payout segue alto; o Pix Automático está no
começo (0,12% do Pix); a ação está na média histórica de múltiplo; o bloco está sem acordo de acionistas.

**7. Por que minoritário e não controle?**
Porque o bloco disponível é de 38% e o take-private custa caro (§5.5: OPA a R$34,80 leva a TIR para 18% ou menos sem dívida). A influência vem
de ser o maior acionista com o restante pulverizado, mais direitos negociados como condição de entrada.

**8. Por que sem dívida?**
Decisão de estrutura: o retorno vem de crescimento de EBITDA e de política de capital, não de alavancagem financeira. Isso deixa a tese
robusta a juros altos (Selic) e evita disputar caixa com o float. Custo: TIR menor que um LBO.

**9. O que mata a tese?**
(1) margem bruta que não volta (21,3%); (2) prêmio alto pela Otello (19,7% com 20%); (3) múltiplo de saída de 5,0x (19,6%); (4) OPA por todas as
ações (14,9% a 18,1%); (5) nenhum direito de governança (22,5%); (6) take rate abaixo de 2,0% antes de 2029.

**10. Seu bear devolve 22% — isso não é bear?**
Concordar: o bear do v5 mede entrega parcial das teses, não deterioração do negócio. Os testes de estresse que importam são preço, múltiplo,
margem bruta e OPA (§7.5).

**11. O caso com teses usa os drivers bull?**
Sim (`Build-Up!H11:H12`). Defesa: cada diferença bull − base corresponde a uma iniciativa (key accounts → TPV; mix recorrente → take rate;
cross-sell e eficiência → custo). Se a banca não aceitar as iniciativas, o caso cai para o standalone (17,3%).

**12. Comprar 38% não dispara a poison pill?**
Sim, o gatilho é 25% (Art. 42). Condição precedente: dispensa em assembleia. Sem ela, a transação vira take-private (18,1% ou 14,9%).

**13. O Pix Automático não desintermedia a Bemobi?**
Risco real. Defesa: a Bemobi opera o canal (SaaS), orquestra todos os trilhos e tem ITP; o mandato cadastrado no canal dela renova sozinho.
KPI: take rate e participação do Pix Automático no TPV.

**14. De onde vêm R$400 bi e 3,8%?**
3,8% é a wallet penetration escrita na apresentação do 2T26; R$400 bi = TPV 2026E ÷ 3,8%. O CEO falou "5–10%" na call (fonte secundária);
usamos o número escrito.

**15. Se o take rate cai, como a receita cresce 19% a.a.?**
O TPV triplica (R$15 → R$44,5 bi); o take rate cai de 2,3% para 2,15%. Volume compensa preço.

**16. Por que EBITDA normalizado (R$213 mm) e não ajustado (R$245 mm)?**
Porque, com 8 aquisições em 5 anos, os add-backs (R$32 mm) são recorrentes; usar o ajustado inflaria o EBITDA e o preço.

**17. E os R$173 mm de earn-outs e R$102 mm de contingências?**
Earn-outs entram no EV como dívida; contingências e ILP (R$111 mm) vão para escrow ou ajuste de preço na diligência.

**18. Por que 3,0x se o operacional dá 3,1x?**
A tese 4 antecipa R$177 mm de dividendos e deixa R$247 mm de passivo na saída: TIR sobe, MOIC cai. Use sempre o par "3,0x e 24,4%".

**19. Concentração?**
Claro e Vivo têm, cada uma, mais de 10% da receita (FRE §1.5); 121 das 162 contas enterprise são telecom. As contas novas em utilities,
saúde e educação diluem o risco.

**20. Por que Ke de 18% se o beta é baixo?**
O beta observado de 5 anos (0,11) não é estimador confiável para small cap pouco líquida; o Ke de 18% é premissa. A TIR do fundo não
depende do Ke; o DCF sim.

---

## 10. Lacunas e o que a diligência precisa provar

| Lacuna | Por que importa | Onde buscar |
|---|---|---|
| Release e apresentação do 3T26 | o deck já usa alguns números do 3T26; o compêndio de dados para no 2T26 | RI da Bemobi |
| Retenção, NRR, churn enterprise, duração de contratos | prova do switching cost | RI (pergunta direta); call de resultados |
| Curva de ramp de TPV por cliente | prova da tese de wallet share | RI; apresentações de clientes (Enel, Sabesp) |
| Mapa de concorrentes com share | slide de posicionamento competitivo | relatórios setoriais; sell-side (citado em `Roteiro` §9; os relatórios não são redistribuídos aqui) |
| CAC, produtos por cliente, receita por cliente | unit economics do cross-sell | RI |
| Dispensa da OPA do Art. 42 e cláusulas do Estatuto | viabilidade do deal | jurídico; precedentes de dispensa em assembleia |
| Quórum histórico das AGOs | influência com 38% | atas de assembleia (CVM/RI) |
| Prêmio típico de OPA no Brasil | sensibilidade do take-private | estudos de mercado (não usar número sem fonte) |
| Disposição da Otello | premissa de entrada | comunicados da Otello (Oslo Børs) |

---

## 11. Os doze achados que sustentam a tese (brainstorm crítico)

O que a leitura das fontes primárias revelou e o que cada achado muda na tese. Cada linha separa o **fato** (com fonte) da
**leitura** (julgamento nosso).

| # | Fato (fonte) | Leitura: o que muda na tese |
|---|---|---|
| 1 | Em 2025 a Bemobi devolveu **R$288,0 mm** aos acionistas contra um FCF real de **R$61 mm** (DFP 2025; `DADOS` §9) | a distribuição foi paga pelo **balanço**, não pelo resultado: a política de capital é o problema que um acionista de referência resolve |
| 2 | Caixa líquido ajustado: **R$578 mm** (2024) → **R$179 mm** (4T25) → **R$114 mm** (2T26) (`DADOS` §10.2) | a política atual não se repete por muitos anos; quem muda a regra antes captura o valor |
| 3 | O *float* líquido foi de **R$62,9 mm** (2024) para **R$200,1 mm** (2T26), +218%, financiado com capital próprio (`DADOS` §11) | crescer em pagamentos **consome caixa**; o *float* entra no FCFE do modelo e é a matéria-prima da tese 4 (cessão de recebíveis) |
| 4 | A Otello detém **38,22%** em holding listada em Oslo, **sem acordo de acionistas e sem controlador declarado** (FRE 2026 §6.1) | o bloco é transacionável: a rota de entrada é o secundário, sem prêmio de controle no caso base |
| 5 | O Art. 42 do Estatuto obriga OPA por todas as ações a quem passa de **25%** (Estatuto; `Deal!C63:F95`) | é o maior risco de estrutura: com OPA a 100% de adesão a TIR cai para 18,1% ou 14,9%; a dispensa em assembleia é condição precedente |
| 6 | A Bemobi atende 7 das 10 maiores telcos e 8 das 10 maiores utilities, mas processa só **3,8%** da carteira dessas contas (deck 2T26 p. 18) | o crescimento está **dentro da base instalada**: cada +1 p.p. de wallet share ≈ R$4 bi de TPV ≈ R$86 mm de receita (deck p. 4) |
| 7 | O take rate digital caiu de forma contínua e o modelo o leva de **2,6%** (2025) a **2,2%** (2032E) (deck p. 4) | take rate estável seria um bull disfarçado; o caso base aceita a compressão e a tese 2 só desacelera a queda pelo mix recorrente |
| 8 | O take rate certo é **~2,4%**, não 2,87%: a receita de Pagamentos tem três componentes e o TPV só mede o digital (`DADOS` §6) | dividir a receita total pelo TPV superestima a monetização; o modelo separa os motores para não cometer esse erro |
| 9 | EBITDA ajustado 2025 **R$245,0 mm** × normalizado **R$213,1 mm** (`DADOS` §7) | os *add-backs* (ILP, M&A, reestruturação) recorrem num adquirente serial: o valuation roda sobre o normalizado |
| 10 | **77%** do CPV é repasse de recarga; sem ele, a margem bruta econômica é de **~60%**, entre os 25,7% contábeis e os 72,8% ajustados (`funcionamento_detalhado.md` §8.1) | a margem "de software" é menor do que a comunicada e maior do que a contábil; a tese 3 parte dessa base |
| 11 | A Paytime foi comprada a **~10,1x** o EBITDA anualizado; o teste de bolt-on mostra que aquisição sem sinergia só não dilui a TIR abaixo de **~4,65x** (`Teses!C176:J214`) | "comprar o consolidador abaixo do que ele paga" não é tese por si só: o caso base **não** inclui aquisições |
| 12 | Auditoria aritmética: **224 testes** de reconciliação, **219** passam; as 5 falhas são inconsistências da própria planilha de RI (`DADOS` §22 e §25) | o modelo parte de séries reconciliadas; a empresa também lista 6 aquisições quando a contabilidade mostra **8** (`DADOS` §16) |

**O que a leitura crítica pede de quem avalia:** o bear com as teses (22,0%) fica acima do standalone (17,3%) porque mantém as
alavancas de capital; o risco que mais pesa está nas sensibilidades do standalone: custos no bear levam a TIR de 17,3% para
**13,1%** e o take rate no bear para **16,2%** (deck p. 4). É por isso que a diligência comercial (ramp das contas Tier-1,
retenção e concentração) é o portão do investimento.
