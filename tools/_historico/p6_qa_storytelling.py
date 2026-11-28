#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/p6_qa_storytelling.py — QA do storytelling do deck BMOB3 (gramática InFinance).

Adaptado do script homônimo do projeto Tigre. **A LÓGICA é a mesma**; mudaram só os
caminhos e a nomenclatura (BMOB3). Valida um arquivo de storytelling em Markdown
estruturado por slides e reporta violações da gramática visual do InFinance.

O que valida (regras de gráficos e títulos do deck):
  1. SUBTÍTULO ≤ 118 caracteres  (título do gráfico e do slide idem).
  2. CAMPOS FIXOS por slide: cada bloco de slide deve declarar
        - `Título do slide:`      (o assunto)
        - `Subtítulo do slide:`    (a tese)
     e cada gráfico do slide deve declarar
        - `Título do gráfico:`     (dado + [unidade])
        - `Subtítulo do gráfico:`  (leitura crítica)
        - `Fonte:`                 (rastreabilidade)
  3. TÍTULO DE GRÁFICO com [unidade]: precisa conter algo entre colchetes.
  4. Cada número material com fonte: linhas com valores R$/%/x que não tenham
     `Fonte:` no mesmo slide são sinalizadas (aviso, não erro).
  5. Lista negra de rótulos proibidos como gráfico ([estimativa], "meta",
     "projeção", "cenário") — aviso para revisão manual.

Formato esperado do storytelling (flexível — ajuste os marcadores no CONFIG):
    ## Slide 3 — Setor
    Título do slide: Materiais de pagamento no Brasil ...
    Subtítulo do slide: a tese da página ...
    ### Gráfico 3.1
    Título do gráfico: TPV por trimestre [R$ bi]
    Subtítulo do gráfico: leitura crítica ...
    Fonte: DADOS_BMOB3.md §6.1 (2T26)

Uso:
    python tools/p6_qa_storytelling.py                         # usa o default do CONFIG
    python tools/p6_qa_storytelling.py caminho/story.md        # arquivo específico
    python tools/p6_qa_storytelling.py --max-len 118 story.md

