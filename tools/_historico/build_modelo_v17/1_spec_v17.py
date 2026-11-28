"""Gera ops_v17.json: v1.6 -> v1.7. Teses reescritas (I: bolt-ons a múltiplo baixo; II: dívida colateralizada em float),
medidas como sobreposição sobre o caso do fundo (K=3). Aplicado por 2_aplica_ops_v17.ps1.
Uso: python tools/build_modelo_v17/1_spec_v17.py
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
ops = []
def op(**k): ops.append(k)
def setf(sheet, cell, v): op(op="set", sheet=sheet, cell=cell, v=v)
A = "Atribuicao_TIR"; T = "Teses_v2"

# ---- Atribuicao_TIR: tabela de dados com FCFE e float por passo K (linha de entrada D4)
setf(A, "B120", "H. Insumos por passo K (tabela de dados; entrada = D4): FCFE e float do motor")
for col, k in zip("DEFGH", range(5)):
    setf(A, f"{col}121", k)
labels = ["FCFE 2027E (R$ mm)", "FCFE 2028E", "FCFE 2029E", "FCFE 2030E", "FCFE 2031E",
          "Float 2026E (R$ mm)", "Float 2027E", "Float 2028E", "Float 2029E", "Float 2030E", "Float 2031E"]
srcs = ["H91", "I91", "J91", "K91", "L91", "G65", "H65", "I65", "J65", "K65", "L65"]
for i, (lab, src) in enumerate(zip(labels, srcs)):
    r = 122 + i
    setf(A, f"B{r}", lab)
    setf(A, f"C{r}", f"='BMOB Standalone Model'!{src}")
op(op="table", sheet=A, rng="C121:H132", rowinput="D4")
# Linhas usadas pela aba de teses: FCFE 2027..2031 = G122..G126; float 2026..2031 = G127..G132

# ---- Teses_v2 (tese 3 reescrita: caixa ocioso + float com recebíveis + BNDES; memo: bolt-on ao preço real da Paytime)
op(op="addsheet", name=T, after=A)
setf(T, "B1", "Teses reescritas (v1.7): T3 Capital = caixa ocioso + float financiado por recebíveis + BNDES subsidiado")
setf(T, "B2", "Sobreposição sobre o caso do fundo (K=3, payout 100% do FCFE). A base reproduz Atribuicao_TIR!G9. T1 e T2 vêm de Atribuicao_TIR §E.")
inp = [
 (4, "M_acq (memo): múltiplo implícito pago pela Paytime, 100% (= C11)", "=C11"),
 (5, "Paytime: caixa pago + escrow pelos 50,1% (R$ mm) [DADOS §16: 18,971 + 9,125]", 28.096),
 (6, "Paytime: participação adquirida [DADOS §16]", 0.501),
 (7, "Paytime: opções sobre os 49,9%, valor justo 2025 (R$ mm) [DADOS §10.5]", 127.376),
 (8, "Paytime: receita líquida 9M25 (R$ mm) [DADOS §16]", 57.9),
 (9, "Paytime: margem EBITDA 2025, aproximada [DADOS §16]", 0.20),
 (10, "Paytime: EBITDA anualizado (R$ mm) = receita 9M25 × 4/3 × margem", "=C8*4/3*C9"),
 (11, "Paytime: múltiplo implícito, 100% = (caixa + escrow + opções) / EBITDA anualizado", "=(C5+C7)/C10"),
 (12, "κ: conversão FCFE / EBITDA, 2031E, fundo K=3 [est]", f"={A}!G126/{A}!G11"),
 (13, "α: adiantamento sobre o float líquido (cessão de recebíveis de cartão) [est]", 0.8),
 (14, "Spread da cessão sobre a taxa de caixa [est]", 0.02),
 (15, "Custo da cessão, pré-IR = cash yield + spread", "=Scenarios!H12+C14"),
 (16, "Custo do BNDES, pré-IR (Scenarios!H13)", "=Scenarios!H13"),
 (17, "BNDES contratado e não sacado (R$ mm) [DADOS §10.4: 65,716 − 19,700]", 46.016),
 (18, "Caixa líquido ajustado distribuído em 2027 (R$ mm) [Deal!F16; DADOS §10.5]", "=Deal!F16"),
 (19, "Cash yield (Scenarios!H12)", "=Scenarios!H12"),
 (20, "Alíquota de IR (Scenarios!H10)", "=Scenarios!H10"),
 (21, "s: participação econômica do fundo", f"={A}!K5"),
 (22, "m_out: múltiplo de saída (= entrada)", f"={A}!K9"),
 (23, "EBITDA normalizado 2031E, fundo K=3 (R$ mm)", f"={A}!G11"),
 (24, "Dívida líquida ampliada 2031E, fundo K=3 (R$ mm; − = caixa líquido)", f"={A}!G12"),
 (25, "F: investimento do fundo (R$ mm)", f"={A}!K4"),
]
for r, lab, v in inp:
    setf(T, f"B{r}", lab); setf(T, f"C{r}", v)

CASES = [("C", "Base: fundo v1.6", (0, 0, 0, 0)), ("D", "T3a: caixa ocioso", (0, 0, 0, 1)),
         ("E", "T3b: float com recebíveis", (0, 1, 0, 0)), ("F", "T3c: BNDES subsidiado", (0, 0, 1, 0)),
         ("G", "T3: capital completa", (0, 1, 1, 1)), ("H", "Memo: bolt-on ao preço da Paytime", (1, 0, 0, 0))]
setf(T, "B28", "Resumo por caso")
for lab, r in [("Bolt-on ativo", 29), ("Float com recebíveis ativo", 30), ("BNDES ativo", 31), ("Caixa ocioso ativo", 32)]:
    setf(T, f"B{r}", lab + " (1 = sim)")
for col, name, sw in CASES:
    setf(T, f"{col}28", name)
    for r, v in zip((29, 30, 31, 32), sw):
        setf(T, f"{col}{r}", v)
setf(T, "B33", "TIR do fundo"); setf(T, "B34", "MOIC"); setf(T, "B35", "Δ TIR vs fundo v1.6 (p.p.)")
setf(T, "B36", "Δ TIR vs standalone (p.p.)"); setf(T, "B37", "Check: base = Atribuicao_TIR!G9 (deve ser 0)")

HEAD = ["Data", "Ano", "FCFE K=3", "Float K=3", "Saldo cessão de recebíveis", "Saldo BNDES adicional",
        "Juros após IR", "Caixa ocioso: distribuição − rendimento perdido", "Caixa do equity antes de M&A",
        "Reinvestido em bolt-on", "EBITDA adquirido (estoque)", "Distribuição ao fundo (× s)", "Fluxo do fundo"]
for j, (col, name, _) in enumerate(CASES):
    h = 40 + 16 * j
    swI, swF, swB, swC = (f"${col}${r}" for r in (29, 30, 31, 32))
    setf(T, f"B{h}", f'="Caso: "&{col}28')
    for c, lab in zip("BCDEFGHIJKLMN", HEAD):
        setf(T, f"{c}{h+1}", lab)
    setf(T, f"B{h+2}", "=Returns!E17"); setf(T, f"N{h+2}", "=-$C$25")
    for i in range(5):
        r = h + 3 + i; q = r - 1
        Fp = "0" if i == 0 else f"F{q}"; Gp = "0" if i == 0 else f"G{q}"; Lp = "0" if i == 0 else f"L{q}"
        setf(T, f"B{r}", f"=Returns!{'FGHIJ'[i]}17"); setf(T, f"C{r}", 2027 + i)
        setf(T, f"D{r}", f"={A}!$G${122+i}"); setf(T, f"E{r}", f"={A}!$G${128+i}")
        setf(T, f"F{r}", f"={swF}*$C$13*E{r}")
        setf(T, f"G{r}", f"={swB}*$C$17")
        setf(T, f"H{r}", f"=($C$15*({Fp}+F{r})/2+$C$16*({Gp}+G{r})/2)*(1-$C$20)")
        setf(T, f"I{r}", f"={swC}*({'$C$18' if i == 0 else '0'}-$C$18*$C$19*(1-$C$20))")
        setf(T, f"J{r}", f"=D{r}+(F{r}-{Fp})+(G{r}-{Gp})-H{r}+I{r}")
        setf(T, f"K{r}", f"={swI}*MAX(0,J{r}+$C$12*{Lp})")
        setf(T, f"L{r}", f"={Lp}+K{r}/$C$4")
        setf(T, f"M{r}", f"=(1-{swI})*MAX(0,J{r})*$C$21")
        setf(T, f"N{r}", f"=M{r}+{('$N$' + str(h+8)) if i == 4 else '0'}")
    setf(T, f"B{h+8}", "Valor de saída ao fundo = s × [m_out × (EBITDA + adquirido) − dívida líquida − cessão − BNDES − caixa distribuído]")
    setf(T, f"N{h+8}", f"=$C$21*($C$22*($C$23+L{h+7})-$C$24-F{h+7}-G{h+7}-{swC}*$C$18)")
    setf(T, f"B{h+9}", "TIR do fundo"); setf(T, f"N{h+9}", f"=XIRR(N{h+2}:N{h+7},B{h+2}:B{h+7})")
    setf(T, f"B{h+10}", "MOIC"); setf(T, f"N{h+10}", f"=(SUM(M{h+3}:M{h+7})+N{h+8})/$C$25")
    setf(T, f"{col}33", f"=N{h+9}"); setf(T, f"{col}34", f"=N{h+10}")
    setf(T, f"{col}35", f"={col}33-$C$33"); setf(T, f"{col}36", f"={col}33-{A}!$D$9")
    op(op="nfcopy", src="Returns!E17", dst=f"{T}!B{h+2}:B{h+7}")
    op(op="nfcopy", src="Returns!D36", dst=f"{T}!D{h+3}:N{h+8}")
    op(op="nfcopy", src="Returns!D36", dst=f"{T}!N{h+2}")
    op(op="nfcopy", src="Returns!F16", dst=f"{T}!N{h+9}"); op(op="nfcopy", src="Returns!F15", dst=f"{T}!N{h+10}")
    op(op="bold", sheet=T, rng=f"B{h}")
setf(T, "C37", f"=ROUND(C33-{A}!G9,6)")

# Escada da T3 por fonte: base -> + dividendos da T3 (saída da base) -> − alavancagem na saída (= T3)
setf(T, "B139", "Escada da T3 por fonte: base → + dividendo incremental → − alavancagem na saída (= T3)")
setf(T, "B140", "Data"); setf(T, "C140", "Base com as distribuições da T3")
setf(T, "B141", "=B42"); setf(T, "C141", "=N42")
for i in range(5):
    setf(T, f"B{142+i}", f"=B{43+i}")
    setf(T, f"C{142+i}", f"=M{107+i}" + ("+N48" if i == 4 else ""))
setf(T, "B147", "TIR do estágio"); setf(T, "C147", "=XIRR(C141:C146,B141:B146)")
setf(T, "B148", "T3: dividendo incremental (p.p.)"); setf(T, "C148", "=C147-C33")
setf(T, "B149", "T3: alavancagem / (desalavancagem) na saída (p.p.)"); setf(T, "C149", "=G33-C147")
setf(T, "B150", "R$ mm: dividendos adicionais ao fundo"); setf(T, "C150", "=SUM(M107:M111)-SUM(M43:M47)")
setf(T, "B151", "R$ mm: redução do valor de saída ao fundo"); setf(T, "C151", "=N112-N48")

# Matriz final: standalone + T1 + T2 + T3 por fonte
setf(T, "B154", "Matriz final de TIR por tese e fonte (p.p.)")
for col, lab in zip("BCDEFG", ["Fonte", "Standalone", "T1 Crescimento", "T2 Margem", "T3 Capital", "Fundo com as teses"]):
    setf(T, f"{col}155", lab)
rows = [(156, "Taxas e custo de entrada", 85, "0"), (157, "Geração de EBITDA", 86, "0"),
        (158, "Expansão de múltiplo", 87, "0"), (159, "Desalavancagem / (alavancagem)", 88, "C149"),
        (160, "Dividendo incremental", 89, "C148")]
for r, lab, ar, t3 in rows:
    setf(T, f"B{r}", lab)
    setf(T, f"C{r}", f"={A}!C{ar}"); setf(T, f"D{r}", f"={A}!D{ar}"); setf(T, f"E{r}", f"={A}!E{ar}")
    setf(T, f"F{r}", f"={t3}"); setf(T, f"G{r}", f"=SUM(C{r}:F{r})")
setf(T, "B161", "TIR")
for c in "CDEFG":
    setf(T, f"{c}161", f"=SUM({c}156:{c}160)")
setf(T, "B162", "Incremental sobre o standalone (p.p.)"); setf(T, "G162", "=G161-C161")
setf(T, "B163", "Check: fundo com as teses − caso T3 (deve ser 0)"); setf(T, "C163", "=ROUND(G161-G33,6)")

# Sensibilidade da T3 ao spread da cessão (tabela de dados de coluna; entrada = C14)
setf(T, "B166", "Sensibilidade: spread da cessão de recebíveis (entrada = C14)")
setf(T, "C167", "spread ↓"); setf(T, "D167", "=G33"); setf(T, "E167", "=G36")
setf(T, "F167", "TIR T3 (col. D) · incremental vs standalone (col. E)")
for i, v in enumerate([0.0, 0.01, 0.02, 0.04, 0.06]):
    setf(T, f"C{168+i}", v)
op(op="tablecol", sheet=T, rng="C167:E172", colinput="C14")

for d, src in [("C4", "Returns!F15"), ("C11", "Returns!F15"), ("C22", "Returns!F15"),
               ("C5", "Returns!D36"), ("C7:C8", "Returns!D36"), ("C10", "Returns!D36"), ("C17:C18", "Returns!D36"),
               ("C23:C25", "Returns!D36"), ("C6", "Scenarios!F10"), ("C9", "Scenarios!F10"), ("C12:C16", "Scenarios!F10"),
               ("C19:C21", "Scenarios!F10"), ("C33:H33", "Returns!F16"), ("C34:H34", "Returns!F15"),
               ("C35:H36", "Returns!F16"), ("B141:B146", "Returns!E17"), ("C141:C146", "Returns!D36"),
               ("C147:C149", "Returns!F16"), ("C150:C151", "Returns!D36"), ("C156:G162", "Returns!F16"),
               ("C168:C172", "Scenarios!F10"), ("D168:E172", "Returns!F16"), ("D167:E167", "Returns!F16")]:
    op(op="nfcopy", src=src, dst=f"{T}!{d}")
for rng in ["B1", "B28:H28", "B139", "B154", "B155:G155", "B166"]:
    op(op="bold", sheet=T, rng=rng)
op(op="colw", sheet=T, col="B", w=74)
op(op="colw", sheet=T, col="C:N", w=17)

add = [o for o in ops if o["op"] == "addsheet"]
ops[:] = add + [o for o in ops if o["op"] != "addsheet"]
pathlib.Path(ROOT / "tools/build_modelo_v17/ops_v17.json").write_text(json.dumps(ops, ensure_ascii=False, indent=1), encoding="utf-8")
print("ops", len(ops))
