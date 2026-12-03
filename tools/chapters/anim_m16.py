#!/usr/bin/env python
"""Animated figures of chapter M16 (used by Claude).

    python tools/chapters/anim_m16.py

Writes into chapitres/m16_couches_affines/figures/:

* ``composition_affines.gif`` : the little house of §2 under f₁ (a shear (x, y) ↦ (x + 2y, y), then the translation
  by (0, 1)) and then f₂ (the homothety of ratio 3, then the translation by (−1, 0)), each piece played continuously ;
  the homogeneous matrix of what has been applied so far is written beside the drawing, and ends at H₁H₂ (rows
  convention of the fiche : a point is a row, [x y 1] H).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("M16") / "figures"

HOUSE = np.array([[0, 0], [2, 0], [2, 1.5], [1, 2.5], [0, 1.5], [0, 0]], dtype=float)
DOOR = np.array([[0.8, 0], [0.8, 0.9], [1.2, 0.9], [1.2, 0]], dtype=float)


def H_shear(s):      # (x, y) ↦ (x + s y, y) : rows convention, [x y 1] H
    return np.array([[1, 0, 0], [s, 1, 0], [0, 0, 1.0]])


def H_trans(a, b):
    return np.array([[1, 0, 0], [0, 1, 0], [a, b, 1.0]])


def H_scale(k):
    return np.array([[k, 0, 0], [0, k, 0], [0, 0, 1.0]])


def apply(H, pts):
    hom = np.column_stack([pts, np.ones(len(pts))]) @ H
    return hom[:, :2]


def mat_text(H, name):
    rows = [" ".join(f"{fr(v, 1):>5}" for v in row) for row in H]
    return f"{name} =\n" + "\n".join(rows)


def composition() -> None:
    # four continuous pieces, each with its own parameter in [0, 1]
    pieces = [("cisaillement (x, y) ↦ (x + 2y, y)", lambda s: H_shear(2 * s), 12),
              ("translation de (0, 1)", lambda s: H_trans(0, s), 8),
              ("homothétie de rapport 3", lambda s: H_scale(1 + 2 * s), 12),
              ("translation de (−1, 0)", lambda s: H_trans(-s, 0), 8)]
    frames = [(i, j / (n - 1)) for i, (_, _, n) in enumerate(pieces) for j in range(n)]
    done = [np.eye(3)]
    for _, h, _ in pieces:
        done.append(done[-1] @ h(1.0))

    def draw(fig, k):
        i, s = frames[k]
        s = ease(s)
        H_now = done[i] @ pieces[i][1](s)
        ax = fig.add_subplot()
        for g, col, lw, alpha in ((np.eye(3), "#9a9893", 1.2, 0.8), (done[2], C[0], 1.2, 0.5 if i >= 2 else 0)):
            if alpha:
                ax.plot(*apply(g, HOUSE).T, color=col, lw=lw, alpha=alpha)
                ax.plot(*apply(g, DOOR).T, color=col, lw=lw, alpha=alpha)
        colour = C[0] if i < 2 else C[1]
        ax.fill(*apply(H_now, HOUSE).T, color=colour, alpha=0.18)
        ax.plot(*apply(H_now, HOUSE).T, color=colour, lw=2.2)
        ax.plot(*apply(H_now, DOOR).T, color=colour, lw=2.2)
        p = apply(H_now, np.array([[1.0, 2.5]]))[0]
        ax.plot(*p, "o", color="black", ms=6)
        ax.text(p[0] + 0.3, p[1] + 0.3, f"({fr(p[0], 2)} ; {fr(p[1], 2)})", fontsize=9)
        ax.set(xlim=(-3, 23), ylim=(-2, 12), aspect="equal", xlabel="x", ylabel="y")
        ax.axhline(0, color="#d8d6d1", lw=0.8)
        ax.axvline(0, color="#d8d6d1", lw=0.8)
        stage = "f₁" if i < 2 else "f₂ ∘ f₁"
        ax.set_title(f"{stage} : {pieces[i][0]}   (le sommet du toit, (1 ; 2,5), est suivi)", fontsize=10)
        ax.text(0.99, 0.97, mat_text(H_now, "H appliquée jusqu'ici"), transform=ax.transAxes, ha="right", va="top",
                family="monospace", fontsize=9, bbox=dict(boxstyle="round", fc="white", ec="#d8d6d1"))
        if k == len(frames) - 1:
            ax.text(0.99, 0.60, "= H₁ H₂ : une seule matrice\npour les quatre gestes", transform=ax.transAxes, ha="right",
                    va="top", fontsize=9.5, color=C[1])

    animate(OUT / "composition_affines.gif", (8.0, 4.8), draw, len(frames), duration_ms=140, hold_last_ms=2800,
            hold_first_ms=1000)


def main() -> int:
    print("M16 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    composition()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
