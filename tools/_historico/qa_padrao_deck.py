# -*- coding: utf-8 -*-
"""
QA do padrao de deck portado do projeto Tigre (tools/p6_qa_storytelling.py, F43; portado em 22/10/2026).
Mede no storytelling: slides de corpo, 3 a 4 visuais por slide, campos obrigatorios, Layout a-e, estrutura de cada grafico
(Titulo, Subtitulo, Dados, Excel, Fonte, Como fica), regra dos graficos (sem qualitativo; [est] so com linha Excel),
titulos e subtitulos (51 / 110 / 62 / 110, com folga de 105 e 58 como aviso), pontuacao proibida e as regras da /legenda.
Uso: python tools/qa_padrao_deck.py [caminho do .md]   (padrao: analise/Storytelling_BMOB3.md)
Formato esperado de cada slide (o mesmo do storytelling da Tigre):
  ## Slide N — <titulo>
  - **Título do slide:** `...`   - **Subtítulo do slide:** `...`   - **Layout: variação b.** ...
  ### Gráfico N.M — [tipo, unidade] · posicao     (com - **Título:** / - **Subtítulo:** / - **Dados:** / - **Excel:** / - **Fonte:** / - **Como fica:**)
22/10/2026: o deck da Bemobi e em ingles (decisao do Lucas). Os rotulos podem estar em portugues ou em ingles (Slide title, Slide subtitle,
Key message, Speech, Counterpoint, Transition, Likely question, Notes, Footer sources; ### Chart N.M com Title, Subtitle, Data, Excel,
Source, How it looks) e as palavras infladas sao cobradas nos dois idiomas.
Menu, agenda, divisorias e os slides de texto do formato PEP (Executive Summary, Thesis and Risks, Deal on a Page, Management,
Transaction Structure) levam <!-- QA-EXCECAO: menu --> e ficam fora das regras de visuais e layout.
Desvios estruturais podem ser declarados numa linha <!-- QA-DESVIOS: corpo; visuais; campos; layout; graficos; padrao_titulos -->.
"""
import io, os, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = next(p for p in Path(__file__).resolve().parents if (p / "README.md").exists())
P = sys.argv[1] if len(sys.argv) > 1 else str(RAIZ / "analise" / "Storytelling_BMOB3.md")
t = io.open(P, encoding="utf-8").read()
falhas, avisos, desvios = [], [], []
m_dev = re.search(r"<!-- QA-DESVIOS: ([^>]*?) -->", t)
DESVIOS = {x.strip() for x in m_dev.group(1).split(";")} if m_dev else set()


def falha(cat, msg):
    (desvios if cat in DESVIOS else falhas).append(msg)


# rotulo em portugues -> equivalente em ingles
EN = {"Título do slide": "Slide title", "Subtítulo do slide": "Slide subtitle", "Mensagem única": "Key message",
      "FALA": "Speech", "Contraponto": "Counterpoint", "Transição": "Transition", "Risco de pergunta": "Likely question",
      "Notas": "Notes", "Fontes do rodapé": "Footer sources", "Título": "Title", "Subtítulo": "Subtitle", "Dados": "Data",
      "Fonte": "Source", "Como fica": "How it looks"}
NORM = {v: k for k, v in EN.items()}


def alt(campo):
    return re.escape(campo) + "|" + re.escape(EN.get(campo, campo))


def tem_campo(campo, txt):
    """Aceita '- **Campo:**' (padrao Tigre) e '**Campo:**', em portugues ou em ingles."""
    return re.search(r"^(?:- )?\*\*(?:" + alt(campo) + r")", txt, re.M)


VIS = r"^### (?:Gráfico|Chart|Visual|Tabela|Table) "
print("=" * 76 + f"\nQA DO PADRAO DE DECK · {os.path.basename(P)}\n" + "=" * 76)

# [1] contagem e corpo (do 3 ao slide anterior ao Q&A)
slides = re.findall(r"^## Slide (\d+) — (.+)$", t, re.M)
_qa = [int(n) for n, tit in slides if re.match(r"\s*Q&A", tit)]
CORPO_MAX = _qa[0] - 1 if _qa else (int(slides[-1][0]) if slides else 0)
blocos = [re.split(r"^# ", b, flags=re.M)[0] for b in re.split(r"^## Slide ", t, flags=re.M)[1:]]
corpo = [b for b in blocos if b.split(" ")[0].isdigit() and 3 <= int(b.split(" ")[0]) <= CORPO_MAX]
excecao = [b.split(" ")[0] for b in corpo if "QA-EXCECAO" in b]
corpo = [b for b in corpo if "QA-EXCECAO" not in b]
print(f"\n[1] CONTAGEM\n    Slides {len(slides)} · corpo 3-{CORPO_MAX} = {len(corpo) + len(excecao)} slides")
if excecao:
    print(f"    Slides com excecao declarada (menu, divisoria, texto do formato PEP): {', '.join(excecao)}")
