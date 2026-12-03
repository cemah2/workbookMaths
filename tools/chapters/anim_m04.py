#!/usr/bin/env python
"""Animated figures of chapter M04 (used by Claude).

    python tools/chapters/anim_m04.py

Writes into chapitres/m04_bayes_beta/figures/:

* ``beta_mise_a_jour.gif`` : the printer of the fiche. The belief on its failure rate θ starts at Beta(2, 8) and is
  updated print after print (a fixed sequence of 48 prints with 8 failures, drawn once with a seed): a failure adds 1
  to a, a success adds 1 to b. The curve narrows and settles near the observed rate; the ticks below the axis show
  the mean of the posterior and the maximum of likelihood (failures / n).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy import stats

from anim_kit import C, animate, chapter_dir, fr, wbplot

OUT = chapter_dir("M04") / "figures"


def updates() -> None:
    rng = np.random.default_rng(416)
    outcomes = (rng.random(48) < 1 / 6).astype(int)        # 1 = failure
    outcomes[:12] = [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0]   # a readable start: failures at prints 3 and 8
    a0, b0 = 2, 8
    x = np.linspace(0, 0.6, 600)
    stages = list(range(0, 13)) + [16, 20, 24, 30, 36, 42, 48]
    n_fail_total = int(outcomes.sum())
    y_max = 1.15 * stats.beta(a0 + n_fail_total, b0 + 48 - n_fail_total).pdf(x).max()

    def draw(fig, k):
        n = stages[k]
        fails = int(outcomes[:n].sum())
        a, b = a0 + fails, b0 + n - fails
        law = stats.beta(a, b)
        top, bottom = fig.subplots(2, 1, height_ratios=[4, 1])
        top.plot(x, stats.beta(a0, b0).pdf(x), color="0.6", lw=1.4, ls="--", label=f"a priori Beta({a0}, {b0})")
        top.plot(x, law.pdf(x), color=C[1], lw=2.4, label=f"a posteriori Beta({a}, {b})")
        top.fill_between(x, law.pdf(x), color=C[1], alpha=0.12)
        if n:
            top.axvline(fails / n, color=C[2], lw=1.2, ls=":", label=f"taux observé {fails}/{n} = {fr(fails / n, 3)}")
        top.axvline(law.mean(), color=C[1], lw=1.2, ls="-.", label=f"moyenne a posteriori {fr(law.mean(), 3)}")
        top.set(xlim=(0, 0.6), ylim=(0, y_max), xlabel="θ, le taux d'échec de l'imprimante", ylabel="densité")
        top.set_title(f"Après {n} impression{'s' if n > 1 else ''} : {fails} échec{'s' if fails > 1 else ''}, "
                      f"{n - fails} réussite{'s' if n - fails > 1 else ''}", fontsize=11)
        top.legend(fontsize=8.5, loc="upper right")
        bottom.set_axis_off()
        bottom.set(xlim=(-0.5, 48.5), ylim=(0, 1))
        for i in range(48):
            seen = i < n
            colour = (wbplot.BAD if outcomes[i] else wbplot.GOOD) if seen else "0.9"
            bottom.add_patch(__import__("matplotlib").patches.Rectangle((i - 0.4, 0.3), 0.8, 0.5, color=colour))
        bottom.text(-0.5, 0.05, "les impressions, dans l'ordre : vert = réussie, rouge = ratée", fontsize=8.5,
                    color="0.35")
        fig.tight_layout()

    animate(OUT / "beta_mise_a_jour.gif", (8.5, 4.8), draw, len(stages), duration_ms=700, hold_last_ms=2500,
            hold_first_ms=1500)


def main() -> int:
    print("M04 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    updates()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
