"""v1.5 -> v1.8 (um único script): entrada 01/01/2027, projeção até 2037E, saída selecionável 2030-2037,
standalone = caso base (plano da empresa ~ consenso), teses sobre o standalone:
  T1 Crescimento = TPV e take rate do bull · T2 Margem = custos do bull · T3 Capital = caixa ocioso + cessão do float + BNDES.
Todas as TIRs são nominais em R$ (XIRR sobre fluxos nominais; nada é deflacionado).
Uso: python tools/build_modelo_v18/1_spec_v18.py [ANO_SAIDA]   (padrão 2031)
"""
import json, pathlib, sys, openpyxl
EXIT = int(sys.argv[1]) if len(sys.argv) > 1 else 2031
ROOT = pathlib.Path(__file__).resolve().parents[2]
wb = openpyxl.load_workbook(ROOT / "Modelo_BMOB3/Modelo_BMOB3_v1.5.xlsx")
bu = wb["Build-Up"]
ops = []
def op(**k): ops.append(k)
def S_(sheet, cell, v): op(op="set", sheet=sheet, cell=cell, v=v)
A, T, BU, SM = "Atribuicao_TIR", "Teses_v2", "Build-Up", "BMOB Standalone Model"
SMq, BUq = "'BMOB Standalone Model'", "'Build-Up'"
YRS = list(range(2027, 2038))                      # 11 anos
EC = [chr(ord("H") + i) for i in range(11)]        # colunas do motor 2027..2037 (H..R após inserir M:R)
RC = [chr(ord("F") + i) for i in range(11)]        # colunas do Returns 2027..2037 (F..P)
NEWC = EC[5:]                                      # M..R = 2032..2037
SC5 = ["E", "F", "G", "H", "I"]                    # Scenarios 2027..2031

# 0. abas novas primeiro (fórmulas citam essas abas)
op(op="addsheet", name=A, after="Returns")
op(op="addsheet", name=T, after=A)
S_(A, "D4", 3); S_(A, "D5", 1); S_(A, "D6", EXIT)

# 1. Motor: inserir 2032E-2037E e copiar 2031E
for sh in (BU, SM):
    op(op="inscols", sheet=sh, rng="M1:R1")
op(op="copy", sheet=BU, src="L6:L51", dst="M6:R51")
op(op="copy", sheet=SM, src="L6:L126", dst="M6:R126")
for sh in (BU, SM):
    for c, y in zip(NEWC, range(2032, 2038)):
        S_(sh, f"{c}6", f"{y}E")

# 1a. drivers de tese 2027-2031: SA = base; teses = CHOOSE(F7, bear, bull, bull)
for row, (bear, base, bull), thr in [(11, (45, 66, 87), 1), (12, (46, 67, 88), 1),
                                    (30, (51, 72, 93), 2), (35, (52, 73, 94), 2)]:
    for yc, sc in zip(EC[:5], SC5):
        old = bu[f"{yc}{row}"].value
        assert old.startswith("=CHOOSE(") and f"Scenarios!{sc}{base}" in old, old
        S_(BU, f"{yc}{row}", f"=IF('{A}'!$D$4>={thr},CHOOSE(Scenarios!$F$7,Scenarios!{sc}{bear},"
                             f"Scenarios!{sc}{bull},Scenarios!{sc}{bull}),Scenarios!{sc}{base})")
# 1b. 2032-2037: convergência ao g terminal; take rate segue caindo; custos no nível de 2031
for n, c in enumerate(NEWC, start=1):
    p = chr(ord(c) - 1)
    S_(BU, f"{c}11", f"=$L11+(Scenarios!$H$17-$L11)*{n}/6")
    S_(BU, f"{c}12", f"=MAX(0.005,{p}12+($L12-$K12))")
    for r in (19, 20):
        S_(BU, f"{c}{r}", f"={p}{r}*(1+($L{r}/$K{r}-1)+(Scenarios!$H$17-($L{r}/$K{r}-1))*{n}/6)")
    for r in (21, 22):
        S_(BU, f"{c}{r}", f"={p}{r}*($L{r}/$K{r})")
    S_(BU, f"{c}30", "=$L30"); S_(BU, f"{c}35", "=$L35")
    S_(SM, f"{c}32", f"=-{BUq}!{c}19*20%*Scenarios!$H$22*CHOOSE(Scenarios!$F$7,Scenarios!$I$55,Scenarios!$I$76,Scenarios!$I$97)")
    S_(SM, f"{c}62", f"={BUq}!{c}24*($L62/{BUq}!$L24)")
    for r in (73, 74, 75, 89, 104):
        S_(SM, f"{c}{r}", 0)