graf_total = len(re.findall(r"^### (?:Gráfico|Chart) \d+\.\d+ ", t, re.M))
vis_total = len(re.findall(r"^### Visual \d+\.\d+ ", t, re.M))
print(f"    Graficos (### Gráfico ou ### Chart) {graf_total} · visuais no formato antigo (### Visual) {vis_total}")

# [2] 3 a 4 visuais por slide de corpo
print("\n[2] VISUAIS POR SLIDE DE CORPO (3 a 4)")
ruins = []
for b in corpo:
    n = len(re.findall(VIS + r"\d+\.\d+ ", b, re.M))
    if not 3 <= n <= 4:
        ruins.append((b.split(" ")[0], n))
for num, n in ruins:
    falha("visuais", f"slide {num} com {n} visual(is)")
print(f"    {len(corpo) - len(ruins)} de {len(corpo)} slides no padrao"
      + (f" · fora: {', '.join(f'{a}({b})' for a, b in ruins[:20])}" if ruins else ""))

# [3] campos obrigatorios por slide de corpo
print("\n[3] CAMPOS OBRIGATORIOS (titulo, subtitulo, mensagem unica, Layout, FALA, contraponto, transicao, risco, notas, fontes)")
OBRIG = ["Título do slide", "Subtítulo do slide", "Mensagem única", "Layout", "FALA", "Contraponto", "Transição",
         "Risco de pergunta", "Notas", "Fontes do rodapé"]
n_sem = 0
for b in corpo:
    falta = [o for o in OBRIG if not tem_campo(o, b)]
    if falta:
        n_sem += 1
        falha("campos", f"slide {b.split(' ')[0]} sem {', '.join(falta)}")
print(f"    {len(corpo) - n_sem} de {len(corpo)} slides completos")

# [4] Layout com variacao a-e
print("\n[4] LAYOUT COM VARIACAO a-e")
n_lay = 0
for b in corpo:
    if not re.search(r"Layout:?\*?\*?\s*(?:varia[çc][ãa]o|variation|option)\s+[a-e]\b", b, re.I):
        n_lay += 1
        falha("layout", f"slide {b.split(' ')[0]} sem 'Layout: variação a-e'")
print(f"    {len(corpo) - n_lay} de {len(corpo)} slides declaram a variacao")

# [5] estrutura de cada grafico
print("\n[5] ESTRUTURA DE CADA GRAFICO (Titulo, Subtitulo, Dados, Excel, Fonte, Como fica)")
gblocos = [re.split(r"^#{1,3} ", g, flags=re.M)[0] for g in re.split(r"^### (?:Gráfico|Chart) ", t, flags=re.M)[1:]]
inc = 0
for g in gblocos:
    falta = [k for k in ("Título", "Subtítulo", "Dados", "Excel", "Fonte", "Como fica") if not tem_campo(k, g)]
    if falta:
        inc += 1
        falha("graficos", f"grafico {g.splitlines()[0][:30]} sem {', '.join(falta)}")
print(f"    {len(gblocos) - inc} de {len(gblocos)} graficos completos")

# [6] regra dos graficos: nada qualitativo; [est] so com linha Excel apontando celulas
print("\n[6] REGRA DOS GRAFICOS")
PROIB = ["qualitativ", "síntese", "premissa", "cenário", "estimativa", "projeção", "semáforo", "veredito", "[est]",
         "assumption", "scenario", "estimate", "projection", "verdict"]
TIPO_PROIB = ["diagrama", "diagram", "tabela", "table", "ficha", "matriz", "matrix", "organograma", "radar", "gauge", "venn", "3d"]
viol = 0
for g in gblocos:
    cab = g.splitlines()[0].lower()
    alvo = " ".join(l for l in g.splitlines() if re.match(r"^(?:- )?\*\*(?:Título|Dados|Title|Data):", l)).lower()
    ach = [p for p in PROIB if p in alvo] + [p for p in TIPO_PROIB if re.search(r"\b" + re.escape(p) + r"\b", cab)]
    est_ok = (re.search(r"\*\*(?:Fonte|Source):\*\*.*\[est\]", g, re.I)
              and re.search(r"\*\*Excel:\*\*\s*`[^`]+![A-Z]+\d+", g))
    if ach and not est_ok:
        viol += 1
        falha("regra_graficos", f"grafico {cab[:30]}: {', '.join(ach)}")
