#!/usr/bin/env python
"""Animated figures of chapter MB5 (used by Claude).

    python tools/chapters/anim_mb5.py

Writes into chapitres/mb5_diffusion/figures/:

* ``recurrence_gaussienne.gif`` : the linear gaussian recurrence x_t = a x_{t−1} + b ε_t of §1 with constant a = 0,8
  and b = 0,6, from a known start x₀ = 8 : 400 trajectories as dots, their histogram, and the exact law N(8 aᵗ, b²(1 −
  a²ᵗ)/(1 − a²)) ; the mean decays geometrically, the variance climbs to the stationary value b²/(1 − a²) = 1, and
  after about fifteen steps the start is forgotten : the law is N(0, 1) whatever x₀ was.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("MB5") / "figures"
A, B, X0 = 0.8, 0.6, 8.0


def recurrence() -> None:
    rng = np.random.default_rng(5)
    n_traj, T = 400, 24
    xs = np.empty((T + 1, n_traj))
    xs[0] = X0
    for t in range(1, T + 1):
        xs[t] = A * xs[t - 1] + B * rng.standard_normal(n_traj)
    grid = np.linspace(-4, 10, 400)
    var_inf = B ** 2 / (1 - A ** 2)

    def draw(fig, k):
        mean = X0 * A ** k
        var = B ** 2 * (1 - A ** (2 * k)) / (1 - A ** 2)
        ax = fig.add_subplot(1, 2, 1)
        for t in range(k + 1):
            ax.scatter(np.full(n_traj, t), xs[t], s=3, color=C[0], alpha=0.12)
        ax.plot(range(k + 1), X0 * A ** np.arange(k + 1), color="black", lw=1.5, label="moyenne 8 · 0,8ᵗ")
        sd = np.sqrt(B ** 2 * (1 - A ** (2 * np.arange(k + 1))) / (1 - A ** 2))
        ax.fill_between(range(k + 1), X0 * A ** np.arange(k + 1) - 2 * sd, X0 * A ** np.arange(k + 1) + 2 * sd, color=C[1], alpha=0.18,
                        label="moyenne ± 2 écarts-types")
        ax.axhline(0, color="#9a9893", lw=0.8)
        ax.set(xlim=(-0.5, T + 0.5), ylim=(-4, 10), xlabel="t", ylabel="xₜ", title="400 trajectoires de xₜ = 0,8 xₜ₋₁ + 0,6 εₜ,\ndepuis x₀ = 8")
        ax.title.set_fontsize(10)
        ax.legend(loc="upper right", fontsize=8)
        ax = fig.add_subplot(1, 2, 2)
        if k == 0:
            ax.axvline(X0, color=C[0], lw=3)
        else:
            ax.hist(xs[k], bins=np.linspace(-4, 10, 57), density=True, color=C[0], alpha=0.6)
            ax.plot(grid, np.exp(-(grid - mean) ** 2 / (2 * var)) / np.sqrt(2 * np.pi * var), color="black", lw=1.8,
                    label=f"N({fr(mean, 2)} ; {fr(var, 3)})")
        ax.plot(grid, np.exp(-grid ** 2 / (2 * var_inf)) / np.sqrt(2 * np.pi * var_inf), color=C[1], lw=1.5, ls="--",
                label="loi stationnaire N(0 ; 1)")
        ax.set(xlim=(-4, 10), ylim=(0, 0.8), xlabel="x", ylabel="densité")
        ax.set_title(f"t = {k} : la loi sachant le départ,\nN(8 · 0,8ᵗ ; 1 − 0,64ᵗ), vers N(0 ; 1)", fontsize=10)
        ax.legend(loc="upper right", fontsize=8)
        fig.tight_layout()

    animate(OUT / "recurrence_gaussienne.gif", (10.0, 4.2), draw, T + 1, duration_ms=300, hold_last_ms=2800, hold_first_ms=1000)


def main() -> int:
    print("MB5 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    recurrence()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
