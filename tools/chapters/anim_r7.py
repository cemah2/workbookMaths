#!/usr/bin/env python
"""Animated figures of chapter R7 (used by Claude).

    python tools/chapters/anim_r7.py

Writes into chapitres/r7_limites_derivation/figures/:

* ``secante_tangente.gif`` : the secant of f(x) = x² − 2x from the point (3 ; 3) to (3 + h ; f(3 + h)) pivots towards
  the tangent as h → 0, while the slope (f(3 + h) − f(3)) / h approaches the number 4 = f'(3). Same function and
  same point as the static figure ``secantes.png`` (§3 of the fiche).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("R7") / "figures"


def f(x):
    return x ** 2 - 2 * x


def secant_tangent() -> None:
    a, slope_tangent = 3.0, 4.0
    hs = [1.5 * (1 - ease(t)) + 0.02 * ease(t) for t in np.linspace(0, 1, 42)]
    x = np.linspace(1.5, 4.8, 300)

    def draw(fig, k):
        h = hs[k]
        slope = (f(a + h) - f(a)) / h
        left, right = fig.subplots(1, 2, width_ratios=[1.35, 1])
        left.plot(x, f(x), color=C[0], lw=2.2, label="y = x² − 2x")
        left.plot(x, f(a) + slope_tangent * (x - a), color="black", lw=1.4, ls="--", label="la tangente en 3 (pente 4)")
        left.plot(x, f(a) + slope * (x - a), color=C[1], lw=1.8, label=f"la sécante, h = {fr(h, 2)}")
        left.plot([a, a + h], [f(a), f(a + h)], "o", color=C[1], ms=6)
        left.plot([a], [f(a)], "o", color="black", ms=6, zorder=5)
        # the two legs of the slope triangle
        left.plot([a, a + h], [f(a), f(a)], color=C[1], lw=1, ls=":")
        left.plot([a + h, a + h], [f(a), f(a + h)], color=C[1], lw=1, ls=":")
        if h > 0.25:
            left.text(a + h / 2, f(a) - 0.45, "h", color=C[1], ha="center", fontsize=10)
            left.text(a + h + 0.08, (f(a) + f(a + h)) / 2, "f(3 + h) − f(3)", color=C[1], va="center", fontsize=9)
        left.set(xlim=(1.5, 4.8), ylim=(-2, 12), xlabel="x")
        left.set_title(f"La sécante pivote : pente {fr(slope, 2)}", fontsize=11)
        left.legend(loc="upper left", fontsize=8.5)

        hh = np.linspace(0.001, 1.6, 200)
        right.plot(hh, (f(a + hh) - f(a)) / hh, color=C[2], lw=2, label="(f(3 + h) − f(3)) / h = 4 + h")
        right.axhline(slope_tangent, color="black", lw=1.2, ls="--")
        right.plot([h], [slope], "o", color=C[1], ms=8)
        right.annotate("", xy=(0.02, slope_tangent), xytext=(h, slope),
                       arrowprops={"arrowstyle": "->", "color": C[1], "lw": 1.2, "alpha": 0.6})
        right.text(1.55, slope_tangent + 0.08, "f'(3) = 4", ha="right", va="bottom", fontsize=10)
        right.set(xlim=(0, 1.6), ylim=(3.5, 5.8), xlabel="h (vers 0)", ylabel="pente de la sécante")
        right.set_title("Le taux d'accroissement tend vers 4", fontsize=11)
        right.legend(loc="upper left", fontsize=8.5)
        fig.tight_layout()

    animate(OUT / "secante_tangente.gif", (10.5, 4.2), draw, len(hs), duration_ms=110, hold_last_ms=2200)


def main() -> int:
    print("R7 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    secant_tangent()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
