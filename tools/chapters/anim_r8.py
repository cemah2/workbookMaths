#!/usr/bin/env python
"""Animated figures of chapter R8 (used by Claude).

    python tools/chapters/anim_r8.py

Writes into chapitres/r8_probabilites/figures/:

* ``simulation_somme.gif`` : two four-sided dice thrown again and again (the sum S of §6) : the frequencies of the
  values 2 to 8 observed after n throws (bars) against the law computed by counting the 16 couples (the dashed
  outline, 1/16, 2/16, …, 4/16, …, 1/16). With n growing from 1 to 20 000, the bars settle on the law : simulating
  estimates a probability (§8), and the estimate gets better slowly.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("R8") / "figures"


def simulation() -> None:
    rng = np.random.default_rng(84)
    n_max = 20_000
    throws = rng.integers(1, 5, size=(n_max, 2)).sum(axis=1)
    values = np.arange(2, 9)
    law = np.array([1, 2, 3, 4, 3, 2, 1]) / 16
    ns = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1000, 2000, 5000, 10_000, 20_000]

    def draw(fig, k):
        n = ns[k]
        ax = fig.subplots()
        counts = np.array([(throws[:n] == v).sum() for v in values])
        freq = counts / n
        ax.bar(values, freq, width=0.7, color=C[0], alpha=0.75, label=f"fréquences observées sur n = {n:,} lancers".replace(",", " "))
        ax.bar(values, law, width=0.7, fill=False, edgecolor="black", ls="--", lw=1.4, label="la loi de S (en comptant les couples)")
        for v, f, c in zip(values, freq, counts):
            ax.text(v, f + 0.01, str(c), ha="center", fontsize=9, color="0.3")
        for v, p in zip(values, law):
            ax.text(v, p + 0.045, f"{int(round(p * 16))}/16", ha="center", fontsize=8.5, color="0.5")
        gap = float(np.abs(freq - law).max())
        ax.set(xlim=(1.3, 8.7), ylim=(0, 0.42), xlabel="S, la somme des deux dés à 4 faces", ylabel="fréquence / probabilité",
               xticks=values)
        ax.set_title(f"n = {n:,} : le plus grand écart à la loi vaut {fr(gap, 3)}".replace(",", " ", 1) if n >= 1000
                     else f"n = {n} : le plus grand écart à la loi vaut {fr(gap, 3)}", fontsize=11)
        ax.legend(loc="upper right", fontsize=9)
        fig.tight_layout()

    animate(OUT / "simulation_somme.gif", (8.5, 4.4), draw, len(ns), duration_ms=800, hold_last_ms=3000,
            hold_first_ms=1500)


def main() -> int:
    print("R8 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    simulation()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