# 1c. float (razão corrigida), FCFE com consumo do float, payout 100% a partir de 2027
S_("Scenarios", "C118", "Razão float líquido / TPV anual (2026E)"); S_("Scenarios", "D118", "[%]")
S_("Scenarios", "F118", f"={SMq}!G65/({BUq}!G10*1000)")
S_("Scenarios", "J118", "DADOS §11.1: 5,1% é sobre TPV trimestral; sobre o anual ~1,3%")
op(op="nfcopy", src="Scenarios!F10", dst="Scenarios!F118")
S_(SM, "G92", 0)
for i, c in enumerate(EC):
    p = chr(ord(c) - 1)
    S_(SM, f"{c}65", f"={BUq}!{c}10*1000*Scenarios!$F$118")
    S_(SM, f"{c}91", f"={c}33+{c}56-{c}50-{c}63+{c}73-{c}75-{c}89-({c}65-{p}65)*'{A}'!$D$5")
    S_(SM, f"{c}92", f"=MAX(0,{c}91)*Scenarios!$H$20")
for c in "EFG":
    S_("Scenarios", f"{c}20", 1)
S_("Scenarios", "F18", "=Deal!F19")
# overrides das tabelas de sensibilidade do Returns (a entrada precisa estar na aba da tabela)
S_("Scenarios", "H18", "=IF(ISNUMBER(Returns!$K$44),Returns!$K$44,CHOOSE($F$7,E18,F18,G18))")
S_("Scenarios", "H19", "=IF(ISNUMBER(Returns!$K$45),Returns!$K$45,CHOOSE($F$7,E19,F19,G19))")
S_("Scenarios", "F7", "=IF(ISNUMBER(Returns!$K$46),Returns!$K$46,'Control Panel'!D12)")
S_("Deal", "F7", "=DATE(2027,1,1)")

# 2. Returns: livro do fundo 2027-2037 com saída em D6
X = f"'{A}'!$D$6"
S_("Returns", "E8", "Entry")
S_("Returns", "C9", "Held at year-end (1 = yes)"); S_("Returns", "D9", "[flag]")
for i, (c, ec) in enumerate(zip(RC, EC)):
    S_("Returns", f"{c}8", YRS[i])
    S_("Returns", f"{c}9", f"=IF({c}$8<={X},1,0)")
    S_("Returns", f"{c}11", f"={SMq}!{ec}92*Deal!$F$21*{c}9")
    S_("Returns", f"{c}12", f"=IF({c}$8={X},{BUq}!{ec}42*Scenarios!$H$18,0)")
    S_("Returns", f"{c}13", f"=IF({c}$8={X},{SMq}!{ec}96-{SMq}!{ec}77-{SMq}!{ec}106,0)")
    S_("Returns", f"{c}14", f"=({c}12+{c}13)*Deal!$F$21")
    S_("Returns", f"{c}17", f"=DATE({c}$8,12,31)")
    S_("Returns", f"{c}18", f"={c}11+{c}14")
    op(op="nfcopy", src="Returns!F11", dst=f"Returns!{c}10:{c}14")
    op(op="nfcopy", src="Returns!F17", dst=f"Returns!{c}17")
    op(op="nfcopy", src="Returns!F18", dst=f"Returns!{c}18")
S_("Returns", "E17", "=Deal!F7")
S_("Returns", "F15", "=(SUM(F11:P11)+SUM(F14:P14))/-E10")
S_("Returns", "F16", "=XIRR(E18:P18,E17:P17)")
# ponte de valor no ano de saída
EXr = f"INDEX({BUq}!$H$42:$R$42,{X}-2026)"; RXr = f"INDEX({BUq}!$H$24:$R$24,{X}-2026)"
MXr = f"INDEX({BUq}!$H$43:$R$43,{X}-2026)"
S_("Returns", "D34", f"=({RXr}-{BUq}!G24)*{BUq}!G43*Deal!F19*Deal!F21")
S_("Returns", "D35", f"=({MXr}-{BUq}!G43)*{RXr}*Deal!F19*Deal!F21")
S_("Returns", "D36", "=(SUM(F13:P13)-Deal!F16)*Deal!F21")
S_("Returns", "F36", "Caixa retido (desalavancagem), após payout de 100% do FCFE")
S_("Returns", "D37", f"={EXr}*(Scenarios!H18-Deal!F19)*Deal!F21")
S_("Returns", "D38", "=-Deal!F42")
S_("Returns", "C39", "Dividendos recebidos pelo fundo"); S_("Returns", "D39", "=SUM(F11:P11)")
S_("Returns", "F39", "Distribuições ao fundo até o ano de saída")
S_("Returns", "C40", "Total value creation"); S_("Returns", "D40", "=SUM(D34:D39)")
S_("Returns", "F40", "Fund proceeds plus dividends less fund equity")
S_("Returns", "C41", "Check: bridge less sponsor gain"); S_("Returns", "D41", "=D40-(SUM(F11:P11)+SUM(F14:P14)+E10)")
S_("Returns", "E41", '=IF(ABS(D41)<0.001,"OK","FAIL")'); S_("Returns", "F41", "Must be zero")
for r in range(34, 40):
    S_("Returns", f"E{r}", f"=D{r}/$D$40")
