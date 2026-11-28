#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/valida_story_excel.py — coerência gráfico/storytelling ↔ Excel (planilha BMOB3).

Adaptado do script homônimo do projeto Tigre. **A LÓGICA é a mesma**; mudaram só o
caminho da planilha e os nomes das abas (as da Bemobi, incl. as OCULTAS).

Faz duas coisas:
  A) INVENTÁRIO DE ABAS — lista todas as planilhas, inclusive as ocultas
     (regra do método: sempre listar abas ocultas), com estado e dimensão.
  B) COERÊNCIA DE ÂNCORAS — para cada número-âncora (de CONFIG['anchors'] e/ou
     extraído de um storytelling .md), procura na planilha uma célula cujo valor
     bata (com tolerância relativa e tolerância de ESCALA: valor, ×1000, ÷1000,
     ×1_000_000). Reporta ONDE achou (aba!célula) ou marca NÃO ENCONTRADO.

Por que a tolerância de escala: a planilha guarda em R$ (unidades) ou R$ mil
conforme a aba; o storytelling cita em R$ mm/bi. O objetivo é pegar divergência
REAL (o número não existe em lugar nenhum), não ruído de escala.

Uso:
    python tools/valida_story_excel.py                          # inventário + âncoras default
    python tools/valida_story_excel.py --xlsx "fontes_bemobi/Planilha_de_resultados/Planilha de Resultados 2T26.xlsx"
    python tools/valida_story_excel.py --story storytelling_bmob3.md   # + checa valores do story
    python tools/valida_story_excel.py --tol 0.01               # tolerância relativa (1%)

