"""Gera a tese em uma página (onepager.html) e o PNG para o LinkedIn.

Rodar da raiz:  python docs/onepager/gera_onepager.py
Saídas: docs/onepager/onepager.html e Bemobi_BMOB3_Thesis_OnePager.png (raiz), 2160 x 2700 px (4:5, o dobro do retrato
1080 x 1350 recomendado pelo LinkedIn).
Todos os números vêm do deck final (Apresentacao_BEMOBI_PEP_2026_vFinal.pdf) e do Modelo_BMOB3.xlsx (v5):
págs. 3, 4, 5, 12, 15, 17 e 18 do deck; abas Build-Up, Teses, Atribuição TIR, Returns e Deal do modelo.
Paleta e fonte copiadas do deck (Arial; azul #0400FF, ciano #00A1E2, cinza #93959B, roxo #6F2F9F).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

BLUE, CYAN, GRAY, PURPLE = "#0400FF", "#00A1E2", "#93959B", "#6F2F9F"
LBLUE, LLBLUE, DGRAY, LGRAY = "#99CCFF", "#C8D2FF", "#585958", "#D8D9D8"


def fmt(v, d=0):
    s = f"{abs(v):,.{d}f}"
    return f"({s})" if v < 0 else s


# ---------------------------------------------------------------- IRR bridge (Atribuição TIR!F9:I9, Teses!I34)
def bridge_svg(w=560, h=222):
    steps = [("Standalone", None, 17.3, "base"), ("Tier-1 Wallet<br>Share", "4", 1.4, "inc"),
             ("Recurring<br>Payments", "2", 1.1, "inc"), ("Cross-<br>Selling", "3", 2.7, "inc"),
             ("Consolidation<br>Platform", "1", 1.9, "inc"), ("Fund case", None, 24.4, "total")]
    top, bot = 24, h - 58
    ymax = 26.0
    sc = lambda v: bot - (bot - top) * v / ymax
    n = len(steps); slot = w / n; bw = slot * 0.56
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    out.append(f'<line x1="0" y1="{bot}" x2="{w}" y2="{bot}" stroke="{LGRAY}" stroke-width="1"/>')
    cum = 0.0
    for i, (lab, badge, v, kind) in enumerate(steps):
        x = slot * i + (slot - bw) / 2
        if kind == "base":
            y0, y1, col, txt = 0, v, DGRAY, f"{v:.1f}%"
            cum = v
        elif kind == "total":
            y0, y1, col, txt = 0, v, BLUE, f"{v:.1f}%"
        else:
            y0, y1, col, txt = cum, cum + v, LBLUE, f"+{v:.1f}pp"
            cum += v
        out.append(f'<rect x="{x:.1f}" y="{sc(y1):.1f}" width="{bw:.1f}" height="{sc(y0)-sc(y1):.1f}" fill="{col}"/>')
        tc = "#000" if kind != "total" else BLUE
        out.append(f'<text x="{x+bw/2:.1f}" y="{sc(y1)-7:.1f}" text-anchor="middle" font-size="15" font-weight="700" fill="{tc}">{txt}</text>')
        if i < n - 1:
            out.append(f'<line x1="{x+bw:.1f}" y1="{sc(cum):.1f}" x2="{slot*(i+1)+(slot-bw)/2:.1f}" y2="{sc(cum):.1f}" stroke="{GRAY}" stroke-dasharray="3,3"/>')
        lines = lab.split("<br>")
        for k, ln in enumerate(lines):
            out.append(f'<text x="{x+bw/2:.1f}" y="{bot+18+k*15}" text-anchor="middle" font-size="12.5" fill="#000">{ln}</text>')
        if badge:
            cy = sc(y0) + 17
            out.append(f'<circle cx="{x+bw/2:.1f}" cy="{cy:.1f}" r="10" fill="{BLUE}"/>'
                       f'<text x="{x+bw/2:.1f}" y="{cy+4.5:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">{badge}</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- operating plan (deck p. 15; Build-Up)
def plan_svg(w=530, h=204):
    yrs = ["2025", "26E", "27E", "28E", "29E", "30E", "31E", "32E"]
    rev = [729, 904, 1043, 1187, 1317, 1464, 1588, 1709]
    ebd = [213, 280, 372, 450, 522, 604, 672, 725]
    mg = [29, 31, 36, 38, 40, 41, 42, 42]
    top, bot = 50, h - 24
    sc = lambda v: bot - (bot - top) * v / 1760
    slot = w / len(yrs); bw = slot * 0.36
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<line x1="0" y1="{bot}" x2="{w}" y2="{bot}" stroke="{LGRAY}"/>']
    pts = []
    for i, y in enumerate(yrs):
        cx = slot * i + slot / 2
        act = i == 0
        out.append(f'<rect x="{cx-bw-1:.1f}" y="{sc(rev[i]):.1f}" width="{bw:.1f}" height="{bot-sc(rev[i]):.1f}" fill="{LGRAY if act else LLBLUE}"/>')
        out.append(f'<rect x="{cx+1:.1f}" y="{sc(ebd[i]):.1f}" width="{bw:.1f}" height="{bot-sc(ebd[i]):.1f}" fill="{LBLUE if act else BLUE}"/>')
        out.append(f'<text x="{cx-bw/2-1:.1f}" y="{sc(rev[i])-4:.1f}" text-anchor="middle" font-size="11" fill="#404040">{rev[i]:,}</text>')
        out.append(f'<text x="{cx+bw/2+1:.1f}" y="{sc(ebd[i])-4:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE}">{ebd[i]}</text>')
        out.append(f'<text x="{cx:.1f}" y="{bot+16}" text-anchor="middle" font-size="12" fill="#000">{y}</text>')
        py = 18 + (42 - mg[i]) * 0.8
        pts.append((cx, py))
        out.append(f'<text x="{cx:.1f}" y="{py-6:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{DGRAY}">{mg[i]}%</text>')
    out.append('<polyline fill="none" stroke="%s" stroke-width="1.6" points="%s"/>' % (DGRAY, " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)))
    out.extend(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{DGRAY}"/>' for x, y in pts)
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- fund cash flow (deck p. 18; Deal e Retornos)
def cash_svg(w=530, h=204):
    labs = ["Entry", "2027", "2028", "2029", "2030", "2031", "2032", "Exit '32"]
    vals = [-789, 163, 68, 53, 100, 98, 125, 1770]
    top, bot = 22, h - 22
    lo, hi = -900, 1900
    sc = lambda v: top + (bot - top) * (hi - v) / (hi - lo)
    z = sc(0)
    slot = w / len(labs); bw = slot * 0.62
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    for i, (l, v) in enumerate(zip(labs, vals)):
        x = slot * i + (slot - bw) / 2
        col = DGRAY if v < 0 else (BLUE if i == len(vals) - 1 else LBLUE)
        y, hh = (z, sc(v) - z) if v < 0 else (sc(v), z - sc(v))
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{max(hh,2):.1f}" fill="{col}"/>')
        if v < 0:
            out.append(f'<text x="{x+bw/2:.1f}" y="{y+hh/2+5:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="#fff">{fmt(v)}</text>')
        else:
            out.append(f'<text x="{x+bw/2:.1f}" y="{sc(v)-5:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="#000">{fmt(v)}</text>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{bot+16}" text-anchor="middle" font-size="12" fill="#000">{l}</text>')
    out.append(f'<line x1="0" y1="{z:.1f}" x2="{w}" y2="{z:.1f}" stroke="{GRAY}"/>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- capital policy (deck p. 3 and p. 5; DFP 2025)
def hbar(label, v, vmax, col, txt, wmax=300):
    return (f'<div class="hb"><span class="hbl">{label}</span><span class="hbt" style="width:{wmax*v/vmax:.0f}px;background:{col}"></span>'
            f'<span class="hbv">{txt}</span></div>')


THESES = [
    ("1", "Consolidation Platform", "+1.9pp",
     "Release the capital only a reference shareholder controls: R$114mm of idle cash, an 80% advance on the float and the undrawn BNDES line. No bolt-ons in the base case."),
    ("2", "Recurring Payments", "+1.1pp",
     "Bills move to Pix Automático and recurring rails: TPV grows from R$15.2bn to R$44.5bn (2026E–32E) while the take rate eases from 2.6% to 2.2%."),
    ("3", "Cross-Selling on the Installed Base", "+2.7pp",
     "SaaS and Paytime sold to the same Tier-1 clients: each R$100 of new revenue costs R$19 of SG&A vs. R$39 today, lifting EBITDA margin from 31% to 42%."),
    ("4", "Tier-1 Wallet-Share Expansion", "+1.4pp",
     "Serves 7 of the 10 largest telcos and 8 of the 10 largest utilities but handles only 3.8% of their R$400bn wallet; the fund case needs ~11% by 2032E."),
]

RISKS = [
    ("Mandatory tender offer", "Bylaws Art. 42 above 25%: IRR falls to 14.9–18.1%; a shareholder waiver is a condition precedent"),
    ("Margin delivery", "bear costs alone take the standalone IRR from 17.3% to 13.1%, the largest single sensitivity"),
    ("Take-rate compression", "a bear take rate alone cuts the standalone IRR to 16.2%; Pix and banks set the pace"),
    ("Entry and exit", "a 20% premium to Otello gives 19.7%; an exit at 5.0x gives 19.6%"),
    ("No governance rights", "the capital thesis is worth zero and the case falls back to 22.5%"),
]


def build():
    tiles = [("Fund cheque", "R$789mm", "100% equity, no debt", False),
             ("Stake acquired", "39.2%", "economic (38.2% legal)", False),
             ("Entry price", "R$23.76", "per share, at market", False),
             ("Enterprise value", "R$1,868mm", "6.7x norm. EBITDA 2026E", False),
             ("MOIC", "3.0x", "3.1x before capital levers", True),
             ("IRR", "24.4%", "22.5% before capital levers", True)]
    tiles_html = "".join(
        f'<div class="tile{" on" if on else ""}"><div class="tl">{a}</div><div class="tv">{b}</div><div class="ts">{c}</div></div>'
        for a, b, c, on in tiles)
    theses_html = "".join(
        f'<div class="th"><div class="tbadge">{n}</div><div class="tbody"><div class="tth">{t}<span class="tpp">{pp}</span></div>'
        f'<div class="ttx">{x}</div></div></div>' for n, t, pp, x in THESES)
    risks_html = "".join(f'<li><b>{a}:</b> {b}</li>' for a, b in RISKS)
    problem = (hbar("Real free cash flow 2025", 61, 578, LBLUE, "R$61mm")
               + hbar("Returned to shareholders 2025", 288, 578, BLUE, "R$288mm"))
    cash = (hbar("Adj. net cash 2024", 578, 578, DGRAY, "R$578mm")
            + hbar("Adj. net cash 4Q25", 179, 578, GRAY, "R$179mm")
            + hbar("Adj. net cash 2Q26", 114, 578, LGRAY, "R$114mm"))

    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1200">
<title>Bemobi (BMOB3) · Private Equity Thesis on a Page</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:1500px;font-family:Arial,Helvetica,sans-serif;color:#000;background:#fff;overflow:hidden}}
.hdr{{position:relative;height:190px;padding:26px 48px 0;color:#fff;overflow:hidden;
  background:linear-gradient(118deg,#0b0636 0%,#170a6e 38%,#2a12b8 70%,#4a2cf2 100%)}}
.hdr .sh1{{position:absolute;right:-60px;top:-40px;width:520px;height:330px;background:rgba(120,100,255,.28);transform:skewX(-22deg)}}
.hdr .sh2{{position:absolute;right:120px;top:34px;width:84px;height:46px;background:#4a1af5;transform:skewX(-14deg)}}
.hdr .sh3{{position:absolute;right:86px;top:90px;width:84px;height:46px;background:rgba(170,150,255,.75);transform:skewX(-14deg)}}
.hdr img{{height:30px;display:block;margin-bottom:16px;position:relative}}
.kick{{font-size:13px;letter-spacing:2px;text-transform:uppercase;opacity:.8;position:relative}}
.ttl{{font-size:33px;font-weight:700;line-height:1.12;margin:8px 0 9px;position:relative;max-width:920px}}
.sub{{font-size:15.5px;line-height:1.35;opacity:.92;position:relative;max-width:900px}}
.wrap{{padding:18px 48px 0}}
.tiles{{display:flex;gap:10px}}
.tile{{flex:1;border:2px solid {BLUE};padding:9px 6px 8px;text-align:center;height:86px}}
.tile.on{{background:{BLUE};color:#fff}}
.tl{{font-size:13px;color:#404040}} .on .tl,.on .ts{{color:#fff}}
.tv{{font-size:27px;font-weight:700;color:{BLUE};margin:3px 0 2px}} .on .tv{{color:#fff}}
.ts{{font-size:12px;color:#404040;line-height:1.2}}
.row{{display:flex;gap:44px;margin-top:16px}}
.col{{flex:1;min-width:0}}
h3{{font-size:19px;color:{CYAN};font-weight:700}}
.cs{{font-size:13px;font-weight:700;margin:3px 0 10px;color:#000}}
.hb{{display:flex;align-items:center;height:23px}}
.hbl{{width:196px;font-size:12.5px;color:#404040}}
.hbt{{height:17px;display:inline-block}}
.hbv{{font-size:13px;font-weight:700;margin-left:7px}}
.callout{{border-left:4px solid {BLUE};padding:3px 0 3px 10px;margin-top:9px;font-size:13px;line-height:1.35;color:#000}}
.callout b{{color:{BLUE}}}
.stats{{display:grid;grid-template-columns:1fr 1fr;gap:8px 18px}}
.st{{border-top:1px solid {LGRAY};padding-top:5px}}
.st .v{{font-size:21px;font-weight:700;color:{BLUE}}}
.st .l{{font-size:12.5px;color:#404040;line-height:1.25}}
.th{{display:flex;gap:10px;margin-bottom:9px}}
.tbadge{{flex:0 0 26px;height:26px;border-radius:50%;background:{BLUE};color:#fff;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center;margin-top:1px}}
.tth{{font-size:14px;font-weight:700;display:flex;justify-content:space-between}}
.tpp{{color:{BLUE}}}
.ttx{{font-size:12.3px;line-height:1.32;color:#404040;margin-top:2px}}
.legend{{font-size:12.5px;color:#404040;margin-top:2px}}
.legend i{{display:inline-block;width:11px;height:11px;margin:0 4px -1px 10px}}
table{{width:100%;border-collapse:collapse;font-size:13.5px}}
th{{text-align:right;font-size:12px;color:#404040;font-weight:700;padding:5px 6px;border-bottom:2px solid #000}}
th:first-child,td:first-child{{text-align:left}}
td{{text-align:right;padding:7px 6px;border-bottom:1px solid {LGRAY}}}
td.irr{{color:{BLUE}}}
tr.base td{{background:#E6E6FF;font-weight:700}}
tr.memo td{{font-style:italic;color:#404040}}
ul.r{{list-style:none}}
ul.r li{{font-size:12.4px;line-height:1.3;padding:5px 0 5px 12px;border-bottom:1px solid {LGRAY};position:relative;color:#404040}}
ul.r li:before{{content:"";position:absolute;left:0;top:10px;width:5px;height:5px;background:{PURPLE}}}
ul.r li b{{color:#000}}
.note{{font-size:12.5px;color:#404040;margin-top:7px;line-height:1.3}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:72px;padding:12px 48px 0;border-top:1px solid {LGRAY};display:flex;justify-content:space-between;gap:30px}}
.foot .a{{font-size:12.5px;line-height:1.45}}
.foot .b{{font-size:11.5px;color:#595959;line-height:1.4;text-align:right;max-width:610px}}
</style></head><body>
<div class="hdr"><div class="sh1"></div><div class="sh2"></div><div class="sh3"></div>
<img src="assets/bemobi_logo_white.png" alt="Bemobi">
<div class="kick">Private Equity Practice 2026.2 · Investment Thesis on a Page</div>
<div class="ttl">A Payments Platform With Capital to Unlock</div>
<div class="sub">The fund buys Otello's 38% block at market with 100% equity and no acquisition debt, redirects capital toward growth and reinvests inside the clients Bemobi already serves.</div>
</div>
<div class="wrap">
<div class="tiles">{tiles_html}</div>

<div class="row">
 <div class="col">
  <h3>The Opportunity: Capital Allocation</h3>
  <div class="cs">2025 cash generated vs. returned, and adjusted net cash, R$mm</div>
  {problem}<div style="height:6px"></div>{cash}
  <div class="callout">Bemobi returned <b>4.7x</b> its real free cash flow in 2025 and adjusted net cash fell <b>80% in 18 months</b>, while the float needs capital to grow. A reference shareholder can redirect that capital to growth.</div>
 </div>
 <div class="col">
  <h3>The Asset</h3>
  <div class="cs">Recurring bill payments and SaaS embedded in Brazil's largest billers</div>
  <div class="stats">
   <div class="st"><div class="v">R$728.8mm</div><div class="l">net revenue 2025, harmonized</div></div>
   <div class="st"><div class="v">R$213mm</div><div class="l">normalized EBITDA 2025 (29.2%), the valuation basis</div></div>
   <div class="st"><div class="v">R$10.9bn</div><div class="l">digital TPV 2025, ≈R$15.6bn annualized in 2Q26</div></div>
   <div class="st"><div class="v">3.8%</div><div class="l">wallet share inside the accounts it already serves</div></div>
   <div class="st"><div class="v">12 of 15</div><div class="l">largest recurring-service companies in Brazil are clients</div></div>
   <div class="st"><div class="v">38.2%</div><div class="l">Otello block, no shareholder agreement, no declared controller</div></div>
  </div>
 </div>
</div>

<div class="row">
 <div class="col" style="flex:0 0 560px">
  <h3>Four Theses, One Model Line Each</h3>
  <div class="cs">Nominal IRR bridge, standalone to fund case, %</div>
  {bridge_svg()}
 </div>
 <div class="col" style="padding-top:4px">{theses_html}</div>
</div>

<div class="row">
 <div class="col">
  <h3>Revenue More Than Doubles at a Higher Margin</h3>
  <div class="cs">Fund case, R$mm · normalized EBITDA margin, %</div>
  {plan_svg()}
  <div class="legend"><i style="background:{LLBLUE}"></i>Net revenue<i style="background:{BLUE}"></i>Normalized EBITDA<i style="background:{DGRAY};height:3px;margin-bottom:3px"></i>Margin · 2025 actual, E = team estimates</div>
 </div>
 <div class="col">
  <h3>What the Fund Receives</h3>
  <div class="cs">Fund cash flow, R$mm · yearly dividends, exit Dec-32 at 6.67x</div>
  {cash_svg()}
  <div class="legend" style="margin-left:-10px"><i style="background:{LBLUE}"></i>R$607mm of dividends + R$1,770mm at exit = R$2,377mm (3.0x)</div>
 </div>
</div>

<div class="row">
 <div class="col">
  <h3>Returns by Scenario</h3>
  <div class="cs">Exit 2032E, no multiple expansion in the base case</div>
  <table>
   <tr><th>Case</th><th>Exit EBITDA</th><th>Exit multiple</th><th>MOIC</th><th>IRR</th></tr>
   <tr><td>Bear + capital levers</td><td>677</td><td>6.33x</td><td>2.7x</td><td class="irr">22.0%</td></tr>
   <tr class="base"><td>Base + capital levers</td><td>725</td><td>6.67x</td><td>3.0x</td><td class="irr">24.4%</td></tr>
   <tr><td>Bull + capital levers</td><td>786</td><td>7.33x</td><td>4.0x</td><td class="irr">31.8%</td></tr>
   <tr class="memo"><td>Memo: base, operations only</td><td>725</td><td>6.67x</td><td>3.1x</td><td class="irr">22.5%</td></tr>
  </table>
  <div class="note">Standalone, with today's capital policy: 17.3% / 2.4x. Bear = no entry premium, bear operations, exit at 6.33x. Bull = 10% entry discount, exit at 7.33x.</div>
 </div>
 <div class="col">
  <h3>What Would Break the Thesis</h3>
  <div class="cs">Each risk tied to a number in the model</div>
  <ul class="r">{risks_html}</ul>
 </div>
</div>
</div>

<div class="foot">
 <div class="a"><b>João Mendes · Camila Pires · Lucas Cruz · Julia Soares</b><br>Mentored by Fernando Varella and Fernando Maia</div>
 <div class="b">Nominal IRR in BRL; entry 1 Jan 2027, exit Dec 2032 at the 6.67x entry multiple. Sources: Bemobi IR (2025 audited financial statements, 2Q26 filing, 2026 Reference Form, Bemobi Day 2025, bylaws); team model. Academic work, not investment advice. github.com/lucascruzfinance/Private-Equity-Practice-2026.2</div>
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
        pg = b.new_page(viewport={"width": 1200, "height": 1500}, device_scale_factor=1.8)
        pg.goto((HERE / "onepager.html").as_uri())
        pg.wait_for_timeout(400)
        over = pg.evaluate("""() => { const f=document.querySelector('.foot').getBoundingClientRect().top;
            const rows=[...document.querySelectorAll('.wrap > *')]; const last=rows[rows.length-1].getBoundingClientRect().bottom;
            return {footTop:f, contentBottom:last}; }""")
        print("layout:", over)
        pg.screenshot(path=str(ROOT / "Bemobi_BMOB3_Thesis_OnePager.png"), full_page=False)
        b.close()


if __name__ == "__main__":
    build()
    render()
    print("ok")