S_("Returns", "E40", "=SUM(E34:E39)")
S_("Checks", "D14", "=Returns!D41")
# grades de sensibilidade: tabelas de dados exatas (com dividendos e datas)
S_("Returns", "J44", "Override: exit multiple (blank = scenario)")
S_("Returns", "J45", "Override: entry premium (blank = scenario)")
S_("Returns", "J46", "Override: operating case 1-3 (blank = Control Panel)")
for rng in ("D46:I50", "D57:I61", "D68:H70"):
    op(op="clear", sheet="Returns", rng=rng)
for r, v in zip(range(46, 51), [-0.1, 0, 0.1, 0.2, 0.3]):
    S_("Returns", f"C{r}", v); S_("Returns", f"C{r+11}", v)
S_("Returns", "C45", "=F15"); S_("Returns", "C56", "=F16"); S_("Returns", "C67", "=F16")
S_("Returns", "C44", "Entry premium (down) vs exit multiple (across), full sponsor ledger")
S_("Returns", "C55", "Entry premium (down) vs exit multiple (across), full sponsor ledger")
for r, v in zip((68, 69, 70), (1, 2, 3)):
    S_("Returns", f"C{r}", v)
S_("Returns", "I67", "1 Bear · 2 Base · 3 Bull")
op(op="table2", sheet="Returns", rng="C45:I50", rowinput="K44", colinput="K45")
op(op="table2", sheet="Returns", rng="C56:I61", rowinput="K44", colinput="K45")
op(op="table2", sheet="Returns", rng="C67:H70", rowinput="K44", colinput="K46")
for d, s in [("C46:C50", "Scenarios!F10"), ("C57:C61", "Scenarios!F10"), ("C45", "Returns!F15"),
             ("C56", "Returns!F16"), ("C67", "Returns!F16")]:
    op(op="nfcopy", src=s, dst=f"Returns!{d}")
S_("Returns", "D78", "=SUM(F14:P14)"); S_("Returns", "D79", "=COUNT(E17:P17)")
S_("Returns", "E79", '=IF(D79=12,"OK","FAIL")'); S_("Returns", "F79", "Twelve dated cash flows")
S_("Returns", "D82", "=F15-(SUM(F11:P11)+SUM(F14:P14))/-E10")
S_("Checks", "D9", f"=SUMPRODUCT(ABS({SMq}!H126:R126))")
# Scenarios: saída por caso no ano de saída
for r, lab, rng in [(104, "Net revenue, exit year", "$H$24:$R$24"), (105, "Normalized EBITDA, exit year", "$H$42:$R$42"),
                    (106, "Normalized EBITDA margin, exit year", "$H$43:$R$43")]:
    S_("Scenarios", f"C{r}", lab); S_("Scenarios", f"E{r}", f"=INDEX({BUq}!{rng},{X}-2026)")
S_("Scenarios", "E110", "=SUM(Returns!F13:P13)"); S_("Scenarios", "E111", "=SUM(Returns!F14:P14)")

# 3. Atribuicao_TIR
def a(cell, v): S_(A, cell, v)
a("B1", "Atribuição de TIR nominal (R$): standalone, teses e fontes de retorno (v1.8)")
a("B2", "Entrada 01/01/2027 a preço de mercado; saída no ano D6, ao múltiplo de entrada. D4 = passo K; D6 = ano de saída.")
a("B4", "Passo K (seletor; 3 = fundo com T1 + T2)"); a("B5", "Float consome caixa no FCFE (1 = sim)")
a("B6", "Ano de saída (2030E a 2037E)")
a("B7", "K=0 standalone (caso base, payout 100%) · K=1 + T1 Crescimento (TPV e take rate bull) · K=2 + T2 Margem (custos bull) · K=3 fundo")
for lc, lab, vc, f in [("J4", "F: investimento do fundo (R$ mm)", "K4", "=Deal!F43"),
                       ("J5", "s: participação econômica do fundo", "K5", "=Deal!F21"),
                       ("J6", "Eq: equity 100% a preço de mercado (R$ mm)", "K6", "=Deal!F12"),
                       ("J7", "E_in: EBITDA normalizado 2026E, LTM na entrada (R$ mm)", "K7", "=Deal!F18"),
                       ("J8", "m_in: múltiplo de entrada", "K8", "=Deal!F19"),
                       ("J9", "m_out: múltiplo de saída", "K9", "=Scenarios!H18"),
                       ("J10", "ND_in: dívida líquida ampliada na entrada (− = caixa)", "K10", "=-Deal!F16")]:
    a(lc, lab); a(vc, f)
KC = "DEFG"
a("B8", "A. Motor por passo K (tabela de dados; entrada de linha = D4)"); a("C8", "K →")
for c, k in zip(KC, range(4)):
    a(f"{c}8", k)
