#!/usr/bin/env python
"""Animated figures of chapter M06 (used by Claude).

    python tools/chapters/anim_m06.py

Writes into chapitres/m06_information/figures/:

* ``entropie_piece.gif`` : the entropy of a biased coin, H(p) = −p log₂ p − (1 − p) log₂ (1 − p), traced while p
  goes from 0 to 1 ; on the left, the two informations −log₂ p and −log₂ (1 − p) as bars, each weighted by its
  probability : the rare face carries a lot of information but rarely shows up, and the average peaks at 1 bit
  for p = 1/2 (§2 of the fiche).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("M06") / "figures"


def h2(p: float) -> float:
    return float(-sum(q * np.log2(q) for q in (p, 1 - p) if q > 0))


def coin() -> None:
    ps = [0.02 + 0.96 * ease(t) for t in np.linspace(0, 1, 44)]
    grid = np.linspace(0.001, 0.999, 300)

    def draw(fig, k):
        p = ps[k]
        left, right = fig.subplots(1, 2, width_ratios=[1, 1.3])
        info = [-np.log2(p), -np.log2(1 - p)]
        left.bar([0, 1], info, width=0.5, color=[C[0], C[1]], alpha=0.35, label="information −log₂ P (bits)")
        left.bar([0, 1], [p * info[0], (1 - p) * info[1]], width=0.5, color=[C[0], C[1]],
                 label="pondérée par la probabilité")
        for x, v, w in zip([0, 1], info, [p * info[0], (1 - p) * info[1]]):
            left.text(x, min(v, 6.2) + 0.12, f"{fr(v, 2)} bit", ha="center", fontsize=9.5, color="0.3")
            left.text(x, w / 2, f"{fr(w, 2)}", ha="center", va="center", fontsize=10, color="white",
                      fontweight="bold")
        left.set(xticks=[0, 1], xticklabels=[f"pile, P = {fr(p, 2)}", f"face, P = {fr(1 - p, 2)}"], ylim=(0, 6.5),
                 ylabel="bits")
        left.set_title(f"H = {fr(p * info[0], 2)} + {fr((1 - p) * info[1], 2)} = {fr(h2(p), 3)} bit", fontsize=10.5)
        left.legend(fontsize=8.5, loc="upper center")
        right.plot(grid, [h2(q) for q in grid], color="0.75", lw=1.2)
        shown = [q for q in ps[: k + 1]]
        right.plot(shown, [h2(q) for q in shown], color=C[2], lw=2.4)
        right.plot(p, h2(p), "o", color=C[2], ms=9, mec="black")
        right.axhline(1, color="0.5", ls=":", lw=1)
        right.axvline(0.5, color="0.5", ls=":", lw=1)
        right.set(xlim=(0, 1), ylim=(0, 1.1), xlabel="p, la probabilité de pile", ylabel="H(p) en bits")
        right.set_title("L'entropie d'une pièce : nulle si la pièce est truquée à coup sûr,\nmaximale (1 bit) si elle est équilibrée",
                        fontsize=10.5)
        fig.tight_layout()

    animate(OUT / "entropie_piece.gif", (10.5, 4.3), draw, len(ps), duration_ms=110, hold_last_ms=2500,
            hold_first_ms=1200)


def main() -> int:
    print("M06 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    coin()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
