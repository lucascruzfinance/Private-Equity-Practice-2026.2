# Bemobi (B3: BMOB3) · Private Equity Investment Thesis

**Private Equity Practice 2026.2 · Advent International + Warburg Pincus track**

> 🇺🇸 English · 🇧🇷 [Versão em português](README.md) (the original; the research documents in `analise/` are written in Portuguese)

<p align="center"><img src="docs/img/slide_01.png" width="72%" alt="Final deck cover"></p>

> **The thesis in one sentence:** Bemobi is a recurring-payments engine growing above 30% inside Brazil's largest billers, run under a
> capital policy that pays out more cash than the business generates; Otello's **38.22%** block, with no shareholder agreement, is the
> entry point for a reference shareholder who changes that policy and accelerates the monetization of the installed base.

| | |
|---|---|
| 🏁 **Final deck** | [`Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`](Apresentacao_BEMOBI_PEP_2026_vFinal.pdf): 19 pages, in English, all values in BRL |
| 🧮 **Final model** | [`Modelo_BMOB3.xlsx`](Modelo_BMOB3.xlsx): 16 tabs, revenue built engine by engine, 100% equity sources & uses, IRR bridge across the four theses, scenarios, DCF and a tender-offer module |
| 🖼️ **The thesis on a page** | [`Bemobi_BMOB3_Thesis_OnePager.png`](Bemobi_BMOB3_Thesis_OnePager.png): returns, deal, the IRR bridge across the four theses, why Bemobi and scenarios in a single image, readable in the LinkedIn feed |
| 📚 **Thesis deep dive** | [`analise/TESE_APROFUNDADA_BMOB3.md`](analise/TESE_APROFUNDADA_BMOB3.md) (PT): industry, company, theses, deal, returns, sensitivities and the hard questions |
| 📊 **Data book** | [`analise/DADOS_BMOB3.md`](analise/DADOS_BMOB3.md) (PT): every number with source, page and accounting basis, plus a 224-test reconciliation audit |

---

## Contents

