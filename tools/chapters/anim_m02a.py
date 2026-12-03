#!/usr/bin/env python
"""Animated figures of chapter M02a (used by Claude).

    python tools/chapters/anim_m02a.py

Writes into chapitres/m02a_integrales_densites/figures/:

* ``riemann_n.gif`` : the Riemann sums of x² on [0 ; 2] (the example of §1) with n = 2, 4, 8, …, 128 rectangles,
  left, midpoint and right side by side : the three sums squeeze the area 8/3 ≈ 2,667 ; the right panel follows
  L_n, M_n and R_n against n.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M02a") / "figures"


def riemann() -> None:
    f = lambda x: x ** 2  # noqa: E731
    a, b, exact = 0.0, 2.0, 8 / 3
    ns = [2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128]
    sums = {n: ((b - a) / n * sum(f(a + i * (b - a) / n) for i in range(n)),
                (b - a) / n * sum(f(a + (i + 0.5) * (b - a) / n) for i in range(n)),
                (b - a) / n * sum(f(a + (i + 1) * (b - a) / n) for i in range(n))) for n in ns}
    xx = np.linspace(a, b, 200)

    def draw(fig, k):
        n = ns[k]
        h = (b - a) / n
        axes = fig.subplots(1, 4, width_ratios=[1, 1, 1, 1.2])
        for ax, kind, colour, title in zip(axes[:3], ("left", "mid", "right"), (C[0], C[2], C[1]),
                                           ("à gauche : Lₙ", "au milieu : Mₙ", "à droite : Rₙ")):
            for i in range(n):
                x0 = a + i * h
                xe = x0 if kind == "left" else (x0 + h / 2 if kind == "mid" else x0 + h)
                ax.add_patch(__import__("matplotlib").patches.Rectangle((x0, 0), h, f(xe), fc=colour, alpha=0.4,
                                                                        ec=colour, lw=0.8))
            ax.plot(xx, f(xx), color="black", lw=1.8)
            val = sums[n][("left", "mid", "right").index(kind)]
            ax.set(xlim=(a, b), ylim=(0, 4.3), xlabel="x")
            ax.set_title(f"{title} = {fr(val, 3)}", fontsize=10.5, color=colour)
        ax = axes[3]
        ks = ns[: k + 1]
        for j, (colour, label) in enumerate(zip((C[0], C[2], C[1]), ("Lₙ", "Mₙ", "Rₙ"))):
            ax.plot(ks, [sums[m][j] for m in ks], "o-", color=colour, ms=4, lw=1.6, label=label)
        ax.axhline(exact, color="black", ls="--", lw=1.2, label="8/3 ≈ 2,667")
        ax.set(xscale="log", xlim=(1.7, 150), ylim=(1, 4.1), xlabel="n (échelle log)")
        ax.set_title("Les trois sommes convergent", fontsize=10.5)
        ax.legend(fontsize=8.5, loc="upper right")
        fig.suptitle(f"Sommes de Riemann de x² sur [0 ; 2] avec n = {n} rectangles de largeur h = {fr(h, 4)}", fontsize=11)
        fig.tight_layout()

    animate(OUT / "riemann_n.gif", (13, 3.9), draw, len(ns), duration_ms=800, hold_last_ms=3000, hold_first_ms=1500)


def main() -> int:
    print("M02a animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    riemann()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
