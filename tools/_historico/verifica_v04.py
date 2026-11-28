# Verifica as fórmulas do Modelo_BMOB3_v0.4.xlsx com pycel (shim p/ Python 3.14).
import ast, json, sys
if not hasattr(ast, "Str"):
    ast.Str = lambda s: ast.Constant(value=s)
from pycel import ExcelCompiler
path = sys.argv[1] if len(sys.argv) > 1 else "Modelo_BMOB3/_historico/Modelo_BMOB3_v0.4.xlsx"
d = json.load(open("Modelo_BMOB3/_historico/blocos_v04.json"))
xl = ExcelCompiler(filename=path)
ev = lambda a: xl.evaluate(a)
def irr(fl):
    lo, hi = -0.9, 2.0
    npv = lambda r: sum(v/(1+r)**t for t, v in enumerate(fl))
    for _ in range(200):
        m = (lo+hi)/2
        if npv(m) > 0: lo = m
        else: hi = m
    return m
out = {}
for k, a in [("mktcap","Aporte!B7"),("caixa_liq_aj","Aporte!B11"),("EV","Aporte!B12"),("LTM_norm","Aporte!B14"),
             ("EBITDA_norm_26E","Aporte!B24"),("EBITDA_aj_26E","Aporte!B25"),("mult_26E","Aporte!B15"),
             ("mult_LTM","Aporte!B16"),("mult_2025","Aporte!B17"),("mult_aj26E","Aporte!B18"),("PL_2025","Aporte!B19"),
             ("cheque","Aporte!B32"),("LTM_rev","H_Trim!B"+d["BLK"]["HT_LTM"].split("!A")[1].split(":")[0]) ]:
    out[k] = ev(a); print(f"{k:16s} {out[k]}")
for n, s in d["SCROW"].items():
    print("\n==", n)
    res = {}
    for k in ["R","EA","EN","FCF","DV","TP","FL","pag","PT","saas","mic","ass","mea"]:
        vals = []
        for c in "BCDEFG":
            v = ev(f"Projecao!{c}{s[k]}")
            vals.append(None if v is None or v == "" else round(v, 3))
        res[k] = vals; print(f"{k:5s}", vals)
    R = d["RET"][n]
    fl = [round(ev(f"Aporte!{c}{R['FL']}"), 1) for c in "BCDEFG"]
    mo = ev(f"Aporte!B{R['MO']}")
    ir = irr(fl)
    d1, d2, d3, tot, chk = [ev(f"Aporte!{c}{R[k]}") for c, k in [("B","D1"),("B","D2"),("B","D3"),("B","TOT"),("C","TOT")]]
    print("fluxo", fl, "| MOIC", round(mo, 3), "| TIR", ir)
    print("decomp", round(d1,1), round(d2,1), round(d3,1), "tot", round(tot,1), "check", round(chk,1))
    res.update(fl=fl, moic=mo, tir=ir, d1=d1, d2=d2, d3=d3, xm=ev(f"Projecao!B{s['XM']}"))
    out[n] = res
json.dump(out, open("Modelo_BMOB3/_historico/resultados_v04.json", "w"), indent=1, default=float)
