#!/usr/bin/env python
"""Animated figures of chapter M12a (used by Claude).

    python tools/chapters/anim_m12a.py

Writes into chapitres/m12a_espaces_vectoriels/figures/:

* ``changement_base.gif`` : the vector v = (0, 6) of §3 does not move while the grid of the canonical basis bends into
  the grid of the basis b₁ = (1, 2), b₂ = (−1, 1) ; its coordinates go from (0, 6) to (2, 2), and the path
  « 2 fois b₁, puis 2 fois b₂ » is then drawn. A change of basis changes the description, not the vector.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("M12a") / "figures"


def changement_base() -> None:
    b1, b2 = np.array([1.0, 2.0]), np.array([-1.0, 1.0])
    v = np.array([0.0, 6.0])
    n_morph, n_path = 24, 14
    n = n_morph + n_path

    def draw(fig, k):
        ax = fig.add_subplot()
        t = ease(min(k, n_morph - 1) / (n_morph - 1))
        u1 = (1 - t) * np.array([1.0, 0.0]) + t * b1
        u2 = (1 - t) * np.array([0.0, 1.0]) + t * b2
        for i in range(-8, 9):                      # the grid of the current basis
            for a, b, col in ((u1, u2, C[0]), (u2, u1, C[1])):
                p0, p1 = i * b - 9 * a, i * b + 9 * a
                ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=col, lw=0.6 if i else 1.4, alpha=0.5 if i else 0.9)
        ax.annotate("", xy=u1, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=C[0], lw=2.4))
        ax.annotate("", xy=u2, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=C[1], lw=2.4))
        ax.text(*(u1 + (0.15, -0.3)), "e₁" if t < 0.5 else "b₁", color=C[0], fontsize=12, fontweight="bold")
        ax.text(*(u2 + (-0.55, 0.1)), "e₂" if t < 0.5 else "b₂", color=C[1], fontsize=12, fontweight="bold")
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="black", lw=2.6))
        ax.text(v[0] + 0.2, v[1] + 0.1, "v", fontsize=13, fontweight="bold")
        if k >= n_morph:                            # the path 2 b₁ + 2 b₂, drawn step by step
            s = ease((k - n_morph + 1) / n_path)
            steps = [(np.zeros(2), 2 * b1, C[0]), (2 * b1, 2 * b1 + 2 * b2, C[1])]
            progress = s * 2
            for i, (p, q, col) in enumerate(steps):
                frac = float(np.clip(progress - i, 0, 1))
                if frac > 0:
                    end = p + frac * (q - p)
                    ax.plot([p[0], end[0]], [p[1], end[1]], color=col, lw=5, alpha=0.55, solid_capstyle="round")
            ax.text(2.3, 2.6, "2 fois b₁", color=C[0], fontsize=11)
            if progress > 1:
                ax.text(1.35, 5.0, "puis 2 fois b₂", color=C[1], fontsize=11)
        # coordinates read in the current basis : solve [u1 u2] c = v
        c = np.linalg.solve(np.column_stack([u1, u2]), v)
        ax.set(xlim=(-4.5, 5.5), ylim=(-1.5, 7.5), aspect="equal", xticks=[], yticks=[])
        ax.axhline(0, color="#9a9893", lw=0.8)
        ax.axvline(0, color="#9a9893", lw=0.8)
        if t < 0.02:
            title = "Le vecteur v et la base canonique : v = (0, 6) = 0 e₁ + 6 e₂"
        elif t > 0.98:
            title = "Le même v, lu dans la base (b₁, b₂) : coordonnées (2, 2), car v = 2 b₁ + 2 b₂"
        else:
            title = f"La grille se déforme, v ne bouge pas : coordonnées ({fr(c[0], 1)} ; {fr(c[1], 1)})"
        ax.set_title(title, fontsize=10.5)

    animate(OUT / "changement_base.gif", (6.6, 6.2), draw, n, duration_ms=130, hold_last_ms=2500, hold_first_ms=1200)


def main() -> int:
    print("M12a animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    changement_base()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
