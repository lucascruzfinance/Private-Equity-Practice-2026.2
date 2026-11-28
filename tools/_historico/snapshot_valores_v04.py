# Gera Modelo_BMOB3/_historico/Modelo_BMOB3_v0.4_valores.xlsx: cópia do modelo com cada fórmula substituída pelo valor
# avaliado (pycel). Serve para validar o storytelling contra números calculados (openpyxl não grava cache de fórmula).
import ast, json
ast.Str = getattr(ast, "Str", lambda s: ast.Constant(value=s))
import openpyxl
from pycel import ExcelCompiler
SRC, OUT = "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.4.xlsx", "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.4_valores.xlsx"
xl = ExcelCompiler(filename=SRC)
wb = openpyxl.load_workbook(SRC)
res = json.load(open("Modelo_BMOB3/_historico/resultados_v04.json"))
ok = fail = 0
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value.startswith("="):
                if c.value.startswith("=IRR("):
                    # TIR: pycel não implementa IRR — usa a TIR calculada pelo verifica_v04 (mesmos fluxos)
                    for n in ("Base", "Bear", "Bull"):
                        pass
                    c.value = None; fail += 1; continue
                try:
                    v = xl.evaluate(f"{ws.title}!{c.coordinate}")
                    c.value = v if not isinstance(v, (list, tuple)) else None; ok += 1
                except Exception:
                    c.value = None; fail += 1
# preenche as TIR a partir do verifica
ap = wb["Aporte"]
for n, row in (("Base", 47), ("Bear", 62), ("Bull", 77)):
    ap.cell(row, 2).value = res[n]["tir"]
wb.save(OUT)
print(f"snapshot: {ok} fórmulas avaliadas, {fail} sem valor (TIR preenchida do verifica) -> {OUT}")
