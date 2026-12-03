#!/usr/bin/env python
"""Animated figures of chapter M13a (used by Claude).

    python tools/chapters/anim_m13a.py

Writes into chapitres/m13a_vraisemblance_logistique/figures/:

* ``vraisemblance_gaussienne.gif`` : the five journey durations of §1 (31, 24, 38, 29, 33 minutes) and a gaussian
  density that one moves (μ) and then widens or narrows (σ) : the density at each data point is a bar, the
  log-likelihood is the sum of the logs of the bars. On the right, the point (μ, σ²) travels on the level lines of
  the log-likelihood and ends at the maximum (31 ; 21,2).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("M13a") / "figures"
DATA = np.array([31.0, 24.0, 38.0, 29.0, 33.0])


def loglik(mu, var):
    return float(np.sum(-0.5 * np.log(2 * np.pi * var) - (DATA - mu) ** 2 / (2 * var)))


def vraisemblance() -> None:
    # the path : μ from 20 to 31 at σ = 8 ; then σ from 8 down to 3 ; then back up to σ = √21,2 ≈ 4,6
    path = []
    for t in np.linspace(0, 1, 16):
        path.append((20 + 11 * ease(t), 8.0))
    for t in np.linspace(0, 1, 12)[1:]:
        path.append((31.0, 8 - 5 * ease(t)))
    for t in np.linspace(0, 1, 8)[1:]:
        path.append((31.0, 3 + (np.sqrt(21.2) - 3) * ease(t)))
    n = len(path)
    mus = np.linspace(22, 40, 121)
    vars_ = np.linspace(4, 70, 121)
    MU, VAR = np.meshgrid(mus, vars_)
    LL = np.vectorize(loglik)(MU, VAR)
    x = np.linspace(10, 52, 400)

    def draw(fig, k):
        mu, sd = path[k]
        var = sd * sd
        ax = fig.add_subplot(1, 2, 1)
        dens = np.exp(-(x - mu) ** 2 / (2 * var)) / np.sqrt(2 * np.pi * var)
        ax.plot(x, dens, color=C[0], lw=2)
        ax.fill_between(x, dens, color=C[0], alpha=0.08)
        d_pts = np.exp(-(DATA - mu) ** 2 / (2 * var)) / np.sqrt(2 * np.pi * var)
        ax.vlines(DATA, 0, d_pts, color=C[1], lw=3)
        ax.plot(DATA, np.zeros_like(DATA), "o", color="black", ms=6, zorder=5)
        ax.plot(DATA, d_pts, "o", color=C[1], ms=5, zorder=6)
        ax.set(xlim=(10, 52), ylim=(0, 0.14), xlabel="durée du trajet (min)", ylabel="densité")
        ax.set_title(f"N(μ = {fr(mu, 1)} ; σ = {fr(sd, 1)}) sur les cinq durées\n"
                     f"ℓ = Σ ln(densité en xᵢ) = {fr(loglik(mu, var), 2)}", fontsize=10)
        ax2 = fig.add_subplot(1, 2, 2)
        cs = ax2.contour(MU, VAR, LL, levels=[-40, -30, -24, -20, -18, -16.5, -15.5, -15, -14.8], colors="#9a9893",
                         linewidths=0.9)
        ax2.clabel(cs, fmt=lambda v: fr(v, 1), fontsize=7)
        trail = np.array(path[: k + 1])
        ax2.plot(trail[:, 0], trail[:, 1] ** 2, color=C[1], lw=1.5, alpha=0.8)
        ax2.plot(mu, var, "o", color=C[1], ms=9, zorder=5)
        ax2.plot(31, 21.2, "*", color=C[2], ms=14, zorder=4, label="maximum : (31 ; 21,2)")
        ax2.set(xlim=(22, 40), ylim=(4, 70), xlabel="μ", ylabel="σ²")
        ax2.set_title("La log-vraisemblance ℓ(μ, σ²)\nles cinq points sont fixés, c'est la loi qui bouge", fontsize=10)
        ax2.legend(loc="lower right", fontsize=8.5)
        fig.tight_layout()

    animate(OUT / "vraisemblance_gaussienne.gif", (9.0, 4.4), draw, n, duration_ms=160, hold_last_ms=2500,
            hold_first_ms=1000)


def main() -> int:
    print("M13a animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    vraisemblance()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
