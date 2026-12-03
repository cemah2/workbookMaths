#!/usr/bin/env python
"""Animated figures of chapter M25a (used by Claude).

    python tools/chapters/anim_m25a.py

Writes into chapitres/m25a_gaussienne/figures/:

* ``cholesky_echantillon.gif`` : 1 500 white-noise points ε ~ N(0, I₂) are carried by x = μ + L_t ε, where L_t goes
  from I to the Cholesky factor L of Σ (lines (16, 4) and (4, 10), μ = (2, −4), the example of §1) : the round cloud
  becomes the elliptic cloud of N(μ, Σ), and its 80 % and 98 % ellipses come with it. The sampling recipe of §2.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("M25a") / "figures"
MU = np.array([2.0, -4.0])
SIGMA = np.array([[16.0, 4.0], [4.0, 10.0]])
L = np.linalg.cholesky(SIGMA)


def cholesky() -> None:
    rng = np.random.default_rng(80)
    eps = rng.standard_normal((1500, 2))
    n = 30
    circle = np.column_stack([np.cos(np.linspace(0, 2 * np.pi, 200)), np.sin(np.linspace(0, 2 * np.pi, 200))])
    c80, c98 = np.sqrt(-2 * np.log(0.2)), np.sqrt(-2 * np.log(0.02))

    def draw(fig, k):
        t = ease(k / (n - 1))
        M = (1 - t) * np.eye(2) + t * L
        m = t * MU
        pts = eps @ M.T + m
        ax = fig.add_subplot()
        ax.scatter(pts[:, 0], pts[:, 1], s=5, color=C[0], alpha=0.35)
        for c, col in ((c80, C[1]), (c98, C[3])):
            e = (c * circle) @ M.T + m
            ax.plot(e[:, 0], e[:, 1], color=col, lw=1.8)
        ax.plot(*m, "+", color="black", ms=12, mew=2)
        ax.set(xlim=(-12, 16), ylim=(-16, 10), aspect="equal", xlabel="x₁", ylabel="x₂")
        rows = [" ".join(f"{fr(v, 2):>6}" for v in row) for row in M]
        ax.text(0.02, 0.97, "Lₜ =\n" + "\n".join(rows), transform=ax.transAxes, va="top", family="monospace", fontsize=9,
                bbox=dict(boxstyle="round", fc="white", ec="#d8d6d1"))
        cov = M @ M.T
        ax.text(0.98, 0.97, f"covariance Lₜ Lₜᵀ =\n{fr(cov[0, 0], 1):>6} {fr(cov[0, 1], 1):>6}\n{fr(cov[1, 0], 1):>6} {fr(cov[1, 1], 1):>6}",
                transform=ax.transAxes, va="top", ha="right", family="monospace", fontsize=9,
                bbox=dict(boxstyle="round", fc="white", ec="#d8d6d1"))
        if t < 0.02:
            title = "1 500 tirages de ε ~ N(0, I) : un nuage rond,\nles cercles à 80 % et 98 %"
        elif t > 0.98:
            title = "x = μ + L ε ~ N(μ, Σ) : le même nuage, étiré par L et décalé de μ,\nles ellipses à 80 % et 98 %"
        else:
            title = "x = t μ + Lₜ ε : chaque point suit la transformation affine,\nles cercles deviennent des ellipses"
        ax.set_title(title, fontsize=10)

    animate(OUT / "cholesky_echantillon.gif", (7.0, 6.6), draw, n, duration_ms=140, hold_last_ms=2800, hold_first_ms=1400)


def main() -> int:
    print("M25a animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    cholesky()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
