"""Gera ops_v16.json: v1.5 -> v1.6 (decomposição de TIR: standalone, teses, fontes). Aplicado por 2_aplica_ops_v16.ps1.

Motor (todas as células de ajuste lêem 'Atribuicao_TIR'!D4 = passo K, D5 = float):
  K=0 standalone: drivers de TPV, take rate (tese IV) e custos (tese III) do caso bear; payout 100%.
  K=1 +IV, K=2 +III, K=3 fundo (referência): drivers base; payout 100%.
  K=4 memo tese I: payout 0 (retém o caixa).
  D5 = 1: float líquido consome caixa (ΔFloat = razão 2026E x ΔTPV). Ratio corrigido: 5,1% é sobre TPV trimestral.
Uso: python tools/build_modelo_v16/1_spec_v16.py
"""
import json, pathlib, openpyxl

ROOT = pathlib.Path(__file__).resolve().parents[2]
wb = openpyxl.load_workbook(ROOT / "Modelo_BMOB3/Modelo_BMOB3_v1.5.xlsx")
bu, sa = wb["Build-Up"], wb["BMOB Standalone Model"]
ops = []
def op(**k): ops.append(k)
def setf(sheet, cell, v): op(op="set", sheet=sheet, cell=cell, v=v)

S = "Atribuicao_TIR"
YC = ["H", "I", "J", "K", "L"]   # 2027E..2031E no Build-Up e no Standalone
SC = ["E", "F", "G", "H", "I"]   # 2027E..2031E no Scenarios

# ---------- 1. Scenarios: payout 100% em todos os casos; saída = entrada na base; razão do float
for c in "EFG":
    setf("Scenarios", f"{c}20", 1)
setf("Scenarios", "F18", "=Deal!F19")
setf("Scenarios", "C116", "Decomposição de TIR (v1.6): ajustes do motor")
setf("Scenarios", "C118", "Razão float líquido / TPV anual (2026E)")
setf("Scenarios", "D118", "[%]")
setf("Scenarios", "F118", "='BMOB Standalone Model'!G65/('Build-Up'!G10*1000)")
setf("Scenarios", "J118", "DADOS §11.1: 5,1% é sobre TPV trimestral; sobre o anual vira ~1,3%")
op(op="nfcopy", src="Scenarios!F10", dst="Scenarios!F118")

# ---------- 2. Build-Up: drivers com passo K
for row, bear_row, thr in [(11, 45, 1), (12, 46, 1), (30, 51, 2), (35, 52, 2)]:
    for yc, sc in zip(YC, SC):
        old = bu[f"{yc}{row}"].value
        assert old.startswith("=CHOOSE(") and f"Scenarios!{sc}{bear_row}" in old, (yc, row, old)
        setf("Build-Up", f"{yc}{row}",
             f"=IF('{S}'!$D$4>={thr},{old[1:]},Scenarios!{sc}{bear_row})")

# ---------- 3. Standalone: float, FCFE e distribuições
prev = {"H": "G", "I": "H", "J": "I", "K": "J", "L": "K"}
setf("BMOB Standalone Model", "G92", 0)   # 2026 fica no caixa (pré-entrada); distribuição a partir de 2027
for yc in YC:
    old65 = sa[f"{yc}65"].value
    assert old65 == f"='Build-Up'!{yc}10*1000*5.1%", old65
    setf("BMOB Standalone Model", f"{yc}65", f"='Build-Up'!{yc}10*1000*Scenarios!$F$118")
    old91 = sa[f"{yc}91"].value
    assert old91 == f"={yc}33+{yc}56-{yc}50-{yc}63+{yc}73-{yc}75-{yc}89", old91
    setf("BMOB Standalone Model", f"{yc}91",
         old91 + f"-({yc}65-{prev[yc]}65)*'{S}'!$D$5")
    setf("BMOB Standalone Model", f"{yc}92",
         f"=MAX(0,{yc}91)*IF('{S}'!$D$4=4,0,Scenarios!$H$20)")

# ---------- 4. Aba de atribuição (cria e preenche)
op(op="addsheet", name=S, after="Returns")
def f(cell, v): setf(S, cell, v)
def t(cell, v): setf(S, cell, v)

