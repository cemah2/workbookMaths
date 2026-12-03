#!/usr/bin/env python
"""Animated figures of chapter R9 (used by Claude).

    python tools/chapters/anim_r9.py

Writes into chapitres/r9_geometrie_vecteurs/figures/:

* ``cercle_trigo_anim.gif`` : a point runs round the unit circle (one full turn, θ from 0 to 2π) ; its abscissa is
  cos θ, its ordinate sin θ ; on the right, the two values are carried along and draw the curves of cos and sin
  against θ, the same wave shifted by π/2 (§6). The remarkable angles are ticked.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("R9") / "figures"


def circle() -> None:
    thetas = np.linspace(0, 2 * np.pi, 64, endpoint=True)
    circ = np.linspace(0, 2 * np.pi, 200)
    ticks = [0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi]
    labels = ["0", "π/2", "π", "3π/2", "2π"]

    def draw(fig, k):
        th = thetas[k]
        left, right = fig.subplots(1, 2, width_ratios=[1, 1.5])
        left.plot(np.cos(circ), np.sin(circ), color="0.6", lw=1)
        left.axhline(0, color="0.6", lw=0.8)
        left.axvline(0, color="0.6", lw=0.8)
        x, y = np.cos(th), np.sin(th)
        arc = np.linspace(0, th, 60)
        left.plot(0.25 * np.cos(arc), 0.25 * np.sin(arc), color=C[3], lw=1.5)
        left.plot([0, x], [0, y], color="0.2", lw=1.5)
        left.plot([x, x], [0, y], color=C[1], lw=2.2, ls="--")
        left.plot([0, x], [0, 0], color=C[0], lw=3.5)
        left.plot([0, 0], [0, y], color=C[1], lw=3.5)
        left.plot(x, y, "o", color="0.1", ms=8, zorder=6)
        left.text(x / 2, -0.14 if y >= 0 else 0.08, "cos θ", color=C[0], ha="center", fontsize=11)
        left.text(-0.3 if x >= 0 else 0.06, y / 2, "sin θ", color=C[1], va="center", fontsize=11)
        left.text(1.15 * x, 1.15 * y, "M(θ)", ha="center", va="center", fontsize=10)
        left.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), aspect="equal", xticks=[-1, 0, 1], yticks=[-1, 0, 1])
        left.set_title(f"θ = {fr(th, 2)} rad = {fr(np.degrees(th), 0)}°", fontsize=11)
        t = np.linspace(0, th, 200)
        right.plot(t, np.cos(t), color=C[0], lw=2.2, label="cos θ (l'abscisse)")
        right.plot(t, np.sin(t), color=C[1], lw=2.2, label="sin θ (l'ordonnée)")
        right.plot(th, x, "o", color=C[0], ms=7)
        right.plot(th, y, "o", color=C[1], ms=7)
        right.axhline(0, color="0.6", lw=0.8)
        for tk in ticks:
            right.axvline(tk, color="0.85", lw=0.8)
        right.set(xlim=(0, 2 * np.pi), ylim=(-1.3, 1.3), xlabel="θ (radians)", xticks=ticks, xticklabels=labels)
        right.set_title("Les deux coordonnées déroulées : la même vague, décalée de π/2", fontsize=10.5)
        right.legend(loc="upper right", fontsize=9)
        fig.tight_layout()

    animate(OUT / "cercle_trigo_anim.gif", (10.5, 4.3), draw, len(thetas), duration_ms=90, hold_last_ms=2500)


def main() -> int:
    print("R9 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    circle()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