rowsA = [(9, "TIR nominal do fundo", "=Returns!F16"), (10, "MOIC", "=Returns!F15"),
         (11, "EBITDA normalizado no ano de saída (R$ mm)", f"={EXr}"),
         (12, "Dívida líquida ampliada no ano de saída (R$ mm)", "=-SUM(Returns!F13:P13)")]
rowsA += [(13 + i, f"Distribuição ao fundo {y} (R$ mm)", f"=Returns!{RC[i]}11") for i, y in enumerate(YRS)]
rowsA += [(24, "Valor de saída ao fundo (R$ mm)", "=SUM(Returns!F14:P14)"), (25, "EV de saída, 100% (R$ mm)", "=SUM(Returns!F12:P12)")]
for r, lab, f in rowsA:
    a(f"B{r}", lab); a(f"C{r}", f)
op(op="table", sheet=A, rng="C8:G25", rowinput="D4")
a("B27", "B. Ganho do fundo por fonte (R$ mm, fração do fundo, sem desconto)")
for c, k in zip(KC, range(4)):
    a(f"{c}27", f"K={k}")
    a(f"{c}28", f"=$K$5*$K$8*({c}11-$K$7)"); a(f"{c}29", f"=$K$5*($K$9-$K$8)*{c}11")
    a(f"{c}30", f"=$K$5*($K$10-{c}12)"); a(f"{c}31", f"=SUM({c}13:{c}23)")
    a(f"{c}32", "=-($K$4-$K$5*$K$6)"); a(f"{c}33", f"=SUM({c}28:{c}32)")
    a(f"{c}34", f"=ROUND({c}33-({c}24+{c}31-$K$4),6)")
for r, lab in [(28, "Geração de EBITDA (a m_in)"), (29, "Expansão de múltiplo"), (30, "Desalavancagem (caixa retido)"),
               (31, "Dividendos recebidos"), (32, "Taxas de entrada"), (33, "Ganho total"), (34, "Check (deve ser 0)")]:
    a(f"B{r}", lab)
a("B36", "C. TIR nominal por passo K (colunas) e ano de saída (linhas)")
a("C37", "=Returns!F16")
for c, k in zip(KC, range(4)):
    a(f"{c}37", k); a(f"{c}48", k)
for i, y in enumerate(range(2030, 2038)):
    a(f"C{38+i}", y); a(f"C{49+i}", y)
op(op="table2", sheet=A, rng="C37:G45", rowinput="D4", colinput="D6")
a("B47", "C2. MOIC por passo K e ano de saída"); a("C48", "=Returns!F15")
op(op="table2", sheet=A, rng="C48:G56", rowinput="D4", colinput="D6")

# D. escada de fontes por passo K
a("B58", "D. Escada de TIR por fonte: fluxos datados por passo K (R$ mm)")
for c, lab in zip("BCDEFG", ["Data", "A: entrada e taxas", "B: + EBITDA", "C: + múltiplo", "D: + desalavancagem", "E: + dividendos"]):
    a(f"{c}59", lab)
TIRROW = {}
for k in range(4):
    Xc = KC[k]; h = 60 + 15 * k
    a(f"B{h}", f"Passo K = {k}")
    a(f"B{h+1}", "=Returns!E17")
    for c in "CDEFG":
        a(f"{c}{h+1}", "=-$K$4")
    for i in range(11):
        r = h + 2 + i
        a(f"B{r}", f"=Returns!{RC[i]}17")
        at = f"YEAR($B{r})=$D$6"
        Av = "$K$5*$K$6"; Bv = f"$K$5*$K$8*({Xc}$11-$K$7)"; Cv = f"$K$5*($K$9-$K$8)*{Xc}$11"; Dv = f"$K$5*($K$10-{Xc}$12)"
        a(f"C{r}", f"=IF({at},{Av},0)")
        a(f"D{r}", f"=IF({at},{Av}+{Bv},0)")
        a(f"E{r}", f"=IF({at},{Av}+{Bv}+{Cv},0)")
        a(f"F{r}", f"=IF({at},{Av}+{Bv}+{Cv}+{Dv},0)")
        a(f"G{r}", f"={Xc}${13+i}+IF({at},{Xc}$24,0)")
    tr = h + 13; TIRROW[k] = tr
    a(f"B{tr}", "TIR do passo")
    for c in "CDEFG":
        a(f"{c}{tr}", f"=XIRR({c}{h+1}:{c}{h+12},$B${h+1}:$B${h+12})")
    op(op="nfcopy", src="Returns!E17", dst=f"{A}!B{h+1}:B{h+12}")
    op(op="nfcopy", src="Returns!D36", dst=f"{A}!C{h+1}:G{h+12}")
    op(op="nfcopy", src="Returns!F16", dst=f"{A}!C{tr}:G{tr}")
    op(op="bold", sheet=A, rng=f"B{h}")
