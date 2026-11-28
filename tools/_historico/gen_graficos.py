#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Renderiza os gráficos CHxx da aba GRAF do Modelo BMOB3 v0.6 para QA.

Este script não cria deck, PDF ou PowerPoint. Ele gera somente PNGs de inspeção e
uma contact sheet em ``Modelo_BMOB3/graficos/v06_qa/rendered``. Os PNGs legados
da v0.3 permanecem preservados e não controlantes.

Uso:
    python tools/_historico/gen_graficos.py
    python tools/_historico/gen_graficos.py --workbook Modelo_BMOB3/_historico/Modelo_BMOB3_v0.6.xlsx
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import openpyxl


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_XLSX = ROOT / "Modelo_BMOB3" / "_historico"/ "Modelo_BMOB3_v0.6.xlsx"
DEFAULT_OUT = ROOT / "Modelo_BMOB3" / "graficos" / "v06_qa" / "rendered"

NAVY = "#1F3864"
ORANGE = "#E8833A"
GREEN = "#70AD47"
GREY = "#7F7F7F"
LIGHT_GREY = "#D9D9D9"
PALETTE = [NAVY, ORANGE, GREEN, GREY, "#A5A5A5", "#5B9BD5"]

plt.rcParams.update(
    {
        "font.family": "Arial",
        "font.size": 9,
        "axes.edgecolor": LIGHT_GREY,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 150,
    }
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Renderiza CH01–CH11 da GRAF para QA.")
    parser.add_argument("--workbook", type=Path, default=DEFAULT_XLSX)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    return parser.parse_args()


def clean(value):
    if isinstance(value, float) and math.isnan(value):
        return None
    return value


def registry(graf) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in graf.iter_rows(min_row=1, values_only=True):
        ident = row[0]
        if (
            isinstance(ident, str)
            and ident.startswith("CH")
            and len(row) >= 14
            and row[3] in {"bar", "line", "doughnut"}
        ):
            out[ident] = {
                "id": ident,
                "title": row[2],
                "type": row[3],
                "unit": row[4],
                "period": row[5],
                "basis": row[6],
                "source": row[7],
                "graf_range": row[9],
                "subtitle": row[10],
                "missing": row[11],
                "status": row[12],
                "qa": row[13],
            }
    return out


def find_block(graf, ident: str) -> tuple[list[str], list[list], str]:
    title_row = None
    for row in range(1, graf.max_row + 1):
        value = graf.cell(row, 1).value
        if isinstance(value, str) and value.startswith(f"{ident} —"):
            title_row = row
            break
    if title_row is None:
        raise ValueError(f"Bloco não encontrado na GRAF: {ident}")

    header_row = title_row + 2
    headers: list[str] = []
    col = 1
    while graf.cell(header_row, col).value not in (None, ""):
        headers.append(str(graf.cell(header_row, col).value))
        col += 1

    rows: list[list] = []
    row = header_row + 1
    while row <= graf.max_row and graf.cell(row, 1).value not in (None, ""):
        rows.append([clean(graf.cell(row, c).value) for c in range(1, len(headers) + 1)])
        row += 1
    return headers, rows, f"GRAF!A{header_row}:{openpyxl.utils.get_column_letter(len(headers))}{row - 1}"


def formatter(unit: str):
    if "%" in unit:
        return FuncFormatter(lambda x, _: f"{x:.1%}")
    if unit == "x":
        return FuncFormatter(lambda x, _: f"{x:.2f}x")
    if unit == "R$/ação":
        return FuncFormatter(lambda x, _: f"R${x:.2f}")
    return FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", "."))


def safe_text(value: object) -> str:
    return str(value).replace("$", r"\$")


def frame(ax, meta: dict, graf_range: str) -> None:
    ax.set_title(safe_text(meta["title"]), loc="left", color=NAVY, fontweight="bold", fontsize=11, pad=22)
    ax.annotate(
        safe_text(meta["subtitle"]),
        xy=(0, 1.02),
        xycoords="axes fraction",
        color=GREY,
        fontsize=8.2,
        va="bottom",
    )
    ax.figure.text(
        0.02,
        0.012,
        safe_text(f"{meta['basis']} · {meta['period']} · {meta['source']} · {graf_range} · {meta['status']}"),
        fontsize=6.5,
        color=GREY,
    )


def render_chart(meta: dict, headers: list[str], rows: list[list], graf_range: str, out: Path) -> Path:
    labels = [str(row[0]) for row in rows]
    series = [[row[col] for row in rows] for col in range(1, len(headers))]
    fig, ax = plt.subplots(figsize=(7.8, 4.4))

    if meta["type"] == "doughnut":
        values = series[0]
        ax.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90,
            colors=PALETTE[: len(values)],
            wedgeprops={"width": 0.42, "edgecolor": "white"},
            textprops={"fontsize": 8},
        )
        ax.set_aspect("equal")
    elif meta["type"] == "line":
        for idx, values in enumerate(series):
            ax.plot(labels, values, marker="o", linewidth=2, markersize=4, label=headers[idx + 1], color=PALETTE[idx])
        ax.yaxis.set_major_formatter(formatter(meta["unit"]))
        if len(series) > 1:
            ax.legend(frameon=False, loc="upper left", ncol=min(3, len(series)))
        ax.grid(axis="y", color="#ECECEC", linewidth=0.7)
    else:
        values = series[0]
        bars = ax.bar(labels, values, color=[NAVY if i == 0 else ORANGE for i in range(len(values))])
        ax.set_ylim(bottom=0)
        ax.yaxis.set_major_formatter(formatter(meta["unit"]))
        ax.grid(axis="y", color="#ECECEC", linewidth=0.7)
        for bar, value in zip(bars, values):
            if "%" in meta["unit"]:
                label = f"{value:.1%}"
            elif meta["unit"] == "x":
                label = f"{value:.2f}x"
            elif meta["unit"] == "R$/ação":
                label = f"R${value:.2f}"
            else:
                label = f"{value:,.1f}".replace(",", ".")
            ax.annotate(label, (bar.get_x() + bar.get_width() / 2, value), ha="center", va="bottom", fontsize=8, color=NAVY)

    ax.tick_params(axis="x", labelrotation=25 if len(labels) > 8 else 0)
    frame(ax, meta, graf_range)
    fig.tight_layout(rect=(0, 0.04, 1, 0.96))
    output = out / f"{meta['id'].lower()}_qa.png"
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output