Saída: relatório humano + código de saída 1 se houver ERRO (não só aviso).
"""
import re
import sys
import os

# ------------------------- CONFIG (ajuste aqui) -------------------------
CONFIG = {
    # candidatos de storytelling, na ordem de preferência (o 1º que existir é usado)
    "default_paths": [
        "storytelling_bmob3.md",
        "analise/Roteiro_analise_bmob3_PEP.md",
    ],
    "max_len": 118,                       # limite de caracteres (subtítulos/títulos)
    "slide_header_re": r"^##\s+.*[Ss]lide",   # início de um bloco de slide
    "chart_header_re": r"^###\s+Gr[áa]fico\s",  # cabeçalho que COMEÇA com "Gráfico" (quadros "não é gráfico" ficam de fora)
    # aceita a forma simples ("Título do slide:") e a forma markdown ("- **Título do slide:**")
    "fields": {
        "slide_title":    r"^\s*(?:-\s*)?\**T[íi]tulo do slide\s*:",
        "slide_subtitle": r"^\s*(?:-\s*)?\**Subt[íi]tulo do slide\s*:",
        "chart_title":    r"^\s*(?:-\s*)?\**T[íi]tulo do gr[áa]fico\s*:",
        "chart_subtitle": r"^\s*(?:-\s*)?\**Subt[íi]tulo do gr[áa]fico\s*:",
        "source":         r"^\s*(?:-\s*)?\**Fonte(?: do rodapé)?\s*:",
    },
    "value_re": r"(R\$\s?[\d\.,]+|\d+[\.,]?\d*\s?%|\b\d+[\.,]?\d*x\b)",
    "blacklist_labels": [r"\[est", r"\bmeta\b", r"\bproje[çc]", r"\bcen[áa]rio\b"],
}
# ------------------------------------------------------------------------

RESET, RED, YEL, GRN, BOLD = "\033[0m", "\033[31m", "\033[33m", "\033[32m", "\033[1m"


def _color(txt, c):
    return f"{c}{txt}{RESET}" if sys.stdout.isatty() else txt


def resolve_path(argv):
    for a in argv[1:]:
        if not a.startswith("--"):
            return a
    for p in CONFIG["default_paths"]:
        if os.path.exists(p):
            return p
    return None


def parse_slides(lines):
    """Divide o arquivo em blocos de slide; cada slide agrega seus gráficos."""
    slide_re = re.compile(CONFIG["slide_header_re"])
    slides, cur = [], None
    for i, ln in enumerate(lines, 1):
        if slide_re.search(ln):
            if cur:
                slides.append(cur)
            cur = {"header": ln.strip(), "start": i, "lines": []}
        elif cur is not None:
            cur["lines"].append((i, ln))
    if cur:
        slides.append(cur)
    return slides


def check_len(label, text, lineno, errors, warnings):
    text = text.replace("*", "").replace("`", "")  # ignora marcação markdown
    n = len(text.strip())
    if n > CONFIG["max_len"]:
        errors.append((lineno, f"{label} com {n} car. (> {CONFIG['max_len']}): «{text.strip()[:60]}…»"))


def main():
    max_len = CONFIG["max_len"]
    if "--max-len" in sys.argv:
        try:
            max_len = int(sys.argv[sys.argv.index("--max-len") + 1])
            CONFIG["max_len"] = max_len
        except (ValueError, IndexError):
            pass

    path = resolve_path(sys.argv)
    if not path or not os.path.exists(path):
        print(_color("ERRO: nenhum arquivo de storytelling encontrado.", RED))
        print("  Passe o caminho: python tools/p6_qa_storytelling.py caminho/story.md")
        print(f"  ou crie um destes: {CONFIG['default_paths']}")
        sys.exit(2)

    with open(path, encoding="utf-8") as f:
        lines = f.readlines()

    slides = parse_slides(lines)
    if not slides:
        print(_color(f"AVISO: nenhum bloco de slide (regex {CONFIG['slide_header_re']}) em {path}.", YEL))
        print("  Este QA só roda sobre um storytelling estruturado por slides.")
        print("  [A PRODUZIR na Fase 4: storytelling_bmob3.md com um bloco '## Slide N' por página.]")
        sys.exit(0)

    field_re = {k: re.compile(v) for k, v in CONFIG["fields"].items()}
    chart_re = re.compile(CONFIG["chart_header_re"])
    value_re = re.compile(CONFIG["value_re"])
    bl_re = [re.compile(b, re.I) for b in CONFIG["blacklist_labels"]]

    errors, warnings = [], []

    for s in slides:
        body = s["lines"]
        text_all = "".join(ln for _, ln in body)
        # campos de slide
        if not any(field_re["slide_title"].search(ln) for _, ln in body):
            errors.append((s["start"], f"slide sem 'Título do slide:' — {s['header']}"))
        if not any(field_re["slide_subtitle"].search(ln) for _, ln in body):
            errors.append((s["start"], f"slide sem 'Subtítulo do slide:' (a tese) — {s['header']}"))
        has_source = any(field_re["source"].search(ln) for _, ln in body)

        # comprimento de títulos/subtítulos de slide
        for lineno, ln in body:
            if field_re["slide_subtitle"].search(ln):
                check_len("Subtítulo do slide", ln.split(":", 1)[1], lineno, errors, warnings)
            if field_re["slide_title"].search(ln):
                check_len("Título do slide", ln.split(":", 1)[1], lineno, errors, warnings)

        # gráficos do slide
        chart_idx = [i for i, (_, ln) in enumerate(body) if chart_re.search(ln)]
        for j, start in enumerate(chart_idx):
            end = chart_idx[j + 1] if j + 1 < len(chart_idx) else len(body)
            chunk = body[start:end]
            ctext = {k: None for k in ("chart_title", "chart_subtitle", "source")}
            for lineno, ln in chunk:
                for key in ctext:
                    if field_re[key].search(ln):
                        ctext[key] = (lineno, ln.split(":", 1)[1])
            hdr = chunk[0][1].strip()
            if not ctext["chart_title"]:
                errors.append((chunk[0][0], f"gráfico sem 'Título do gráfico:' — {hdr}"))
            else:
                lineno, t = ctext["chart_title"]
                check_len("Título do gráfico", t, lineno, errors, warnings)
                if "[" not in t or "]" not in t:
                    warnings.append((lineno, f"título de gráfico sem [unidade]: «{t.strip()[:60]}»"))
            if not ctext["chart_subtitle"]:
                errors.append((chunk[0][0], f"gráfico sem 'Subtítulo do gráfico:' — {hdr}"))
            else:
                lineno, t = ctext["chart_subtitle"]
                check_len("Subtítulo do gráfico", t, lineno, errors, warnings)
            if not ctext["source"] and not has_source:
                warnings.append((chunk[0][0], f"gráfico sem 'Fonte:' — {hdr}"))

        # números sem fonte no slide (aviso)
        if value_re.search(text_all) and not has_source:
            warnings.append((s["start"], f"slide com número (R$/%/x) e sem 'Fonte:' — {s['header']}"))

        # rótulos de lista negra (aviso — não plotar como gráfico factual)
        for lineno, ln in body:
            for b in bl_re:
                if b.search(ln) and chart_re.search("".join(x for _, x in body[:1])):
                    warnings.append((lineno, f"rótulo suspeito p/ gráfico factual: «{ln.strip()[:60]}»"))

    # ---------------- relatório ----------------
    print(_color(f"\nQA storytelling — {path}", BOLD))
    print(f"  slides analisados: {len(slides)} · limite de caracteres: {CONFIG['max_len']}")
    print(f"  ERROS: {len(errors)} · AVISOS: {len(warnings)}\n")

    for lineno, msg in sorted(errors):
        print(_color(f"  ERRO   L{lineno}: {msg}", RED))
    for lineno, msg in sorted(warnings):
        print(_color(f"  aviso  L{lineno}: {msg}", YEL))

    if not errors and not warnings:
        print(_color("  ✓ tudo certo — storytelling passa na gramática InFinance.", GRN))

    print()
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