# E. matriz de TIR
a("B121", "E. Matriz de TIR nominal por tese e fonte (p.p.; as colunas somam à TIR do fundo)")
for c, lab in zip("BCDEF", ["Fonte", "Standalone (K=0)", "+ T1 Crescimento", "+ T2 Margem", "Fundo T1 + T2 (K=3)"]):
    a(f"{c}122", lab)
def st(k, s): return f"{s}{TIRROW[k]}"
srcdef = {123: ("Taxas e custo de entrada", lambda k: st(k, "C")),
          124: ("Geração de EBITDA", lambda k: f"{st(k,'D')}-{st(k,'C')}"),
          125: ("Expansão de múltiplo", lambda k: f"{st(k,'E')}-{st(k,'D')}"),
          126: ("Desalavancagem (caixa retido)", lambda k: f"{st(k,'F')}-{st(k,'E')}"),
          127: ("Dividendo incremental", lambda k: f"{st(k,'G')}-{st(k,'F')}")}
for r, (lab, fn) in srcdef.items():
    a(f"B{r}", lab)
    a(f"C{r}", f"={fn(0)}"); a(f"D{r}", f"=({fn(1)})-({fn(0)})"); a(f"E{r}", f"=({fn(2)})-({fn(1)})"); a(f"F{r}", f"={fn(3)}")
a("B128", "TIR nominal")
for c in "CDEF":
    a(f"{c}128", f"=SUM({c}123:{c}127)")
a("B129", "MOIC"); a("C129", "=D10"); a("D129", "=E10-D10"); a("E129", "=F10-E10"); a("F129", "=G10")
a("B130", "Check: SA + T1 + T2 − fundo (deve ser 0)"); a("C130", "=ROUND(C128+D128+E128-F128,6)")
# F. matriz de valor
a("B132", "F. Matriz de valor (R$ mm, fração do fundo, sem desconto)")
for c, lab in zip("BCDEF", ["Fonte", "Standalone", "+ T1", "+ T2", "Fundo T1 + T2"]):
    a(f"{c}133", lab)
for r, lab, src in [(134, "Geração de EBITDA", 28), (135, "Expansão de múltiplo", 29), (136, "Desalavancagem", 30),
                    (137, "Dividendos recebidos", 31), (138, "Taxas de entrada", 32)]:
    a(f"B{r}", lab); a(f"C{r}", f"=D{src}"); a(f"D{r}", f"=E{src}-D{src}"); a(f"E{r}", f"=F{src}-E{src}"); a(f"F{r}", f"=G{src}")
a("B139", "Ganho total")
for c in "CDEF":
    a(f"{c}139", f"=SUM({c}134:{c}138)")
# G. checagens
a("B141", "G. Checagens")
a("B142", "Escada de TIR = motor, K=0..3 (diferença máx.)")
a("C142", "=ROUND(MAX(" + ",".join(f"ABS({st(k,'G')}-{KC[k]}9)" for k in range(4)) + "),6)")
a("B143", "A+B+C+D = valor de saída, K=0..3 (diferença máx., R$ mm)")
a("C143", "=ROUND(MAX(" + ",".join(f"ABS(SUM(F{62+15*k}:F{72+15*k})-{KC[k]}24)" for k in range(4)) + "),6)")
a("B144", "Ganho = saída + dividendos − F (diferença máx.)"); a("C144", "=ROUND(MAX(ABS(D34),ABS(E34),ABS(F34),ABS(G34)),6)")
a("B145", "Matriz de TIR fecha"); a("C145", '=IF(ABS(C130)<0.000001,"OK","ERRO")')
a("B146", "Ano de saída dentro da janela 2030-2037"); a("C146", '=IF(AND(D6>=2030,D6<=2037),"OK","ERRO")')
a("B147", "Seletor K = 3"); a("C147", '=IF(D4=3,"OK","ATENÇÃO")')
# H. insumos por ano para a T3 (tabela de dados; entrada = D4)
a("B149", "H. Insumos por ano e passo K (tabela de dados; entrada = D4)")
for c, k in zip(KC, range(4)):
    a(f"{c}150", k)
hrows = []
for i, y in enumerate(YRS):
    hrows.append((f"FCFE {y} (R$ mm)", f"={SMq}!{EC[i]}91"))
hrows.append(("Float 2026 (R$ mm)", f"={SMq}!G65"))
for i, y in enumerate(YRS):
    hrows.append((f"Float {y} (R$ mm)", f"={SMq}!{EC[i]}65"))
for i, y in enumerate(YRS):
    hrows.append((f"EBITDA normalizado {y} (R$ mm)", f"={BUq}!{EC[i]}42"))
for i, y in enumerate(YRS):
    e = EC[i]; hrows.append((f"Dívida líquida ampliada {y} (R$ mm)", f"={SMq}!{e}77+{SMq}!{e}106-{SMq}!{e}96"))
