#!/usr/bin/env python
"""Animated figures of chapter M14 (used by Claude).

    python tools/chapters/anim_m14.py

Writes into chapitres/m14_ensembles/figures/:

* ``queue_binomiale_anim.gif`` : the law B(n ; 0,25) while n grows from 5 to 200, with the tail P(X ≥ 0,4 n) coloured ;
  on the right, that tail in logarithmic scale, built point by point, with the Hoeffding bound e^(−0,045 n) and the
  Chernoff bound e^(−0,0541 n) of §1 : three straight lines, the tail falls exponentially fast.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy import stats

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M14") / "figures"
P, A = 0.25, 0.4
KL = A * np.log(A / P) + (1 - A) * np.log((1 - A) / (1 - P))   # ≈ 0,0541


def queue() -> None:
    ns = [5, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200]
    grid = np.arange(5, 201, 5)            # 0,4 n entier : la queue exacte est lisse
    tail = np.array([stats.binom.sf(np.ceil(A * m) - 1, m, P) for m in grid])

    def draw(fig, k):
        m = ns[k]
        ax = fig.add_subplot(1, 2, 1)
        xs = np.arange(0, m + 1)
        pmf = stats.binom.pmf(xs, m, P)
        thr = np.ceil(A * m)
        cols = [C[1] if x >= thr else C[0] for x in xs]
        ax.bar(xs / m, pmf, width=0.8 / m, color=cols)
        ax.axvline(A, color="black", ls="--", lw=1.2)
        tail_m = stats.binom.sf(thr - 1, m, P)
        ax.set(xlim=(0, 1), xlabel="X / n (part de succès)", ylabel="P(X = k)")
        ax.set_title(f"B(n = {m} ; 0,25) : P(X ≥ 0,4 n) = {fr(100 * tail_m, 2 if tail_m > 0.01 else 4)} %", fontsize=10)
        ax.text(A + 0.02, ax.get_ylim()[1] * 0.9, "0,4 n", fontsize=9)
        ax2 = fig.add_subplot(1, 2, 2)
        ax2.plot(grid, np.exp(-2 * (A - P) ** 2 * grid), color=C[2], lw=1.6, label="Hoeffding : e^(−0,045 n)")
        ax2.plot(grid, np.exp(-KL * grid), color=C[3], lw=1.6, label="Chernoff : e^(−0,0541 n)")
        sel = grid <= m
        ax2.plot(grid[sel], tail[sel], color=C[1], lw=2.2, label="la queue exacte P(X ≥ 0,4 n)")
        ax2.plot(m, tail_m, "o", color=C[1], ms=8)
        ax2.set(yscale="log", xlim=(0, 205), ylim=(1e-6, 1.5), xlabel="n", ylabel="probabilité (échelle log)")
        ax2.set_title("P(X ≥ 0,4 n) en échelle log : une droite,\ndonc une décroissance exponentielle", fontsize=10)
        ax2.legend(loc="lower left", fontsize=8.5)
        fig.tight_layout()

    animate(OUT / "queue_binomiale_anim.gif", (9.0, 4.2), draw, len(ns), duration_ms=500, hold_last_ms=2500,
            hold_first_ms=1200)


def main() -> int:
    print("M14 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    queue()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
