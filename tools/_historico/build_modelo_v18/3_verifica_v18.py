"""Lê a v1.8 calculada e imprime o placar: erros, tabelas, checagens e TIRs (todas nominais, R$).

Uso: python tools/build_modelo_v18/3_verifica_v18.py [arquivo.xlsx]
"""
import sys
import openpyxl

f = sys.argv[1] if len(sys.argv) > 1 else "Modelo_BMOB3/Modelo_BMOB3_v1.8.xlsx"
wv = openpyxl.load_workbook(f, data_only=True)


def r(v):
    return round(v, 4) if isinstance(v, float) else v


def row(ws, rr, c0, c1):
    return [r(ws.cell(rr, c).value) for c in range(c0, c1)]


errs = [f"{ws.title}!{c.coordinate}={c.value}" for ws in wv.worksheets for line in ws.iter_rows()
        for c in line if isinstance(c.value, str) and c.value.startswith("#")]
print("errors", len(errs), errs[:8])
a, t = wv["Atribuicao_TIR"], wv["Teses_v2"]
print("seletores K, float, saída:", a["D4"].value, a["D5"].value, a["D6"].value)
for rr in (9, 10, 11, 12, 24):
    print("A", rr, str(a.cell(rr, 2).value)[:30], row(a, rr, 4, 8))
print("TIR por K (D..G) x ano de saída")
for rr in range(38, 46):
    print(" ", row(a, rr, 3, 8))
print("Matriz E (SA, +T1, +T2, fundo)")
for rr in range(123, 131):
    print(" ", str(a.cell(rr, 2).value)[:28], row(a, rr, 3, 7))
print("checks Atribuicao", [a.cell(rr, 3).value for rr in range(142, 148)])
print("Teses resumo")
for rr in range(26, 35):
    print(" ", str(t.cell(rr, 2).value)[:28], row(t, rr, 3, 8))
print("Matriz final")
for rr in range(153, 161):
    print(" ", str(t.cell(rr, 2).value)[:28], row(t, rr, 3, 8))
print("T3 escada", [r(t.cell(rr, 3).value) for rr in range(144, 149)])
print("Com teses por ano de saída (ano, TIR, MOIC, TIR T1+T2, -, incremental)")
for rr in range(200, 208):
    print(" ", row(a, rr, 3, 9))
ch = wv["Checks"]
print("Checks", [(ch.cell(rr, 4).value, ch.cell(rr, 5).value) for rr in range(7, 17)])
bu = wv["Build-Up"]
print("anos", row(bu, 6, 7, 19))
print("TPV", row(bu, 10, 7, 19))
print("take rate", row(bu, 12, 7, 19))
print("EBITDA norm", row(bu, 42, 7, 19))
rt = wv["Returns"]
print("Returns MOIC/TIR", r(rt["F15"].value), r(rt["F16"].value), "datas", rt["E17"].value, rt["P17"].value)
print("ponte", row(rt, 34, 4, 5), [r(rt.cell(x, 4).value) for x in range(34, 42)], rt["E41"].value)
print("grade MOIC prêmio 0", row(rt, 47, 3, 10))
print("grade TIR prêmio 0", row(rt, 58, 3, 10))
print("grade TIR caso", [row(rt, x, 3, 9) for x in (68, 69, 70)])
s = wv["Scenarios"]
print("Scenarios MOIC", row(s, 112, 5, 9), "TIR", row(s, 113, 5, 9))
print("Teses sens spread", [row(t, rr, 3, 6) for rr in range(164, 169)])