Saída: relatório humano + código de saída 1 se alguma âncora NÃO for encontrada.
"""
import glob
import os
import re
import sys

try:
    import openpyxl
except ImportError:
    print("ERRO: instale openpyxl (pip install openpyxl).")
    sys.exit(2)

# ------------------------- CONFIG (ajuste aqui) -------------------------
CONFIG = {
    "xlsx_glob": "fontes_bemobi/Planilha_de_resultados/*.xlsx",
    "prefer": "2T26",                     # se houver várias, prefere a que contém isto
    "sheets_expected": [                  # abas esperadas (aviso se faltar)
        "Menu", "KPIs", "DRE | IS", "DRE I IS (Harm)", "BP | BS", "DFC | CFS",
        "DRE Harmonizada", "One Bemobi (2)",
    ],
    "model_sheets_expected": [
        "00_Capa", "INDEX", "H_Anual", "H_Trim", "Custos", "QoE", "Balanco",
        "Governanca", "Mercado", "ROIC", "Premissas", "Projecao", "Model_3Stmt",
        "Aporte", "Returns", "DCF_FCFE", "Sensibilidade", "Checks", "GRAF",
    ],
    "rel_tol": 0.005,                     # tolerância relativa default (0,5%)
    # âncoras verificadas (de DADOS_BMOB3.md), em R$ mil quando aplicável
    "anchors": {
        "Receita líquida 2025 (R$ mil)": 728770,
        "EBITDA ajustado 2025 (R$ mil)": 244968,
        "EBITDA normalizado 2025 (R$ mil)": 213054,
        "Lucro controladores 2025 (R$ mil)": 156660,
        "Receita líquida 2024 (R$ mil)": 607495,
        "EBITDA ajustado 2024 (R$ mil)": 200395,
    },
    "scale_factors": [1, 1000, 1 / 1000, 1_000_000, 1 / 1_000_000],
    "value_re": r"R\$\s?([\d\.]+,\d+|\d[\d\.]*)\s?(bilh|bi|milh|mm|mn|mil)?",
}
# ------------------------------------------------------------------------

RESET, RED, YEL, GRN, BOLD = "\033[0m", "\033[31m", "\033[33m", "\033[32m", "\033[1m"


def _c(txt, c):
    return f"{c}{txt}{RESET}" if sys.stdout.isatty() else txt


def find_xlsx(argv):
    if "--xlsx" in argv:
        return argv[argv.index("--xlsx") + 1]
    cands = sorted(glob.glob(CONFIG["xlsx_glob"]))
    if not cands:
        return None
    pref = [c for c in cands if CONFIG["prefer"] in c]
    return (pref or cands)[-1]


def collect_numeric_cells(wb):
    """Mapa: valor_float -> [(aba, célula), ...] de todas as células numéricas."""
    cells = {}
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                v = cell.value
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    cells.setdefault(round(float(v), 4), []).append(f"{ws.title}!{cell.coordinate}")
    return cells


def match_anchor(target, cells, rel_tol):
    """Procura target (com tolerâncias de escala) entre as chaves numéricas."""
    keys = list(cells.keys())
    matches = []
    for sf in CONFIG["scale_factors"]:
        t = target * sf
        if t == 0:
            continue
        tol = abs(t) * rel_tol
        for k in keys:
            if abs(k - t) <= tol:
                scale = "" if sf == 1 else f" (escala ×{sf:g})"
                relative_error = abs(k - t) / abs(t)
                matches.append((relative_error, cells[k][:3], scale))
    if matches:
        _, where, scale = min(matches, key=lambda item: item[0])
        return where, scale
    return None, ""


def extract_story_values(path):
    out = []
    if not path or not os.path.exists(path):
        return out
    rx = re.compile(CONFIG["value_re"], re.I)
    with open(path, encoding="utf-8") as f:
        for i, ln in enumerate(f, 1):
            for m in rx.finditer(ln):
                raw, unit = m.group(1), (m.group(2) or "").lower()
                num = float(raw.replace(".", "").replace(",", "."))
                if unit in ("bilh", "bi"):
                    num *= 1_000_000            # bi -> mil (planilha em R$ mil)
                elif unit in ("milh", "mm", "mn"):
                    num *= 1000                 # mm -> mil
                out.append((i, m.group(0), num))
    return out


def main():
    argv = sys.argv
    rel_tol = CONFIG["rel_tol"]
    if "--tol" in argv:
        try:
            rel_tol = float(argv[argv.index("--tol") + 1])
        except (ValueError, IndexError):
            pass

    xlsx = find_xlsx(argv)
    if not xlsx or not os.path.exists(xlsx):
        print(_c(f"ERRO: planilha não encontrada (glob {CONFIG['xlsx_glob']}).", RED))
        sys.exit(2)

    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)

    # ---- A) inventário de abas ----
    print(_c(f"\nvalida_story_excel — {xlsx}", BOLD))
    print(_c("\n[A] INVENTÁRIO DE ABAS (inclui ocultas):", BOLD))
    titles = [ws.title for ws in wb.worksheets]
    for ws in wb.worksheets:
        flag = "" if ws.sheet_state == "visible" else _c("  ← OCULTA", YEL)
        try:
            dims = ws.calculate_dimension()
        except ValueError:
            # XLSX exportado pelo artifact-tool pode omitir a dimensão pré-calculada.
            # No modo read-only, forçar a leitura preserva o inventário sem regravar o arquivo.
            dims = ws.calculate_dimension(force=True)
        print(f"  {ws.title!r:28} state={ws.sheet_state:8} dims={dims}{flag}")
    expected = CONFIG["model_sheets_expected"] if {"00_Capa", "GRAF"}.issubset(titles) else CONFIG["sheets_expected"]
    faltando = [s for s in expected if s not in titles]
    if faltando:
        print(_c(f"  AVISO: abas esperadas ausentes: {faltando}", YEL))

    # ---- B) coerência de âncoras ----
    print(_c("\n[B] COERÊNCIA DE ÂNCORAS (tolerância relativa "
             f"{rel_tol:.1%}, com escala):", BOLD))
    cells = collect_numeric_cells(wb)
    print(f"  células numéricas indexadas: {sum(len(v) for v in cells.values())}\n")

    nao_encontradas = 0
    for label, target in CONFIG["anchors"].items():
        where, scale = match_anchor(target, cells, rel_tol)
        if where:
            print(_c(f"  ✓ {label} = {target:g}{scale}", GRN) + f"  → {', '.join(where)}")
        else:
            nao_encontradas += 1
            print(_c(f"  ✗ {label} = {target:g}  → NÃO ENCONTRADO na planilha", RED))

    # ---- B2) valores do storytelling (opcional) ----
    story = argv[argv.index("--story") + 1] if "--story" in argv else None
    if story:
        vals = extract_story_values(story)
        print(_c(f"\n[B2] VALORES DO STORYTELLING ({story}) — {len(vals)} encontrados:", BOLD))
        miss = 0
        for lineno, raw, num in vals:
            where, scale = match_anchor(num, cells, rel_tol)
            if not where:
                miss += 1
                print(_c(f"  ✗ L{lineno}: «{raw}» (≈{num:g}) sem correspondência na planilha", YEL))
        if not miss:
            print(_c("  ✓ todos os valores do storytelling têm correspondência na planilha.", GRN))
        else:
            print(_c(f"  {miss} valor(es) do storytelling sem correspondência — revisar.", YEL))

    print(_c(f"\nResumo: {len(CONFIG['anchors']) - nao_encontradas}/"
             f"{len(CONFIG['anchors'])} âncoras encontradas.\n", BOLD))
    sys.exit(1 if nao_encontradas else 0)


if __name__ == "__main__":
    main()
