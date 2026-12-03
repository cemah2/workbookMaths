#!/usr/bin/env python
"""Animated figures of chapter M25b (used by Claude).

    python tools/chapters/anim_m25b.py

Writes into chapitres/m25b_variables_latentes/figures/:

* ``em_melange.gif`` : the EM algorithm of §4 on 80 morning temperatures drawn from the station model of §3,
  (1/4) N(11, 4) + (3/4) N(3, 9), from a poor start (μ = 9 and 3, σ = 4 and 4, π = ½ : two wide, overlapping components). The E step colours each
  temperature by its responsibility r₁(x) ; the M step moves the two gaussians to the weighted means and variances ;
  the log-likelihood on the right never goes down.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M25b") / "figures"


def em() -> None:
    rng = np.random.default_rng(25)
    n_pts = 80
    z = rng.random(n_pts) < 0.25
    x = np.where(z, rng.normal(11, 2, n_pts), rng.normal(3, 3, n_pts))
    pis, mus, sds = np.array([0.5, 0.5]), np.array([9.0, 3.0]), np.array([4.0, 4.0])

    def dens(xx, mu, sd):
        return np.exp(-(xx - mu) ** 2 / (2 * sd ** 2)) / (sd * np.sqrt(2 * np.pi))

    states, lls = [], []
    for _ in range(20):
        w = np.column_stack([pis[j] * dens(x, mus[j], sds[j]) for j in range(2)])
        ll = float(np.log(w.sum(axis=1)).sum())
        r = w / w.sum(axis=1, keepdims=True)
        states.append(("E", pis.copy(), mus.copy(), sds.copy(), r.copy(), ll))
        nk = r.sum(axis=0)
        mus = (r * x[:, None]).sum(axis=0) / nk
        sds = np.sqrt((r * (x[:, None] - mus) ** 2).sum(axis=0) / nk)
        pis = nk / n_pts
        states.append(("M", pis.copy(), mus.copy(), sds.copy(), r.copy(), ll))
        lls.append(ll)
    grid = np.linspace(-6, 18, 400)

    def draw(fig, k):
        step, pi_, mu_, sd_, r, ll = states[k]
        it = k // 2
        ax = fig.add_subplot(1, 2, 1)
        for j in range(2):
            ax.plot(grid, pi_[j] * dens(grid, mu_[j], sd_[j]), color=C[j], lw=2, label=f"{fr(pi_[j], 2)} · N({fr(mu_[j], 1)} ; {fr(sd_[j], 1)}²)")
        mix = sum(pi_[j] * dens(grid, mu_[j], sd_[j]) for j in range(2))
        ax.plot(grid, mix, color="black", lw=1.2, ls="--", label="le mélange")
        colours = [(r[i, 0] * np.array([0.165, 0.47, 0.84]) + r[i, 1] * np.array([0.92, 0.41, 0.2])) for i in range(n_pts)]
        jitter = (np.arange(n_pts) % 7) * 0.004
        ax.scatter(x, -0.012 - jitter, s=22, c=colours, edgecolor="none")
        ax.set(xlim=(-6, 18), ylim=(-0.05, 0.2), xlabel="température du matin (°C)", ylabel="densité")
        ax.legend(loc="upper right", fontsize=8)
        what = ("pas E : chaque température colorée par sa responsabilité r₁(x)\n(bleu : composante 1, orange : composante 2)"
                if step == "E" else "pas M : chaque composante va à la moyenne et à la variance\npondérées par ses responsabilités")
        ax.set_title(f"Itération {it} · {what}", fontsize=9)
        ax = fig.add_subplot(1, 2, 2)
        shown = lls[: it + (1 if step == "M" else 1)]
        ax.plot(range(len(shown)), shown, "-o", color=C[2], ms=4)
        ax.set(xlim=(-0.5, 20), ylim=(min(lls) - 1, max(lls) + 1), xlabel="itération", ylabel="log-vraisemblance ℓ")
        ax.set_title(f"ℓ = {fr(ll, 2)}\nla log-vraisemblance ne descend jamais (§4)", fontsize=9.5)
        fig.tight_layout()

    animate(OUT / "em_melange.gif", (10.0, 4.0), draw, len(states), duration_ms=450, hold_last_ms=2800, hold_first_ms=1200)


def main() -> int:
    print("M25b animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    em()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