t("B1", "Atribuição de TIR: standalone, teses e fontes de retorno (v1.6)")
t("B2", "Motor: BMOB Standalone Model + Returns. D4 (passo K) e D5 (float) são as entradas das tabelas de dados desta aba.")
t("B4", "Passo K (seletor; 3 = fundo, caso de referência)"); f("D4", 3)
t("B5", "Float consome caixa no FCFE (1 = sim; 0 = memo da tese II)"); f("D5", 1)
t("B6", "K=0 standalone · K=1 +tese IV (TPV, take rate) · K=2 +tese III (custos) · K=3 fundo (payout 100%) · K=4 memo tese I (retém caixa)")
t("J3", "Constantes (ligadas a Deal, Scenarios e Returns)")
consts = [("J4", "F: investimento do fundo (R$ mm)", "K4", "=Deal!F43"),
          ("J5", "s: participação econômica do fundo", "K5", "=Deal!F21"),
          ("J6", "Eq: equity 100% a preço de mercado (R$ mm)", "K6", "=Deal!F12"),
          ("J7", "E_in: EBITDA normalizado 2026E (R$ mm)", "K7", "=Deal!F18"),
          ("J8", "m_in: múltiplo de entrada (EV / EBITDA 2026E)", "K8", "=Deal!F19"),
          ("J9", "m_out: múltiplo de saída (caso selecionado)", "K9", "=Scenarios!H18"),
          ("J10", "ND_in: dívida líquida ampliada na entrada (− = caixa líquido)", "K10", "=-Deal!F16")]
for lab_cell, lab, val_cell, formula in consts:
    t(lab_cell, lab); f(val_cell, formula)

# A. Motor por passo K (tabela de dados, linha de entrada D4)
t("B7", "A. Motor do fundo por passo K (tabela de dados; entrada de linha = D4)")
t("C8", "K →")
for col, k in zip("DEFGH", range(5)):
    f(f"{col}8", k)
rowsA = [(9, "TIR do fundo", "=Returns!F16"),
         (10, "MOIC", "=Returns!F15"),
         (11, "EBITDA normalizado 2031E (R$ mm)", "='Build-Up'!L42"),
         (12, "Dívida líquida ampliada 2031E (R$ mm; − = caixa líquido)", "=-Returns!J13"),
         (13, "Distribuição ao fundo 2027 (R$ mm)", "=Returns!F11"),
         (14, "Distribuição ao fundo 2028 (R$ mm)", "=Returns!G11"),
         (15, "Distribuição ao fundo 2029 (R$ mm)", "=Returns!H11"),
         (16, "Distribuição ao fundo 2030 (R$ mm)", "=Returns!I11"),
         (17, "Distribuição ao fundo 2031 (R$ mm)", "=Returns!J11"),
         (18, "Valor de saída ao fundo (R$ mm)", "=Returns!J14"),
         (19, "EV de saída, 100% (R$ mm)", "=Returns!J12")]
for r, lab, formula in rowsA:
    t(f"B{r}", lab); f(f"C{r}", formula)
op(op="table", sheet=S, rng="C8:H19", rowinput="D4")

# B. Ganho por fonte (R$ mm, fração do fundo)
t("B21", "B. Ganho do fundo por fonte (R$ mm, fração do fundo, sem desconto)")
for col, k in zip("DEFGH", range(5)):
    t(f"{col}21", f"K={k}")
    f(f"{col}22", f"=$K$5*$K$8*({col}11-$K$7)")
    f(f"{col}23", f"=$K$5*($K$9-$K$8)*{col}11")
    f(f"{col}24", f"=$K$5*($K$10-{col}12)")
    f(f"{col}25", f"=SUM({col}13:{col}17)")
    f(f"{col}26", f"=-($K$4-$K$5*$K$6)")
    f(f"{col}27", f"=SUM({col}22:{col}26)")
    f(f"{col}28", f"=ROUND({col}27-({col}18+{col}25-$K$4),6)")
for r, lab in [(22, "Geração de EBITDA (a m_in)"), (23, "Expansão / (contração) de múltiplo"),
               (24, "Desalavancagem (caixa retido)"), (25, "Dividendos recebidos"),
               (26, "Taxas de entrada"), (27, "Ganho total"),
               (28, "Check: ganho − (saída + dividendos − F) = 0")]:
    t(f"B{r}", lab)

# C. TIR por passo K e float (tabela de dados de 2 entradas)
t("B30", "C. TIR do fundo por passo K e por float (tabela de dados de 2 entradas)")
f("C31", "=Returns!F16")
for col, k in zip("DEFGH", range(5)):
    f(f"{col}31", k)
f("C32", 1); f("C33", 0)
t("B31", "K → (topo) · float ↓ (esquerda)")
t("B32", "Float consome caixa (tese II como custo; caso correto)")
t("B33", "Float fora do FCFE (memo: float tratado como fonte)")
op(op="table2", sheet=S, rng="C31:H33", rowinput="D4", colinput="D5")

# D. Escada de fluxos por passo K
t("B35", "D. Escada de TIR por fonte: fluxos datados por passo K (R$ mm)")
for col, lab in zip("BCDEFG", ["Data", "A: entrada e taxas", "B: + EBITDA", "C: + múltiplo",
                                "D: + desalavancagem", "E: + dividendos"]):
    t(f"{col}36", lab)
