#!/usr/bin/env python
"""Animated figures of chapter MB3 (used by Claude).

    python tools/chapters/anim_mb3.py

Writes into chapitres/mb3_rotations_attention/figures/:

* ``horloges.gif`` : a month counter t runs from 0 to 36 ; three clocks of periods 12, 6 and 4 months turn, each at its
  own speed (the encoding E(t) = (cos ω₁t, sin ω₁t, cos ω₂t, sin ω₂t, cos ω₃t, sin ω₃t) of §4) ; on the right the
  distance ‖E(t) − E(0)‖ : it comes back to zero only when t is a multiple of all three periods, every 12 months.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from matplotlib.patches import Circle

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("MB3") / "figures"
PERIODS = [12, 6, 4]


def encode(t):
    return np.concatenate([[np.cos(2 * np.pi * t / p), np.sin(2 * np.pi * t / p)] for p in PERIODS])


def horloges() -> None:
    ts = np.arange(0, 37)
    e0 = encode(0)
    dist = [np.linalg.norm(encode(t) - e0) for t in np.linspace(0, 36, 361)]

    def draw(fig, k):
        t = ts[k]
        for j, p in enumerate(PERIODS):
            ax = fig.add_subplot(2, 3, j + 1)
            ax.add_patch(Circle((0, 0), 1, fill=False, color="#9a9893", lw=1.2))
            for m in range(p):
                a = 2 * np.pi * m / p
                ax.plot([0.92 * np.cos(a), np.cos(a)], [0.92 * np.sin(a), np.sin(a)], color="#9a9893", lw=1)
            a = 2 * np.pi * t / p
            ax.annotate("", xy=(0.85 * np.cos(a), 0.85 * np.sin(a)), xytext=(0, 0),
                        arrowprops=dict(arrowstyle="-|>", color=C[j], lw=2.5))
            ax.plot(0, 0, "o", color=C[j], ms=4)
            ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), aspect="equal", xticks=[], yticks=[])
            ax.set_title(f"période {p} mois\n(cos, sin) = ({fr(np.cos(a), 2)} ; {fr(np.sin(a), 2)})", fontsize=8.5, color=C[j])
        ax = fig.add_subplot(2, 1, 2)
        ax.plot(np.linspace(0, 36, 361), dist, color="#52514e", lw=1.2)
        sel = np.linspace(0, 36, 361) <= t
        ax.plot(np.linspace(0, 36, 361)[sel], np.array(dist)[sel], color=C[3], lw=2.2)
        ax.plot(t, np.linalg.norm(encode(t) - e0), "o", color=C[3], ms=8)
        for m in (12, 24, 36):
            ax.axvline(m, color="#d8d6d1", ls="--", lw=1)
        ax.set(xlim=(0, 36), ylim=(0, 3.6), xlabel="t (mois)", ylabel="‖E(t) − E(0)‖")
        ax.set_title(f"t = {t} mois : l'encodage à trois horloges ne revient à E(0) qu'aux multiples de 12", fontsize=9.5)
        fig.tight_layout()

    animate(OUT / "horloges.gif", (8.0, 5.6), draw, len(ts), duration_ms=260, hold_last_ms=2500, hold_first_ms=1000)


def main() -> int:
    print("MB3 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    horloges()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
