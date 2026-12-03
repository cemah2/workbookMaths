#!/usr/bin/env python
"""Animated figures of chapter M09a (used by Claude).

    python tools/chapters/anim_m09a.py

Writes into chapitres/m09a_matrices/figures/:

* ``pivot_gauss.gif`` : the elimination of §6 on the system x + 2y + z = 3, 2x − y + 3z = 14, 3x + y − z = 2, one row
  operation at a time, down to the reduced row echelon form (Gauss-Jordan) : the pivot is framed, the row being
  changed is highlighted, the operation is written, and the solution (x, y, z) = (2, −1, 3) appears at the end.
"""

from __future__ import annotations

from fractions import Fraction as Fr
from pathlib import Path

import matplotlib.patches as mpatches

from anim_kit import C, animate, chapter_dir

OUT = chapter_dir("M09a") / "figures"


def ftxt(v: Fr) -> str:
    if v.denominator == 1:
        return str(v.numerator).replace("-", "−")
    return f"{v.numerator}/{v.denominator}".replace("-", "−")


def steps():
    M = [[Fr(1), Fr(2), Fr(1), Fr(3)], [Fr(2), Fr(-1), Fr(3), Fr(14)], [Fr(3), Fr(1), Fr(-1), Fr(2)]]
    out = [("Le système, en matrice augmentée", [r[:] for r in M], None, None)]

    def op(label, pivot, changed):
        out.append((label, [r[:] for r in M], pivot, changed))

    # forward elimination
    M[1] = [a - 2 * b for a, b in zip(M[1], M[0])]
    op("L₂ ← L₂ − 2 L₁ : un zéro sous le pivot 1", (0, 0), 1)
    M[2] = [a - 3 * b for a, b in zip(M[2], M[0])]
    op("L₃ ← L₃ − 3 L₁", (0, 0), 2)
    M[2] = [a - b for a, b in zip(M[2], M[1])]
    op("L₃ ← L₃ − L₂ : un zéro sous le pivot −5", (1, 1), 2)
    # scale pivots
    M[1] = [a / Fr(-5) for a in M[1]]
    op("L₂ ← L₂ / (−5) : le pivot devient 1", (1, 1), 1)
    M[2] = [a / Fr(-5) for a in M[2]]
    op("L₃ ← L₃ / (−5) : le pivot devient 1 ; on lit z = 3", (2, 2), 2)
    # back substitution
    M[1] = [a + Fr(1, 5) * b for a, b in zip(M[1], M[2])]
    op("L₂ ← L₂ + (1/5) L₃ : un zéro au-dessus du pivot de z", (2, 2), 1)
    M[0] = [a - b for a, b in zip(M[0], M[2])]
    op("L₁ ← L₁ − L₃", (2, 2), 0)
    M[0] = [a - 2 * b for a, b in zip(M[0], M[1])]
    op("L₁ ← L₁ − 2 L₂ : forme échelonnée réduite", (1, 1), 0)
    out.append(("Lecture : x = 2, y = −1, z = 3 (vérifie dans les trois équations de départ)", [r[:] for r in M], None, None))
    return out


def pivot() -> None:
    S = steps()

    def draw(fig, k):
        label, M, piv, changed = S[k]
        ax = fig.subplots()
        ax.set_axis_off()
        ax.set(xlim=(-0.5, 5.6), ylim=(-1.2, 3.4), aspect="equal")
        for i in range(3):
            if changed == i:
                ax.add_patch(mpatches.Rectangle((-0.1, 2 - i - 0.42), 4.7, 0.84, fc=C[1], alpha=0.15, ec="none"))
            for j in range(4):
                x = j + (0.5 if j == 3 else 0)
                ax.text(x, 2 - i, ftxt(M[i][j]), ha="center", va="center", fontsize=19,
                        color=(C[0] if j == 3 else "0.1"))
        ax.plot([3.25, 3.25], [-0.5, 2.5], color="0.4", lw=1.2)
        ax.plot([-0.35, -0.35], [-0.5, 2.5], color="0.2", lw=2)
        ax.plot([-0.35, -0.15], [-0.5, -0.5], color="0.2", lw=2)
        ax.plot([-0.35, -0.15], [2.5, 2.5], color="0.2", lw=2)
        ax.plot([4.1, 4.1], [-0.5, 2.5], color="0.2", lw=2)
        ax.plot([3.9, 4.1], [-0.5, -0.5], color="0.2", lw=2)
        ax.plot([3.9, 4.1], [2.5, 2.5], color="0.2", lw=2)
        for j, name in enumerate("xyz"):
            ax.text(j, 2.95, name, ha="center", fontsize=13, color="0.4")
        ax.text(3.5, 2.95, "=", ha="center", fontsize=13, color="0.4")
        if piv is not None:
            ax.add_patch(mpatches.Rectangle((piv[1] - 0.32, 2 - piv[0] - 0.36), 0.64, 0.72, fill=False, ec=C[3], lw=2.5))
            ax.text(piv[1], 2 - piv[0] - 0.62, "pivot", ha="center", fontsize=9, color=C[3])
        ax.text(2.1, -1.0, label, ha="center", fontsize=12.5, color=C[1] if changed is not None else "0.1")
        ax.set_title(f"Pivot de Gauss, étape {k} sur {len(S) - 1}", fontsize=11)
        fig.tight_layout()

    animate(OUT / "pivot_gauss.gif", (7.5, 4.6), draw, len(S), duration_ms=1700, hold_last_ms=4000, hold_first_ms=2000)


def main() -> int:
    print("M09a animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    pivot()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
