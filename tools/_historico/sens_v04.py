# Gera a aba 'Sensibilidade' do Modelo_BMOB3_v0.4 a partir dos resultados verificados (resultados_v04.json).
# Lógica idêntica à aba Aporte: equity de saída = EBITDA norm 2031E × múltiplo + caixa líquido 286,8; fluxos intermediários = FCF distribuível.
import json, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment
P = "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.4.xlsx"
res = json.load(open("Modelo_BMOB3/_historico/resultados_v04.json")); B = json.load(open("Modelo_BMOB3/_historico/blocos_v04.json"))
MK = res["mktcap"]; NC = 286.8
def irr(fl):
    lo, hi = -0.9, 2.0
    f = lambda r: sum(v/(1+r)**t for t, v in enumerate(fl))
    for _ in range(200):
        m = (lo+hi)/2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return m
def run(sc, prem=0.0, mult=None):
    s = res[sc]; dv = s["DV"][1:]; en = s["EN"][5]; m = s["xm"] if mult is None else mult
    eq = en*m + NC; fl = [-MK*(1+prem)] + dv[:4] + [dv[4] + eq]
    return sum(fl[1:])/-fl[0], irr(fl)
wb = openpyxl.load_workbook(P)
if "Sensibilidade" in wb.sheetnames: del wb["Sensibilidade"]
ws = wb.create_sheet("Sensibilidade")
T = Font(bold=True, size=12, color="1F3864"); S = Font(bold=True, color="C00000"); HF = PatternFill("solid", fgColor="1F3864"); H = Font(bold=True, color="FFFFFF")
N = Font(italic=True, size=9, color="595959")
ws["A1"] = "Sensibilidades do retorno (aporte de equity, sem dívida) — [modelo]"; ws["A1"].font = T
ws["A2"] = "Valores calculados por tools/_historico/sens_v04.py com a MESMA lógica da aba Aporte, a partir das fórmulas avaliadas (tools/_historico/verifica_v04.py)."; ws["A2"].font = N
ws.column_dimensions["A"].width = 34
def grid(r, key, title, rowlab, rows, collab, cols, fn, fmt):
    ws.cell(r, 1, f"[{key}] {title}").font = S
    ws.cell(r+1, 1, f"{rowlab} x {collab}").font = H; ws.cell(r+1, 1).fill = HF
    for j, c in enumerate(cols):
        x = ws.cell(r+1, 2+j, c[0]); x.font = H; x.fill = HF; x.alignment = Alignment(horizontal="center")
    for i, rr in enumerate(rows):
        ws.cell(r+2+i, 1, rr[0]).font = Font(bold=True)
        for j, c in enumerate(cols):
            v = fn(rr[1], c[1]); x = ws.cell(r+2+i, 2+j, v); x.number_format = fmt
    B["BLK"][key] = f"Sensibilidade!A{r+1}:{openpyxl.utils.get_column_letter(1+len(cols))}{r+1+len(rows)}"
    return r + len(rows) + 4
em = res["mult_26E"]
mults = [("5,0x", 5.0), ("5,5x", 5.5), ("6,0x", 6.0), (f"{em:.1f}x (entrada)".replace(".", ","), em), ("7,5x", 7.5), ("8,5x", 8.5)]
prems = [("−15%", -.15), ("−10%", -.10), ("0% (mercado)", 0.0), ("+10%", .10), ("+20% (OPA)", .20)]
r = 4
r = grid(r, "S_TIR_PREMxMULT", "TIR — caso-base: prêmio/(desconto) de entrada × múltiplo de saída [%]", "Entrada", prems, "Saída", mults,
         lambda p, m: run("Base", p, m)[1], "0.0%")
r = grid(r, "S_MOIC_PREMxMULT", "MOIC — caso-base: prêmio/(desconto) de entrada × múltiplo de saída [x]", "Entrada", prems, "Saída", mults,
         lambda p, m: run("Base", p, m)[0], '0.00"x"')
