#!/usr/bin/env python
"""Animated figures of chapter M02c (used by Claude).

    python tools/chapters/anim_m02c.py

Writes into chapitres/m02c_echantillons_estimation/figures/:

* ``tcl_n.gif`` : the central limit theorem, n growing. The law of one draw is the very skewed law of the static figure
  ``tcl.png`` (0 with probability 0,9 ; 10 with probability 0,1 ; mean 1, standard deviation 3). For each n, the
  histogram of the means of n draws (40 000 samples) and the normal law N(1, 3/√n) that the theorem announces.
* ``lgn_trajectoires.gif`` : the law of large numbers as a film: the running mean of a growing number of dice
  throws, for five different sequences, all drawn towards 3,5.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from scipy import stats

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M02c") / "figures"


def clt() -> None:
    rng = np.random.default_rng(2)
    mu, sigma = 1.0, 3.0
    ns = [1, 2, 3, 4, 5, 7, 10, 15, 20, 30, 50, 75, 100, 150, 200]
    samples = {n: (rng.random((40_000, n)) < 0.1).mean(axis=1) * 10 for n in ns}

    def draw(fig, k):
        n = ns[k]
        ax = fig.subplots()
        means = samples[n]
        values, counts = np.unique(means, return_counts=True)
        width = 10 / n
        ax.bar(values, counts / len(means) / width, width=width * 0.9, color=C[0], alpha=0.6,
               label=f"moyenne de n = {n} tirage{'s' if n > 1 else ''} (40 000 échantillons)")
        sd = sigma / math.sqrt(n)
        xs = np.linspace(mu - 4 * sd, mu + 4 * sd, 300)
        ax.plot(xs, stats.norm(mu, sd).pdf(xs), color="black", lw=1.6, label=f"N(1 ; (3/√n)²), écart type {fr(sd, 2)}")
        lo, hi = (-2, 12) if n <= 3 else (mu - 4.2 * sd, mu + 4.2 * sd)
        ax.set(xlim=(lo, hi), xlabel="moyenne de n tirages", ylabel="densité (histogramme)")
        ax.set_title(f"n = {n} : la loi de la moyenne se resserre autour de 1 et prend la forme d'une cloche",
                     fontsize=10.5)
        ax.legend(fontsize=9, loc="upper left")
        fig.tight_layout()

    animate(OUT / "tcl_n.gif", (8.5, 4.2), draw, len(ns), duration_ms=800, hold_last_ms=2500, hold_first_ms=1600)


def lln() -> None:
    rng = np.random.default_rng(7)
    n_max, n_paths = 600, 5
    throws = rng.integers(1, 7, size=(n_paths, n_max))
    running = np.cumsum(throws, axis=1) / np.arange(1, n_max + 1)
    checkpoints = [3, 6, 10, 15, 25, 40, 60, 90, 130, 180, 250, 330, 420, 520, 600]

    def draw(fig, k):
        n = checkpoints[k]
        ax = fig.subplots()
        ax.axhline(3.5, color="black", lw=1.3, ls="--", label="l'espérance 3,5")
        for j in range(n_paths):
            ax.plot(np.arange(1, n + 1), running[j, :n], color=C[j], lw=1.4, alpha=0.9)
            ax.plot(n, running[j, n - 1], "o", color=C[j], ms=5)
        ax.set(xlim=(1, n_max), ylim=(1, 6), xlabel="nombre de lancers n (échelle logarithmique)",
               ylabel="moyenne des n premiers lancers", xscale="log")
        ax.set_title(f"Loi des grands nombres : après {n} lancers, cinq moyennes entre {fr(running[:, n - 1].min(), 2)} "
                     f"et {fr(running[:, n - 1].max(), 2)}", fontsize=10.5)
        ax.legend(fontsize=9, loc="upper right")
        fig.tight_layout()

    animate(OUT / "lgn_trajectoires.gif", (8.5, 4), draw, len(checkpoints), duration_ms=500, hold_last_ms=2500)


def main() -> int:
    print("M02c animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    clt()
    lln()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
