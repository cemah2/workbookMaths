#!/usr/bin/env python
"""The « carte du chapitre » of every fiche : one SVG per chapter, drawn from the syllabus data (used by Claude).

    python tools/visuels/cartes_chapitre.py            # writes chapitres/<dir>/figures/carte_chapitre.svg (49 files)
    python tools/visuels/cartes_chapitre.py --check    # exit 1 if a file differs from what the data gives

Three columns, to see a chapter before reading it :

* left, **ce que tu réutilises** : the chapters whose notions this one requires (``requires`` of the syllabus), the
  most used first, with one or two of the notions ;
* centre, **les sections** of the fiche, in order ;
* right, **où ça resservira** : the later chapters that require notions taught here, with the notion.

Colours follow the four threads of ``cartes.py`` (``TRACKS``). Pure SVG written by hand : no Graphviz needed, the
text is real text (searchable, zoomable), and GitHub displays the file in the fiche like a PNG.
"""

from __future__ import annotations

import collections
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "visuels"))
sys.path.insert(0, str(ROOT / "src"))

import cartes  # noqa: E402
import syllabus  # noqa: E402
from wbm import chapters  # noqa: E402

W = 1000
COL = {"left": (20, 290), "mid": (340, 660), "right": (710, 980)}
ROW_H = 58
TOP = 64
GREY = ("#8a8884", "#f3f2ee")
SKIP = [c for c in cartes.OUTSIDE if c != "R0"]      # R0 has a fiche and gets a card ; exams, POS and PS do not


def colour_of(cid: str) -> tuple[str, str]:
    name = cartes.track_of().get(cid)
    if not name:
        return GREY
    t = cartes.TRACKS[name]
    return t["color"], t["light"]


def cut(text: str, n: int) -> str:
    text = text.split(" (")[0].strip()
    return text if len(text) <= n else text[: n - 1].rstrip(" ,;") + "…"


def wrap(text: str, n: int, max_lines: int = 2) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = cut(lines[-1], n - 1) + ("…" if not lines[-1].endswith("…") else "")
    return lines


def folder_of(cid: str) -> Path:
    prefix = cid.lower() + "_"
    return next(p for p in (ROOT / "chapitres").iterdir() if p.is_dir() and p.name.startswith(prefix))


def card_data(cid: str, data: dict) -> dict:
    ch = data[cid]
    sections = [(num, title) for num, title in ch.get("sections", [])]
    # left : prerequisite chapters, by number of notions
    needs: dict[str, list[str]] = collections.OrderedDict()
    for notion, src in ch.get("requires", []):
        if src.startswith("IA:") or src in SKIP or src == cid:
            continue
        needs.setdefault(src, []).append(notion)
    left = sorted(needs.items(), key=lambda kv: (-len(kv[1]), chapters.CHAPTER_ORDER.index(kv[0])))[:6]
    # right : later chapters that require this one
    used: dict[str, list[str]] = collections.OrderedDict()
    for other, oc in data.items():
        if other == cid or other in SKIP:
            continue
        for notion, src in oc.get("requires", []):
            if src == cid:
                used.setdefault(other, []).append(notion)
    right = sorted(used.items(), key=lambda kv: (-len(kv[1]), chapters.CHAPTER_ORDER.index(kv[0])))[:6]
    return {"sections": sections, "left": left, "right": right, "title": chapters.TITLES[cid]}