scs = [("Bear", "Bear"), ("Base", "Base"), ("Bull", "Bull")]
r = grid(r, "S_TIR_SCxMULT", "TIR — cenário operacional × múltiplo de saída (entrada a mercado) [%]", "Cenário", scs, "Saída", mults,
         lambda s, m: run(s, 0.0, m)[1], "0.0%")
r = grid(r, "S_MOIC_SCxMULT", "MOIC — cenário operacional × múltiplo de saída (entrada a mercado) [x]", "Cenário", scs, "Saída", mults,
         lambda s, m: run(s, 0.0, m)[0], '0.00"x"')
# variantes de entrada (tabela resumo)
ws.cell(r, 1, "[S_ENTRADA] Rotas de entrada — caso-base, múltiplo de saída = entrada").font = S
hd = ["Rota", "Preço/ação (R$)", "Cheque do fundo (R$ mm)", "MOIC", "TIR"]
for j, h in enumerate(hd):
    x = ws.cell(r+1, 1+j, h); x.font = H; x.fill = HF
rot = [("Bloco com desconto de holding (−10%)", -.10), ("Bloco a mercado", 0.0), ("OPA por 100% com prêmio de 20%", .20)]
for i, (n, p) in enumerate(rot):
    mo, ti = run("Base", p)
    sh = 83427657 if "OPA" in n else 32719588
    vals = [n, 23.76*(1+p), sh*23.76*(1+p)/1e6, mo, ti]
    fm = [None, "0.00", "#,##0.0", '0.00"x"', "0.0%"]
    for j, v in enumerate(vals):
        x = ws.cell(r+2+i, 1+j, v)
        if fm[j]: x.number_format = fm[j]
B["BLK"]["S_ENTRADA"] = f"Sensibilidade!A{r+1}:E{r+4}"
ws.cell(r+5, 1, "Na OPA por 100%, o cheque é o market cap × 1,20 (≈ R$2,38 bi); o retorno % independe do tamanho da participação quando não há dívida.").font = N
# ---- S_ANO: TIR por ano de saída × múltiplo (caso-base, entrada a mercado) ----
EO_REM = {3: 89.0, 4: 89.0, 5: 0.0}   # earn-outs ainda devidos na saída (opção Paytime 2031)
def run_year(sc, k, m):
    s_ = res[sc]; dv = s_["DV"][1:]; en = s_["EN"][k]
    eq = en*m + NC - EO_REM[k]
    fl = [-MK] + dv[:k-1] + [dv[k-1] + eq]
    return sum(fl[1:])/-fl[0], irr(fl)
r0 = r + 7
ws.cell(r0, 1, "[S_ANO] TIR — caso-base: ano de saída × múltiplo de saída (entrada a mercado) [%]").font = S
ws.cell(r0+1, 1, "Saída x Múltiplo").font = H; ws.cell(r0+1, 1).fill = HF
mm_ = [("5,5x", 5.5), (f"{em:.1f}x".replace(".", ","), em), ("7,5x", 7.5), ("8,5x", 8.5)]
for j, (lab, _) in enumerate(mm_):
    x = ws.cell(r0+1, 2+j, lab); x.font = H; x.fill = HF
for i, (lab, k) in enumerate([("2029 (3 anos)", 3), ("2030 (4 anos)", 4), ("2031 (5 anos)", 5)]):
    ws.cell(r0+2+i, 1, lab).font = Font(bold=True)
    for j, (_, m) in enumerate(mm_):
        mo, ti = run_year("Base", k, m)
        x = ws.cell(r0+2+i, 2+j, ti); x.number_format = "0.0%"
        y = ws.cell(r0+2+i, 7+j, mo); y.number_format = '0.00"x"'
for j, (lab, _) in enumerate(mm_):
    x = ws.cell(r0+1, 7+j, "MOIC " + lab); x.font = H; x.fill = HF
