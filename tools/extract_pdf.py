#!/usr/bin/env python
"""
extract_pdf.py — utilitário de extração de texto para o projeto BMOB3.

Uso:
    python tools/extract_pdf.py "caminho/arquivo.pdf"            # imprime o texto
    python tools/extract_pdf.py "caminho/arquivo.pdf" saida.txt  # salva em .txt
    python tools/extract_pdf.py --titles "caminho/deck.pdf"      # só títulos/1as linhas por página (mapa de slides)

Por que existe: a leitura nativa de PDF depende de poppler
(pdftoppm). Quando o poppler não está instalado, este script (pdfplumber)
gera um .txt legível fácil de ler, buscar e versionar.
"""
import sys
import pdfplumber


def extract_text(src, dst=None):
    with pdfplumber.open(src) as pdf:
        n = len(pdf.pages)
        parts = []
        for i, page in enumerate(pdf.pages):
            parts.append(f"\n===== PÁGINA {i+1}/{n} =====\n" + (page.extract_text() or ""))
    out = "".join(parts)
    if dst:
        with open(dst, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"OK: {n} páginas -> {dst}")
    else:
        print(out)


def extract_titles(src):
    with pdfplumber.open(src) as pdf:
        for i, page in enumerate(pdf.pages):
            lines = (page.extract_text() or "").strip().split("\n")
            title = " ".join(lines[:2]) if lines else ""
            print(f"s{i+1}: {title[:120]}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    if args[0] == "--titles":
        extract_titles(args[1])
    else:
        src = args[0]
        dst = args[1] if len(args) > 1 else None
        extract_text(src, dst)
