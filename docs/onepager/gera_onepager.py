"""Gera a tese em uma imagem para o LinkedIn (onepager.html e o PNG).

Rodar da raiz:  python docs/onepager/gera_onepager.py
Saídas: docs/onepager/onepager.html e Bemobi_BMOB3_Thesis_OnePager.png (raiz).
Canvas de 800 x 1000 (4:5) exportado a 2,7x = 2160 x 2700 px, o dobro do retrato 1080 x 1350 do LinkedIn.
Feita para ser lida no feed sem zoom: poucos números, letra grande.
Números: deck final (Apresentacao_BEMOBI_PEP_2026_vFinal.pdf, págs. 3, 7, 15, 17 e 18) e Modelo_BMOB3.xlsx v5
(Atribuição TIR!F9:I9, Teses!I34:I35, Returns!C25:I27, Deal, Build-Up).
Paleta e fonte do deck: Arial; azul #0400FF, ciano #00A1E2, cinza #93959B; degradê da capa no cabeçalho.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

BLUE, CYAN, GRAY, DGRAY, LBLUE, LGRAY = "#0400FF", "#00A1E2", "#93959B", "#585958", "#99CCFF", "#D8D9D8"


def bridge_svg(w=704, h=212):
    """Escada da TIR nominal: standalone 17,3% -> 24,4% (Atribuição TIR!F9:I9; Teses!I34)."""
    steps = [("Standalone", "", 17.3, "base"), ("Wallet", "share", 1.4, "inc"), ("Recurring", "payments", 1.1, "inc"),
             ("Cross-", "selling", 2.7, "inc"), ("Consolidation", "platform", 1.9, "inc"), ("Fund", "case", 24.4, "total")]
    top, bot = 30, h - 44
    sc = lambda v: bot - (bot - top) * v / 25.5
    slot = w / len(steps); bw = slot * 0.6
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
            y0, y1, col, txt, tc = cum, cum + v, LBLUE, f"+{v:.1f}", "#000"
            cum += v
        out.append(f'<rect x="{x:.1f}" y="{sc(y1):.1f}" width="{bw:.1f}" height="{sc(y0)-sc(y1):.1f}" fill="{col}"/>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{sc(y1)-9:.1f}" text-anchor="middle" font-size="21" font-weight="700" fill="{tc}">{txt}</text>')
        if i < len(steps) - 1:
            out.append(f'<line x1="{x+bw:.1f}" y1="{sc(cum):.1f}" x2="{slot*(i+1)+(slot-bw)/2:.1f}" y2="{sc(cum):.1f}" '
                       f'stroke="{GRAY}" stroke-width="1.5" stroke-dasharray="4,4"/>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{bot+21}" text-anchor="middle" font-size="15.5" fill="#000">{l1}</text>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{bot+39}" text-anchor="middle" font-size="15.5" fill="#000">{l2}</text>')
    out.append("</svg>")
    return "".join(out)


def build():
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=800">
<title>Bemobi (BMOB3) · Private Equity Thesis</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:800px;height:1000px;font-family:Arial,Helvetica,sans-serif;color:#000;background:#fff;overflow:hidden;position:relative}}
.hdr{{position:relative;height:300px;padding:34px 48px 0;color:#fff;overflow:hidden;
  background:linear-gradient(120deg,#0b0636 0%,#170a6e 40%,#2a12b8 72%,#4a2cf2 100%)}}
.s1{{position:absolute;right:-90px;top:-60px;width:360px;height:420px;background:rgba(120,100,255,.25);transform:skewX(-22deg)}}
.s2{{position:absolute;right:70px;top:38px;width:62px;height:34px;background:#4a1af5;transform:skewX(-14deg)}}
.s3{{position:absolute;right:46px;top:80px;width:62px;height:34px;background:rgba(170,150,255,.75);transform:skewX(-14deg)}}
.top{{display:flex;align-items:center;gap:14px;position:relative}}
.top img{{height:24px}}
.kick{{font-size:13px;letter-spacing:1.6px;text-transform:uppercase;opacity:.85;border-left:1px solid rgba(255,255,255,.5);padding-left:14px}}
h1{{position:relative;font-size:54px;line-height:1.05;font-weight:700;margin-top:26px;letter-spacing:-.5px}}
.h1b{{position:relative;font-size:31px;font-weight:700;color:#9fb0ff;margin-top:6px}}
.sub{{position:relative;font-size:18px;line-height:1.38;margin-top:14px;opacity:.93;max-width:650px}}
.kpis{{display:flex;gap:12px;padding:0 48px;margin-top:-30px;position:relative}}
.k{{flex:1;background:#fff;border:2.5px solid {BLUE};text-align:center;padding:13px 4px 12px}}
.k.on{{background:{BLUE};color:#fff}}
.kv{{font-size:31px;font-weight:700;color:{BLUE};line-height:1}}
.on .kv{{color:#fff}}
.kl{{font-size:14px;margin-top:7px;color:#404040}}
.on .kl{{color:#fff}}
.sec{{padding:0 48px;margin-top:22px}}
h2{{font-size:23px;color:{CYAN};font-weight:700}}
.cap{{font-size:15px;font-weight:700;margin-top:4px}}
.cols{{display:flex;gap:30px;padding:0 48px;margin-top:14px}}
.c{{flex:1}}
.fact{{display:flex;align-items:baseline;gap:12px;border-top:1.5px solid {LGRAY};padding:8px 0 7px}}
.fv{{flex:0 0 104px;font-size:27px;font-weight:700;color:{BLUE};white-space:nowrap}}
.ft{{font-size:15.5px;line-height:1.3;color:#262626}}
table{{width:100%;border-collapse:collapse;margin-top:2px}}
th{{font-size:14px;color:#404040;text-align:right;padding:9px 6px 7px;border-bottom:2px solid #000}}
th:first-child,td:first-child{{text-align:left}}
td{{font-size:19px;text-align:right;padding:9px 6px;border-bottom:1.5px solid {LGRAY}}}
td.i{{color:{BLUE};font-weight:700}}
tr.b td{{background:#E6E6FF;font-weight:700}}
.nt{{font-size:13px;color:#595959;margin-top:9px;line-height:1.35}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:86px;background:#0b0636;color:#fff;padding:17px 48px 0;
  display:flex;justify-content:space-between;align-items:flex-start}}
.fa{{font-size:15px;line-height:1.5}}
.fa b{{font-size:15.5px}}
.fb{{text-align:right;font-size:14px;line-height:1.5;opacity:.9}}
.fb b{{color:#9fb0ff}}
</style></head><body>
<div class="hdr"><div class="s1"></div><div class="s2"></div><div class="s3"></div>
 <div class="top"><img src="assets/bemobi_logo_white.png" alt="Bemobi"><div class="kick">BMOB3 · Private Equity Practice 2026.2</div></div>
 <h1>24.4% IRR, 3.0x MOIC</h1><div class="h1b">No debt. No multiple expansion.</div>
 <div class="sub">We buy Otello's 38% block in Bemobi at market, all equity, and put its capital to work on growth inside the billers it already serves.</div>
</div>

<div class="kpis">
 <div class="k"><div class="kv">R$789mm</div><div class="kl">fund cheque</div></div>
 <div class="k"><div class="kv">6.7x</div><div class="kl">entry EV/EBITDA</div></div>
 <div class="k on"><div class="kv">3.0x</div><div class="kl">MOIC</div></div>
 <div class="k on"><div class="kv">24.4%</div><div class="kl">nominal IRR</div></div>
</div>

<div class="sec">
 <h2>Four Theses Add 7.1pp of IRR</h2>
 <div class="cap">IRR bridge, standalone to fund case, %</div>
 <div style="margin-top:6px">{bridge_svg()}</div>
</div>

<div class="cols">
 <div class="c">
  <h2>Why Bemobi</h2>
  <div style="margin-top:6px"></div>
  <div class="fact"><div class="fv">12 of 15</div><div class="ft">largest recurring-service companies in Brazil are clients</div></div>
  <div class="fact"><div class="fv">3.8%</div><div class="ft">of those clients' bills run on Bemobi today</div></div>
  <div class="fact"><div class="fv">2.3x</div><div class="ft">revenue by 2032E, margin from 29% to 42%</div></div>
 </div>
 <div class="c">
  <h2>Returns by Scenario</h2>
  <table>
   <tr><th>Case</th><th>MOIC</th><th>IRR</th></tr>
   <tr><td>Bear</td><td>2.7x</td><td class="i">22.0%</td></tr>
   <tr class="b"><td>Base</td><td>3.0x</td><td class="i">24.4%</td></tr>
   <tr><td>Bull</td><td>4.0x</td><td class="i">31.8%</td></tr>
  </table>
  <div class="nt">Exit in 2032E. Base exits at the 6.67x entry multiple.</div>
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