for k in range(5):
    X = "DEFGH"[k]
    h = 37 + 9 * k
    t(f"B{h}", f"Passo K = {k}")
    dates = ["E", "F", "G", "H", "I", "J"]
    for i, dc in enumerate(dates):
        f(f"B{h+1+i}", f"=Returns!{dc}17")
    for c in "CDEFG":
        f(f"{c}{h+1}", "=-$K$4")
    for i, yr_row in enumerate([13, 14, 15, 16]):      # 2027..2030
        r = h + 2 + i
        for c in "CDEF":
            f(f"{c}{r}", 0)
        f(f"G{r}", f"={X}{yr_row}")
    r = h + 6                                          # 2031
    f(f"C{r}", "=$K$5*$K$6")
    f(f"D{r}", f"=$K$5*$K$6+$K$5*$K$8*({X}$11-$K$7)")
    f(f"E{r}", f"=D{r}+$K$5*($K$9-$K$8)*{X}$11")
    f(f"F{r}", f"=E{r}+$K$5*($K$10-{X}$12)")
    f(f"G{r}", f"={X}$18+{X}$17")
    for c in "CDEFG":
        f(f"{c}{h+7}", f"=XIRR({c}{h+1}:{c}{h+6},$B${h+1}:$B${h+6})")
    t(f"B{h+7}", "TIR do passo")

# E. Matriz de TIR por tese e fonte
t("B83", "E. Matriz de TIR por tese e fonte (pp; as colunas somam à TIR do fundo)")
for col, lab in zip("BCDEFGH", ["Fonte", "Standalone (K=0)", "+ Tese IV (TPV, take rate)",
                                "+ Tese III (custos)", "Fundo (K=3)",
                                "Memo: tese I (reter caixa, K=4 − K=3)",
                                "Memo: tese II (float: consome − fora)"]):
    t(f"{col}84", lab)
def tir(k, stage):   # célula da TIR do passo k na coluna de estágio (C=A ... G=E)
    return f"{stage}{44 + 9 * k}"
src_rows = [(85, "Taxas e custo de entrada", "C"),
            (86, "Geração de EBITDA", None),
            (87, "Expansão de múltiplo", None),
            (88, "Desalavancagem (caixa retido)", None),
            (89, "Dividendo incremental", None)]
stage_pairs = {86: ("D", "C"), 87: ("E", "D"), 88: ("F", "E"), 89: ("G", "F")}
for r, lab, _ in src_rows:
    t(f"B{r}", lab)
    if r == 85:
        S_of = lambda k: f"C{44+9*k}"
    else:
        a, b = stage_pairs[r]
        S_of = (lambda a, b: (lambda k: f"{a}{44+9*k}-{b}{44+9*k}"))(a, b)
    f(f"C{r}", f"={S_of(0)}")
    f(f"D{r}", f"=({S_of(1)})-({S_of(0)})")
    f(f"E{r}", f"=({S_of(2)})-({S_of(1)})")
    f(f"F{r}", f"={S_of(3)}")
t("B90", "TIR total"); 
for c in "CDEF":
    f(f"{c}90", f"=SUM({c}85:{c}89)")
f("G90", "=H9-G9"); f("H90", "=G32-G33")
t("B91", "MOIC")
f("C91", "=D10"); f("D91", "=E10-D10"); f("E91", "=F10-E10"); f("F91", "=G10"); f("G91", "=H10-G10")
t("B92", "Check: SA + IV + III − fundo (deve ser 0)"); f("C92", "=ROUND(C90+D90+E90-F90,6)")

# F. Matriz de valor (R$ mm)
t("B94", "F. Matriz de valor (R$ mm, fração do fundo, sem desconto)")
for col, lab in zip("BCDEFG", ["Fonte", "Standalone (K=0)", "+ Tese IV", "+ Tese III",
                                "Fundo (K=3)", "Memo: tese I (K=4 − K=3)"]):
    t(f"{col}95", lab)
for r, lab, src in [(96, "Geração de EBITDA", 22), (97, "Expansão de múltiplo", 23),
                    (98, "Desalavancagem (caixa retido)", 24), (99, "Dividendos recebidos", 25),
                    (100, "Taxas de entrada", 26)]:
    t(f"B{r}", lab)
    f(f"C{r}", f"=D{src}"); f(f"D{r}", f"=E{src}-D{src}"); f(f"E{r}", f"=F{src}-E{src}")
    f(f"F{r}", f"=G{src}"); f(f"G{r}", f"=H{src}-G{src}")
t("B101", "Ganho total")
for c in "CDEFG":
    f(f"{c}101", f"=SUM({c}96:{c}100)")
t("B102", "Check: fundo − (SA + IV + III) (deve ser 0)")
f("C102", "=ROUND(F101-(C101+D101+E101),6)")