print(f"    {viol} violacao(oes)")

# [7] titulos e subtitulos: limites, folga e pontuacao (so corpo)
print("\n[7] TITULOS E SUBTITULOS (51 / 110 / 62 / 110; folga 105 e 58; pontuacao)")
LIM = {"Título do slide": 51, "Subtítulo do slide": 110, "Título": 62, "Subtítulo": 110}
FOLGA = {"Subtítulo do slide": 105, "Título": 58, "Subtítulo": 105}
RUIM = [(r"(?<!\d)\.|\.(?!\d)", "ponto"), (r":", "dois-pontos"), (r";", "ponto e vírgula"), (r"p\.p", "p.p."),
        (r"[()]", "parênteses"), (r"[—–]", "travessão"), (r"\bvs\b", "vs"),
        (r"\b(mm|bi|mn|bn|est|aj|adj)\b", "abreviação"), (r"×", "×")]
INFL = ["alavancar", "impulsion", "potencializ", "desbloque", "robust", "jornada", "cenário", "revolucion",
        "transformador", "sólid", "destac", "evidenci",
        "leveraging", "unlock", "boost", "empower", "solid", "journey", "revolutionary", "transformative",
        "game changer", "seamless", "highlight", "showcase", "delve"]
ROT = r"Título do slide|Subtítulo do slide|Título|Subtítulo|Slide title|Slide subtitle|Title|Subtitle"
pad, leg, fol = 0, 0, 0
for b in corpo:
    num = b.split(" ")[0]
    for m in re.finditer(r"^(?:- )?\*\*(" + ROT + r"):\*\* (.+)$", b, re.M):
        campo, txt = NORM.get(m.group(1), m.group(1)), m.group(2).strip().strip("`").strip()
        prob = []
        if len(txt) > LIM[campo]:
            prob.append(f"{len(txt)} > {LIM[campo]}")
        base = re.sub(r"\[[^\]]*\]", "", txt) if campo == "Título" else txt
        prob += [n for rx, n in RUIM if re.search(rx, base)]
        if campo == "Título":
            if "[" not in txt:
                prob.append("sem [unidade]")
            if re.search(r"\b(19|20)\d{2}[AE]?\b|\b[1-4][TQ]\d{2}\b", txt):
                prob.append("período no título")
        if prob:
            pad += 1
            falha("padrao_titulos", f"slide {num} · {campo}: {', '.join(prob)} | {txt[:60]}")
        elif campo in FOLGA and len(txt) > FOLGA[campo]:
            fol += 1
            avisos.append(f"slide {num} · {campo} com {len(txt)} (folga pede ate {FOLGA[campo]})")
        if campo.startswith("Subtítulo"):
            p2 = []
            if len(txt) < 90:
                p2.append(f"{len(txt)} < 90")
            if len(re.findall(r"\d+(?:[.,]\d+)?", txt)) > 1:
                p2.append("mais de um número")
            p2 += [f"'{w}'" for w in INFL if w in txt.lower()]
            if p2:
                leg += 1
                avisos.append(f"slide {num} · {campo} fora da /legenda: {', '.join(p2)}")
print(f"    {pad} texto(s) fora do padrao · {leg} subtitulo(s) fora da /legenda · {fol} acima da folga")

# [8] numeracao N.1, N.2... dentro de cada slide
print("\n[8] NUMERACAO DOS VISUAIS")
err = 0
for b in blocos:
    num = b.split(" ")[0]
    ids = re.findall(r"^### (?:Gráfico|Chart|Visual|Tabela|Table) (\d+)\.(\d+)", b, re.M)
    if ids and ({int(a) for a, _ in ids} != {int(num)} or [int(c) for _, c in ids] != list(range(1, len(ids) + 1))):
        err += 1
        falha("numeracao", f"numeracao do slide {num}: {ids}")
print(f"    {err} slide(s) com numeracao errada")

print("\n" + "=" * 76)
print(f"RESULTADO: {len(falhas)} falha(s), {len(avisos)} aviso(s)" + (f", {len(desvios)} desvio(s) declarado(s)" if desvios else ""))
for x in falhas[:40]:
    print(f"  FALHA  {x}")
if len(falhas) > 40:
    print(f"  ... e mais {len(falhas) - 40} falha(s)")
for x in avisos[:15]:
    print(f"  AVISO  {x}")
print("=" * 76)
sys.exit(1 if falhas else 0)
