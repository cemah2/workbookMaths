#!/usr/bin/env python
"""Animated figures of chapter M11 (used by Claude).

    python tools/chapters/anim_m11.py

Writes into chapitres/m11_logique_concentration/figures/:

* ``rayon_confiance_anim.gif`` : a coin of unknown bias (0,6) tossed again and again : the running mean, with the
  band given by Hoeffding at 95 % (radius √(ln(2/0,05) / (2n))) and, for comparison, the band of Tchebychev ; both
  shrink like 1/√n, Hoeffding's much faster to become useful (§6 of the fiche). The true value stays inside.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M11") / "figures"


def radius() -> None:
    rng = np.random.default_rng(11)
    p, n_max = 0.6, 2000
    draws = (rng.random(n_max) < p).astype(float)
    means = np.cumsum(draws) / np.arange(1, n_max + 1)
    ns = np.arange(1, n_max + 1)
    hoeff = np.sqrt(np.log(2 / 0.05) / (2 * ns))
    tcheb = np.sqrt(0.25 / (0.05 * ns))        # σ² ≤ 1/4 : P(|X̄ − p| ≥ t) ≤ 1/(4 n t²) = 0,05
    stops = [5, 10, 20, 40, 80, 150, 300, 600, 1000, 1500, 2000]

    def draw(fig, k):
        n = stops[k]
        ax = fig.subplots()
        ax.fill_between(ns[:n], means[:n] - tcheb[:n], means[:n] + tcheb[:n], color=C[2], alpha=0.15,
                        label="bande de Tchebychev à 95 %")
        ax.fill_between(ns[:n], means[:n] - hoeff[:n], means[:n] + hoeff[:n], color=C[0], alpha=0.3,
                        label="bande de Hoeffding à 95 % : rayon √(ln 40 / 2n)")
        ax.plot(ns[:n], means[:n], color=C[0], lw=1.8, label="moyenne observée")
        ax.axhline(p, color="black", ls="--", lw=1.2, label="la vraie probabilité 0,6")
        ax.set(xscale="log", xlim=(1, n_max), ylim=(-0.1, 1.3), xlabel="nombre de lancers n (échelle log)",
               ylabel="fréquence des piles")
        ax.set_title(f"n = {n} : moyenne {fr(means[n - 1], 3)}, rayon de Hoeffding {fr(hoeff[n - 1], 3)}, "
                     f"de Tchebychev {fr(tcheb[n - 1], 3)}", fontsize=10.5)
        ax.legend(fontsize=8.5, loc="upper right", ncol=2)
        fig.tight_layout()

    animate(OUT / "rayon_confiance_anim.gif", (9, 4.3), draw, len(stops), duration_ms=800, hold_last_ms=3000,
            hold_first_ms=1500)


def main() -> int:
    print("M11 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    radius()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