def svg(cid: str, d: dict) -> str:
    n_rows = max(len(d["sections"]), len(d["left"]), len(d["right"]), 1)
    height = TOP + n_rows * ROW_H + 24
    col, light = colour_of(cid)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" '
           f'font-family="Helvetica, Arial, sans-serif" font-size="12.5">',
           '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
           '<path d="M 0 0 L 10 5 L 0 10 z" fill="#9a9893"/></marker></defs>',
           f'<rect width="{W}" height="{height}" fill="#fcfcfb" rx="12"/>',
           f'<text x="{W / 2}" y="26" text-anchor="middle" font-size="16" font-weight="bold" fill="#0b0b0b">'
           f'Carte du chapitre {html.escape(cid)} · {html.escape(d["title"])}</text>',
           f'<text x="{(COL["left"][0] + COL["left"][1]) / 2}" y="50" text-anchor="middle" font-size="12" fill="#52514e" '
           f'font-weight="bold">CE QUE TU RÉUTILISES</text>',
           f'<text x="{(COL["mid"][0] + COL["mid"][1]) / 2}" y="50" text-anchor="middle" font-size="12" fill="{col}" '
           f'font-weight="bold">LES SECTIONS, DANS L\'ORDRE</text>',
           f'<text x="{(COL["right"][0] + COL["right"][1]) / 2}" y="50" text-anchor="middle" font-size="12" fill="#52514e" '
           f'font-weight="bold">OÙ ÇA RESSERVIRA</text>']

    def box(x0, x1, y, stroke, fill, lines, bold_first=False, dashed=False):
        h = ROW_H - 10
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        out.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" '
                   f'stroke-width="1.4"{dash}/>')
        ty = y + 18 if len(lines) > 1 else y + h / 2 + 4
        for i, line in enumerate(lines):
            weight = ' font-weight="bold"' if (bold_first and i == 0) else ""
            size = ' font-size="11"' if i > 0 else ""
            out.append(f'<text x="{x0 + 10}" y="{ty + i * 15}" fill="#0b0b0b"{weight}{size}>{html.escape(line)}</text>')

    # centre : the sections
    mx0, mx1 = COL["mid"]
    mid_y = {}
    for i, (num, title) in enumerate(d["sections"]):
        y = TOP + i * ROW_H
        mid_y[i] = y
        box(mx0, mx1, y, col, light, wrap(f"{num} · {title}", 44), bold_first=False)
        if i:
            out.append(f'<line x1="{(mx0 + mx1) / 2}" y1="{y - 10}" x2="{(mx0 + mx1) / 2}" y2="{y - 1}" '
                       f'stroke="{col}" stroke-width="1.4" marker-end="url(#a)"/>')
    # left : prerequisites
    lx0, lx1 = COL["left"]
    for i, (src, notions) in enumerate(d["left"]):
        y = TOP + i * ROW_H
        c, l = colour_of(src)
        lines = [f"{src} · {cut(chapters.TITLES.get(src, src), 30)}"] + wrap(", ".join(cut(n, 40) for n in notions[:2]), 42, 1)
        box(lx0, lx1, y, c, l, lines, bold_first=True)
        out.append(f'<line x1="{lx1}" y1="{y + 24}" x2="{mx0 - 2}" y2="{TOP + 24}" stroke="#bdbbb4" '
                   f'stroke-width="1.1" marker-end="url(#a)" opacity="0.8"/>')
    # right : later uses
    rx0, rx1 = COL["right"]
    last_mid = TOP + (len(d["sections"]) - 1) * ROW_H + 24 if d["sections"] else TOP + 24
    for i, (other, notions) in enumerate(d["right"]):
        y = TOP + i * ROW_H
        c, l = colour_of(other)
        lines = [f"{other} · {cut(chapters.TITLES.get(other, other), 30)}"] + wrap(", ".join(cut(n, 40) for n in notions[:2]), 42, 1)
        box(rx0, rx1, y, c, l, lines, bold_first=True, dashed=True)
        out.append(f'<line x1="{mx1 + 2}" y1="{last_mid}" x2="{rx0}" y2="{y + 24}" stroke="#bdbbb4" '
                   f'stroke-width="1.1" marker-end="url(#a)" opacity="0.8"/>')
    if not d["left"]:
        out.append(f'<text x="{(lx0 + lx1) / 2}" y="{TOP + 30}" text-anchor="middle" fill="#8a8884" font-style="italic">'
                   f'aucun prérequis : on part de zéro</text>')
    if not d["right"]:
        out.append(f'<text x="{(rx0 + rx1) / 2}" y="{TOP + 30}" text-anchor="middle" fill="#8a8884" font-style="italic">'
                   f'(chapitre terminal)</text>')
    out.append(f'<text x="{W - 16}" y="{height - 8}" text-anchor="end" font-size="10" fill="#9a9893">'
               f'générée depuis le syllabus · tools/visuels/cartes_chapitre.py</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def all_cards() -> dict[str, tuple[Path, str]]:
    data = syllabus.load()
    result = {}
    for cid in chapters.CHAPTER_ORDER:
        if cid in SKIP or cid not in data:
            continue
        path = folder_of(cid) / "figures" / "carte_chapitre.svg"
        result[cid] = (path, svg(cid, card_data(cid, data)))
    return result


def main() -> int:
    cards = all_cards()
    if "--check" in sys.argv:
        stale = [cid for cid, (path, text) in cards.items()
                 if not path.exists() or path.read_text(encoding="utf-8") != text]
        print("cartes de chapitre :", "à jour" if not stale else f"à régénérer ({', '.join(stale)})")
        return 1 if stale else 0
    for cid, (path, text) in cards.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"  {len(cards)} cartes de chapitre écrites (chapitres/<dir>/figures/carte_chapitre.svg)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
