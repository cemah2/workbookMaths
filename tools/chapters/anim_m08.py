#!/usr/bin/env python
"""Animated figures of chapter M08 (used by Claude).

    python tools/chapters/anim_m08.py

Writes into chapitres/m08_tests/figures/:

* ``permutation_anim.gif`` : the fertilizer test of §3 as a film : the nine heights, re-dealt at random between
  « engrais » (5) and « témoin » (4), the difference of means of each deal added to a histogram ; after a dozen
  deals seen one by one, the 126 possible deals at once, with the observed 1,6 cm in the tail and the p-value.
* ``erreurs_types.gif`` : the two kinds of error of a test with a threshold : under H₀ (left bell) the statistic
  rarely exceeds the threshold (α, the type I error) ; under H₁ (right bell) it often does (the power, 1 − β).
  The threshold glides : lowering α raises β. A continuous picture of §4.
"""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import numpy as np
from matplotlib.ticker import MaxNLocator
from scipy import stats

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M08") / "figures"
ENGRAIS = [14.2, 15.1, 13.8, 16.0, 15.4]
TEMOIN = [13.1, 12.6, 14.0, 13.5]


def permutation() -> None:
    values = np.array(ENGRAIS + TEMOIN)
    observed = np.mean(ENGRAIS) - np.mean(TEMOIN)
    all_diffs = []
    for idx in combinations(range(9), 5):
        mask = np.zeros(9, bool)
        mask[list(idx)] = True
        all_diffs.append(values[mask].mean() - values[~mask].mean())
    all_diffs = np.array(all_diffs)
    rng = np.random.default_rng(8)
    deals = [rng.permutation(9) for _ in range(12)]
    frames = [("obs", None)] + [("deal", j) for j in range(len(deals))] + [("all", None)] * 2
    bins = np.arange(-2.05, 2.15, 0.1)

    def draw(fig, k):
        stage, j = frames[k]
        deal = deals[j] if stage == "deal" else None
        top, bottom = fig.subplots(2, 1, height_ratios=[1, 1.6])
        top.set_axis_off()
        top.set(xlim=(12, 16.6), ylim=(-0.5, 1.5))
        order = np.arange(9) if stage == "obs" else (deal if stage == "deal" else np.arange(9))
        groups = ["engrais"] * 5 + ["témoin"] * 4
        labels = {}
        for pos, i in enumerate(order):
            labels[i] = groups[pos]
        for i, v in enumerate(values):
            colour = C[2] if labels[i] == "engrais" else C[1]
            top.plot(v, 0.5, "o", color=colour, ms=14, alpha=0.9)
            top.text(v, 0.95, fr(v, 1), ha="center", fontsize=9)
        e = values[[i for i in range(9) if labels[i] == "engrais"]].mean()
        t = values[[i for i in range(9) if labels[i] == "témoin"]].mean()
        top.plot([e, e], [0.15, 0.85], color=C[2], lw=2)
        top.plot([t, t], [0.15, 0.85], color=C[1], lw=2)
        top.text(12.05, 1.3, {"obs": "La répartition observée : engrais (vert) et témoin (orange)",
                              "deal": "Une répartition au hasard des mêmes 9 hauteurs (sous H₀, toutes se valent)",
                              "all": "Les 126 répartitions possibles"}[stage], fontsize=10.5)
        top.text(12.05, -0.35, f"moyenne engrais {fr(e, 2)} − moyenne témoin {fr(t, 2)} = {fr(e - t, 2)} cm",
                 fontsize=10, color="0.25")
        if stage == "obs":
            shown = np.array([])
        elif stage == "deal":
            shown = np.array([values[d[:5]].mean() - values[d[5:]].mean() for d in deals[: j + 1]])
        else:
            shown = all_diffs
        bottom.hist(shown, bins=bins, color=C[0], alpha=0.7)
        bottom.axvline(observed, color="black", lw=2)
        bottom.text(observed + 0.05, bottom.get_ylim()[1] * 0.85 if len(shown) else 0.8, f"observé : {fr(observed, 1)} cm",
                    fontsize=10)
        if stage == "all":
            extreme = all_diffs >= observed - 1e-9
            bottom.hist(all_diffs[extreme], bins=bins, color=C[3], alpha=0.9)
            bottom.set_title(f"Loi nulle exacte : {int(extreme.sum())} répartitions sur 126 donnent un écart ≥ {fr(observed, 1)} : "
                             f"p = {int(extreme.sum())}/126 ≈ {fr(extreme.mean(), 3)} (unilatérale)", fontsize=10.5)
        else:
            bottom.set_title(f"Les écarts de moyennes des répartitions tirées : {len(shown)} jusqu'ici", fontsize=10.5)
        bottom.set(xlim=(-2.1, 2.1), xlabel="écart des moyennes (cm)", ylabel="nombre de répartitions")
        bottom.yaxis.set_major_locator(MaxNLocator(integer=True))
        fig.tight_layout()

    animate(OUT / "permutation_anim.gif", (9, 6.0), draw, len(frames), duration_ms=900, hold_last_ms=4000,
            hold_first_ms=2000)


def errors() -> None:
    delta = 2.2
    thresholds = list(np.linspace(0.3, 3.2, 30)) + list(np.linspace(3.2, 1.645, 20))
    x = np.linspace(-3.5, 6, 500)

    def draw(fig, k):
        c = thresholds[k]
        ax = fig.subplots()
        f0, f1 = stats.norm(0, 1).pdf(x), stats.norm(delta, 1).pdf(x)
        ax.plot(x, f0, color=C[0], lw=2, label="sous H₀ (rien ne se passe)")
        ax.plot(x, f1, color=C[1], lw=2, label=f"sous H₁ (un effet de {fr(delta, 1)})")
        ax.fill_between(x, f0, where=x >= c, color=C[3], alpha=0.5, label="α : rejeter H₀ à tort (type I)")
        ax.fill_between(x, f1, where=x < c, color=C[2], alpha=0.35, label="β : garder H₀ à tort (type II)")
        ax.axvline(c, color="black", lw=1.5)
        alpha, beta = 1 - stats.norm.cdf(c), stats.norm(delta, 1).cdf(c)
        ax.text(c + 0.08, 0.41, f"seuil = {fr(c, 2)}", fontsize=10)
        ax.set(xlim=(-3.5, 6), ylim=(0, 0.46), xlabel="la statistique de test", ylabel="densité")
        ax.set_title(f"α = {fr(100 * alpha, 1)} %   β = {fr(100 * beta, 1)} %   puissance 1 − β = {fr(100 * (1 - beta), 1)} %",
                     fontsize=11)
        ax.legend(fontsize=8.5, loc="upper left")
        fig.tight_layout()

    animate(OUT / "erreurs_types.gif", (9, 4.2), draw, len(thresholds), duration_ms=110, hold_last_ms=3000,
            hold_first_ms=1200)


def main() -> int:
    print("M08 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    permutation()
    errors()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
