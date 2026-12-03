#!/usr/bin/env python
"""Animated figures of chapter MB8 (used by Claude).

    python tools/chapters/anim_mb8.py

Writes into chapitres/mb8_gradient_politique/figures/:

* ``score_moyenne_nulle.gif`` : for X ~ N(μ, σ²) with μ = 5 and σ = 2 known, the score s(x) = ∂ ln p(x ; μ)/∂μ =
  (x − μ)/σ² is a straight line ; samples fall one after the other, each with its score ; the running mean of the
  scores goes to 0 and the running mean of their squares to the Fisher information 1/σ² = 0,25 (§1).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("MB8") / "figures"
MU, SD = 5.0, 2.0


def score() -> None:
    rng = np.random.default_rng(8)
    n_max = 400
    xs = rng.normal(MU, SD, n_max)
    sc = (xs - MU) / SD ** 2
    counts = [1, 2, 3, 5, 8, 12, 18, 25, 35, 50, 70, 100, 140, 200, 280, 400]
    grid = np.linspace(-2, 12, 300)
    means = np.cumsum(sc) / np.arange(1, n_max + 1)
    sq = np.cumsum(sc ** 2) / np.arange(1, n_max + 1)

    def draw(fig, k):
        n = counts[k]
        ax = fig.add_subplot(1, 2, 1)
        dens = np.exp(-(grid - MU) ** 2 / (2 * SD ** 2)) / (SD * np.sqrt(2 * np.pi))
        ax.plot(grid, dens, color=C[0], lw=2, label="densité p(x ; μ)")
        ax.fill_between(grid, dens, color=C[0], alpha=0.08)
        ax2 = ax.twinx()
        ax2.plot(grid, (grid - MU) / SD ** 2, color=C[1], lw=2, label="score s(x) = (x − μ)/σ²")
        ax2.axhline(0, color="#9a9893", lw=0.8)
        pts = xs[:n]
        ax2.scatter(pts, (pts - MU) / SD ** 2, s=18, color=np.where((pts - MU) > 0, C[2], C[3]), zorder=5, alpha=0.8)
        ax.set(xlim=(-2, 12), ylim=(0, 0.25), xlabel="x", ylabel="densité")
        ax2.set(ylim=(-1.9, 1.9), ylabel="score")
        ax.set_title(f"{n} tirage{'s' if n > 1 else ''} de N(5 ; 2²) et leurs scores\n(positif à droite de μ, négatif à gauche)", fontsize=9.5)
        h1, l1 = ax.get_legend_handles_labels()
        h2, l2 = ax2.get_legend_handles_labels()
        ax.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=8)
        ax = fig.add_subplot(1, 2, 2)
        ax.plot(range(1, n + 1), means[:n], color=C[2], lw=1.8, label="moyenne des scores → 0")
        ax.plot(range(1, n + 1), sq[:n], color=C[3], lw=1.8, label="moyenne des scores² → I(μ) = 1/σ² = 0,25")
        ax.axhline(0, color="#9a9893", lw=0.8)
        ax.axhline(0.25, color=C[3], ls="--", lw=1)
        ax.set(xscale="log", xlim=(1, n_max), ylim=(-1.2, 1.0), xlabel="nombre de tirages n (échelle log)")
        ax.set_title(f"après {n} tirage{'s' if n > 1 else ''} : moyenne des scores {fr(means[n - 1], 3)},\nmoyenne de leurs carrés {fr(sq[n - 1], 3)}", fontsize=9.5)
        ax.legend(loc="upper right", fontsize=8)
        fig.tight_layout()

    animate(OUT / "score_moyenne_nulle.gif", (10.0, 4.0), draw, len(counts), duration_ms=500, hold_last_ms=2800, hold_first_ms=1000)


def main() -> int:
    print("MB8 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    score()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