B["BLK"]["S_ANO"] = f"Sensibilidade!A{r0+1}:J{r0+4}"
ws.cell(r0+5, 1, "Saída antes de 2031 desconta as opções da Paytime ainda devidas (R$ 89 mm).").font = N
# ---- S_FF: football field do equity de entrada ----
r1 = r0 + 8
ws.cell(r1, 1, "[S_FF] Football field — valor do equity da Bemobi (100%) [R$ mm]").font = S
for j, h in enumerate(["Método", "Mínimo", "Máximo", "Ponto"]):
    x = ws.cell(r1+1, 1+j, h); x.font = H; x.fill = HF
SHS = 83.427657
def pv(fl, k):
    return sum(v/(1+k)**t for t, v in enumerate([0]+fl[1:]))
fb = res["Base"]["fl"]; fbe = res["Bear"]["fl"]; fbu = res["Bull"]["fl"]
LIQ = 113.98
rows_ff = [
    ("Preço de mercado (R$ 23,76)", MK, MK, MK),
    ("Preço-alvo do sell-side (R$ 16–30)", 16*SHS, 30*SHS, 22.4*SHS),
    ("Comps BR: EV/EBITDA aj. 26E de 4,8x (Locaweb) a 6,7x (Intelbras)", 4.8*res["EBITDA_aj_26E"]+LIQ, 6.7*res["EBITDA_aj_26E"]+LIQ, 5.7*res["EBITDA_aj_26E"]+LIQ),
    ("[MODELO] DCF ao equity, caso-base, Ke 20% → 16%", pv(fb, .20), pv(fb, .16), pv(fb, .18)),
    ("[MODELO] DCF ao equity a 16%, bear → bull", pv(fbe, .16), pv(fbu, .16), pv(fb, .16)),
]
for i, row in enumerate(rows_ff):
    ws.cell(r1+2+i, 1, row[0])
    for j in range(3):
        x = ws.cell(r1+2+i, 2+j, row[1+j]); x.number_format = "#,##0.0"
B["BLK"]["S_FF"] = f"Sensibilidade!A{r1+1}:D{r1+1+len(rows_ff)}"
ws.cell(r1+2+len(rows_ff), 1, "Comps BR somam o caixa líquido ajustado (R$ 114,0 mm). A média de Payments (13,5x) daria R$ 4,3 bi — referência, não usada.").font = N
for lab, k in [("2029", 3), ("2030", 4), ("2031", 5)]:
    print("S_ANO", lab, [round(run_year("Base", k, m)[1], 3) for _, m in mm_])
for row in rows_ff: print("S_FF", row[0], [round(x, 1) for x in row[1:]])

# aba INDEX: bloco -> intervalo (a linha "Excel:" do storytelling cita estes intervalos)
if "INDEX" in wb.sheetnames: del wb["INDEX"]
ix = wb.create_sheet("INDEX", 1)
ix["A1"] = "INDEX — blocos do modelo (chave -> intervalo). O storytelling cita estes intervalos na linha 'Excel:'."; ix["A1"].font = T
for j, h in enumerate(["Chave", "Intervalo (cabeçalho + dados)"]):
    x = ix.cell(3, 1+j, h); x.font = H; x.fill = HF
for i, (k, v) in enumerate(B["BLK"].items()):
    ix.cell(4+i, 1, k); ix.cell(4+i, 2, v)
ix.column_dimensions["A"].width = 22; ix.column_dimensions["B"].width = 40
wb.save(P); json.dump(B, open("Modelo_BMOB3/_historico/blocos_v04.json", "w"), indent=1)
for k in ["S_TIR_PREMxMULT", "S_TIR_SCxMULT", "S_ENTRADA"]:
    print(k, B["BLK"][k])
for n, p in rot: print(n, [round(x, 3) for x in run("Base", p)])
print("Base mult 5,5 / 8,5:", [round(x,3) for x in run("Base",0,5.5)], [round(x,3) for x in run("Base",0,8.5)])