for j, (lab, f) in enumerate(hrows):
    a(f"B{151+j}", lab); a(f"C{151+j}", f)
H_END = 151 + len(hrows) - 1           # 151..195
op(op="table", sheet=A, rng=f"C150:G{H_END}", rowinput="D4")
FC0, FL0, EB0, ND0 = 151, 162, 174, 185   # FCFE 2027 · float 2026 · EBITDA 2027 · ND 2027 (coluna G = K3)
for d, s in [("C9:G9", "Returns!F16"), ("C10:G10", "Returns!F15"), ("C11:G25", "Returns!D36"), ("D28:G34", "Returns!D36"),
             ("D38:G45", "Returns!F16"), ("C37", "Returns!F16"), ("D49:G56", "Returns!F15"), ("C48", "Returns!F15"),
             ("C123:F128", "Returns!F16"), ("C129:F129", "Returns!F15"), ("C134:F139", "Returns!D36"),
             ("D151:G195", "Returns!D36"), ("K4", "Returns!D36"), ("K6:K7", "Returns!D36"), ("K10", "Returns!D36"),
             ("K5", "Returns!F16"), ("K8:K9", "Returns!F15")]:
    op(op="nfcopy", src=s, dst=f"{A}!{d}")
for rng in ["B1", "B8", "B27", "B36", "B47", "B58", "B59:G59", "B121", "B122:F122", "B132", "B133:F133", "B141", "B149"]:
    op(op="bold", sheet=A, rng=rng)
op(op="colw", sheet=A, col="B", w=66); op(op="colw", sheet=A, col="C:H", w=18); op(op="colw", sheet=A, col="J", w=56)

# 4. Teses_v2: T3 Capital sobre o fundo (K=3)
def t(cell, v): S_(T, cell, v)
t("B1", "Teses v1.8: T3 Capital = caixa ocioso + cessão de recebíveis do float + BNDES subsidiado (sobre o fundo K=3)")
t("B2", "TIR nominal em R$. Entrada 01/01/2027; saída no ano Atribuicao_TIR!D6. A base reproduz Atribuicao_TIR!G9.")
inp = [(4, "Memo (bolt-on descartado): Paytime, caixa + escrow pelos 50,1% (R$ mm) [DADOS §16]", 28.096),
       (5, "Memo: participação adquirida [DADOS §16]", 0.501),
       (6, "Memo: opções sobre os 49,9%, valor justo 2025 (R$ mm) [DADOS §10.5]", 127.376),
       (7, "Memo: receita líquida 9M25 (R$ mm) [DADOS §16]", 57.9),
       (8, "Memo: margem EBITDA 2025, aproximada [DADOS §16]", 0.20),
       (9, "Memo: EBITDA anualizado (R$ mm)", "=C7*4/3*C8"),
       (10, "Memo: múltiplo implícito pago pela Paytime, 100% (x)", "=(C4+C6)/C9"),
       (12, "α: adiantamento sobre o float líquido (cessão de recebíveis de cartão) [est]", 0.8),
       (13, "Spread da cessão sobre a taxa de caixa [est]", 0.02),
       (14, "Custo da cessão, pré-IR = cash yield + spread", "=Scenarios!H12+C13"),
       (15, "Custo do BNDES, pré-IR (Scenarios!H13)", "=Scenarios!H13"),
       (16, "BNDES contratado e não sacado (R$ mm) [DADOS §10.4]", 46.016),
       (17, "Caixa líquido ajustado distribuído em 2027 (R$ mm) [Deal!F16]", "=Deal!F16"),
       (18, "Cash yield (Scenarios!H12)", "=Scenarios!H12"),
       (19, "Alíquota de IR (Scenarios!H10)", "=Scenarios!H10"),
       (20, "s: participação econômica do fundo", f"={A}!K5"),
       (21, "m_out: múltiplo de saída (= entrada)", f"={A}!K9"),
       (22, "F: investimento do fundo (R$ mm)", f"={A}!K4"),
       (23, "Ano de saída", f"={A}!D6")]
for r, lab, v in inp:
    t(f"B{r}", lab); t(f"C{r}", v)
CASES = [("C", "Fundo T1 + T2", (0, 0, 0)), ("D", "+ T3a caixa ocioso", (0, 0, 1)), ("E", "+ T3b cessão do float", (1, 0, 0)),
         ("F", "+ T3c BNDES", (0, 1, 0)), ("G", "Fundo T1 + T2 + T3", (1, 1, 1))]
t("B26", "Resumo por caso")
for lab, r in [("Cessão do float ativa", 27), ("BNDES adicional ativo", 28), ("Caixa ocioso distribuído", 29)]:
    t(f"B{r}", lab + " (1 = sim)")
for col, name, sw in CASES:
    t(f"{col}26", name)
    for r, v in zip((27, 28, 29), sw):
        t(f"{col}{r}", v)
