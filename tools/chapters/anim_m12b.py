#!/usr/bin/env python
"""Animated figures of chapter M12b (used by Claude).

    python tools/chapters/anim_m12b.py

Writes into chapitres/m12b_orthogonalite/figures/:

* ``gram_schmidt_3d.gif`` : the example of §3 in ℝ³, a₁ = (2, 2, 1), a₂ = (2, −2, 3), a₃ = (2, 1, 3), straightened one
  vector at a time : a₁ is normed into q₁ ; the projection of a₂ on q₁ is removed, what remains is normed into q₂ ;
  the projections of a₃ on q₁ and q₂ are removed, what remains is already of norm 1 : q₃. The camera turns slowly.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease

OUT = chapter_dir("M12b") / "figures"

A = [np.array([2.0, 2.0, 1.0]), np.array([2.0, -2.0, 3.0]), np.array([2.0, 1.0, 3.0])]
Q = [np.array([2.0, 2.0, 1.0]) / 3, np.array([1.0, -2.0, 2.0]) / 3, np.array([-2.0, 1.0, 2.0]) / 3]
GREY = "#9a9893"


def arrow(ax, start, end, colour, lw=2.0, ls="-", alpha=1.0):
    d = np.asarray(end) - np.asarray(start)
    if np.linalg.norm(d) < 1e-9:
        return
    ax.quiver(*start, *d, color=colour, lw=lw, linestyle=ls, alpha=alpha, arrow_length_ratio=0.12)


def gram_schmidt() -> None:
    # stages : 0 the three a ; 1 q1 ; 2 projection of a2 on q1 ; 3 v2 ; 4 q2 ; 5 projections of a3 ; 6 v3 ; 7 q3 = v3
    plan = [(0, 4), (1, 5), (2, 5), (3, 5), (4, 5), (5, 6), (6, 5), (7, 6)]
    frames = [(stage, i / (count - 1) if count > 1 else 1.0) for stage, count in plan for i in range(count)]
    n = len(frames)
    o = np.zeros(3)
    labels = ["Les trois vecteurs a₁, a₂, a₃ : libres, mais ni orthogonaux ni unitaires",
              "Étape 1 : q₁ = a₁ / ‖a₁‖ = (2, 2, 1) / 3",
              "Étape 2 : la projection de a₂ sur q₁, (a₂ · q₁) q₁ = q₁",
              "Étape 2 : v₂ = a₂ − (a₂ · q₁) q₁ = (4, −8, 8) / 3, orthogonal à q₁",
              "Étape 2 : q₂ = v₂ / ‖v₂‖ = (1, −2, 2) / 3",
              "Étape 3 : les projections de a₃ sur q₁ et sur q₂ : 3 q₁ et 2 q₂",
              "Étape 3 : v₃ = a₃ − 3 q₁ − 2 q₂ = (−2, 1, 2) / 3,\northogonal à q₁ et à q₂",
              "q₃ = v₃ (déjà de norme 1) : (q₁, q₂, q₃) est orthonormée\net engendre le même espace que (a₁, a₂, a₃)"]

    def draw(fig, k):
        stage, s = frames[k]
        s = ease(s)
        ax = fig.add_subplot(projection="3d")
        # the original vectors, grey once used
        for i, a in enumerate(A):
            used = (i == 0 and stage >= 1) or (i == 1 and stage >= 4) or (i == 2 and stage >= 7)
            arrow(ax, o, a, GREY if used else "black", lw=1.4 if used else 2.0, alpha=0.6 if used else 1.0)
            ax.text(*(a * 1.08), f"a{'₁₂₃'[i]}", color=GREY if used else "black", fontsize=11)
        if stage >= 1:
            arrow(ax, o, Q[0], C[0], lw=2.6)
            ax.text(*(Q[0] * 1.25 + (0, 0, -0.25)), "q₁", color=C[0], fontsize=12, fontweight="bold")
        if stage == 2:
            arrow(ax, o, s * Q[0] * (A[1] @ Q[0]), C[1], lw=2.0, ls="--")
            foot = Q[0] * (A[1] @ Q[0])
            ax.plot(*zip(A[1], foot), color=C[1], lw=1.0, ls=":")
        if stage == 3:
            foot = Q[0] * (A[1] @ Q[0])
            v2 = A[1] - foot
            arrow(ax, foot, A[1], C[1], lw=2.0, ls="--", alpha=0.6)
            arrow(ax, o, s * v2, C[1], lw=2.4)
            ax.text(*(v2 * 1.05), "v₂", color=C[1], fontsize=12, fontweight="bold")
        if stage >= 4:
            arrow(ax, o, Q[1], C[1], lw=2.6)
            ax.text(*(Q[1] * 1.3), "q₂", color=C[1], fontsize=12, fontweight="bold")
        if stage == 5:
            arrow(ax, o, s * 3 * Q[0], C[2], lw=2.0, ls="--")
            arrow(ax, s * 3 * Q[0], s * (3 * Q[0] + 2 * Q[1]), C[2], lw=2.0, ls="--")
        if stage == 6:
            foot = 3 * Q[0] + 2 * Q[1]
            arrow(ax, o, foot, C[2], lw=1.6, ls="--", alpha=0.5)
            arrow(ax, o, s * (A[2] - foot), C[2], lw=2.4)
            ax.text(*((A[2] - foot) * 1.1), "v₃", color=C[2], fontsize=12, fontweight="bold")
        if stage >= 7:
            arrow(ax, o, Q[2], C[2], lw=2.6)
            ax.text(*(Q[2] * 1.3), "q₃", color=C[2], fontsize=12, fontweight="bold")
        ax.set(xlim=(-1.2, 3), ylim=(-2.5, 2.5), zlim=(0, 3.4), xticks=[], yticks=[], zticks=[])
        ax.view_init(elev=22, azim=-55 + 40 * k / n)
        ax.set_title(labels[stage], fontsize=10.5)

    animate(OUT / "gram_schmidt_3d.gif", (6.4, 5.4), draw, n, duration_ms=220, hold_last_ms=2500, hold_first_ms=1200)


def main() -> int:
    print("M12b animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    gram_schmidt()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
