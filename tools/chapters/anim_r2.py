#!/usr/bin/env python
"""Animated figures of chapter R2 (used by Claude).

    python tools/chapters/anim_r2.py

Writes into chapitres/r2_calcul_litteral/figures/:

* ``carre_somme_anim.gif`` : the square of side a + b, b growing from 0 to a : the four pieces a², ab, ab, b² and the
  identity (a + b)² = a² + 2ab + b² read on their areas, then the numbers for a = 50, b = 1 (51² = 2601, the mental
  calculation of §3).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("R2") / "figures"


def square() -> None:
    a = 3.0
    bs = [0.0] + [a * (0.05 + 0.95 * ease(t)) for t in np.linspace(0, 1, 26)]
    frames = [("sym", b) for b in bs] + [("num", bs[-1])] * 4 + [("num2", bs[-1])] * 4

    def draw(fig, k):
        stage, b = frames[k]
        left, right = fig.subplots(1, 2, width_ratios=[1.1, 1])
        s = a + b
        left.add_patch(Rectangle((0, 0), a, a, fc=C[0], alpha=0.35, ec="0.2"))
        left.add_patch(Rectangle((a, 0), b, a, fc=C[1], alpha=0.35, ec="0.2"))
        left.add_patch(Rectangle((0, a), a, b, fc=C[1], alpha=0.35, ec="0.2"))
        left.add_patch(Rectangle((a, a), b, b, fc=C[2], alpha=0.35, ec="0.2"))
        left.text(a / 2, a / 2, "a²", ha="center", va="center", fontsize=16)
        if b > 0.5:
            left.text(a + b / 2, a / 2, "ab", ha="center", va="center", fontsize=14)
            left.text(a / 2, a + b / 2, "ab", ha="center", va="center", fontsize=14)
            left.text(a + b / 2, a + b / 2, "b²", ha="center", va="center", fontsize=14)
        # side labels
        left.plot([0, a], [-0.25, -0.25], color=C[0], lw=2)
        left.text(a / 2, -0.5, "a", ha="center", va="top", fontsize=13, color=C[0])
        if b > 0.05:
            left.plot([a, s], [-0.25, -0.25], color=C[2], lw=2)
            left.text(a + b / 2, -0.5, "b", ha="center", va="top", fontsize=13, color=C[2])
        left.plot([-0.25, -0.25], [0, s], color="0.2", lw=1.2)
        left.text(-0.45, s / 2, "a + b", ha="right", va="center", fontsize=12, rotation=90)
        left.set(xlim=(-1.3, 2 * a + 0.3), ylim=(-1.1, 2 * a + 0.3), aspect="equal")
        left.set_axis_off()
        left.set_title(f"Le carré de côté a + b, avec b = {fr(b / a, 2)} a", fontsize=11)
        right.set_axis_off()
        right.set(xlim=(0, 1), ylim=(0, 1))
        lines = ["(a + b)²", "= aire du grand carré", "= a²  +  ab  +  ab  +  b²", "= a² + 2ab + b²"]
        for i, text in enumerate(lines):
            right.text(0.02, 0.9 - 0.13 * i, text, fontsize=15 if i in (0, 3) else 12.5,
                       fontweight="bold" if i == 3 else None)
        if stage in ("num", "num2"):
            right.text(0.02, 0.33, "Calcul mental : 51² = (50 + 1)²", fontsize=12.5, color=C[3])
            right.text(0.02, 0.22, "= 50² + 2 × 50 × 1 + 1²", fontsize=12.5, color=C[3])
            if stage == "num2":
                right.text(0.02, 0.11, "= 2 500 + 100 + 1 = 2 601", fontsize=13.5, color=C[3], fontweight="bold")
        right.text(0.02, 0.0, "⚠️ (a + b)² ≠ a² + b² : il manque les deux rectangles ab", fontsize=10.5, color="0.35")
        fig.tight_layout()

    animate(OUT / "carre_somme_anim.gif", (9.5, 4.6), draw, len(frames), duration_ms=120, hold_last_ms=3000,
            hold_first_ms=1200)


def main() -> int:
    print("R2 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    square()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
