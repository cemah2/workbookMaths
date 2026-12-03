#!/usr/bin/env python
"""Animated figures of chapter M22 (used by Claude).

    python tools/chapters/anim_m22.py

Writes into chapitres/m22_recurrences/figures/:

* ``puissances_matrice.gif`` : x_{t+1} = A x_t from x₀ = (1, 0) for three matrices of §2 and §3 : M = [[1, −1], [1, 1]]
  (eigenvalues 1 ± i, ρ = √2 : an outward spiral, ×16 after eight steps), A = [[1, −1], [0,8, 0,2]] (eigenvalues on the
  unit circle, ρ = 1 : an ellipse, forever), and A/1,15 (ρ ≈ 0,87 : an inward spiral). The points appear one step at a
  time ; the right panel shows ‖x_t‖ in logarithmic scale : a straight line of slope ln ρ for each.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M22") / "figures"
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
MATS = [("M = (1 −1 ; 1 1), ρ = √2 ≈ 1,41", np.array([[1.0, -1.0], [1.0, 1.0]]), 2.2),
        ("A = (1 −1 ; 0,8 0,2), ρ = 1", np.array([[1.0, -1.0], [0.8, 0.2]]), 2.2),
        ("A / 1,15, ρ ≈ 0,87", np.array([[1.0, -1.0], [0.8, 0.2]]) / 1.15, 2.2)]


def puissances() -> None:
    T = 16
    trajs = []
    for _, A, _ in MATS:
        x = np.array([1.0, 0.0])
        pts = [x.copy()]
        for _ in range(T):
            x = A @ x
            pts.append(x.copy())
        trajs.append(np.array(pts))

    def draw(fig, k):
        for j, ((name, A, lim), pts) in enumerate(zip(MATS, trajs)):
            ax = fig.add_subplot(1, 4, j + 1)
            shown = pts[: k + 1]
            rho = max(abs(np.linalg.eigvals(A)))
            scale = lim if j else max(lim, 1.15 * np.abs(shown).max())
            ax.plot(shown[:, 0], shown[:, 1], "-", color=C[j], lw=1, alpha=0.6)
            ax.scatter(shown[:, 0], shown[:, 1], c=np.arange(len(shown)), cmap="viridis", s=22, zorder=4)
            ax.plot(*shown[-1], "o", color=C[j], ms=8, zorder=5)
            ax.plot(0, 0, "+", color="black", ms=8)
            ax.set(xlim=(-scale, scale), ylim=(-scale, scale), aspect="equal", xticks=[], yticks=[])
            ax.set_title(f"{name}\n‖x{str(k).translate(SUB)}‖ = {fr(np.linalg.norm(shown[-1]), 2)}", fontsize=9, color=C[j])
        ax = fig.add_subplot(1, 4, 4)
        for j, ((name, A, _), pts) in enumerate(zip(MATS, trajs)):
            norms = np.linalg.norm(pts[: k + 1], axis=1)
            ax.plot(range(k + 1), norms, "-o", color=C[j], ms=3, lw=1.4)
        ax.set(yscale="log", xlim=(0, T), ylim=(1e-2, 1e3), xlabel="t", title="‖xₜ‖ en échelle log :\npente ln ρ")
        ax.title.set_fontsize(9)
        fig.suptitle("xₜ₊₁ = A xₜ depuis (1, 0) : le rayon spectral ρ décide : spirale sortante, orbite, spirale rentrante", fontsize=10)
        fig.tight_layout()

    animate(OUT / "puissances_matrice.gif", (10.4, 3.4), draw, T + 1, duration_ms=380, hold_last_ms=2800, hold_first_ms=800)


def main() -> int:
    print("M22 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    puissances()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