1. [The thesis in 60 seconds](#1-the-thesis-in-60-seconds)
2. [The program and the challenge](#2-the-program-and-the-challenge)
3. [Bemobi in one minute](#3-bemobi-in-one-minute)
4. [The problem the thesis solves: capital policy](#4-the-problem-the-thesis-solves-capital-policy)
5. [The four value-creation theses](#5-the-four-value-creation-theses)
6. [The deal](#6-the-deal)
7. [Returns, scenarios and sensitivities](#7-returns-scenarios-and-sensitivities)
8. [Risks and what would kill the thesis](#8-risks-and-what-would-kill-the-thesis)
9. [The deck, slide by slide](#9-the-deck-slide-by-slide)
10. [The Excel model, tab by tab](#10-the-excel-model-tab-by-tab)
11. [Twelve research findings](#11-twelve-research-findings)
12. [Method: how every number was built](#12-method-how-every-number-was-built)
13. [Python code](#13-python-code)
14. [Repository map](#14-repository-map)
15. [Project timeline](#15-project-timeline)
16. [Errata, limitations and disclaimer](#16-errata-limitations-and-disclaimer)
17. [Team and acknowledgements](#17-team-and-acknowledgements)

---

## 1. The thesis in 60 seconds

<p align="center"><img src="Bemobi_BMOB3_Thesis_OnePager.png" width="80%" alt="The thesis on a page"></p>
<p align="center"><sub>The whole thesis on one page, in the deck's visual style (built by <code>docs/onepager/gera_onepager.py</code>)</sub></p>

| Item | Value | Where |
|---|---|---|
| **What we buy** | Otello's block: 32,719,588 shares = **38.22%** legal, **39.22%** economic (ex-treasury) | 2026 Reference Form §6.1; `Deal` |
| **Structure** | secondary purchase, **100% equity**, no acquisition debt | `Deal` |
| **Fund cheque** | **R$789.1mm** = R$777.4mm for the block + R$11.7mm of transaction costs | `Deal` |
| **Price** | **R$23.76/share** (31 Jul 2026), at market, no premium | `Deal` |
| **Entry valuation** | EV of **R$1,868mm** = **6.67x** normalized 2026E EBITDA (R$280.2mm) | `Deal` |
| **Exit** | 31 Dec 2032 at the same multiple, **no re-rating** | `Scenarios`, `Returns` |
| **Return without us (standalone)** | **17.28% / 2.43x** | `Atribuição TIR!F9:F10` |
| **Return with the four theses** | **24.36% / 3.01x** (+7.08pp) | `Teses!I34:I35` |
| **Bear / bull (with the theses)** | 22.01% / 2.72x · 31.81% / 3.99x | `Returns!C25:I27` |
| **Condition precedent** | waiver of the mandatory tender offer in Article 42 of the bylaws, plus governance rights | `Deal!C63:F95` |

*Nominal IRR in BRL. Entry on 1 Jan 2027. Data cut-off: 2Q26 (some deck figures already use 3Q26).*

<p align="center"><img src="docs/img/slide_18.png" width="85%" alt="Slide 18 — Deal at a Glance"></p>
<p align="center"><sub>Slide 18 · Deal at a Glance: cheque, structure, valuation bridge, fund cash flow and scenarios</sub></p>

---

## 2. The program and the challenge

The **Private Equity Practice (PEP) 2026.2** is a private equity training program on the **Advent International + Warburg Pincus**
track. Each team picks a company and defends a **complete investment thesis** before a panel: industry analysis → company analysis →
value-creation levers → deal structure → return decomposition (how we get in, what we do, how we get out).

We chose **Bemobi**, a company **listed** on B3. That changes the exercise compared with a private-company case:

- **the data is public and abundant** (audited annual statements, quarterly filings, the Reference Form, earnings releases, Investor
  Day), so the bar is to rebuild every number from the source instead of accepting the presentation figure;
- **there is no declared seller**: the "seller" is the free float and, above all, Otello's block;
- **the public-market thesis and the PE thesis differ**: the stock already trades above sell-side consensus, so the thesis only works
  for someone who can **change the company's rules**, not for someone who just buys the stock.

---

## 3. Bemobi in one minute

Bemobi is the **payments layer of the large companies that bill consumers every month**: telecom, energy, water, education and
healthcare. It delivers the bill in the client's app or on WhatsApp, orchestrates every payment rail (Pix, Pix Automático, cards,
wallets, bank slips) behind a single integration, and gets paid on each transaction routed through it.

| Indicator | Value | Basis and source |
|---|---|---|
| Net revenue 2025 | **R$728.8mm** | harmonized (excludes the gross-up of physical top-up resale) · 2025 audited statements |
| Adjusted EBITDA 2025 | R$245.0mm (33.6%) | adjusted, the company's headline |
| **Normalized EBITDA 2025** | **R$213mm (29.2%)** | **valuation basis**: adjusted minus add-backs that recur |
| TPV 2025 → 2026E | R$10.9bn → R$15.2bn | `Build-Up` |
| Digital take rate | ~2.4% (2Q26) | reported; the most sensitive variable |
| Wallet penetration of served accounts | **3.8%** | 2Q26 earnings presentation, p. 18 |
| Clients | 7 of the 10 largest telcos, 8 of the 10 largest utilities, 12 of the 15 largest recurring-service companies | IR |
| Market cap | R$1.98bn (R$23.76/share, 31 Jul 2026) | B3 |
| Largest shareholder | Otello, **38.22%**, a holding listed in Oslo, no shareholder agreement | 2026 Reference Form |

**Revenue mix (2025, R$728.8mm):** Payments 39% · Subscriptions and legacy 28% · SaaS 21% · Microfinance 11%. From 2026 the mix adds
**Paytime** (50.1%, consolidated since 1Q26), a white-label payments platform for SMBs.

<table>
<tr>
<td width="50%"><img src="docs/img/slide_05.png" alt="Slide 5 — Bemobi at a Glance"></td>
<td width="50%"><img src="docs/img/slide_06.png" alt="Slide 6 — Business Model Explained"></td>
</tr>
<tr>
<td align="center"><sub>Slide 5 · Bemobi at a Glance: revenue, margin, mix, TPV and take rate</sub></td>
<td align="center"><sub>Slide 6 · the business model through the journey of a R$100 bill</sub></td>
</tr>
</table>

---

## 4. The problem the thesis solves: capital policy

The central finding came from the **audited statements**, not from the earnings decks:

| Fact | Value | Source |
|---|---|---|
| Returned to shareholders in 2025 | **R$288.0mm** | 2025 audited statements |
| Real free cash flow in 2025 | **R$61mm** | 2025 audited statements, de-cumulated cash flow (`DADOS` §9) |
| Adjusted net cash | **R$578mm** (2024) → R$179mm (4Q25) → **R$114mm** (2Q26) | `DADOS` §10.2 |
| Net payments float | R$62.9mm (2024) → **R$200.1mm** (2Q26) | `DADOS` §11 |

The company paid out almost **five times** its free cash flow and funded the gap from the balance sheet, while its fastest-growing
business (payments) **consumes capital**: the float grows with TPV. A minority shareholder locked into a 100% payout cannot change that
rule. **Whoever buys the 38% block can.** The same evidence that weakens the public-market thesis builds the PE thesis.

<p align="center"><img src="docs/img/g05_caixa_payout.png" width="80%" alt="Cash and payout"></p>
<p align="center"><sub>Left: 2025 cash returned vs. generated (4.7x). Right: adjusted net cash, −80% in 18 months</sub></p>

---

## 5. The four value-creation theses

Design rule: **each thesis moves its own line of the model**, so no real is ever counted twice. The IRR bridge follows the order
volume → price → margin → capital.

| Deck order | Thesis | What it moves | Model line | IRR | Δ IRR |
|---|---|---|---|---|---|
| — | **Standalone** (the company as it is, 100% payout) | — | — | **17.28%** | — |
| 4 | **Tier-1 Wallet-Share Expansion** | volume: TPV growth in existing accounts | `Build-Up` row 11 | 18.71% | **+1.43pp** |
| 2 | **Recurring Payments** | price and mix: digital take rate | `Build-Up` row 12 | 19.80% | **+1.09pp** |
| 3 | **Cross-Selling on the Installed Base** | margin: COGS and SG&A over revenue | `Build-Up` rows 30 and 35 | 22.50% | **+2.70pp** |
| 1 | **Consolidation Platform** | capital: idle cash, float receivables, undrawn BNDES line | `Teses` tab | **24.36%** | **+1.86pp** |

<p align="center"><img src="docs/img/escada_tir.png" width="85%" alt="IRR bridge"></p>
<p align="center"><sub>IRR bridge of the final model: 17.28% → 24.36% (<code>Atribuição TIR!F9:I9</code>, <code>Teses!I34</code>)</sub></p>

**1 · Tier-1 Wallet-Share Expansion: the growth is already inside the client base.** Bemobi already serves Brazil's largest billers
but processes only **3.8%** of their wallet (~R$400bn a year). Each +1pp of wallet share ≈ R$4bn of TPV ≈ R$86mm of revenue. The fund
case takes TPV from R$15.2bn (2026E) to **R$44.5bn (2032E)**, which requires reaching **~11%** of that wallet without winning a single
new client.

**2 · Recurring Payments: a higher-value mix.** Pix Automático and card-on-file recurrence turn a monthly bill into a standing mandate.
The model **accepts take-rate compression** (2.6% in 2025 → 2.2% in 2032E); the thesis only slows that decline through the recurring
mix. Payments + Paytime go from 49% to 68% of revenue.

**3 · Cross-Selling on the Installed Base: more products per client turn into margin.** SaaS (R$183mm → R$334mm) and Paytime
white-label (R$101mm → R$203mm) are sold through the same Tier-1 channel. Normalized EBITDA margin rises from **31% to 42%**
(2026E–2032E) because each R$100 of new revenue costs **R$19 of SG&A**, against R$39 in 2025. It is the largest thesis and the largest
sensitivity.

**4 · Consolidation Platform: the capital only a reference shareholder can release.** Pay out the idle net cash in 2027 (R$114mm),
advance 80% of the net float through receivables assignment, and use the contracted but undrawn BNDES line (R$46mm). **The base case
includes no acquisitions**: the bolt-on test (`Teses!C176:J214`) shows that buying companies without synergies only avoids diluting the
IRR below **~4.65x** EBITDA, against the ~10.1x paid for Paytime.

<table>
<tr>
<td width="50%"><img src="docs/img/slide_17.png" alt="Slide 17 — Tier-1 Wallet Share"></td>
<td width="50%"><img src="docs/img/slide_15.png" alt="Slide 15 — Cross-Selling and margin"></td>
</tr>
<tr>
<td align="center"><sub>Slide 17 · Tier-1 Wallet Share turns existing accounts into volume</sub></td>
<td align="center"><sub>Slide 15 · revenue more than doubles on a much lighter SG&A base</sub></td>
</tr>
</table>

The full defense of each thesis (what it proves, what it does **not** prove, the math and the break criterion) is in
[`analise/TESES_BMOB3.md`](analise/TESES_BMOB3.md) and [`analise/TESE_APROFUNDADA_BMOB3.md`](analise/TESE_APROFUNDADA_BMOB3.md) §4.

---

## 6. The deal

**Sources and uses (R$mm):**

| Uses | | Sources | |
|---|---|---|---|
| Secondary block purchase | 777.4 | Fund equity | 789.1 |
| Transaction costs (1.5%) | 11.7 | Acquisition debt | 0.0 |
| **Total** | **789.1** | **Total** | **789.1** |

**Valuation bridge (R$mm):** market cap 1,982 − gross cash 328 + BNDES debt 41 + earn-outs 173 = **EV 1,868** = 6.67x normalized 2026E
EBITDA of R$280mm. Contingencies and the cash-settled incentive plan (R$111mm) are left to diligence as price adjustments.

**Why 100% equity and no debt:** value comes from changing the capital policy and reinvesting in growth, not from financial leverage.
Without acquisition debt, the return depends only on operations and released capital, which makes the thesis easier to defend.

**The structural risk:** **Article 42 of the bylaws** requires anyone crossing 25% of the shares to launch a tender offer for all
shares. With a tender offer at 100% acceptance, IRR falls to **18.1% or 14.9%**, depending on the structure. A shareholder-meeting
waiver is a condition precedent to the investment.

<table>
<tr>
<td width="50%"><img src="docs/img/fonte_Estatuto_pag12_art42.png" alt="Bylaws, Article 42"></td>
<td width="50%"><img src="docs/img/g07_opa.png" alt="IRR with and without the tender offer"></td>
</tr>
<tr>
<td align="center"><sub>Bylaws, p. 12: Article 42 (primary source, in Portuguese)</sub></td>
<td align="center"><sub>IRR impact of the tender offer (<code>Deal!C63:F95</code>)</sub></td>
</tr>
</table>

---

## 7. Returns, scenarios and sensitivities

| Case | Exit EBITDA (R$mm) | Exit multiple | MOIC | IRR |
|---|---|---|---|---|
| Bear + capital levers | 677 | 6.33x | 2.72x | 22.01% |
| Base, operations only (theses 1–3) | 725 | 6.67x | 3.10x | 22.50% |
| **Base + capital levers (fund case)** | **725** | **6.67x** | **3.01x** | **24.36%** |
| Bull + capital levers | 786 | 7.33x | 3.99x | 31.81% |

**Fund cash flow:** R$789mm invested on 1 Jan 2027; R$607mm of dividends from 2027 to 2032 plus R$1,770mm at exit = **R$2,377mm
(3.0x)**. The capital levers pull cash forward: they trade 0.09x of MOIC for +1.9pp of IRR.

<table>
<tr>
<td width="50%"><img src="docs/img/g03_fluxo_fundo.png" alt="Fund cash flow"></td>
<td width="50%"><img src="docs/img/g04_sensibilidade.png" alt="Sensitivity"></td>
</tr>
<tr>
<td align="center"><sub>Fund cash flow, case with the four theses</sub></td>
<td align="center"><sub>IRR with the four theses: entry price × exit multiple</sub></td>
</tr>
</table>

**What moves the return most** (deck p. 4 and `Scenarios`): bear costs take the standalone IRR from 17.3% to **13.1%** (the largest
single sensitivity); a bear take rate, to **16.2%**; a 20% premium to Otello, to 19.7%; an exit at 5.0x, to 19.6%.

---

## 8. Risks and what would kill the thesis

| Risk | Mechanism | KPI to monitor |
|---|---|---|
| **Client insourcing and settlement terms** | large clients could bring part of the service in-house, split it across providers or demand faster settlement (shrinking the float) | renewals, average settlement term |
| **Take-rate compression and float** | Pix and banks could compress the take rate faster; working capital rises from R$226mm to R$513mm (2025–2032E) | quarterly take rate, NWC/revenue |
| **Margin delivery and legacy decay** | margins must rise 11pp; Subscriptions (−5% p.a.) and Microfinance (−2% p.a.) shrink | incremental SG&A per R$100 of revenue |
| **Account ramp and concentration** | 2026E TPV growth of +39% depends on new Tier-1 accounts ramping up; revenue is concentrated in a few clients | TPV per account, top-10 clients |
| **Structure** | Article 42 tender offer; influence with 38% and no control | meeting waiver, governance rights |

**What kills the thesis:** a gross margin that does not recover (IRR 21.3%), a 20% premium to Otello (19.7%), an exit at 5.0x (19.6%),
a mandatory tender offer for all shares (14.9% to 18.1%), or no governance rights at all (thesis 4 is worth zero and the case falls back
to 22.5%).

<p align="center"><img src="docs/img/slide_04.png" width="80%" alt="Slide 4 — Thesis & Risks"></p>

---

## 9. The deck, slide by slide

[`Apresentacao_BEMOBI_PEP_2026_vFinal.pdf`](Apresentacao_BEMOBI_PEP_2026_vFinal.pdf) · 19 pages · English · values in BRL · built on the
Private Equity Practice deck format (answer-first, macro to micro, "the title states, the chart proves").

| Page | Slide | What it proves |
|---|---|---|
| 1 | Cover | team and mentors |
| 2 | Agenda | Executive Summary → Bemobi → Industry → Value Creation (four theses) → Transaction |
| 3 | Executive Summary | objective, asset, problem, value creation, transaction and return in six lines |
| 4 | Thesis & Risks | the theses with confidence levels, each risk tied to a KPI |
| 5 | Bemobi at a Glance | revenue, margin, revenue mix, TPV × take rate, leverage |
| 6 | Business Model Explained | the journey of a R$100 bill and the SaaS–Payments flywheel |
| 7 | Strong Client Expansion | 12 of the 15 largest recurring-service companies are clients; 2025 wins |
| 8 | Industry Overview | essential bills grow steadily; legacy bill rails fell from 49% to 12% of transactions in a decade (Central Bank) |
| 9 | Addressable Market | a R$1tn bill-payment market; the wallet of existing accounts is ~R$400bn; the case needs ~11% |
| 10 | Too Good to Leave, Too Hard to Rebuild | one integration for every rail: why billers neither leave nor insource |
| 11 | Competitive Advantage | product breadth, accumulated capabilities and operational integration |
| 12 | Recurring Payments | TPV, take rate, payments revenue and Pix Automático adoption |
| 13 | Where Bemobi Sits | the flow of one monthly bill and how Bemobi gets paid on any rail |
| 14 | White Space in the Installed Base | products sold by vertical and new engines outgrowing legacy |
| 15 | Margin | revenue more than doubles on a much lighter SG&A base; margin +11pp; FCFE |
| 16 | Tier-1 Wallet Share (divider) | the R$400bn wallet and the share needed by 2032E |
| 17 | Tier-1 Wallet Share | presence in the largest billers, quarterly TPV and the path to ~11% |
| 18 | Deal at a Glance | cheque, structure, valuation bridge, fund cash flow and returns by scenario |
| 19 | Q&A | — |

<details>
<summary><b>See all slides</b></summary>

| | |
|---|---|
| <img src="docs/img/slide_02.png"> | <img src="docs/img/slide_03.png"> |
| <img src="docs/img/slide_07.png"> | <img src="docs/img/slide_08.png"> |
| <img src="docs/img/slide_09.png"> | <img src="docs/img/slide_10.png"> |
| <img src="docs/img/slide_11.png"> | <img src="docs/img/slide_12.png"> |
| <img src="docs/img/slide_13.png"> | <img src="docs/img/slide_14.png"> |
| <img src="docs/img/slide_16.png"> | <img src="docs/img/slide_19.png"> |

</details>

The full deck record (each chart with data, source and Excel cell, plus the speech and counterpoint of each slide) is in
[`analise/Storytelling_BMOB3.md`](analise/Storytelling_BMOB3.md) (PT).

---

## 10. The Excel model, tab by tab

[`Modelo_BMOB3.xlsx`](Modelo_BMOB3.xlsx) · 16 tabs · blue inputs with a source column, black formulas, green links · every historical
input comes from [`DADOS_BMOB3.md`](analise/DADOS_BMOB3.md). Some tab names and labels are in Portuguese.

| Tab | Role |
|---|---|
| `Cover` | cover |
| `Control Panel` | scenario selector (bear/base/bull), payout, acquisition debt (off) and structure; shows operating and all-theses IRR and MOIC |
| `Scenarios` | drivers by scenario (TPV, take rate, COGS, SG&A, working capital) and the recalculated red team (`C123:J134`) |
| `Historical` | historical series by revenue engine, adjusted and normalized EBITDA, net income, capex, real FCF, distributions, cash and take rate, plus the 2Q26 entry inputs (cash, BNDES, earn-outs, float, contingencies, incentive plan, price, shares) |
| `Build-Up` | **the core of the model**: five separate revenue engines (Payments = TPV × take rate, Paytime, SaaS, Microfinance, Subscriptions), costs, normalized EBITDA and the wallet-share memo (`G54:M59`) |
| `BMOB Standalone Model` | full projection of the company without the theses: income statement, PP&E and intangibles, working capital, float, BNDES and FCFE |
| `Valuation` | exit-multiple DCF (R$33.49/share) |
| `WACC` | BRL cost of equity (18% Ke, flagged as an estimate) |
| `Macro` | Brazil (GDP, unemployment, IPCA inflation, Selic, TJLP) and US (10-year Treasury, inflation) assumptions, and the PTAX FX rate |
| `Deal` | sources and uses, valuation bridge, economic stake and the bylaws **tender-offer module** (`C63:F95`) |
| `Deal e Retornos` | dated fund cash flow and a selectable exit year (2030–2037) |
| `Returns` | fund ledger, bear/base/bull cases, live sensitivity tables and the IRR decomposition by source |
| `Atribuição TIR` | the bridge standalone → thesis 1 → thesis 2 → thesis 3 (`F9:I9`) |
| `Teses` | thesis 4 assumptions, summary by case, final bridge (`E156:J163`) and the bolt-on test (`C176:J214`) |

<p align="center"><img src="docs/img/excel_control_panel.png" width="60%" alt="Excel — Control Panel"></p>
<p align="center"><sub><code>Control Panel</code>: one selector switches the scenario of the whole model</sub></p>

<p align="center"><img src="docs/img/excel_build_up.png" width="100%" alt="Excel — Build-Up"></p>
<p align="center"><sub><code>Build-Up</code>: TPV × take rate, revenue by engine, costs, normalized EBITDA and the wallet-share memo</sub></p>

<table>
<tr>
<td width="50%"><img src="docs/img/excel_teses.png" alt="Excel — Teses"></td>
<td width="50%"><img src="docs/img/excel_deal.png" alt="Excel — Deal"></td>
</tr>
<tr>
<td align="center"><sub><code>Teses</code>: Consolidation Platform assumptions and summary by case</sub></td>
<td align="center"><sub><code>Deal</code>: sources and uses and valuation bridge</sub></td>
</tr>
</table>

<p align="center"><img src="docs/img/excel_returns.png" width="100%" alt="Excel — Returns"></p>
<p align="center"><sub><code>Returns</code>: the fund ledger and returns by case</sub></p>

**Data-hygiene rules that keep the model honest** (detail in `DADOS` §22 and `TESE_APROFUNDADA` §8.3):

1. run on **normalized EBITDA** (R$213mm), not adjusted (R$245mm): add-backs recur at a serial acquirer;
2. **never divide total payments revenue by TPV**: revenue has three components and TPV only measures digital (2.4%, not 2.87%);
3. **declining take rate in the base case**: a flat take rate would be a disguised bull case;
4. **Paytime consolidated at 50.1%**, with minorities (13.2% of net income) in the equity bridge;
5. the **float consumes cash** and flows through FCFE;
6. **de-cumulate the cash-flow statement**: the company's quarterly columns are year-to-date;
7. earnings series always from the restated `KPIs` tab of the IR workbook;
8. start from the **R$114mm** adjusted net cash, not the figure from 18 months earlier.

---

## 11. Twelve research findings

The full version, with the reading of each finding, is in
[`TESE_APROFUNDADA_BMOB3.md` §11](analise/TESE_APROFUNDADA_BMOB3.md#11-os-doze-achados-que-sustentam-a-tese-brainstorm-crítico) (PT).

1. **R$288mm returned against R$61mm of real FCF** in 2025: the payout was funded by the balance sheet.
2. **Adjusted net cash down 80% in 18 months** (R$578mm → R$114mm).
3. **The float tripled** (R$63mm → R$200mm) and is funded with the company's own capital.
4. **Otello holds 38.22% with no shareholder agreement** and no declared controller: the block is transactable.
5. **Article 42 of the bylaws:** mandatory tender offer above 25%, the largest structural risk.
6. **3.8% penetration** in accounts Bemobi already serves: growth sits inside the base.
7. **The take rate is falling** and the model accepts it: 2.6% → 2.2% by 2032E.
8. **The right take rate is ~2.4%, not 2.87%**: the classic error of dividing total revenue by TPV.
9. **Adjusted EBITDA of R$245mm vs. normalized R$213mm**: valuation uses normalized.
10. **77% of COGS is top-up pass-through**: the economic gross margin is ~60%, between 25.7% reported and 72.8% adjusted.
11. **Buying cheap is not enough:** acquisitions without synergies only avoid diluting IRR below ~4.65x EBITDA.
12. **224 reconciliation tests, 219 passed**; the 5 failures are inconsistencies in the company's own IR workbook, and the accounts show
    **8 acquisitions** where the presentation lists 6.

<table>
<tr>
<td width="50%"><img src="docs/img/fonte_2T26_pag18_wallet.png" alt="2Q26 presentation, p. 18"></td>
<td width="50%"><img src="docs/img/fonte_BemobiDay_pag77_penetracao.png" alt="Bemobi Day, p. 77"></td>
</tr>
<tr>
<td align="center"><sub>Primary source: 2Q26 earnings presentation, p. 18 (3.8% penetration)</sub></td>
<td align="center"><sub>Primary source: Bemobi Day 2025, p. 77 (penetration by vertical)</sub></td>
</tr>
</table>

---

## 12. Method: how every number was built

**Source hierarchy (which number wins when two sources disagree):** audited annual statements → quarterly filings → Reference Form →
earnings release → earnings presentation → Investor Day (management basis, unaudited) → sell-side and aggregators (secondary).

**The basis rule.** Bemobi reports on several bases, and mixing them is the project's largest error risk. Every number in this
repository states its basis:

| Basis | What it is |
|---|---|
| Accounting | the regulatory (CVM) view, no harmonization |
| Harmonized | excludes the gross-up of M4U's top-up resale |
| Adjusted | harmonized minus add-backs (incentive plan, M&A, restructuring): the company's headline |
| **Normalized** | without the add-backs that recur: **the valuation basis** |
| Organic | ex-Paytime |
| FX-neutral | without currency effects |
| Management | Investor Day basis (annualized run-rate), never used to override an audited figure |

**Epistemic separation.** Each statement is labeled as **reported fact**, **our calculation**, **management claim**, **assumption**,
**estimate** or **gap**. A number without a source becomes a gap, never a guess.

**Rebuild the number, don't copy it.** Every anchor was recalculated from the source: **224 reconciliation tests** (`DADOS` §25), with
the score reported even when a test fails. The 19 inconsistencies found between deck, release, workbook and audited statements are logged
in `DADOS` §22, and the gaps (what the company does not disclose, such as NRR, churn and CAC) in `DADOS` §23.

**Four-layer critical lens.** Every relevant data point answers: what it shows (fact, unit, period, basis) → what it implies (good or
bad, and for whom) → what it proves about the thesis → what the counterpoint is.

---

## 13. Python code

Python was used to extract the IR PDFs, build and version the model, audit formulas, check the storyline against the Excel model and
render the charts. Setup:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
```

### Active tools (`tools/`)

| Script | What it does | How to run |
|---|---|---|
| [`extract_pdf.py`](tools/extract_pdf.py) | extracts the text of IR PDFs (releases, quarterly and annual statements, Reference Form) page by page into `.txt`, or just the title of each slide | `python tools/extract_pdf.py "fontes_bemobi/ITR_e_DFP/DFP 4T25.pdf" out.txt` |
| [`valida_story_excel.py`](tools/valida_story_excel.py) | checks the storyline anchors (revenue, EBITDA, net income) against the IR workbook cells, listing every tab including hidden ones | `python tools/valida_story_excel.py` |
| [`docs/onepager/gera_onepager.py`](docs/onepager/gera_onepager.py) | builds the thesis on a page in HTML/CSS with SVG charts and renders the 2160 × 2700 px PNG (4:5, LinkedIn portrait) | `python docs/onepager/gera_onepager.py` |
| [`gera_imagens_readme.py`](tools/gera_imagens_readme.py) | renders the charts and prints in this README from the deck, `Modelo_BMOB3.xlsx` and source pages | `python tools/gera_imagens_readme.py` |

### Model build, version by version (`tools/_historico/`)

| Script | What it did |
|---|---|
| `build_modelo_bmob3.py` | builds v0.1: a 12-tab skeleton and foundation tabs from `DADOS_BMOB3.md` |
| `build_modelo_v02.py` | v0.2: builds the data layer for every chart (`GRAF` tab) |
| `build_modelo_v03.py` | v0.3: return model for an all-equity investment with no debt (QoE, investment, DCF, returns) |
| `build_modelo_v04.py` | v0.4: full rebuild after finding a material error in v0.3 (projection from the wrong basis) |
| `build_modelo_v05.py` | v0.5: fixes the fund ledger and centralizes assumptions |
| `verifica_v04.py`, `verifica_v05.py` | independent formula audit (recalculation with `pycel` and checks after Excel recalculation) |
| `sens_v04.py`, `snapshot_valores_v04.py` | sensitivity tables and a values-only copy of the model |
| `gen_graficos.py`, `sync_graf_v07.py` | render the `GRAF` charts and keep the chart manifest in sync with the storyline |
| `build_modelo_v09_hologic_style.ps1`, `build_modelo_v14/` to `build_modelo_v18/` | institutional Excel formatting and versioned method fixes (each folder holds the operations, the apply step and the check) |
| `red_team.py` | cross-check of the final model: recomputes return anchors and internal integrity |
| `qa_padrao_deck.py`, `qa_storytelling_bmob3.py`, `p6_qa_storytelling.py` | storyline validators from the build phase (required fields, 3 to 4 visuals per slide, title length) |
| `build_storytelling_*.py` | generators of the storyline scripts and guides in PDF |

Verification outputs live in `Modelo_BMOB3/_historico/` (`_verificacao_v0X.txt`, `resultados_v0X.json`).

---

## 14. Repository map

```
Private-Equity-Practice-2026.2/
│
├── README.md                                  main guide (Portuguese)
├── README.en.md                               this file
├── Apresentacao_BEMOBI_PEP_2026_vFinal.pdf    🏁 final deck (19 pages)
├── Modelo_BMOB3.xlsx                          🧮 final model (16 tabs)
├── Bemobi_BMOB3_Thesis_OnePager.png           🖼️ the thesis on a page
├── requirements.txt · LICENSE
│
├── analise/                                   🔬 research and thesis (Portuguese)
│   ├── TESE_APROFUNDADA_BMOB3.md                  the full thesis in depth + the 12 findings
│   ├── TESES_BMOB3.md                             the defense of each of the four theses, with the math
│   ├── DADOS_BMOB3.md                             data book: source, page and basis for every number; 224 tests
│   ├── Roteiro_analise_bmob3_PEP.md               base analysis: company, industry, financials, moats, risks, sell-side
│   ├── funcionamento_detalhado.md                 how Bemobi works inside: payments, AI, costs, switching costs, disclosed risks
│   └── Storytelling_BMOB3.md                      the deck slide by slide: data, Excel cells, speech and counterpoint
│
├── fontes_bemobi/                             📁 public primary sources + one _RESUMO.md (summary) per type
│   ├── ITR_e_DFP/                                 2025 audited statements, 1Q26 and 2Q26 quarterly filings
│   ├── Formulario_de_referencia/                  2026 Reference Form
│   ├── Release_de_resultados/                     2Q25, 4Q25, 2Q26 earnings releases
│   ├── Apresentacao_de_resultados/                2Q25, 4Q25, 1Q26, 2Q26 earnings presentations
│   ├── Planilha_de_resultados/                    4Q25 and 2Q26 IR workbooks
│   └── Outros_BMOB3/                              Bemobi Day 2025 (Investor Day) and bylaws
│
├── Modelo_BMOB3/                              🧮 model evolution
│   ├── Modelo_BMOB3_2026-11-23_pre-v5.xlsx        23 Nov version (first with the four theses)
│   ├── _historico/                                v0.1 to v1.9 + verification outputs (txt/json)
│   └── graficos/                                  historical-data charts from the research phase
│
├── outputs/                                   📤 other pieces
│   ├── Apresentacao_BEMOBI_PEP_2026_v1.pdf        first deck version
│   ├── Apresentacao_BEMOBI_PEP_2026_vFinal_2026-11-27.pdf   27 Nov version
│   └── QA_Stress_Test_Bemobi.pdf                  likely panel questions and how to answer them
│
├── tools/                                     🔧 Python code (active) · _historico/ = model builds
└── docs/                                      🖼️ img/ = slide, Excel and source prints and charts; onepager/ = source of the one-page image
```

---

## 15. Project timeline

| When (2026) | Step |
|---|---|
| Sep | full read of the primary sources (audited statements, quarterly filings, the 276-page Reference Form, releases, presentations, IR workbooks, Bemobi Day); one summary per source |
| Sep–Oct | data book with 224 reconciliation tests; discovery of the gap between cash generated and cash returned |
| Oct | first model (v0.1–v0.2) and the **structure decision: 100% equity, no acquisition debt** (v0.3), instead of an LBO; value now comes from capital policy and growth |
| Oct | full rebuild in v0.4 after finding a material basis error in the projection; independent formula audit |
| Nov | model v0.5–v1.9: fund ledger with dated cash flows (XIRR), institutional formatting, separate revenue engines, red team |
| 21 Nov | three-thesis version (Payments Growth, Operating Efficiency, Capital Structure) |
| 23 Nov | **the four final theses**, each moving its own line of the model |
| 27 Nov | final model (v5): recalibrated bear case, exit-multiple DCF, bylaws tender-offer module, recalculated red team |
| 28 Nov | final presentation to the panel |

---

## 16. Errata, limitations and disclaimer

**Errata in the delivered deck.** Slide 3 shows the bear case from an earlier model version (1.10x and 2.0%). The correct figure is the
one on slide 18 and in the `Returns` tab of the final model: **2.72x and 22.01%**. The full list is in
[`analise/Storytelling_BMOB3.md`](analise/Storytelling_BMOB3.md) ("Errata do deck entregue").

**Limitations.** The company does not disclose retention, NRR, churn, CAC or per-client ramp curves; the fund case uses the bull-scenario
operating drivers, and each difference from the base case must be proven in commercial diligence. The 18% cost of equity is an estimate.
Data cut-off 2Q26; share price as of 31 Jul 2026.

**Sources.** All primary sources are public Bemobi documents (IR and CVM). Sell-side reports and third-party materials consulted during
the research are cited with source and date but are not redistributed here.

**Disclaimer.** Academic work produced within a training program. It is not investment advice, does not represent the views of Advent
International, Warburg Pincus or Bemobi, and uses no non-public information.

---

## 17. Team and acknowledgements

**Team:** João Mendes · Camila Pires · Lucas Cruz · Julia Soares
**Mentors:** Fernando Varella and Fernando Maia

Thanks to our mentors for reviews that made the thesis better, and to the team for the work together all the way to the panel.

<sub>MIT license for the code and original documents in this repository. The Bemobi documents in `fontes_bemobi/` belong to the
company and are included only as cited public sources.</sub>
