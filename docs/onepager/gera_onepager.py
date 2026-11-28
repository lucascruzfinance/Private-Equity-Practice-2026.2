"""Gera a tese em uma imagem para o LinkedIn (onepager.html e o PNG).

Rodar da raiz:  python docs/onepager/gera_onepager.py
Saídas: docs/onepager/onepager.html e Bemobi_BMOB3_Thesis_OnePager.png (raiz).
Canvas de 800 x 1000 (4:5) exportado a 2,7x = 2160 x 2700 px, o dobro do retrato 1080 x 1350 do LinkedIn.
Feita para ser lida no feed sem zoom: letra mínima de 13 px no canvas de 800.
Números: deck final (Apresentacao_BEMOBI_PEP_2026_vFinal.pdf, págs. 3, 4, 7, 12, 15, 17 e 18) e Modelo_BMOB3.xlsx v5
(Atribuição TIR!F9:I9, Teses!I34:I35, Returns!C25:I27, Deal, Build-Up).
Paleta e fonte do deck: Arial; azul #0400FF, ciano #00A1E2, cinza #93959B; degradê da capa no cabeçalho.
O símbolo do PEP é desenhado em CSS (quadrado preto, "PEP" em serifa branca) para ficar nítido em qualquer escala.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

BLUE, CYAN, GRAY, DGRAY, LBLUE, LGRAY = "#0400FF", "#00A1E2", "#93959B", "#585958", "#99CCFF", "#D8D9D8"


def bridge_svg(w=712, h=184):
    """Escada da TIR nominal: standalone 17,3% -> 24,4% (Atribuição TIR!F9:I9; Teses!I34)."""
    steps = [("Standalone", "2.4x MOIC", 17.3, "base"), ("Tier-1", "wallet share", 1.4, "inc"),
             ("Recurring", "payments", 1.1, "inc"), ("Cross-selling", "on the base", 2.7, "inc"),
             ("Consolidation", "platform", 1.9, "inc"), ("Fund case", "3.0x MOIC", 24.4, "total")]
    top, bot = 28, h - 40
    sc = lambda v: bot - (bot - top) * v / 25.5
    slot = w / len(steps); bw = slot * 0.56
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<line x1="0" y1="{bot}" x2="{w}" y2="{bot}" stroke="{LGRAY}" stroke-width="1.5"/>']
    cum = 0.0
    for i, (l1, l2, v, kind) in enumerate(steps):
        x = slot * i + (slot - bw) / 2
        if kind == "base":
            y0, y1, col, txt, tc = 0, v, DGRAY, f"{v:.1f}%", "#000"
            cum = v
        elif kind == "total":
            y0, y1, col, txt, tc = 0, v, BLUE, f"{v:.1f}%", BLUE
        else:
            y0, y1, col, txt, tc = cum, cum + v, LBLUE, f"+{v:.1f}pp", "#000"
            cum += v
        out.append(f'<rect x="{x:.1f}" y="{sc(y1):.1f}" width="{bw:.1f}" height="{sc(y0)-sc(y1):.1f}" fill="{col}"/>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{sc(y1)-8:.1f}" text-anchor="middle" font-size="19" font-weight="700" fill="{tc}">{txt}</text>')
        if i < len(steps) - 1:
            out.append(f'<line x1="{x+bw:.1f}" y1="{sc(cum):.1f}" x2="{slot*(i+1)+(slot-bw)/2:.1f}" y2="{sc(cum):.1f}" '
                       f'stroke="{GRAY}" stroke-width="1.5" stroke-dasharray="4,4"/>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{bot+19}" text-anchor="middle" font-size="14.5" font-weight="700" fill="#000">{l1}</text>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{bot+36}" text-anchor="middle" font-size="13.5" fill="#404040">{l2}</text>')
    out.append("</svg>")
    return "".join(out)


def build():
    kpis = [("R$789mm", "fund cheque", "100% equity, no debt", False),
            ("6.7x", "EV/EBITDA at entry", "normalized 2026E", False),
            ("3.0x", "MOIC", "exit in 2032E", True),
            ("24.4%", "IRR", "nominal, in BRL", True)]
    kpi_html = "".join(f'<div class="k{" on" if on else ""}"><div class="kv">{v}</div><div class="kl">{l}</div>'
                       f'<div class="ks">{s}</div></div>' for v, l, s, on in kpis)
    plan = [("Net revenue", "R$729mm", "R$1.7bn"), ("Norm. EBITDA", "R$213mm", "R$725mm"),
            ("Margin", "29%", "42%"), ("TPV", "R$10.9bn", "R$44.5bn")]
    plan_html = "".join(f'<div class="p"><div class="pl">{l}</div><div class="pv"><span class="a">{a}</span>'
                        f'<span class="ar">→ 2032E</span><span class="b">{b}</span></div></div>' for l, a, b in plan)

    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=800">
<title>Bemobi (BMOB3) · Private Equity Thesis</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:800px;height:1000px;font-family:Arial,Helvetica,sans-serif;color:#000;background:#fff;overflow:hidden;position:relative}}
.hdr{{position:relative;height:274px;padding:28px 44px 0;color:#fff;overflow:hidden;
  background:linear-gradient(120deg,#0b0636 0%,#170a6e 40%,#2a12b8 72%,#4a2cf2 100%)}}
.s1{{position:absolute;right:-110px;top:-60px;width:330px;height:420px;background:rgba(120,100,255,.22);transform:skewX(-22deg)}}
.top{{display:flex;align-items:center;justify-content:space-between;position:relative}}
.tl{{display:flex;align-items:center;gap:13px}}
.tl img{{height:22px}}
.kick{{font-size:12.5px;letter-spacing:1.5px;text-transform:uppercase;opacity:.88;border-left:1px solid rgba(255,255,255,.5);padding-left:13px}}
.pep{{background:#000;color:#fff;font-family:"Times New Roman",Times,serif;font-size:25px;line-height:1;padding:7px 9px 6px;letter-spacing:.5px;
  outline:1px solid rgba(255,255,255,.35)}}
h1{{position:relative;font-size:50px;line-height:1.04;font-weight:700;margin-top:24px;letter-spacing:-.5px}}
.h1b{{position:relative;font-size:27px;font-weight:700;color:#9fb0ff;margin-top:6px}}
.sub{{position:relative;font-size:16.5px;line-height:1.38;margin-top:12px;opacity:.94;max-width:690px}}
.kpis{{display:flex;gap:10px;padding:0 44px;margin-top:-24px;position:relative}}
.k{{flex:1;background:#fff;border:2.5px solid {BLUE};text-align:center;padding:10px 4px 9px}}
.k.on{{background:{BLUE};color:#fff}}
.kv{{font-size:29px;font-weight:700;color:{BLUE};line-height:1}}
.on .kv{{color:#fff}}
.kl{{font-size:14px;font-weight:700;margin-top:5px}}
.ks{{font-size:13px;color:#404040;margin-top:2px}}
.on .kl,.on .ks{{color:#fff}}
.sec{{padding:0 44px;margin-top:18px}}
.hd{{display:flex;align-items:baseline;justify-content:space-between}}
h2{{font-size:21px;color:{CYAN};font-weight:700}}
.cap{{font-size:13.5px;font-weight:700;color:#404040}}
.plan{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:9px}}
.p{{min-width:0;background:#F1F2F1;padding:9px 10px 9px}}
.pl{{font-size:13.5px;color:#404040;font-weight:700}}
.pv{{margin-top:3px;white-space:nowrap}}
.pv .a{{font-size:14.5px;color:#585958}}
.pv .ar{{font-size:14.5px;color:{GRAY};margin:0 4px}}
.pv .b{{display:block;font-size:21px;font-weight:700;color:{BLUE};margin-top:1px}}
.cols{{display:flex;gap:28px;padding:0 44px;margin-top:14px}}
.c{{flex:1;min-width:0}}
.fact{{display:flex;align-items:center;gap:10px;border-top:1.5px solid {LGRAY};padding:7px 0}}
.fv{{flex:0 0 92px;font-size:23px;font-weight:700;color:{BLUE};white-space:nowrap}}
.ft{{font-size:14px;line-height:1.28;color:#262626}}
table{{width:100%;border-collapse:collapse;margin-top:6px}}
th{{font-size:13px;color:#404040;text-align:right;padding:6px 5px 5px;border-bottom:2px solid #000}}
th:first-child,td:first-child{{text-align:left}}
td{{font-size:17px;text-align:right;padding:7px 5px;border-bottom:1.5px solid {LGRAY}}}
td.i{{color:{BLUE};font-weight:700}}
tr.b td{{background:#E6E6FF;font-weight:700}}
.nt{{font-size:13px;color:#595959;margin-top:7px;line-height:1.35}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:78px;background:#0b0636;color:#fff;padding:15px 44px 0;
  display:flex;justify-content:space-between;align-items:flex-start}}
.fa{{font-size:14px;line-height:1.5}}
.fa b{{font-size:14.5px}}
.fb{{text-align:right;font-size:13.5px;line-height:1.5;opacity:.92}}
.fb b{{color:#9fb0ff}}
</style></head><body>
<div class="hdr"><div class="s1"></div>
 <div class="top">
  <div class="tl"><img src="assets/bemobi_logo_white.png" alt="Bemobi"><div class="kick">BMOB3 · Investment Thesis</div></div>
  <div class="pep">PEP</div>
 </div>
 <h1>24.4% IRR, 3.0x MOIC</h1>
 <div class="h1b">No debt. No multiple expansion.</div>
 <div class="sub">A secondary purchase of Otello's 38.2% block at market, R$23.76 per share, with the fund's capital put to work on growth inside the large billers Bemobi already serves.</div>
</div>

<div class="kpis">{kpi_html}</div>

<div class="sec">
 <div class="hd"><h2>Four Theses Add 7.1pp of IRR</h2><div class="cap">Nominal IRR bridge, %</div></div>
 <div style="margin-top:4px">{bridge_svg()}</div>
</div>

<div class="sec" style="margin-top:12px">
 <div class="hd"><h2>The Plan, 2025 to 2032E</h2><div class="cap">Fund case, team estimates</div></div>
 <div class="plan">{plan_html}</div>
</div>

<div class="cols">
 <div class="c">
  <h2>Why Bemobi</h2>
  <div style="margin-top:6px"></div>
  <div class="fact"><div class="fv">12 of 15</div><div class="ft">largest recurring-service companies in Brazil are clients</div></div>
  <div class="fact"><div class="fv">3.8%</div><div class="ft">of their bills run on Bemobi today; the fund case needs ~11%</div></div>
  <div class="fact"><div class="fv">R$19</div><div class="ft">of SG&amp;A per R$100 of new revenue, vs. R$39 today</div></div>
 </div>
 <div class="c">
  <h2>Returns by Scenario</h2>
  <table>
   <tr><th>Case</th><th>Exit multiple</th><th>MOIC</th><th>IRR</th></tr>
   <tr><td>Bear</td><td>6.33x</td><td>2.7x</td><td class="i">22.0%</td></tr>
   <tr class="b"><td>Base</td><td>6.67x</td><td>3.0x</td><td class="i">24.4%</td></tr>
   <tr><td>Bull</td><td>7.33x</td><td>4.0x</td><td class="i">31.8%</td></tr>
  </table>
  <div class="nt">Exit Dec 2032, base at the entry multiple.</div>
 </div>
</div>

<div class="foot">
 <div class="fa"><b>João Mendes · Camila Pires · Lucas Cruz · Julia Soares</b><br>Mentored by Fernando Varella and Fernando Maia</div>
 <div class="fb">Full thesis, model and code on GitHub<br><b>github.com/lucascruzfinance</b></div>
</div>
</body></html>"""
    (HERE / "onepager.html").write_text(html, encoding="utf-8")


def render():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:  # sem o Chromium do Playwright: usa o Chrome ou o Edge instalados
            try:
                b = p.chromium.launch(channel="chrome")
            except Exception:
                b = p.chromium.launch(channel="msedge")
        pg = b.new_page(viewport={"width": 800, "height": 1000}, device_scale_factor=2.7)
        pg.goto((HERE / "onepager.html").as_uri())
        pg.wait_for_timeout(400)
        print("layout:", pg.evaluate("""() => ({foot: document.querySelector('.foot').getBoundingClientRect().top,
            cols: document.querySelector('.cols').getBoundingClientRect().bottom})"""))
        pg.screenshot(path=str(ROOT / "Bemobi_BMOB3_Thesis_OnePager.png"))
        b.close()


if __name__ == "__main__":
    build()
    render()
    print("ok")
