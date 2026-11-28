#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_modelo_v04.py — reconstrução do modelo BMOB3 (P5 revisado).

Por que existe: a v0.3 tinha um erro material — projetava a partir do EBITDA de 2025
(R$213 mm) a +12% a.a., quando a empresa já roda a +32,7% a/a (LTM 2T26 ajustado R$282,7 mm),
e ignorava o fluxo de caixa ao acionista. A v0.4 corrige:
  - base 2026E = 1S26 real + 2 x 2T26 (sem crescimento sequencial) — conservador e rastreável;
  - projeção por MOTOR (Pagamentos orgânico, Paytime, SaaS, Microfinanças, Assinaturas);
  - FCF explícito (capex, IR caixa, float atrelado ao TPV, recebíveis), minoritários e earn-outs;
  - aporte 100% equity no bloco Otello (38,22%), sem dívida; MOIC/TIR com fluxo intermediário.

Todas as séries históricas saem do DADOS_BMOB3.md (fonte no comentário de cada bloco).
Premissas de projeção = [estimativa], azul. Derivadas = fórmula, preto.
Gera Modelo_BMOB3/_historico/Modelo_BMOB3_v0.4.xlsx + Modelo_BMOB3/_historico/blocos_v04.json (bloco -> intervalo).
"""
import json, os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

OUT = "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.4.xlsx"
wb = openpyxl.Workbook()
BLK = {}

INP = Font(color="0000CC"); CALC = Font(color="000000"); B = Font(bold=True)
TIT = Font(bold=True, size=12, color="1F3864"); SEC = Font(bold=True, size=11, color="C00000")
HF = PatternFill("solid", fgColor="1F3864"); HFONT = Font(bold=True, color="FFFFFF")
NOTE = Font(italic=True, size=9, color="595959")
F1, F0, P1, X2, F2 = '#,##0.0', '#,##0', '0.0%', '0.00"x"', '#,##0.00'


def cm(t):
    c = Comment(t, "BMOB3 v0.4"); c.width, c.height = 380, 150; return c


def sheet(name, title, sub):
    ws = wb.create_sheet(name)
    ws["A1"] = title; ws["A1"].font = TIT
    ws["A2"] = sub; ws["A2"].font = NOTE
    ws.column_dimensions["A"].width = 46
    for c in range(2, 16):
        ws.column_dimensions[L(c)].width = 12
    return ws


def table(ws, r, key, title, headers, rows, fmt=F1, src="", inp=True, fmts=None):
    """Escreve bloco: título (com fonte no comentário), cabeçalho, linhas. Registra BLK[key]."""
    t = ws.cell(r, 1, f"[{key}] {title}"); t.font = SEC; t.comment = cm("Fonte: " + src)
    hr = r + 1
    for j, h in enumerate(headers):
        c = ws.cell(hr, 1 + j, h); c.font = HFONT; c.fill = HF
        c.alignment = Alignment(horizontal="center", wrap_text=True)
    rr = hr + 1
    for row in rows:
        for j, v in enumerate(row):
            c = ws.cell(rr, 1 + j, v)
            if j == 0:
                continue
            f = (fmts[j] if fmts and j < len(fmts) and fmts[j] else fmt)
            c.number_format = f
            is_f = isinstance(v, str) and v.startswith("=")
            c.font = CALC if is_f else (INP if inp else CALC)
        rr += 1
    ws.cell(rr, 1, "Fonte: " + src).font = NOTE
    BLK[key] = f"{ws.title}!A{hr}:{L(len(headers))}{rr-1}"
    return rr + 2


def mm(xs):
    return [None if x is None else round(x / 1000, 3) for x in xs]

# ============================ 00 CAPA ============================
ws = wb.active; ws.title = "00_Capa"
ws["A1"] = "BEMOBI (B3: BMOB3) — Modelo de investimento (aporte de equity, sem dívida) · v0.4"; ws["A1"].font = TIT
capa = [
    ("Data-corte", "2T26 (30/06/2026) · preço de referência R$23,76 (31/07/2026, XP) · DFP 2025 auditada · FRE 2026"),
    ("Estrutura do deal", "Aporte de equity do fundo no bloco da Otello (38,22%), SEM dívida de aquisição"),
    ("Unidade", "R$ mm (milhões) salvo indicação; TPV em R$ bi"),
    ("Fonte de verdade", "DADOS_BMOB3.md — cada bloco cita a seção no comentário do título"),
    ("Convenção", "AZUL = input (fato ou premissa) · PRETO = fórmula · [est] = estimativa do analista"),
    ("Correção vs v0.3", "base forward (1S26 + 2x2T26), FCF explícito, fluxo ao acionista, projeção por motor"),
    ("Índice de blocos", "aba INDEX — cada bloco [CHAVE] tem intervalo citado no storytelling (linha 'Excel:')"),
]
for i, (a, b) in enumerate(capa, 3):
    ws.cell(i, 1, a).font = B; ws.cell(i, 2, b)
ws.column_dimensions["A"].width = 26; ws.column_dimensions["B"].width = 110

# ============================ H_ANUAL ============================
ws = sheet("H_Anual", "Histórico anual 2019–2025 (R$ mm, base harmonizada/ajustada)",
           "Fonte: DADOS_BMOB3.md §2–§6, §9–§10 (planilhas de RI aba KPIs, conferidas contra DFP)")
Y = ["2019", "2020", "2021", "2022", "2023", "2024", "2025"]
seg = {
    "Pagamentos": [4612, 6767, 34590, 177693, 186094, 211592, 285920],
    "SaaS": [27718, 42417, 78760, 121627, 119385, 134516, 156296],
    "Microfinanças": [7362, 11265, 30328, 67184, 69333, 72084, 79162],
    "Assinaturas": [182050, 180676, 184535, 189829, 166390, 189304, 207391],
}
r = 4
rows = [[k] + mm(v) for k, v in seg.items()]
rows.append(["Receita líquida total"] + [f"=SUM({L(c)}6:{L(c)}9)" for c in range(2, 9)])
r = table(ws, r, "HA_REC", "Receita líquida por segmento [R$ mm]", ["Linha"] + Y, rows,
          src="DADOS §3.1 (R$ mil ÷ 1000)")
# mix (fórmulas)
rows = []
for i, k in enumerate(seg):
    rows.append([k] + [f"={L(c)}{6+i}/{L(c)}$10" for c in range(2, 9)])
rows.append(["Pagamentos + SaaS"] + [f"={L(c)}{r+2}+{L(c)}{r+3}" for c in range(2, 9)])
r = table(ws, r, "HA_MIX", "Mix da receita [% da receita líquida]", ["Linha"] + Y, rows, fmt=P1,
          src="cálculo sobre HA_REC (confere DADOS §3.3)")
fin = {
    "EBITDA ajustado": [84501, 93365, 121164, 179961, 176457, 200395, 244968],
    "Lucro líquido ajustado": [32340, 39795, 78078, 97275, 120349, 129314, 170139],
    "Lucro contábil (controladores)": [37190, 45273, 75349, 85566, 86932, 120149, 156665],
    "Capex": [31471, 16571, 26378, 47327, 48979, 52302, 56603],
}
r0 = r
rows = [[k] + mm(v) for k, v in fin.items()]
rows.append(["Margem EBITDA ajustada"] + [f"={L(c)}{r0+2}/{L(c)}10" for c in range(2, 9)])
rows.append(["EBITDA aj. − capex ('geração de caixa' da gestão)"] + [f"={L(c)}{r0+2}-{L(c)}{r0+5}" for c in range(2, 9)])
r = table(ws, r, "HA_RES", "EBITDA, lucro e capex [R$ mm; %]", ["Linha"] + Y, rows,
          src="DADOS §2.1 (aba KPIs; lucro contábil 2025 da planilha 156.665 vs DFP 156.660, §22.1d)",
          fmts=[None, F1, F1, F1, F1, F1, F1, F1])
for c in range(2, 9):
    ws.cell(r0 + 6, c).number_format = P1
marg = [
    ["Margem bruta ajustada", .674, .667, .692, .721, .732, .715, .728],
    ["Margem EBITDA ajustada", .381, .387, .369, .323, .326, .330, .336],
    ["Margem líquida", .146, .165, .238, .175, .241, .213, .233],
    ["'Conversão de caixa' divulgada (EBITDA−capex)/EBITDA", .628, .823, .782, .737, .723, .739, .769],
]
r = table(ws, r, "HA_MARG", "Margens e conversão divulgada [%]", ["Linha"] + Y, marg, fmt=P1, src="DADOS §5.1")
geo = [["Brasil"] + mm([154554, 149770, 180119, 342513, 333550, 368125, 449245]),
       ["Internacional"] + mm([67188, 91355, 148094, 213820, 207652, 239370, 279524])]
r0 = r
geo.append(["% internacional"] + [f"={L(c)}{r0+3}/({L(c)}{r0+2}+{L(c)}{r0+3})" for c in range(2, 9)])
r = table(ws, r, "HA_GEO", "Receita por geografia [R$ mm; %]", ["Linha"] + Y, geo, src="DADOS §3.6")
for c in range(2, 9):
    ws.cell(r0 + 4, c).number_format = P1
cust = [["SG&A / receita", .323, .397, .406, .386, .392, .346, .332],
        ["CPV / receita", .308, .280, .268, .285, .272, .318, .319]]
r = table(ws, r, "HA_OPLEV", "SG&A e CPV como % da receita [%]",
          ["Linha", "2021", "2022", "2023", "2024", "2025", "1T26", "2T26"], cust, fmt=P1, src="DADOS §4.3")
tpv = [["TPV (R$ bi)", 6.0, 6.3, 8.2, 10.9], ["Take rate (Pagamentos Digitais)", .030, .030, .026, .026]]
r = table(ws, r, "HA_TPV", "TPV e take rate anual [R$ bi; %]", ["Linha", "2022", "2023", "2024", "2025"], tpv,
          fmts=[None, F1, F1, F1, F1], src="DADOS §6.1 (aba KPIs L12)")
for c in range(2, 6):
    ws.cell(r - 3, c).number_format = P1
dfc = [
    ["Caixa das atividades operacionais"] + mm([28206, 218443, 139055, 212209, 179271]),
    ["(−) IR/CSLL pagos"] + mm([-3961, -13407, -39708, -44306, -61031]),
    ["= FCO líquido"] + mm([23311, 200912, 97705, 167143, 117609]),
    ["(−) Capex"] + mm([-26380, -47354, -48694, -52305, -56611]),
]
r0 = r
dfc.append(["= FCF real (FCO − capex)"] + [f"={L(c)}{r0+4}+{L(c)}{r0+5}" for c in range(2, 7)])
r = table(ws, r, "HA_DFC", "Fluxo de caixa anual [R$ mm]", ["Linha", "2021", "2022", "2023", "2024", "2025"], dfc,
          src="DADOS §9.4 (DFC descumulada; juros líquidos omitidos por imateriais)")
cap = [
    ["Caixa + aplicações"] + mm([513733, 579108, 507744, 588575, 363156]),
    ["(−) Contraprestações (earn-outs)"] + mm([-82886, -26726, -29478, -10590, -164502]),
    ["Caixa líquido ajustado"] + mm([430847, 552382, 478266, 577985, 198654]),
    ["Patrimônio líquido"] + mm([1029723, 1058526, 1086342, 1170039, 973357]),
]
r = table(ws, r, "HA_CAP", "Estrutura de capital anual [R$ mm]", ["Linha", "2021", "2022", "2023", "2024", "2025"], cap,
          src="DADOS §10.2")
div = [["Dividendos declarados (R$ mm)", 18, 20, 45, 114, 142],
       ["Pay-out", .25, .25, .50, 1.00, 1.00],
       ["Recompra acumulada (mm ações)", 2.3, 4.2, 5.1, 6.4, 8.0]]
r = table(ws, r, "HA_DIV", "Retorno ao acionista (Bemobi Day, gestão) [R$ mm; %; mm ações]",
          ["Linha", "2021", "2022", "2023", "2024", "2025E"], div,
          src="DADOS §19 (Bemobi Day 2025 s91–92; 2025E = guidance de mai/25)")
for c in range(2, 7):
    ws.cell(r - 4, c).number_format = P1
roe = [["Dividendos pagos (DFC)", -40.425, -265.424], ["Recompra de ações (DFC)", -16.978, -22.578],
       ["Aquisição de controladas (DFC)", -0.008, -27.725], ["Captação BNDES (DFC)", 0.0, 19.002],
       ["Variação de caixa", 115.637, -137.454]]
r = table(ws, r, "HA_USOS", "Usos de caixa 2024 × 2025 [R$ mm]", ["Linha", "2024", "2025"], roe, src="DADOS §9.2")
bday = [["Receita líq. ajust. (gestão)", 241, 328, 556, 541, 607, 668],
        ["EBITDA ajustado (gestão)", 93, 121, 180, 176, 200, 226],
        ["Geração de caixa op. (EBITDA − capex)", 78, 95, 128, 133, 148, 173]]
r = table(ws, r, "HA_BDAY", "Série do Bemobi Day (base gestão; 1T25 anualizado) [R$ mm]",
          ["Linha", "2020", "2021", "2022", "2023", "2024", "1T25 an."], bday,
          src="Bemobi Day 2025 s87/s90 (rótulos de gráfico; 2020–2024 conferem com DADOS §2.1)")
cv = [["FCF real (DFC)", "=B65", "=C65", "=D65", "=E65", "=F65"],
      ["EBITDA ajustado", "=D24", "=E24", "=F24", "=G24", "=H24"]]
r0 = r
cv.append(["Conversão real (FCF / EBITDA aj.)"] + [f"={L(c)}{r0+2}/{L(c)}{r0+3}" for c in range(2, 7)])
cv.append(["Conversão divulgada ((EBITDA − capex)/EBITDA)", .782, .737, .723, .739, .769])
r = table(ws, r, "HA_CONV", "Conversão de caixa: divulgada × real [R$ mm; %]", ["Linha", "2021", "2022", "2023", "2024", "2025"], cv,
          src="DADOS §9.1, §9.4, §5.1 — cálculo sobre HA_DFC e HA_RES")
for c in range(2, 7):
    ws.cell(r0 + 4, c).number_format = P1; ws.cell(r0 + 5, c).number_format = P1
cf = [["FCF real 2025", 60.998], ["(−) Devolvido ao acionista (dividendos + recompra)", -288.002], ["= Déficit", "=B{a}+B{b}"],
      ["Financiado por: resgate de aplicações", 87.965], ["Financiado por: queda do caixa", 137.454], ["Financiado por: BNDES", 19.002],
      ["Patrimônio líquido 2024", 1170.039], ["Patrimônio líquido 2025", 973.357], ["Variação do PL", "=B{c}/B{d}-1"]]
r0 = r
cf[2][1] = f"=B{r0+2}+B{r0+3}"; cf[8][1] = f"=B{r0+9}/B{r0+8}-1"
r = table(ws, r, "HA_CONFRONTO", "O confronto de 2025: caixa gerado × devolvido [R$ mm]", ["Item", "R$ mm"], cf,
          src="DADOS §9.3 (DFC e BP auditados); as fontes de financiamento também cobriram M&A (R$ 27,7 mm)")
ws.cell(r0 + 10, 2).number_format = P1

# ============================ H_TRIM ============================
ws = sheet("H_Trim", "Histórico trimestral (R$ mm)", "Fonte: DADOS_BMOB3.md §3.2, §3.4, §5.2, §6, §7.7, §9.4, §10, §11")
Q = ["1T25", "2T25", "3T25", "4T25", "1T26", "2T26"]
segq = {"Pagamentos": [62008.0, 63960.6, 73825.0, 86126.7, 109752.5, 111974.3],
        "SaaS": [35615.0, 38178.5, 39735.5, 42767.5, 44565.7, 46131.2],
        "Microfinanças": [16657.8, 21439.1, 20908.0, 20156.7, 19711.4, 20545.1],
        "Assinaturas": [52721.5, 51506.8, 53025.8, 50137.4, 47956.7, 48689.9]}
r = 4
rows = [[k] + mm(v) for k, v in segq.items()]
rows.append(["Receita total"] + [f"=SUM({L(c)}6:{L(c)}9)" for c in range(2, 8)])
r = table(ws, r, "HT_REC", "Receita líquida por segmento — trimestral [R$ mm]", ["Linha"] + Q, rows, src="DADOS §3.2")
yoy = [["Receita total", .179, .190, .223, .205, .329, .298], ["Pagamentos", .232, .257, .399, .496, .770, .751],
       ["SaaS", .116, .140, .157, .230, .251, .208], ["Microfinanças", -.050, .271, .119, .061, .183, -.042],
       ["Assinaturas", .259, .122, .115, -.071, -.090, -.055], ["EBITDA ajustado", .216, .241, .238, .198, .320, .327]]
r = table(ws, r, "HT_YOY", "Crescimento YoY por linha [% a/a]", ["Linha"] + Q, yoy, fmt=P1, src="DADOS §3.4")
dre = [["Receita líquida ajustada"] + mm([167002, 175084, 187497, 199185, 221989, 227340]),
       ["(−) CPV ajustado"] + mm([-45928, -46980, -49144, -55946, -70510, -72514]),
       ["(−) SG&A"] + mm([-64514, -68241, -75675, -77373, -76820, -75377]),
       ["(−) D&A (base ajustada)"] + mm([-13005, -13207, -13154, -12981, -13792, -13856]),
       ["Resultado financeiro"] + mm([2450, 9283, 10655, 9825, 1776, 2925]),
       ["(−) IR/CSLL ajustado"] + mm([-15086, -19827, -16120, 841, -21244, -18220]),
       ["(−) Não controladores"] + mm([-105, -1434, -1590, -1473, -4017, -5051]),
       ["Lucro líquido ajustado"] + mm([30838, 34707, 42491, 62103, 37342, 45176]),
       ["Lucro líquido contábil"] + mm([31172, 33233, 41014, 51246, 34212, 33224])]
r0 = r
dre.insert(3, ["= EBITDA ajustado"] + [f"={L(c)}{r0+2}+{L(c)}{r0+3}+{L(c)}{r0+4}" for c in range(2, 8)])
r = table(ws, r, "HT_DRE", "DRE ajustada trimestral [R$ mm]", ["Linha"] + Q, dre, src="DADOS §7.7 (aba DRE | IS)")
EBQ_ROW = r0 + 5
mq = [["Margem bruta ajustada", .725, .732, .738, .719, .682, .681],
      ["Margem EBITDA ajustada", .339, .342, .334, .331, .336, .349],
      ["Margem líquida ajustada", .185, .198, .227, .312, .168, .199],
      ["Margem líquida contábil", .187, .190, .219, .257, .154, .146],
      ["Conversão divulgada", .766, .753, .757, .797, .822, .815]]
r = table(ws, r, "HT_MARG", "Margens trimestrais [%]", ["Linha"] + Q, mq, fmt=P1, src="DADOS §5.2 (ex-Paytime 2T26: bruta 71,7%, EBITDA 36,8%)")
kp = [["TPV (R$ bi)", 2.4, 2.5, 2.9, 3.1, 3.5, 3.9],
      ["Float líquido (R$ mm)"] + mm([80262, 94189, 148009, 160054, 185592, 200119])]
r0 = r
kp.append(["Float / TPV do trimestre"] + [f"={L(c)}{r0+3}/({L(c)}{r0+2}*1000)" for c in range(2, 8)])
r = table(ws, r, "HT_TPVFLOAT", "TPV, float e float/TPV [R$ bi; R$ mm; %]", ["Linha"] + Q, kp, src="DADOS §11.1")
for c in range(2, 8):
    ws.cell(r0 + 4, c).number_format = P1
tr = [["2022", .029, .029, .030, .031], ["2023", .032, .032, .030, .027], ["2024", .027, .026, .025, .025],
      ["2025", .026, .025, .025, .028], ["2026", .028, .024, None, None]]
r = table(ws, r, "HT_TAKE", "Take rate trimestral 2022–2026 [% do TPV]", ["Ano", "1T", "2T", "3T", "4T"], tr, fmt=P1,
          src="DADOS §6.1 (aba KPIs L12)")
fc = [["Caixa das atividades operacionais"] + mm([37421, 40188, 44861, 56801, 6516, 72910]),
      ["(−) IR/CSLL pagos"] + mm([-7823, -11745, -18858, -22605, -17619, -18096]),
      ["(−) Capex"] + mm([-13237, -14800, -15219, -13355, -13277, -14670])]
r0 = r
fc.append(["= FCF isolado (aprox., ex-juros)"] + [f"=SUM({L(c)}{r0+2}:{L(c)}{r0+4})" for c in range(2, 8)])
fc.append(["FCF isolado (DADOS, com juros)"] + mm([16197, 13433, 10531, 20837, -24618, 39864]))
r = table(ws, r, "HT_FCF", "Fluxo de caixa isolado por trimestre [R$ mm]", ["Linha"] + Q, fc, src="DADOS §9.4 (descumulado)")
cq = [["Caixa + aplicações"] + mm([492436, 363156, 349216, 327965]),
      ["(−) Empréstimos (BNDES)"] + mm([-19002, -19286, -40893, -41200]),
      ["(−) Earn-outs"] + mm([-16744, -164502, -169930, -172785]),
      ["= Caixa líquido ajustado"] + mm([456690, 179368, 138393, 113980]),
      ["Patrimônio líquido"] + mm([1132244, 973357, 996982, 968594])]
r = table(ws, r, "HT_CAP", "Estrutura de capital trimestral [R$ mm]", ["Linha", "2T25", "4T25", "1T26", "2T26"], cq, src="DADOS §10.2")
leg = [["Transações (mm)", 78.1, 67.9, 60.5, 59.0, 57.8, 58.2, 58.8, 58.5, 54.0, 50.9],
       ["Assinaturas (mm)", 24.7, 25.5, 26.2, 26.2, 25.9, 26.7, 27.0, 26.4, 26.4, 26.8],
       ["ARPU (R$)", 1.70, 1.80, 1.82, 2.06, 2.03, 1.93, 1.96, 1.90, 1.82, 1.81],
       ["Receita por transação (R$)", .223, .248, .309, .322, .288, .368, .356, .345, .365, .340]]
r = table(ws, r, "HT_LEG", "Volumes do legado [mm; R$]",
          ["Linha", "1T24", "2T24", "3T24", "4T24", "1T25", "2T25", "3T25", "4T25", "1T26", "2T26"], leg, fmt=F2,
          src="DADOS §6.2")
gq = [["Brasil"] + mm([153799, 161382]), ["Internacional"] + mm([68187, 65958])]
r = table(ws, r, "HT_GEO", "Geografia 1T26 × 2T26 [R$ mm]", ["Linha", "1T26", "2T26"], gq,
          src="DADOS §3.6 (internacional −0,3% e −5,7% a/a)")
bdq = [["Receita líq. ajust.", .03, .11, .15, .18, .20], ["EBITDA ajustado", .07, .11, .17, .19, .22]]
r = table(ws, r, "HT_ACEL", "Aceleração do crescimento 1T24–1T25 (Bemobi Day) [% a/a]",
          ["Linha", "1T24", "2T24", "3T24", "4T24", "1T25"], bdq, fmt=P1, src="Bemobi Day 2025 s88")
# LTM
ws.cell(r, 1, "[HT_LTM] LTM 2T26 (3T25–2T26) [R$ mm]").font = SEC
ws.cell(r + 1, 1, "Receita LTM"); ws.cell(r + 1, 2, "=SUM(D10:G10)").number_format = F1
ws.cell(r + 2, 1, "EBITDA ajustado LTM"); ws.cell(r + 2, 2, f"=SUM(D{EBQ_ROW}:G{EBQ_ROW})").number_format = F1
ws.cell(r + 3, 1, "EBITDA 2T26 anualizado (x4)"); ws.cell(r + 3, 2, f"=G{EBQ_ROW}*4").number_format = F1
ws.cell(r + 4, 1, "TPV run-rate 2T26 (R$ bi, TPV do trimestre x4)"); ws.cell(r + 4, 2, "=G48*4").number_format = F1
BLK["HT_LTM"] = f"H_Trim!A{r+1}:B{r+4}"
LTM_REV, LTM_EB = f"H_Trim!B{r+1}", f"H_Trim!B{r+2}"
r += 6
pt = [["Pagamentos (reportado, c/ Paytime)", 109.7525, 111.9743],
      ["Pagamentos um ano antes (1T25 / 2T25)", 62.008, 63.9606],
      ["Crescimento orgânico divulgado", .41, .34],
      ["= Pagamentos orgânico", "=C{a}*(1+C{b})", "=D{a}*(1+D{b})"],
      ["= Paytime (derivada)", "=B{c}-B{d}", "=C{c}-C{d}"]]
r0 = r
pt[3] = ["= Pagamentos orgânico", f"=B{r0+3}*(1+B{r0+4})", f"=C{r0+3}*(1+C{r0+4})"]
pt[4] = ["= Paytime (derivada)", f"=B{r0+2}-B{r0+5}", f"=C{r0+2}-C{r0+5}"]
r = table(ws, r, "HT_PAYTIME", "Paytime derivada: Pagamentos reportado − orgânico [R$ mm; %]", ["Linha", "1T26", "2T26"], pt,
          src="DADOS §3.2; crescimento orgânico de Pagamentos: deck 1T26 s14 (+41%) e deck 2T26 s24 (+34%) — derivação do analista")
ws.cell(r0 + 4, 2).number_format = P1; ws.cell(r0 + 4, 3).number_format = P1
h1 = [["Caixa gerado nas operações", 120.823, 153.472], ["Variação de capital de giro", -43.214, -74.046],
      ["  — a receber de operadoras", -97.056, -163.216], ["  — a repassar a operadoras", 65.756, 123.151],
      ["IR/CS pagos", -19.568, -35.715], ["OCF", 57.667, 43.193], ["Capex", -28.037, -27.947],
      ["FCF", 29.630, 15.246], ["Dividendos pagos", -109.256, -14.132], ["Recompra de ações", -22.579, -44.259],
      ["Captação BNDES", 19.002, 21.415]]
r = table(ws, r, "HT_1S", "DFC 1S25 × 1S26 [R$ mm]", ["Linha", "6M25", "6M26"], h1, src="DADOS §9.2 (DFC acumulada do semestre, ITR)")
ex = [["Margem bruta — reportada", .725, .732, .682, .681], ["Margem bruta — ex-Paytime", None, None, .712, .717],
      ["Margem EBITDA aj. — reportada", .339, .342, .336, .349], ["Margem EBITDA aj. — ex-Paytime", None, None, .350, .368],
      ["Margem EBITDA Paytime (~)", None, None, None, .20]]
r = table(ws, r, "HT_EXPT", "Margens reportada × ex-Paytime [%]", ["Linha", "1T25", "2T25", "1T26", "2T26"], ex, fmt=P1,
          src="Decks 1T26 s16/s18 e 2T26 s26/s28 (ex-Paytime); margem Paytime ~20%: call 2T26 (F10)")

# ============================ CUSTOS ============================
ws = sheet("Custos", "Custos por natureza (contábil, DFP 2025)", "Fonte: DADOS_BMOB3.md §4.1–§4.2 (DFP Notas 24 e 25)")
cpv = [["Revenda de mercadorias (recarga)"] + mm([890567, 967639]),
       ["Comissões, direitos autorais e mídia"] + mm([123307, 127141]),
       ["Depreciação e amortização"] + mm([48081, 52224]),
       ["Serviços de terceiros (≈ MDR/adquirência)"] + mm([28902, 45082]),
       ["Pessoal"] + mm([41896, 44571]),
       ["Perdas com recargas (nanocrédito)"] + mm([17772, 16841]),
       ["Outros"] + mm([2932, 6124])]
r0 = 4
cpv = [row + [f"=C{r0+2+i}/B{r0+2+i}-1"] for i, row in enumerate(cpv)]
r = table(ws, 4, "CU_CPV", "CPV contábil por natureza [R$ mm; var. %]", ["Linha", "2024", "2025", "Var."], cpv,
          fmts=[None, F1, F1, P1], src="DADOS §4.1.1")
sga = [["Pessoal"] + mm([114373, 148229]), ["Serviços de terceiros (nuvem/hosting)"] + mm([76322, 94653]),
       ["Outras (principalmente PDD)"] + mm([9108, 24001]), ["Depreciação e amortização"] + mm([18544, 17179]),
       ["Viagens"] + mm([5297, 6338]), ["Aluguéis (<12 meses)"] + mm([2932, 2909])]
r0 = r
sga = [row + [f"=C{r0+2+i}/B{r0+2+i}-1"] for i, row in enumerate(sga)]
r = table(ws, r, "CU_SGA", "SG&A contábil por natureza [R$ mm; var. %]", ["Linha", "2024", "2025", "Var."], sga,
          fmts=[None, F1, F1, P1], src="DADOS §4.2")

# ============================ QoE ============================
ws = sheet("QoE", "Qualidade do resultado — pontes", "Fonte: DADOS_BMOB3.md §5.3, §7, §8")
r = table(ws, 4, "Q_EBITDA", "Ponte EBIT → EBITDA contábil → ajustado 2025 [R$ mm]", ["Item", "R$ mm"],
          [["EBIT (DRE 3.05)", 143.651], ["(+) D&A", 66.495], ["(+) D&A direito de uso", 2.908],
           ["= EBITDA contábil (normalizado)", "=B6+B7+B8"], ["(+) Ajustes 'não recorrentes'", 31.946],
           ["= EBITDA ajustado divulgado", "=B9+B10"]], src="DADOS §7.1 (DFP)")
r = table(ws, r, "Q_ADD", "Add-backs pré-imposto (FRE §2.5) e ILP [R$ mm]", ["Item", "2023", "2024", "2025"],
          [["Ajustes 'não recorrentes'", 22.5, 13.8, 32.0], ["ILP (despesa)", None, None, 19.347],
           ["M&A/reestruturação (resíduo)", None, None, "=D16-D17"]], src="DADOS §7.2, §14.3")
r = table(ws, r, "Q_ILP", "ILP 2025 por plano [R$ mm]", ["Plano", "R$ mm"],
          [["Ações restritas (liquidação em ações)", 7.475], ["Phantom (liquidação em CAIXA)", 8.239],
           ["Matching (em ações)", 3.633]], src="DADOS §14.3 (DFP Nota 31)")
r = table(ws, r, "Q_LUCRO", "Ponte lucro contábil → ajustado 2025 [R$ mm]", ["Item", "R$ mm"],
          [["Lucro contábil (controladores)", 156.665], ["(+) Ajustes não recorrentes (pós-IR)", 21.128],
           ["(+) Amortização de intangíveis de M&A (pós-IR)", 11.256], ["(−) Ganho de swap (pós-IR)", -18.910],
           ["= Lucro líquido ajustado", "=SUM(B{0}:B{1})"]], src="DADOS §7.6")
ws.cell(r - 3, 2).value = f"=SUM(B{r-7}:B{r-4})"
r = table(ws, r, "Q_M4U", "Ponte da harmonização M4U 2025 [R$ mm]", ["Item", "R$ mm"],
          [["Prestação de serviços", 710.244], ["Revenda de mercadorias (recarga)", 1119.050],
           ["(−) Tributos", -132.887], ["= Receita líquida contábil", "=SUM(B{a}:B{b})"],
           ["(−) Revenda bruta", -1119.050], ["(+) Margem da revenda (13,5%)", 151.411],
           ["= Receita líquida harmonizada", "=B{c}+B{d}+B{e}"]], src="DADOS §7.3")
base = r - 9
ws.cell(base + 3, 2).value = f"=SUM(B{base}:B{base+2})"
ws.cell(base + 6, 2).value = f"=B{base+3}+B{base+4}+B{base+5}"
r = table(ws, r, "Q_FIN", "Resultado financeiro 2025 por natureza [R$ mm]", ["Item", "2024", "2025"],
          [["Rendimentos de aplicações", 46.600, 50.279], ["Ganho com swap de ações", 0.0, 22.593],
           ["Outras receitas", 5.950, 7.847], ["Variações cambiais (líquidas)", 6.302, -14.027],
           ["Outras despesas", -6.593, -7.392], ["IOF", -2.798, -3.229], ["Juros", -0.904, -1.268]],
          src="DADOS §8 (DFP Nota 26)")
r = table(ws, r, "Q_MIN", "Minoritários (Paytime 50,1%) [R$ mm; % do lucro]", ["Linha", "2023", "2024", "2025", "2T25", "2T26"],
          [["Atribuível a não controladores", .289, .696, 4.602, 1.434, 5.051],
           ["% do lucro consolidado", .003, .006, .029, .041, .132]], src="DADOS §7.5")
for c in range(2, 7):
    ws.cell(r - 3, c).number_format = P1
r = table(ws, r, "Q_CONT", "Margens contábeis (≠ ajustadas) [R$ mm; %]", ["Linha", "2023", "2024", "2025"],
          [["Receita líquida contábil", 1307.844, 1498.065, 1696.407], ["Margem bruta contábil", .237, .230, .257],
           ["EBIT", 94.832, 120.024, 143.651], ["Resultado financeiro", 37.071, 44.266, 54.803],
           ["Alíquota efetiva de IR", .341, .269, .187]], src="DADOS §5.3")
for rr in (r - 6, r - 3):
    for c in range(2, 5):
        ws.cell(rr, c).number_format = P1

# ============================ BALANÇO ============================
ws = sheet("Balanco", "Balanço, float, intangível, contingências, earn-outs", "Fonte: DADOS_BMOB3.md §10–§13")
bs = [["Caixa total"] + mm([588575, 475183, 363156, 349216, 327965]),
      ["Contas a receber (clientes)"] + mm([191402, 179710, 203353, 231331, 241062]),
      ["A receber de operadoras/adquirentes"] + mm([208542, 453084, 604777, 744554, 767993]),
      ["A repassar a parceiros"] + mm([-145653, -305075, -444723, -558962, -567874])]
r0 = 4
bs.append(["= Float líquido"] + [f"={L(c)}{r0+4}+{L(c)}{r0+5}" for c in range(2, 7)])
bs += [["Intangível"] + mm([477396, 456322, 510839, 501447, 497719]),
       ["Empréstimos (BNDES)"] + mm([0, 19170, 19286, 40893, 41200]),
       ["Contraprestações (earn-outs)"] + mm([10590, 17388, 164501, 169930, 172785]),
       ["Patrimônio líquido"] + mm([1170039, 1142604, 973357, 996982, 968594]),
       ["Participação de não controladores"] + mm([3542, None, 18785, None, 27739])]
r = table(ws, 4, "BS_SER", "Séries-chave do balanço [R$ mm]", ["Linha", "2024", "3T25", "2025", "1T26", "2T26"], bs, src="DADOS §10.1")
fl = [["A receber das adquirentes", 0, 11.584, 106.793, 208.542, 603.678, 767.993],
      ["A repassar a parceiros", 0, 44.987, 73.637, 145.653, 443.624, 567.874]]
r0 = r
fl.append(["= Float líquido"] + [f"={L(c)}{r0+2}-{L(c)}{r0+3}" for c in range(2, 8)])
r = table(ws, r, "BS_FLOAT", "Float de pagamentos 2021–2T26 [R$ mm]", ["Linha", "2021", "2022", "2023", "2024", "2025", "2T26"], fl,
          src="DADOS §11 (aba BP | BS)")
r = table(ws, r, "BS_INT", "Intangível 2025 por componente [R$ mm]", ["Componente", "R$ mm"],
          [["Ágio", 275.886], ["Plataformas desenvolvidas (software próprio)", 138.402], ["Mais-valia carteira", 65.675],
           ["Mais-valia tecnologia", 24.435], ["Mais-valia marca", 4.017], ["Softwares de terceiros", 2.424]], src="DADOS §12.1")
r = table(ws, r, "BS_AGIO", "Ágio por origem [R$ mm]", ["Origem", "R$ mm"],
          [["Opera/Bemobi 2015 (sob disputa fiscal)", 154.933], ["Tiaxa", 40.459], ["Agenda Edu", 24.999], ["M4P", 22.755],
           ["Paytime", 18.187], ["7AZ", 6.082], ["Celer", 5.203], ["Wave Tech", 3.260], ["Bemobi Finance (Friday)", 0.008]],
          src="DADOS §12.2")
r = table(ws, r, "BS_CONT", "Contingências possíveis sem provisão [R$ mm]", ["Natureza", "2024", "2025"],
          [["Tributárias", 21.142, 84.506], ["Cíveis", 0.405, 17.598], ["Trabalhistas", 0.0, 0.331]], src="DADOS §13.1 (DFP Nota 30)")
r = table(ws, r, "BS_EO", "Earn-outs por aquisição (31/12/2025) [R$ mm]", ["Aquisição", "R$ mm"],
          [["Paytime (opções sobre 49,9% em 2029/2031)", 127.376], ["Wave Tech", 19.609], ["7AZ (opção 49% em 2027)", 17.516]],
          src="DADOS §10.5 (DFP Nota 20)")
cd = [["Tributário: dedução do ágio Opera/Bemobi (auto de infração de R$ 52,6 mm em 11/07/2025)", 58.557],
      ["Tributário: IR/CS na Multidisplay", 25.439], ["Tributário: outros", "=84.506-B{a}-B{b}"],
      ["Cível: arbitragem do earn-out da M4U (termo de 29/07/2025)", 16.578], ["Cível: outros", "=17.598-B{c}"],
      ["Trabalhistas", 0.331], ["Total", "=SUM(B{d}:B{e})"], ["Patrimônio líquido 2025", 973.357], ["Contingências / PL", "=B{f}/B{g}"]]
r0 = r
cd[2][1] = f"=84.506-B{r0+2}-B{r0+3}"; cd[4][1] = f"=17.598-B{r0+5}"; cd[6][1] = f"=SUM(B{r0+2}:B{r0+7})"
cd[8][1] = f"=B{r0+8}/B{r0+9}"
r = table(ws, r, "BS_CONT2", "Contingências possíveis 2025 — detalhe e peso no PL [R$ mm; %]", ["Item", "R$ mm"], cd,
          src="DADOS §13.1 (DFP Nota 30)")
ws.cell(r0 + 10, 2).number_format = P1

# ============================ GOVERNANÇA ============================
ws = sheet("Governanca", "Cap table, management, remuneração, M&A, Otello", "Fonte: DADOS_BMOB3.md §14–§16, FRE")
r = table(ws, 4, "G_CAP", "Estrutura acionária [ações; %]", ["Acionista", "Ações", "%"],
          [["Otello (holding listada em Oslo)", 32719588, "=B6/B11"], ["Pedro Ripper (CEO)", 5239323, "=B7/B11"],
           ["SPX Gestão", 4297333, "=B8/B11"], ["Tesouraria", 2180735, "=B9/B11"], ["Free float", 41171413, "=B10/B11"],
           ["Total", "=SUM(B6:B10)", "=SUM(C6:C10)"]], fmts=[None, F0, P1], src="DADOS §15.1 (FRE §6.1/6.2)")
rem = [["Salário/pró-labore"] + mm([2946.742, 3082.638, 3181.081]), ["Benefícios"] + mm([412.505, 482.807, 524.756]),
       ["Participação nos resultados"] + mm([2006.251, 2692.527, 4893.971]),
       ["Remuneração baseada em ações"] + mm([11798.034, 13179.712, 15957.806])]
r0 = r
rem.append(["% em ações"] + [f"={L(c)}{r0+5}/SUM({L(c)}{r0+2}:{L(c)}{r0+5})" for c in range(2, 5)])
r = table(ws, r, "G_REM", "Remuneração da diretoria estatutária [R$ mm]", ["Componente", "2024", "2025", "2026 prev."], rem,
          fmt=F2, src="DADOS §14.2 (FRE §8.2)")
for c in range(2, 5):
    ws.cell(r - 3, c).number_format = P1
r = table(ws, r, "G_MA", "As 8 aquisições [ano; R$ mm]", ["Alvo", "Ano", "Valor (R$ mm)"],
          [["M4U", 2021, None], ["Tiaxa", 2021, None], ["7aZ", 2023, None], ["Agenda Edu", 2023, None], ["Wave Tech", 2024, None],
           ["Friday (49% da IP, licença ITP)", 2024, None], ["Paytime (50,1%)", 2025, 56.784], ["Celer (100%)", 2025, 8.754]],
          fmts=[None, '0', F1], src="DADOS §16 (valores só divulgados para Paytime e Celer — DFP Notas 1.1/1.2)")
r = table(ws, r, "G_OTELLO", "Otello: valor da fatia × valor de mercado da holding", ["Item", "Valor"],
          [["Ações BMOB3 detidas", 32719588], ["Preço BMOB3 (R$, 31/07/2026)", 23.76], ["Valor da fatia (R$ mm)", "=B{a}*B{b}/1e6"],
           ["BRL→NOK (26/08/2026)", 1.8054], ["Valor da fatia (NOK mm)", "=B{c}*B{d}"],
           ["Market cap Otello (NOK mm, faixa baixa)", 1170], ["Market cap Otello (NOK mm, faixa alta)", 1259],
           ["Desconto implícito (alto)", "=1-B{f}/B{e}"], ["Desconto implícito (baixo)", "=1-B{g}/B{e}"]],
          fmt=F2, src="DADOS §15.3 / Roteiro §9.5 (FX e market cap Otello: fontes secundárias)")
b0 = r - 11
ws.cell(b0 + 2, 2).value = f"=B{b0}*B{b0+1}/1e6"
ws.cell(b0 + 4, 2).value = f"=B{b0+2}*B{b0+3}"
ws.cell(b0 + 7, 2).value = f"=1-B{b0+5}/B{b0+4}"
ws.cell(b0 + 8, 2).value = f"=1-B{b0+6}/B{b0+4}"
ws.cell(b0 + 7, 2).number_format = P1; ws.cell(b0 + 8, 2).number_format = P1; ws.cell(b0, 2).number_format = F0
gp = [["Preço pelos 50,1% (R$ mm)", 56.784], ["Valor implícito de 100% (R$ mm)", "=B{a}/0.501"],
      ["Receita Paytime 9M25 (R$ mm)", 57.9], ["Receita anualizada (R$ mm)", "=B{b}/9*12"],
      ["Margem EBITDA (~)", .20], ["EBITDA anualizado (R$ mm) [est]", "=B{c}*B{d}"],
      ["EV/EBITDA implícito [est]", "=B{e}/B{f}"], ["EV/Receita implícito [est]", "=B{e}/B{c}"]]
r = b0 + 11
r0 = r
gp[1][1] = f"=B{r0+2}/0.501"; gp[3][1] = f"=B{r0+4}/9*12"; gp[5][1] = f"=B{r0+5}*B{r0+6}"
gp[6][1] = f"=B{r0+3}/B{r0+7}"; gp[7][1] = f"=B{r0+3}/B{r0+5}"
r = table(ws, r, "G_PAYTIME", "Economia da compra da Paytime (dez/2025) [R$ mm; x]", ["Item", "Valor"], gp,
          src="DADOS §16 (DFP Nota 1.1); margem ~20% (call 2T26); múltiplos = cálculo do analista [est] — não plotar como fato")
ws.cell(r0 + 6, 2).number_format = P1; ws.cell(r0 + 8, 2).number_format = X2; ws.cell(r0 + 9, 2).number_format = X2

# ============================ MERCADO ============================
ws = sheet("Mercado", "Setor, clientes, TAM, comps, sell-side, liquidez", "Fonte: DADOS_BMOB3.md §6.3–§6.4, §17–§18.1; Bemobi Day")
r = table(ws, 4, "M_TAM", "TAM, TPV atual e meta por vertical (Bemobi Day, gestão, 1T25 an.) [R$ mm]",
          ["Vertical", "TAM", "TPV atual", "Penetração atual", "Meta penetração 3–5a", "TPV meta"],
          [["Telco", 182000, 6500, "=C6/B6", .13, "=B6*E6"], ["Utilities", 212000, 1800, "=C7/B7", .068, "=B7*E7"],
           ["Educação", 178000, 700, "=C8/B8", .066, "=B8*E8"],
           ["Total", "=SUM(B6:B8)", "=SUM(C6:C8)", "=C9/B9", "=F9/B9", "=SUM(F6:F8)"]],
          fmts=[None, F0, F0, P1, P1, F0], src="DADOS §18.1 (Bemobi Day s77–s80). Meta = cenário da gestão, NÃO plotar como fato")
r = table(ws, r, "M_SUB", "Subsegmentos (Bemobi Day) [R$ bi; %]",
          ["Subsegmento", "TAM (R$ bi)", "TAM clientes %", "SAM %", "Penetração %", "TPV atual (R$ bi)"],
          [["Telecom móvel pré-pago", 20, 1.00, .25, .46, 2.4], ["Telecom móvel pós-pago", 84, .98, .15, .32, 3.9],
           ["Banda larga fixa", 76, .16, .20, .08, 0.2], ["Distribuição de energia", 212, .68, .08, .16, 1.8],
           ["Educação K12 privada", 120, .07, .35, .26, 0.8], ["Educação superior", 58, .09, .35, None, None]],
          fmts=[None, F0, P1, P1, P1, F1], src="DADOS §18.1 (Bemobi Day s77–s79)")
r = table(ws, r, "M_H2", "Avenidas H2 (Bemobi Day) [R$ bi]", ["Alvo", "TAM (R$ bi)"],
          [["Distribuição de água", 59], ["Seguros / saúde privada", 316], ["Condomínios", 190]],
          fmt=F0, src="DADOS §18.1 e §6.4 (TAMs de recortes diferentes; não somar)")
r = table(ws, r, "M_CLI", "Presença nas maiores de cada vertical (2T26) [nº]", ["Vertical", "Clientes", "Universo"],
          [["Telcos", 7, 10], ["Utilities", 8, 10], ["Educação básica", 2, 5], ["Educação superior", 2, 7],
           ["Saúde/seguros", 2, 5], ["Top recorrentes do Brasil", 16, 20]], fmt=F0, src="DADOS §6.3 (deck 2T26 s18)")
r = table(ws, r, "M_BASE", "Base de clientes FY2025 (FRE §1.5) [nº]", ["Tipo", "Nº"],
          [["Operadoras móveis", 121], ["Bancos digitais/wallets/e-commerce", 26], ["Utilities", 8], ["Escolas (grandes)", 4],
           ["ISPs (grandes)", 3], ["Escolas privadas (PME)", 1203], ["ISPs (PME)", 210], ["Fintechs (PME)", 20]],
          fmt=F0, src="DADOS §6.3")
r = table(ws, r, "M_NOVAS", "Contas assinadas em 2026 — TPV anual do cliente [R$ mm]", ["Cliente (vertical)", "TPV anual"],
          [["Aegea (saneamento)", 16000], ["Qualicorp (saúde)", 10000], ["Vitru (educação)", 2300],
           ["APSA (condomínios)", 1200], ["FMU (educação)", 290], ["Total", "=SUM(B6:B10)"]], fmt=F0,
          src="DADOS §6.4 (deck 2T26 s14–s17; é o TPV do cliente, não o capturado pela Bemobi)")
fixr = r - 3
ws.cell(fixr, 2).value = f"=SUM(B{fixr-5}:B{fixr-1})"
r = table(ws, r, "M_WALLET", "Penetração de carteira (wallet share) 2T26 [%]", ["Base", "%"],
          [["TPV dos clientes atuais", .038], ["TPV total dos setores", .019]], fmt=P1, src="DADOS §6.3 (deck 2T26 s18)")
r = table(ws, r, "M_PIX", "Pix — indicadores de mercado", ["Indicador", "Valor"],
          [["Usuários (mm)", 170], ["Chaves (mm)", 253], ["Volume jan–mai/2026 (R$ tri)", 16.6], ["Crescimento a/a", .265],
           ["Transações em mai/2026 (bi)", 7.0], ["Pix Automático — transações mai/2026 (mm)", 2.0],
           ["Pix Automático / total de transações", "=B{a}/(B{b}*1000)"], ["Open Finance — iniciação 2025 (R$ bi)", 15.3]],
          fmt=F1, src="DADOS §18 (agregadores secundários; rebaixar para BCB antes do deck)")
pb = r - 10
ws.cell(pb + 6, 2).value = f"=B{pb+5}/(B{pb+4}*1000)"; ws.cell(pb + 6, 2).number_format = '0.00%'
ws.cell(pb + 3, 2).number_format = P1
r = table(ws, r, "M_COMPS", "Comparáveis (XP TMT Stock Guide, 31/07/2026)",
          ["Empresa", "Mkt cap (US$ mm)", "P/E 26E", "P/E 27E", "EV/EBITDA 26E", "EV/EBITDA 27E"],
          [["Bemobi", 388, 11.0, 10.0, 5.7, 4.9], ["Paymentus (NYSE)", 3960, 39.8, 31.8, 21.4, 17.5],
           ["Média setor Payments", None, 25.4, 20.9, 13.5, 11.2], ["Locaweb", 412, 13.0, 10.5, 4.8, 4.2],
           ["Intelbras", 874, 7.5, 6.8, 6.7, 6.2]], fmts=[None, F0, F1, F1, F1, F1], src="DADOS §17.1 (fonte secundária)")
r = table(ws, r, "M_SELL", "Sell-side: preço-alvo × preço [R$/ação]", ["Casa", "Alvo", "vs preço"],
          [["BTG Pactual (Buy)", 30.0, "=B6/23.76-1"], ["XP (Buy)", 25.0, "=B7/23.76-1"], ["Citi (Buy)", 21.0, "=B8/23.76-1"],
           ["Itaú BBA (Buy)", 20.0, "=B9/23.76-1"], ["Morgan Stanley (Neutral)", 16.0, "=B10/23.76-1"],
           ["Consenso", "=AVERAGE(B6:B10)", "=B11/23.76-1"]], fmts=[None, F2, P1],
          src="DADOS §17.2 (página oficial de RI, analistas nomeados)")
sr = r - 8
for i in range(6):
    ws.cell(sr + i, 3).value = f"=B{sr+i}/23.76-1"
ws.cell(sr + 5, 2).value = f"=AVERAGE(B{sr}:B{sr+4})"
r = table(ws, r, "M_RERATE", "Múltiplos mai/2025 × jul/2026 [x; R$]", ["Métrica", "31/05/2025", "31/07/2026"],
          [["EV/EBITDA (ano corrente E)", 4.8, 5.7], ["P/E (ano corrente E)", 12.0, 11.0], ["Preço BMOB3 (R$)", 19.06, 23.76]],
          fmt=F2, src="DADOS §17.3 (Bemobi Day s94; XP)")
r = table(ws, r, "M_LIQ", "Liquidez e performance", ["Métrica", "Valor"],
          [["ADTV BMOB3 (R$ mm/dia, mai/25)", 6.4], ["Var. ADTV desde 4T24 (BMOB3)", 1.23], ["Var. liquidez SMLL no período", .24],
           ["Retorno BMOB3 12m (até jul/26)", .89], ["Retorno BMOB3 2025 até 31/05", .46]], fmt=P1,
          src="DADOS §17.1/§17.3 (Bemobi Day s93–94)")
ws.cell(r - 7, 2).number_format = F1
r = table(ws, r, "M_HIST", "Expansão da empresa (Bemobi Day) [nº]", ["Fase", "Países", "Indústrias", "Parceiros"],
          [["2009", 1, 1, 1], ["2013–2019", 8, 1, 12], ["2019–2021", 36, 2, 65], ["2022–2023", 47, 3, 108],
           ["2024–2025", 60, 5, 1513]], fmt=F0, src="Bemobi Day 2025 s5–s9")
r0 = r
r = table(ws, r, "M_PIXSER", "Pix e Open Finance — crescimento [R$ tri; R$ bi]", ["Métrica", "Ano anterior", "Ano corrente"],
          [["Volume Pix jan–mai (R$ tri)", f"=C{r0+2}/1.265", 16.6], ["Iniciação via Open Finance (R$ bi)", f"=C{r0+3}/5", 15.3]],
          fmt=F1, src="DADOS §18 (agregadores); ano anterior DERIVADO do crescimento divulgado (+26,5%; +5x) — conta determinística")
r = table(ws, r, "M_CANAIS", "O canal conversacional (Brasil) [%]", ["Indicador", "%"],
          [["Celulares com WhatsApp", .99], ["Empresas que operam via WhatsApp", .95], ["Usuários que usam diariamente", .96],
           ["Preferem resolver problemas por mensagem", .85], ["Queda no custo das mensagens WhatsApp 2024/25", .80]],
          fmt=P1, src="Bemobi Day 2025 s64–s66 citando Mobile Time/Opinion Box (2024) e Olhar Digital — terceiros com data")
r = table(ws, r, "M_PRECO", "BMOB3: pontos de preço datados [R$/ação]", ["Data", "Preço", "Referência"],
          [["02/01/2025", 13.09, "preço de outorga do ILP (DFP Nota 31)"], ["31/05/2025", 19.06, "Bemobi Day s94"],
           ["31/07/2026", 23.76, "XP TMT Stock Guide"]], fmts=[None, F2, None], src="DADOS §14.3, §17.1, §17.3")
xs = [["Equity de saída — caso-base (R$ mm)", "=Aporte!G44"], ["Participação do fundo sobre ações em circulação", "=Aporte!B29/Aporte!B6"],
      ["Valor do bloco na saída (R$ mm)", "=B{a}*B{b}"], ["ADTV BMOB3 (R$ mm/dia)", 6.4],
      ["Pregões para vender o bloco a 100% do ADTV", "=B{c}/B{d}"], ["Pregões a 20% do ADTV (execução sem pressionar preço)", "=B{e}/0.2"]]
r0 = r
xs[2][1] = f"=B{r0+2}*B{r0+3}"; xs[4][1] = f"=B{r0+4}/B{r0+5}"; xs[5][1] = f"=B{r0+6}/0.2"
r = table(ws, r, "X_SAIDA", "Liquidez de saída do bloco [R$ mm; pregões]", ["Item", "Valor"], xs, fmt=F1,
          src="Aporte (modelo) + DADOS §17.3 (ADTV de mai/25) — cálculo do analista")
ws.cell(r0 + 3, 2).number_format = P1

# ============================ ROIC ============================
ws = sheet("ROIC", "Retorno sobre o capital investido (contábil) [R$ mm; %]", "Fonte: DADOS §5.3, §10; cálculo do analista")
rows = [["EBIT contábil", 94.832, 120.024, 143.651], ["Alíquota efetiva de IR", .341, .269, .187],
        ["NOPAT", "=B6*(1-B7)", "=C6*(1-C7)", "=D6*(1-D7)"], ["Patrimônio líquido", 1086.342, 1170.039, 973.357],
        ["(+) Dívida (BNDES)", 0.0, 0.0, 19.286], ["(−) Caixa + aplicações", -507.744, -588.575, -363.156],
        ["= Capital investido", "=B9+B10+B11", "=C9+C10+C11", "=D9+D10+D11"], ["ROIC", "=B8/B12", "=C8/C12", "=D8/D12"],
        ["Ke em BRL [est] (Selic 14% + prêmio)", .16, .16, .16], ["Spread ROIC − Ke", "=B13-B14", "=C13-C14", "=D13-D14"]]
r = table(ws, 4, "R_ROIC", "ROIC contábil 2023–2025", ["Linha", "2023", "2024", "2025"], rows, src="DADOS §5.3, §10.2; Ke = premissa")
for rr in (7, 13, 14, 15):
    for c in range(2, 5):
        ws.cell(rr, c).number_format = P1

# ============================ PROJEÇÃO ============================
ws = sheet("Projecao", "Projeção por motor 2026E–2031E [R$ mm] — [estimativa]",
           "2026E = 1S26 real + 2 x 2T26 (sem crescimento sequencial). 2027E+ = premissas por motor. Todas as premissas em AZUL.")
YR = ["2026E", "2027E", "2028E", "2029E", "2030E", "2031E"]
# premissas globais
G = {}
gl = [("D&A / receita", .06, "D&A base ajustada 2025 = 7,2% (52,3/728,8); 1S26 = 6,1%"),
      ("Capex / receita", .065, "2025 = 7,8%; 1S26 = 6,2% (27,9/449,3)"),
      ("IR caixa / EBIT normalizado", .22, "alíquota efetiva 2025 18,7%; conservador"),
      ("Float / TPV anual", .013, "float 2T26 R$200,1 mm ÷ TPV run-rate R$15,6 bi = 1,28%"),
      ("Δ contas a receber / Δ receita", .25, "clientes 2T26 R$241,1 mm ÷ receita run-rate R$909 mm = 26,5%"),
      ("Crescimento dos add-backs a.a.", .05, "ILP + M&A crescem com a inflação"),
      ("Lucro líquido Paytime / EBITDA Paytime", .55, "após D&A e IR"),
      ("Caixa líquido clássico mantido (R$ mm)", 286.8, "2T26: caixa 328,0 − BNDES 41,2; política: distribuir FCF após earn-outs")]
ws.cell(4, 1, "PREMISSAS GLOBAIS").font = SEC
for i, (k, v, s) in enumerate(gl):
    ws.cell(5 + i, 1, k); c = ws.cell(5 + i, 2, v); c.font = INP; c.comment = cm(s)
    c.number_format = P1 if v < 1 else F1
    G[k] = f"$B${5+i}"
BLK["P_PREM"] = f"Projecao!A5:B{4+len(gl)}"

SC = {
 "Base": dict(pag=[.28, .22, .18, .15, .12], pt=[.25, .22, .20, .17, .15], saas=[.18, .16, .14, .12, .11],
              mic=[-.03]*5, ass=[-.06]*5, mcore=[.365, .37, .375, .38, .385, .385], mpt=[.20, .22, .24, .26, .28, .30],
              tprem=[.03]*5, exitm="ENTRY"),
 "Bear": dict(pag=[.18, .14, .11, .09, .08], pt=[.15, .12, .10, .08, .08], saas=[.12, .10, .09, .08, .08],
              mic=[-.06]*5, ass=[-.10]*5, mcore=[.365, .36, .355, .355, .355, .355], mpt=[.20]*6,
              tprem=[.04]*5, exitm=5.5),
 "Bull": dict(pag=[.34, .27, .22, .18, .15], pt=[.30, .26, .22, .18, .16], saas=[.20, .18, .16, .14, .12],
              mic=[0.0]*5, ass=[-.04]*5, mcore=[.365, .375, .385, .39, .395, .40], mpt=[.20, .24, .27, .30, .30, .30],
              tprem=[.03]*5, exitm=8.5),
}
BASE26 = dict(pag=344.5, pt=101.2, saas=183.0, mic=81.3, ass=194.0, tpv=15.2, addb=33.0)  # Pag org: 1T26 62,0x1,41 + 2T26 63,96x1,34 + 2x2T26 org
EO = [40.0, 0.0, 80.0, 0.0, 89.0]        # earn-outs pagos 2027–2031
MINSH = [.499, .499, .2495, .2495, 0.0]  # participação de minoritários na Paytime
SCROW = {}
r = 15
cols = [L(c) for c in range(2, 8)]  # B..G = 2026E..2031E
for name, p in SC.items():
    top = r
    ws.cell(r, 1, f"CENÁRIO {name.upper()}").font = SEC; r += 1
    for j, y in enumerate(YR):
        c = ws.cell(r, 2 + j, y); c.font = HFONT; c.fill = HF
    ws.cell(r, 1, "R$ mm").font = HFONT; ws.cell(r, 1).fill = HF
    r += 1
    rw = {}
    def inrow(label, vals, start=1, fmt=P1, note=""):
        global r
        ws.cell(r, 1, label)
        for j, v in enumerate(vals):
            c = ws.cell(r, 2 + start + j, v); c.font = INP; c.number_format = fmt
        if note:
            ws.cell(r, 1).comment = cm(note)
        rw[label] = r; r += 1
    inrow("g Pagamentos orgânico", p["pag"], note="2T26 orgânico +34% a/a; contas assinadas = 50–60% do crescimento 2027 (call 2T26)")
    inrow("g Paytime", p["pt"], note="Paytime ~R$26 mm/tri no 1S26 (derivado: Pagamentos − orgânico)")
    inrow("g SaaS", p["saas"], note="SaaS +20,8% a/a no 2T26, estável ~20% (DADOS §3.4)")
    inrow("g Microfinanças", p["mic"], note="−4,2% a/a no 2T26")
    inrow("g Assinaturas", p["ass"], note="−5,5% a/a no 2T26; 3 trimestres de queda absoluta")
    inrow("Margem EBITDA aj. core (ex-Paytime)", p["mcore"], start=0, note="2T26 ex-Paytime 36,8%; SG&A diluindo")
    inrow("Margem EBITDA aj. Paytime", p["mpt"], start=0, note="~20% hoje; meta da gestão ~30% em 2–3 anos")
    inrow("Prêmio de crescimento do TPV sobre Pagamentos (p.p.)", p["tprem"], note="take rate cai: TPV cresce mais que a receita")
    # receitas
    def frow(label, formulas, fmt=F1, bold=False):
        global r
        ws.cell(r, 1, label).font = B if bold else Font()
        for j, f in enumerate(formulas):
            if f is None:
                continue
            c = ws.cell(r, 2 + j, f); c.number_format = fmt
        rw[label] = r; r += 1
    def grow(label, base, grow_label):
        g = rw[grow_label]
        fs = [base] + [f"={cols[j-1]}{r}*(1+{cols[j]}{g})" for j in range(1, 6)]
        frow(label, fs)
        ws.cell(rw[label], 2).font = INP
        ws.cell(rw[label], 2).comment = cm("2026E = 1S26 real + 2 x 2T26 (DADOS §3.2); Paytime derivada: 1T26 R$22,3 mm, 2T26 R$26,3 mm (H_Trim HT_PAYTIME) [est]")
    grow("Pagamentos orgânico", BASE26["pag"], "g Pagamentos orgânico")
    grow("Paytime (white-label/PaaS)", BASE26["pt"], "g Paytime")
    grow("SaaS", BASE26["saas"], "g SaaS")
    grow("Microfinanças", BASE26["mic"], "g Microfinanças")
    grow("Assinaturas", BASE26["ass"], "g Assinaturas")
    a, e = rw["Pagamentos orgânico"], rw["Assinaturas"]
    frow("Receita líquida total", [f"=SUM({c}{a}:{c}{e})" for c in cols], bold=True)
    R = rw["Receita líquida total"]
    frow("Crescimento da receita", [None] + [f"={cols[j]}{R}/{cols[j-1]}{R}-1" for j in range(1, 6)], fmt=P1)
    PT = rw["Paytime (white-label/PaaS)"]
    frow("EBITDA aj. core", [f"=({c}{R}-{c}{PT})*{c}{rw['Margem EBITDA aj. core (ex-Paytime)']}" for c in cols])
    frow("EBITDA aj. Paytime", [f"={c}{PT}*{c}{rw['Margem EBITDA aj. Paytime']}" for c in cols])
    frow("EBITDA ajustado", [f"={c}{r-2}+{c}{r-1}" for c in cols], bold=True)
    EA = rw["EBITDA ajustado"]
    frow("Margem EBITDA ajustada", [f"={c}{EA}/{c}{R}" for c in cols], fmt=P1)
    frow("(−) Add-backs (ILP + M&A)", [BASE26["addb"]] + [f"={cols[j-1]}{r}*(1+{G['Crescimento dos add-backs a.a.']})" for j in range(1, 6)])
    ws.cell(r - 1, 2).font = INP; ws.cell(r - 1, 2).comment = cm("ILP 2T26 R$7,2 mm/tri x4 + M&A (DADOS §7.2) [est]")
    AB = r - 1
    frow("EBITDA normalizado", [f"={c}{EA}-{c}{AB}" for c in cols], bold=True)
    EN = rw["EBITDA normalizado"]
    frow("(−) D&A", [f"={c}{R}*{G['D&A / receita']}" for c in cols])
    frow("EBIT normalizado", [f"={c}{EN}-{c}{r-1}" for c in cols])
    frow("(−) IR caixa", [f"={c}{r-1}*{G['IR caixa / EBIT normalizado']}" for c in cols])
    TX = r - 1
    frow("(−) Capex", [f"={c}{R}*{G['Capex / receita']}" for c in cols])
    CX = r - 1
    tg = rw["Prêmio de crescimento do TPV sobre Pagamentos (p.p.)"]; gp = rw["g Pagamentos orgânico"]
    frow("TPV (R$ bi)", [BASE26["tpv"]] + [f"={cols[j-1]}{r}*(1+{cols[j]}{gp}+{cols[j]}{tg})" for j in range(1, 6)])
    ws.cell(r - 1, 2).font = INP; ws.cell(r - 1, 2).comment = cm("1T26 3,5 + 2T26 3,9 + 2 x 3,9 (DADOS §6.1) [est]")
    TP = r - 1
    frow("Float líquido", [f"={c}{TP}*1000*{G['Float / TPV anual']}" for c in cols])
    FL = r - 1
    frow("(−) Δ Float", [None] + [f"={cols[j]}{FL}-{cols[j-1]}{FL}" for j in range(1, 6)])
    DF = r - 1
    frow("(−) Δ Contas a receber", [None] + [f"=({cols[j]}{R}-{cols[j-1]}{R})*{G['Δ contas a receber / Δ receita']}" for j in range(1, 6)])
    DR = r - 1
    frow("= FCF (sem dívida)", [None] + [f"={cols[j]}{EN}-{cols[j]}{TX}-{cols[j]}{CX}-{cols[j]}{DF}-{cols[j]}{DR}" for j in range(1, 6)], bold=True)
    FCF = r - 1
    ws.cell(r, 1, "Participação de minoritários na Paytime")
    for j, v in enumerate(MINSH):
        c = ws.cell(r, 3 + j, v); c.font = INP; c.number_format = P1
    ws.cell(r, 1).comment = cm("49,9% até o exercício das opções (2029 e 2031, DADOS §16)")
    MS = r; r += 1
    frow("(−) Lucro dos minoritários", [None] + [f"={cols[j]}{rw['EBITDA aj. Paytime']}*{G['Lucro líquido Paytime / EBITDA Paytime']}*{cols[j]}{MS}" for j in range(1, 6)])
    MN = r - 1
    ws.cell(r, 1, "(−) Earn-outs pagos")
    for j, v in enumerate(EO):
        c = ws.cell(r, 3 + j, v); c.font = INP; c.number_format = F1
    ws.cell(r, 1).comment = cm("7AZ+Wave 2027; opções Paytime 2029/2031 + escrow; total R$209 mm vs R$172,8 mm contábil (+valor justo) [est]")
    EOR = r; r += 1
    frow("= FCF distribuível ao acionista", [None] + [f"={cols[j]}{FCF}-{cols[j]}{MN}-{cols[j]}{EOR}" for j in range(1, 6)], bold=True)
    DV = r - 1
    ws.cell(r, 1, "Múltiplo de saída (EV/EBITDA normalizado)")
    xm = ws.cell(r, 2, "=Aporte!$B$15" if p["exitm"] == "ENTRY" else p["exitm"]); xm.number_format = X2
    xm.font = CALC if p["exitm"] == "ENTRY" else INP
    ws.cell(r, 1).comment = cm("Base = múltiplo de entrada (flat, zero re-rating); Bear 5,5x; Bull 8,5x (ainda ~40% abaixo da média de Payments 13,5x)")
    XM = r; r += 1
    SCROW[name] = dict(R=R, EA=EA, EN=EN, FCF=FCF, DV=DV, XM=XM, TP=TP, FL=FL, PT=PT, MN=MN, EOR=EOR,
                       pag=rw["Pagamentos orgânico"], saas=rw["SaaS"], mic=rw["Microfinanças"], ass=rw["Assinaturas"],
                       mea=rw["Margem EBITDA ajustada"], top=top)
    BLK[f"P_{name.upper()}"] = f"Projecao!A{top+1}:G{r-1}"
    r += 2

ws.cell(r, 1, "[P_MIX] MIX E EBITDA 2031E POR CENÁRIO").font = SEC
r += 1
for j, h in enumerate(["Cenário", "Pag+SaaS 2026E", "Pag+SaaS 2031E", "Legado 2031E", "EBITDA norm. 2031E", "CAGR receita 26–31", "CAGR EBITDA norm. 26–31"]):
    c = ws.cell(r, 1 + j, h); c.font = HFONT; c.fill = HF
pm0 = r; r += 1
for name in SC:
    sc = SCROW[name]
    ws.cell(r, 1, name)
    ws.cell(r, 2, f"=(B{sc['pag']}+B{sc['PT']}+B{sc['saas']})/B{sc['R']}").number_format = P1
    ws.cell(r, 3, f"=(G{sc['pag']}+G{sc['PT']}+G{sc['saas']})/G{sc['R']}").number_format = P1
    ws.cell(r, 4, f"=(G{sc['mic']}+G{sc['ass']})/G{sc['R']}").number_format = P1
    ws.cell(r, 5, f"=G{sc['EN']}").number_format = F1
    ws.cell(r, 6, f"=(G{sc['R']}/B{sc['R']})^(1/5)-1").number_format = P1
    ws.cell(r, 7, f"=(G{sc['EN']}/B{sc['EN']})^(1/5)-1").number_format = P1
    r += 1
BLK["P_MIX"] = f"Projecao!A{pm0}:G{r-1}"

# ============================ APORTE ============================
ws = sheet("Aporte", "Aporte de equity no bloco Otello — entrada, estrutura e retorno (SEM dívida)",
           "Entrada: 31/12/2026 com balanço do 2T26 (simplificação declarada). Saída: 31/12/2031 (5 anos).")
ent = [("Preço de referência BMOB3 (R$/ação)", 23.76, F2, "XP, 31/07/2026 (DADOS §17.1)"),
       ("Ações em circulação (ex-tesouraria)", 83427657, F0, "85.608.392 − 2.180.735 (DADOS §15.1)"),
       ("Market cap (R$ mm)", "=B5*B6/1e6", F1, ""),
       ("Caixa + aplicações 2T26", 327.965, F1, "DADOS §10.1"),
       ("(−) Dívida BNDES", 41.2, F1, "DADOS §10.3"),
       ("(−) Earn-outs (debt-like)", 172.785, F1, "DADOS §10.5"),
       ("Caixa líquido ajustado", "=B8-B9-B10", F1, ""),
       ("Enterprise value (EV)", "=B7-B11", F1, "EV = market cap − caixa líquido ajustado"),
       ("EBITDA normalizado 2025", 213.054, F1, "DADOS §7.1 (DFP)"),
       ("EBITDA normalizado LTM 2T26 [est]", f"={LTM_EB}*(1-31.946/244.968)", F1, "LTM aj. × (1 − add-backs/EBITDA aj. 2025)"),
       ("EV / EBITDA normalizado 2026E (múltiplo de entrada)", "=B12/B24", X2, ""),
       ("EV / EBITDA normalizado LTM", "=B12/B14", X2, ""),
       ("EV / EBITDA normalizado 2025", "=B12/B13", X2, ""),
       ("EV / EBITDA ajustado 2026E", "=B12/B25", X2, ""),
       ("P / Lucro contábil 2025", "=B7/156.66", X2, "DFP (controladores)")]
ws.cell(4, 1, "ENTRADA (a mercado)").font = SEC
for i, (k, v, f, s) in enumerate(ent):
    ws.cell(5 + i, 1, k); c = ws.cell(5 + i, 2, v); c.number_format = f
    c.font = CALC if isinstance(v, str) and v.startswith("=") else INP
    if s: c.comment = cm(s)
# refs 2026E
bs = SCROW["Base"]
ws.cell(24, 1, "EBITDA normalizado 2026E (Projecao, comum aos cenários)"); ws.cell(24, 2, f"=Projecao!B{bs['EN']}").number_format = F1
ws.cell(25, 1, "EBITDA ajustado 2026E"); ws.cell(25, 2, f"=Projecao!B{bs['EA']}").number_format = F1
BLK["A_ENT"] = "Aporte!A5:B25"
# S&U e bloco
su = [("Participação adquirida (bloco Otello)", 0.3822, P1, "32.719.588 / 85.608.392 (sobre ações totais)"),
      ("Ações adquiridas", 32719588, F0, ""),
      ("Prêmio/(desconto) sobre o preço de referência", 0.0, P1, "base: a mercado; variantes abaixo"),
      ("Preço pago por ação (R$)", "=B5*(1+B30)", F2, ""),
      ("CHEQUE DE EQUITY (R$ mm) — Uses", "=B29*B31/1e6", F1, ""),
      ("Custos de transação (1,5%) [est]", "=B32*0.015", F1, "assessoria, due diligence, jurídico"),
      ("Total de usos", "=B32+B33", F1, ""),
      ("Sources: equity do fundo", "=B34", F1, "100% equity"),
      ("Sources: dívida de aquisição", 0, F1, "zero — decisão do Lucas")]
ws.cell(27, 1, "SOURCES & USES (100% EQUITY)").font = SEC
for i, (k, v, f, s) in enumerate(su):
    ws.cell(28 + i, 1, k); c = ws.cell(28 + i, 2, v); c.number_format = f
    c.font = CALC if isinstance(v, str) and v.startswith("=") else INP
    if s: c.comment = cm(s)
BLK["A_SU"] = "Aporte!A28:B36"
# fluxos por cenário (base 100% equity e o fundo)
r = 39
ws.cell(r, 1, "FLUXOS AO ACIONISTA POR CENÁRIO (100% da companhia, R$ mm; t0 = entrada a mercado)").font = SEC
r += 1
hdr = ["Linha", "t0 (2026)", "2027", "2028", "2029", "2030", "2031"]
RET = {}
for name in SC:
    sc = SCROW[name]
    top = r
    ws.cell(r, 1, f"{name}").font = B
    for j, h in enumerate(hdr[1:]):
        c = ws.cell(r, 2 + j, h); c.font = HFONT; c.fill = HF
    r += 1
    ws.cell(r, 1, "FCF distribuível")
    for j in range(5):
        ws.cell(r, 3 + j, f"=Projecao!{cols[j+1]}{sc['DV']}").number_format = F1
    DVr = r; r += 1
    ws.cell(r, 1, "EV de saída (EBITDA norm. 2031E × múltiplo)"); ws.cell(r, 7, f"=Projecao!G{sc['EN']}*Projecao!B{sc['XM']}").number_format = F1
    EVr = r; r += 1
    ws.cell(r, 1, "(+) Caixa líquido na saída"); ws.cell(r, 7, f"=Projecao!{G['Caixa líquido clássico mantido (R$ mm)']}").number_format = F1
    NCr = r; r += 1
    ws.cell(r, 1, "= Equity de saída"); ws.cell(r, 7, f"=G{EVr}+G{NCr}").number_format = F1
    EQr = r; r += 1
    ws.cell(r, 1, "Fluxo total").font = B
    ws.cell(r, 2, "=-B7").number_format = F1
    for j in range(5):
        col = L(3 + j)
        f = f"={col}{DVr}" + (f"+G{EQr}" if j == 4 else "")
        ws.cell(r, 3 + j, f).number_format = F1
    FLr = r; r += 1
    ws.cell(r, 1, "MOIC"); ws.cell(r, 2, f"=SUM(C{FLr}:G{FLr})/-B{FLr}").number_format = X2
    MOr = r; r += 1
    ws.cell(r, 1, "TIR"); ws.cell(r, 2, f"=IRR(B{FLr}:G{FLr})").number_format = P1
    IRr = r; r += 1
    ws.cell(r, 1, "① Crescimento de EBITDA × múltiplo de saída"); ws.cell(r, 2, f"=(Projecao!G{sc['EN']}-B24)*Projecao!B{sc['XM']}").number_format = F1
    D1 = r; r += 1
    ws.cell(r, 1, "② Variação de múltiplo × EBITDA de entrada"); ws.cell(r, 2, f"=(Projecao!B{sc['XM']}-B15)*B24").number_format = F1
    D2 = r; r += 1
    ws.cell(r, 1, "③ Caixa: FCF distribuído + Δ caixa líquido"); ws.cell(r, 2, f"=SUM(C{DVr}:G{DVr})+(G{NCr}-B11)").number_format = F1
    D3 = r; r += 1
    ws.cell(r, 1, "= Criação de valor (checagem: soma = equity saída + distribuições − entrada)")
    ws.cell(r, 2, f"=B{D1}+B{D2}+B{D3}").number_format = F1
    ws.cell(r, 3, f"=G{EQr}+SUM(C{DVr}:G{DVr})-B7").number_format = F1
    TOT = r; r += 1
    ws.cell(r, 1, "Cheque do fundo no bloco (R$ mm)"); ws.cell(r, 2, "=B32").number_format = F1; r += 1
    ws.cell(r, 1, "Distribuições + saída ao fundo (R$ mm)"); ws.cell(r, 2, f"=SUM(C{FLr}:G{FLr})*B28/(B7/B5*B5)*B7/B7*(B6/85608392)").number_format = F1
    ws.cell(r, 2).value = f"=SUM(C{FLr}:G{FLr})*B29/B6"
    r += 2
    RET[name] = dict(FL=FLr, MO=MOr, IR=IRr, D1=D1, D2=D2, D3=D3, TOT=TOT, EQ=EQr, EV=EVr, DV=DVr)
    BLK[f"A_RET_{name.upper()}"] = f"Aporte!A{top}:G{r-2}"
AP_R = r
# ---- placar por tese (caso-base) ----
bs = SCROW["Base"]; rb = RET["Base"]
ws.cell(r, 1, "[A_TESES] PLACAR POR TESE — caso-base (R$ mm, 100% do equity)").font = SEC; r += 1
hdrs = ["Componente", "R$ mm", "% da criação de valor"]
for j, h in enumerate(hdrs):
    c = ws.cell(r, 1 + j, h); c.font = HFONT; c.fill = HF
t0 = r; r += 1
rows_t = [
    ("Margem EBITDA normalizada 2026E", f"=Projecao!B{bs['EN']}/Projecao!B{bs['R']}", P1),
    ("EBITDA norm. 2031E a margem constante de 2026E", f"=Projecao!G{bs['R']}*B{t0+1}", F1),
    ("T1 Crescimento: (EBITDA a margem constante − EBITDA 2026E) × múltiplo", f"=(B{t0+2}-B24)*Projecao!B{bs['XM']}", F1),
    ("T2 Margem: (EBITDA 2031E − EBITDA a margem constante) × múltiplo", f"=(Projecao!G{bs['EN']}-B{t0+2})*Projecao!B{bs['XM']}", F1),
    ("T3 Capital: FCF distribuído + Δ caixa líquido (= ③)", f"=B{rb['D3']}", F1),
    ("Múltiplo (= ②, flat no caso-base)", f"=B{rb['D2']}", F1),
    ("= Criação de valor total (confere com a decomposição ①②③)", f"=B{t0+3}+B{t0+4}+B{t0+5}+B{t0+6}", F1),
    ("T4 Entrada: valor capturado comprando o bloco com 10% de desconto (100% do equity)", "=B7*0.10", F1),
]
for i, (k, f, fm) in enumerate(rows_t):
    ws.cell(r, 1, k); c = ws.cell(r, 2, f); c.number_format = fm
    if 2 <= i <= 6:
        ws.cell(r, 3, f"=B{r}/B{t0+7}").number_format = P1
    r += 1
ws.cell(r, 1, "EBITDA norm. 2031E: ponte 2026E → 2031E").font = B; r += 1
ws.cell(r, 1, "EBITDA normalizado 2026E"); ws.cell(r, 2, "=B24").number_format = F1; r += 1
ws.cell(r, 1, "(+) Crescimento da receita a margem constante"); ws.cell(r, 2, f"=B{t0+2}-B24").number_format = F1; r += 1
ws.cell(r, 1, "(+) Expansão de margem"); ws.cell(r, 2, f"=Projecao!G{bs['EN']}-B{t0+2}").number_format = F1; r += 1
ws.cell(r, 1, "= EBITDA normalizado 2031E"); ws.cell(r, 2, f"=Projecao!G{bs['EN']}").number_format = F1; r += 1
BLK["A_TESES"] = f"Aporte!A{t0}:C{r-1}"
r += 2
ws.cell(r, 1, "[A_BRIDGE] EQUITY BRIDGE E AJUSTES DE PREÇO DO APORTE (R$ mm)").font = SEC; r += 1
for j, h in enumerate(["Item", "R$ mm", "% do market cap"]):
    cc = ws.cell(r, 1 + j, h); cc.font = HFONT; cc.fill = HF
b0 = r; r += 1
br = [("Enterprise value (a mercado)", "=B12"), ("(+) Caixa + aplicações", "=B8"), ("(−) Dívida BNDES", "=-B9"),
      ("(−) Earn-outs (debt-like)", "=-B10"), ("(=) Equity (market cap)", f"=B{b0+1}+B{b0+2}+B{b0+3}+B{b0+4}"),
      ("Ajuste de preço/escrow: contingências possíveis sem provisão", "=Balanco!B" + str(int(BLK["BS_CONT2"].split("!A")[1].split(":")[0]) + 7)),
      ("Ajuste: ILP phantom liquidado em caixa (1 ano)", "=QoE!B24"),
      ("Ajuste: earn-outs (já no EV — lembrete)", "=B10"),
      ("(=) Ajustes que o sell-side não desconta", "")]
for i, (k, f) in enumerate(br):
    ws.cell(r, 1, k); ws.cell(r, 2, f).number_format = F1
    r += 1
ws.cell(b0 + 9, 2, f"=B{b0+6}+B{b0+7}+B{b0+8}").number_format = F1
for rr in range(b0 + 6, b0 + 10):
    ws.cell(rr, 3, f"=B{rr}/B7").number_format = P1
BLK["A_BRIDGE"] = f"Aporte!A{b0}:C{r-1}"
r += 2
ws.cell(r, 1, "[A_FUNDO] FLUXOS AO FUNDO — caso-base (R$ mm; participação sobre ações em circulação)").font = SEC; r += 1
for j, h in enumerate(["Linha", "t0 (2026)", "2027", "2028", "2029", "2030", "2031"]):
    cc = ws.cell(r, 1 + j, h); cc.font = HFONT; cc.fill = HF
f0 = r; r += 1
ws.cell(r, 1, "Participação do fundo nos fluxos"); ws.cell(r, 2, "=B29/B6").number_format = P1; SH = r; r += 1
ws.cell(r, 1, "Fluxo ao fundo")
ws.cell(r, 2, "=-B32").number_format = F1
for j in range(5):
    ws.cell(r, 3 + j, f"={L(3+j)}{RET['Base']['FL']}*$B${SH}").number_format = F1
FF = r; r += 1
ws.cell(r, 1, "  dos quais distribuições");
for j in range(5):
    ws.cell(r, 3 + j, f"={L(3+j)}{RET['Base']['DV']}*$B${SH}").number_format = F1
DD = r; r += 1
ws.cell(r, 1, "  dos quais venda do bloco (saída)"); ws.cell(r, 7, f"=G{RET['Base']['EQ']}*$B${SH}").number_format = F1; r += 1
ws.cell(r, 1, "Total recebido pelo fundo"); ws.cell(r, 2, f"=SUM(C{FF}:G{FF})").number_format = F1; r += 1
ws.cell(r, 1, "MOIC do fundo"); ws.cell(r, 2, f"=SUM(C{FF}:G{FF})/-B{FF}").number_format = X2; r += 1
ws.cell(r, 1, "Distribuições / total recebido"); ws.cell(r, 2, f"=SUM(C{DD}:G{DD})/SUM(C{FF}:G{FF})").number_format = P1; r += 1
BLK["A_FUNDO"] = f"Aporte!A{f0}:G{r-1}"
r += 2

# ============================ HIGIENE DE RÓTULOS ============================
# A coluna A só tem rótulos; rótulo iniciado por "=" seria gravado como fórmula (#NAME?). Troca por "(=)".
for w in wb.worksheets:
    for row in w.iter_rows(min_col=1, max_col=1):
        c = row[0]
        if isinstance(c.value, str) and c.value.startswith("="):
            c.value = "(=)" + c.value[1:]
wb.save(OUT)
json.dump({"BLK": BLK, "SCROW": SCROW, "RET": RET, "G": G, "AP_R": AP_R}, open("Modelo_BMOB3/_historico/blocos_v04.json", "w"), indent=1)
print("OK", OUT, len(BLK), "blocos")
