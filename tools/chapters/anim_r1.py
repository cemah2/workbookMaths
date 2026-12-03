#!/usr/bin/env python
"""Animated figures of chapter R1 (used by Claude).

    python tools/chapters/anim_r1.py

Writes into chapitres/r1_nombres_calcul/figures/:

* ``zoom_droite.gif`` : the number line zoomed ten times around 1/3, four times in a row : between two graduations
  there are always other numbers, a decimal with a finite number of digits (0,3 ; 0,33 ; 0,333) is never 1/3, and
  0,33 < 1/3 is read at the second zoom (§1 of the fiche).
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease

OUT = chapter_dir("R1") / "figures"
THIRD = 1 / 3


def fmt(v: float, digits: int) -> str:
    return f"{v:.{digits}f}".replace(".", ",").replace("-", "−")


def zoom() -> None:
    # windows: centre and half-width, each ten times narrower; the camera glides between them
    windows = [(0.0, 10.0), (0.5, 0.5), (0.35, 0.05), (0.335, 0.005), (0.3335, 0.0005)]
    per = 14
    frames = []
    for i in range(len(windows) - 1):
        (c0, w0), (c1, w1) = windows[i], windows[i + 1]
        for t in np.linspace(0, 1, per, endpoint=False):
            e = ease(t)
            # zoom geometrically in width, linearly in centre
            frames.append((c0 + e * (c1 - c0), w0 * (w1 / w0) ** e, i + e))
    frames.append((*windows[-1], len(windows) - 1))
    for _ in range(6):
        frames.append(frames[-1])
    markers = [(THIRD, "1/3", C[3]), (0.33, "0,33", C[0]), (0.3, "0,3", C[0]), (0.333, "0,333", C[0]),
               (0.0, "0", "0.3"), (1.0, "1", "0.3"), (2 ** 0.5, "√2", C[2]), (-0.75, "−0,75", C[2]),
               (0.5, "1/2", C[2]), (0.25, "1/4", C[2])]

    def draw(fig, k):
        centre, half, stage = frames[k]
        lo, hi = centre - half, centre + half
        ax = fig.subplots()
        ax.set_axis_off()
        ax.set(xlim=(lo, hi), ylim=(-1.6, 1.6))
        ax.annotate("", xy=(hi, 0), xytext=(lo, 0), arrowprops={"arrowstyle": "-|>", "lw": 1.6, "color": "0.2"})
        # graduations: big ticks every half-decade of the window width, small ticks five times finer
        big = 10 ** np.floor(np.log10(4 * half)) / 2
        small = big / 5
        digits = max(0, int(-np.floor(np.log10(big))))
        i0, i1 = int(np.ceil(lo / small)), int(np.floor(hi / small))
        for i in range(i0, i1 + 1):
            x = i * small
            is_big = i % 5 == 0
            ax.plot([x, x], [-0.18 if is_big else -0.1, 0.18 if is_big else 0.1], color="0.2", lw=1.2 if is_big else 0.8)
            if is_big:
                ax.text(x, -0.42, fmt(x, digits), ha="center", va="top", fontsize=9, color="0.25")
        for x, label, colour in markers:
            visible = lo <= x <= hi and (label == "1/3" or abs(x - THIRD) >= 0.03 * half)
            if visible:
                ax.plot([x], [0], "o", color=colour, ms=9 if label == "1/3" else 7, zorder=5)
                ax.text(x, 0.45 if label == "1/3" else 0.95, label, ha="center",
                        fontsize=12 if label == "1/3" else 10.5, color=colour,
                        fontweight="bold" if label == "1/3" else None)
        titles = ["De −10 à 10 : 1/3 est tout près de 0", "De 0 à 1 : 1/3 est entre 0,3 et 0,4",
                  "De 0,3 à 0,4 : 0,33 est à gauche de 1/3, donc 0,33 < 1/3",
                  "De 0,33 à 0,34 : 1/3 est entre 0,333 et 0,334", "De 0,333 à 0,334 : et ainsi de suite, sans fin"]
        ax.set_title(f"Zoom × 10 autour de 1/3 = 0,3333… — {titles[min(int(round(stage)), 4)]}", fontsize=10.5)
        ax.text(lo + 0.02 * (hi - lo), -1.35, f"fenêtre : de {fmt(lo, digits)} à {fmt(hi, digits)}", fontsize=9, color="0.4")
        fig.tight_layout()

    animate(OUT / "zoom_droite.gif", (9.5, 2.6), draw, len(frames), duration_ms=120, hold_last_ms=2500, hold_first_ms=1500)


def main() -> int:
    print("R1 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    zoom()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