def contact_sheet(images: list[Path], out: Path) -> Path:
    cols = 3
    rows = math.ceil(len(images) / cols)
    fig, axes = plt.subplots(rows, cols, figsize=(15, rows * 3.2))
    axes = list(axes.flat) if hasattr(axes, "flat") else [axes]
    for ax, image_path in zip(axes, images):
        ax.imshow(plt.imread(image_path))
        ax.set_title(image_path.stem, fontsize=9, color=NAVY)
        ax.axis("off")
    for ax in axes[len(images) :]:
        ax.axis("off")
    fig.suptitle("BMOB3 v0.6 — contact sheet de QA (não é apresentação)", fontsize=14, color=NAVY, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.98))
    output = out / "_contact_sheet_v06_qa.png"
    fig.savefig(output, bbox_inches="tight", dpi=120)
    plt.close(fig)
    return output


def main() -> int:
    args = parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.load_workbook(args.workbook, data_only=True, read_only=False)
    graf = wb["GRAF"]
    meta = registry(graf)
    if len(meta) != 11:
        raise ValueError(f"Esperados 11 gráficos CHxx; encontrados {len(meta)}")

    outputs: list[Path] = []
    rendered_meta: list[dict] = []
    for ident in sorted(meta):
        headers, rows, graf_range = find_block(graf, ident)
        if not rows:
            raise ValueError(f"Bloco sem dados: {ident}")
        output = render_chart(meta[ident], headers, rows, graf_range, args.out)
        outputs.append(output)
        rendered_meta.append({**meta[ident], "file": output.name, "excel": graf_range, "rows": len(rows)})
        print(f"OK {ident}: {output.name} <- {graf_range}")

    sheet = contact_sheet(outputs, args.out)
    (args.out / "_meta_v06_qa.json").write_text(json.dumps(rendered_meta, ensure_ascii=False, indent=2), encoding="utf-8")
    index_lines = [
        "# QA visual do Modelo BMOB3 v0.6",
        "",
        "Arquivos de inspeção. Não são slides, apresentação, PDF ou material final de IC.",
        "",
        "| ID | Arquivo | Excel | Base | Status |",
        "|---|---|---|---|---|",
    ]
    index_lines.extend(f"| {x['id']} | `{x['file']}` | `{x['excel']}` | {x['basis']} | {x['status']} |" for x in rendered_meta)
    index_lines.extend(["", f"Contact sheet: `{sheet.name}`", ""])
    (args.out / "_INDEX_v06_QA.md").write_text("\n".join(index_lines), encoding="utf-8")
    print(f"OK contact sheet: {sheet}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
