#!/usr/bin/env python
"""Animated figures of chapter M07 (used by Claude).

    python tools/chapters/anim_m07.py

Writes into chapitres/m07_vecteurs_rn/figures/:

* ``grande_dimension_anim.gif`` : 2 000 gaussian vectors of ℝⁿ while n grows from 1 to 500 : the histogram of their
  norms divided by √n concentrates around 1, and the histogram of the angle between two of them concentrates around
  90° (§7 of the fiche). In high dimension, every random vector has about the same length and every pair is almost
  orthogonal.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M07") / "figures"


def concentration() -> None:
    rng = np.random.default_rng(7)
    ns = [1, 2, 3, 5, 8, 12, 20, 30, 50, 80, 120, 200, 300, 500]
    data = {}
    for n in ns:
        X = rng.normal(size=(2000, n))
        Y = rng.normal(size=(2000, n))
        norms = np.linalg.norm(X, axis=1) / np.sqrt(n)
        cos = np.sum(X * Y, axis=1) / (np.linalg.norm(X, axis=1) * np.linalg.norm(Y, axis=1))
        data[n] = (norms, np.degrees(np.arccos(np.clip(cos, -1, 1))))

    def draw(fig, k):
        n = ns[k]
        norms, angles = data[n]
        left, right = fig.subplots(1, 2)
        left.hist(norms, bins=np.linspace(0, 3, 61), color=C[0], alpha=0.8)
        left.axvline(1, color="black", ls="--", lw=1.2)
        left.set(xlim=(0, 3), xlabel="‖X‖ / √n", ylabel="nombre de vecteurs (sur 2 000)")
        left.set_title(f"n = {n} : la norme vaut √n à {fr(100 * norms.std(), 1)} % près", fontsize=10.5)
        right.hist(angles, bins=np.linspace(0, 180, 61), color=C[1], alpha=0.8)
        right.axvline(90, color="black", ls="--", lw=1.2)
        right.set(xlim=(0, 180), xlabel="angle entre deux vecteurs au hasard (degrés)", xticks=[0, 45, 90, 135, 180])
        right.set_title(f"n = {n} : angle moyen {fr(angles.mean(), 1)}°, écart type {fr(angles.std(), 1)}°", fontsize=10.5)
        fig.suptitle(f"La grande dimension : 2 000 vecteurs gaussiens de ℝⁿ, n = {n}", fontsize=11)
        fig.tight_layout()

    animate(OUT / "grande_dimension_anim.gif", (10.5, 4), draw, len(ns), duration_ms=750, hold_last_ms=3000,
            hold_first_ms=1500)


def main() -> int:
    print("M07 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    concentration()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