# G. Checagens
t("B104", "G. Checagens")
t("B105", "Escada de TIR fecha com o motor, todos os passos (diferença máx.)")
f("C105", "=ROUND(MAX(ABS(G44-D9),ABS(G53-E9),ABS(G62-F9),ABS(G71-G9),ABS(G80-H9)),6)")
t("B106", "A+B+C+D = valor de saída, todos os passos (diferença máx., R$ mm)")
f("C106", "=ROUND(MAX(ABS(F43-D18),ABS(F52-E18),ABS(F61-F18),ABS(F70-G18),ABS(F79-H18)),6)")
t("B107", "Ganho = saída + dividendos − F, todos os passos (diferença máx., R$ mm)")
f("C107", "=ROUND(MAX(ABS(D28),ABS(E28),ABS(F28),ABS(G28),ABS(H28)),6)")
t("B108", "Matriz de TIR fecha (SA + IV + III = fundo)")
f("C108", '=IF(ABS(C92)<0.000001,"OK","ERRO")')
t("B109", "Seletor D4 = 3 (fundo como caso de referência)")
f("C109", '=IF(D4=3,"OK","ATENÇÃO: seletor diferente de 3")')

# Formatos (copiados de células já corretas; COM não aceita o código literal no locale pt-BR)
for rng, src in [("C9:H9", "Returns!F16"), ("C31:H33", "Returns!F16"), ("C44:G44", "Returns!F16"),
                 ("C53:G53", "Returns!F16"), ("C62:G62", "Returns!F16"), ("C71:G71", "Returns!F16"),
                 ("C80:G80", "Returns!F16"), ("C85:H90", "Returns!F16"), ("K5", "Returns!F16"),
                 ("C10:H10", "Returns!F15"), ("C91:G91", "Returns!F15"), ("K8:K9", "Returns!F15"),
                 ("C11:H19", "Returns!D36"), ("D22:H28", "Returns!D36"), ("K4", "Returns!D36"),
                 ("K6:K7", "Returns!D36"), ("K10", "Returns!D36"), ("C96:G102", "Returns!D36"),
                 ("B38:B43", "Returns!E17"), ("B46:B51", "Returns!E17"), ("B55:B60", "Returns!E17"),
                 ("B64:B69", "Returns!E17"), ("B73:B78", "Returns!E17")]:
    op(op="nfcopy", src=src, dst=f"{S}!{rng}")
for k in range(5):
    h = 37 + 9 * k
    op(op="nfcopy", src="Returns!D36", dst=f"{S}!C{h+1}:G{h+6}")
    op(op="bold", sheet=S, rng=f"B{h}")
for rng in ["B1", "B7", "B21", "B30", "B35", "B36:G36", "B83", "B84:H84", "B94", "B95:G95", "B104"]:
    op(op="bold", sheet=S, rng=rng)
op(op="colw", sheet=S, col="B", w=62)
op(op="colw", sheet=S, col="C", w=20)
op(op="colw", sheet=S, col="D:H", w=20)
op(op="colw", sheet=S, col="J", w=52)

# ---------- 5. Ponte de valor (Returns 34-41): inclui dividendos recebidos; check passa para D41
setf("Returns", "E34", "=D34/$D$40"); setf("Returns", "E35", "=D35/$D$40")
setf("Returns", "E36", "=D36/$D$40"); setf("Returns", "E37", "=D37/$D$40")
setf("Returns", "E38", "=D38/$D$40")
setf("Returns", "F36", "Caixa retido (desalavancagem), após o payout de 100% do FCFE a partir de 2027")
setf("Returns", "C39", "Dividendos recebidos pelo fundo")
setf("Returns", "D39", "=SUM(F11:J11)")
setf("Returns", "E39", "=D39/$D$40")
setf("Returns", "F39", "Distribuições ao fundo, 2027-2031")
setf("Returns", "C40", "Total value creation")
setf("Returns", "D40", "=SUM(D34:D39)")
setf("Returns", "E40", "=SUM(E34:E39)")
setf("Returns", "F40", "Fund proceeds plus dividends less fund equity")
setf("Returns", "C41", "Check: bridge less sponsor gain")
setf("Returns", "D41", "=D40-(SUM(F11:J11)+J14+E10)")
setf("Returns", "E41", '=IF(ABS(D41)<0.001,"OK","FAIL")')
setf("Returns", "F41", "Must be zero")
setf("Checks", "D14", "=Returns!D41")

# a aba precisa existir antes de qualquer fórmula que a cite (senão o Excel grava referência externa [1])
add=[o for o in ops if o["op"]=="addsheet"]; ops[:]=add+[o for o in ops if o["op"]!="addsheet"]
pathlib.Path(ROOT / "tools/build_modelo_v16/ops_v16.json").write_text(
    json.dumps(ops, ensure_ascii=False, indent=1), encoding="utf-8")
print("ops:", len(ops))