t("B30", "TIR nominal do fundo"); t("B31", "MOIC"); t("B32", "Δ TIR vs fundo T1 + T2 (p.p.)")
t("B33", "Δ TIR vs standalone (p.p.)"); t("B34", "Check: base = Atribuicao_TIR!G9 (deve ser 0)")
HEAD = ["Data", "Ano", "Detido (1 = sim)", "FCFE K=3", "Float K=3", "EBITDA K=3", "Dívida líquida K=3", "Saldo da cessão",
        "Saldo BNDES adicional", "Juros após IR", "Caixa ocioso: distribuição − rendimento perdido", "Caixa do equity",
        "Distribuição ao fundo (× s)", "Saída ao fundo", "Fluxo do fundo"]
COLS = "BCDEFGHIJKLMNOP"
BLK = {}
for j, (col, name, _) in enumerate(CASES):
    h = 37 + 18 * j; BLK[col] = h
    swF, swB, swC = (f"${col}${r}" for r in (27, 28, 29))
    t(f"B{h}", f'="Caso: "&{col}26')
    for c, lab in zip(COLS, HEAD):
        t(f"{c}{h+1}", lab)
    t(f"B{h+2}", "=Returns!E17"); t(f"P{h+2}", "=-$C$22")
    for i, y in enumerate(YRS):
        r = h + 3 + i; q = r - 1
        Ip = "0" if i == 0 else f"I{q}"; Jp = "0" if i == 0 else f"J{q}"
        t(f"B{r}", f"=Returns!{RC[i]}17"); t(f"C{r}", y)
        t(f"D{r}", f"=IF(C{r}<=$C$23,1,0)")
        t(f"E{r}", f"={A}!$G${FC0+i}"); t(f"F{r}", f"={A}!$G${FL0+1+i}")
        t(f"G{r}", f"={A}!$G${EB0+i}"); t(f"H{r}", f"={A}!$G${ND0+i}")
        t(f"I{r}", f"={swF}*$C$12*F{r}*D{r}")
        t(f"J{r}", f"={swB}*$C$16*D{r}")
        t(f"K{r}", f"=($C$14*({Ip}+I{r})/2+$C$15*({Jp}+J{r})/2)*(1-$C$19)*D{r}")
        t(f"L{r}", f"={swC}*({'$C$17' if i == 0 else '0'}-$C$17*$C$18*(1-$C$19))*D{r}")
        t(f"M{r}", f"=(E{r}+(I{r}-{Ip})+(J{r}-{Jp})-K{r}+L{r})*D{r}")
        t(f"N{r}", f"=MAX(0,M{r})*$C$20")
        t(f"O{r}", f"=IF(C{r}=$C$23,$C$20*($C$21*G{r}-H{r}-I{r}-J{r}-{swC}*$C$17),0)")
        t(f"P{r}", f"=N{r}+O{r}")
    t(f"B{h+14}", "TIR nominal do fundo"); t(f"P{h+14}", f"=XIRR(P{h+2}:P{h+13},B{h+2}:B{h+13})")
    t(f"B{h+15}", "MOIC"); t(f"P{h+15}", f"=SUM(P{h+3}:P{h+13})/$C$22")
    t(f"{col}30", f"=P{h+14}"); t(f"{col}31", f"=P{h+15}")
    t(f"{col}32", f"={col}30-$C$30"); t(f"{col}33", f"={col}30-{A}!$D$9")
    op(op="nfcopy", src="Returns!E17", dst=f"{T}!B{h+2}:B{h+13}")
    op(op="nfcopy", src="Returns!D36", dst=f"{T}!E{h+3}:P{h+13}")
    op(op="nfcopy", src="Returns!D36", dst=f"{T}!P{h+2}")
    op(op="nfcopy", src="Returns!F16", dst=f"{T}!P{h+14}"); op(op="nfcopy", src="Returns!F15", dst=f"{T}!P{h+15}")
    op(op="bold", sheet=T, rng=f"B{h}")
t("C34", f"=ROUND(C30-{A}!G9,6)")
hb, h3 = BLK["C"], BLK["G"]
t("B130", "Escada da T3 por fonte: fundo → + dividendo incremental → − alavancagem na saída (= T3)")
t("B131", "Data"); t("C131", "Fundo com as distribuições da T3")
t("B132", f"=B{hb+2}"); t("C132", f"=P{hb+2}")
for i in range(11):
    t(f"B{133+i}", f"=B{hb+3+i}"); t(f"C{133+i}", f"=N{h3+3+i}+O{hb+3+i}")
t("B144", "TIR do estágio"); t("C144", "=XIRR(C132:C143,B132:B143)")
t("B145", "T3: dividendo incremental (p.p.)"); t("C145", "=C144-C30")
t("B146", "T3: alavancagem na saída (p.p.)"); t("C146", "=G30-C144")
t("B147", "R$ mm: dividendos adicionais ao fundo"); t("C147", f"=SUM(N{h3+3}:N{h3+13})-SUM(N{hb+3}:N{hb+13})")
t("B148", "R$ mm: variação do valor de saída ao fundo"); t("C148", f"=SUM(O{h3+3}:O{h3+13})-SUM(O{hb+3}:O{hb+13})")
t("B151", "Matriz final de TIR nominal por tese e fonte (p.p.)")
for c, lab in zip("BCDEFG", ["Fonte", "Standalone", "T1 Crescimento", "T2 Margem", "T3 Capital", "Fundo com as teses"]):
    t(f"{c}152", lab)
for r, lab, ar, t3 in [(153, "Taxas e custo de entrada", 123, "0"), (154, "Geração de EBITDA", 124, "0"),
                       (155, "Expansão de múltiplo", 125, "0"), (156, "Desalavancagem / (alavancagem)", 126, "C146"),
                       (157, "Dividendo incremental", 127, "C145")]:
    t(f"B{r}", lab); t(f"C{r}", f"={A}!C{ar}"); t(f"D{r}", f"={A}!D{ar}"); t(f"E{r}", f"={A}!E{ar}")
    t(f"F{r}", f"={t3}"); t(f"G{r}", f"=SUM(C{r}:F{r})")
t("B158", "TIR nominal")
for c in "CDEFG":
    t(f"{c}158", f"=SUM({c}153:{c}157)")
t("B159", "Incremental sobre o standalone (p.p.)"); t("G159", "=G158-C158")
t("B160", "Check: fundo com as teses − caso T3 (deve ser 0)"); t("C160", "=ROUND(G158-G30,6)")
t("B162", "Sensibilidade: spread da cessão (tabela de dados; entrada = C13)")
t("C163", "spread ↓"); t("D163", "=G30"); t("E163", "=G33")
for i, v in enumerate([0.0, 0.01, 0.02, 0.04, 0.06]):
    t(f"C{164+i}", v)
op(op="tablecol", sheet=T, rng="C163:E168", colinput="C13")
for d, s in [("C4", "Returns!D36"), ("C6:C7", "Returns!D36"), ("C9", "Returns!D36"), ("C10", "Returns!F15"),
             ("C5", "Scenarios!F10"), ("C8", "Scenarios!F10"), ("C12:C15", "Scenarios!F10"), ("C18:C20", "Scenarios!F10"),
             ("C16:C17", "Returns!D36"), ("C21", "Returns!F15"), ("C22", "Returns!D36"),
             ("C30:G30", "Returns!F16"), ("C31:G31", "Returns!F15"), ("C32:G33", "Returns!F16"),
             ("B132:B143", "Returns!E17"), ("C132:C143", "Returns!D36"), ("C144:C146", "Returns!F16"), ("C147:C148", "Returns!D36"),
             ("C153:G159", "Returns!F16"), ("C164:C168", "Scenarios!F10"), ("D163:E168", "Returns!F16")]:
    op(op="nfcopy", src=s, dst=f"{T}!{d}")
for rng in ["B1", "B26:G26", "B130", "B151", "B152:G152", "B162"]:
    op(op="bold", sheet=T, rng=rng)
op(op="colw", sheet=T, col="B", w=74); op(op="colw", sheet=T, col="C:P", w=16)

# 5. Caso com as teses por ano de saída (tabela de coluna na Atribuicao; entrada = D6)
a("B198", "I. Caso com as teses (T1 + T2 + T3) por ano de saída (tabela de dados; entrada = D6)")
a("C199", "Ano ↓"); a("D199", f"='{T}'!G30"); a("E199", f"='{T}'!G31"); a("F199", f"='{T}'!C30")
a("G199", "TIR com teses · MOIC · TIR fundo T1 + T2"); a("H199", "Incremental vs standalone (p.p.)")
for i, y in enumerate(range(2030, 2038)):
    a(f"C{200+i}", y)
    a(f"H{200+i}", f"=D{200+i}-D{38+i}")
op(op="tablecol", sheet=A, rng="C199:F207", colinput="D6")
for d, s in [("D200:D207", "Returns!F16"), ("E200:E207", "Returns!F15"), ("F200:F207", "Returns!F16"), ("H200:H207", "Returns!F16"),
             ("D199", "Returns!F16"), ("E199", "Returns!F15"), ("F199", "Returns!F16")]:
    op(op="nfcopy", src=s, dst=f"{A}!{d}")
op(op="bold", sheet=A, rng="B198")

add = [o for o in ops if o["op"] == "addsheet"]
ops[:] = add + [o for o in ops if o["op"] != "addsheet"]
pathlib.Path(ROOT / "tools/build_modelo_v18/ops_v18.json").write_text(json.dumps(ops, ensure_ascii=False, indent=1), encoding="utf-8")
print("ops", len(ops), "exit", EXIT)
