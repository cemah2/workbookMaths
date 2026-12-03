#!/usr/bin/env python
"""Animated figures of chapter R7 (used by Claude).

    python tools/chapters/anim_r7.py

Writes into chapitres/r7_limites_derivation/figures/:

* ``secante_tangente.gif`` : the secant of f(x) = x² − 2x from the point (3 ; 3) to (3 + h ; f(3 + h)) pivots towards
  the tangent as h → 0, while the slope (f(3 + h) − f(3)) / h approaches the number 4 = f'(3). Same function and
  same point as the static figure ``secantes.png`` (§3 of the fiche).
* ``dichotomie_anim.gif`` : the bisection on x³ + x − 1 over [0 ; 1] (§2), eight steps : the midpoint, its sign,
  the half kept ; the right panel follows the length of the interval, divided by 2 at each step.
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


def bisection() -> None:
    g = lambda x: x ** 3 + x - 1  # noqa: E731
    lo, hi = 0.0, 1.0
    steps = [(lo, hi, None, None)]
    for _ in range(8):
        m = (lo + hi) / 2
        fm = g(m)
        if fm < 0:
            lo = m
        else:
            hi = m
        steps.append((lo, hi, m, fm))
    root = 0.6823278
    frames = [(0, "interval")] + [(i, s) for i in range(1, 9) for s in ("mid", "interval")]

    def draw(fig, k):
        i, stage = frames[k]
        lo_i, hi_i, m, fm = steps[i]
        prev_lo, prev_hi = steps[i - 1][0], steps[i - 1][1]
        left, right = fig.subplots(1, 2, width_ratios=[1.5, 1])
        x = np.linspace(0, 1, 300)
        left.plot(x, g(x), color=C[0], lw=2.2, label="f(x) = x³ + x − 1")
        left.axhline(0, color="black", lw=0.8)
        # all past intervals, as nested brackets below the axis
        for j in range(1, i + 1):
            a, b = steps[j][0], steps[j][1]
            y = -1.25 + 0.12 * j
            left.plot([a, b], [y, y], color=C[1], lw=2.5, alpha=0.3 + 0.7 * j / 8)
        a, b = (prev_lo, prev_hi) if stage == "mid" else (lo_i, hi_i)
        left.axvspan(a, b, color=C[1], alpha=0.12)
        left.plot([a, a], [-0.1, 0.1], color=C[1], lw=2.5)
        left.plot([b, b], [-0.1, 0.1], color=C[1], lw=2.5)
        left.plot(root, 0, "*", color=C[3], ms=13, zorder=6, label="le zéro ≈ 0,6823")
        if stage == "mid" and m is not None:
            left.plot([m, m], [0, fm], ":", color="0.4")
            left.plot(m, fm, "o", color=C[2], ms=8, zorder=6)
            left.annotate(f"m = {fr(m, 4)}, f(m) = {fr(fm, 3)} {'< 0 : le zéro est à droite' if fm < 0 else '> 0 : le zéro est à gauche'}",
                          (m, fm), xytext=(0.02, 0.92), fontsize=9.5, color=C[2],
                          arrowprops={"arrowstyle": "->", "color": C[2], "lw": 1})
            left.set_title(f"Étape {i} : on coupe [{fr(prev_lo, 4)} ; {fr(prev_hi, 4)}] en deux", fontsize=10.5)
        else:
            if i == 0:
                left.set_title("Départ : f(0) = −1 < 0 et f(1) = 1 > 0, donc un zéro dans [0 ; 1]", fontsize=10.5)
            else:
                left.set_title(f"Étape {i} : on garde [{fr(lo_i, 4)} ; {fr(hi_i, 4)}], de longueur 1/{2 ** i}", fontsize=10.5)
        left.set(xlim=(-0.02, 1.02), ylim=(-1.3, 1.1), xlabel="x")
        left.legend(loc="lower right", fontsize=9)
        shown = i if stage == "mid" else i + 1
        right.semilogy(range(shown), [1 / 2 ** j for j in range(shown)], "o-", color=C[1], ms=6)
        right.set(xlim=(-0.3, 8.5), ylim=(2e-3, 1.5), xlabel="étape n", ylabel="longueur de l'intervalle",
                  xticks=range(9))
        right.set_title("Divisée par 2 à chaque étape : (b − a) / 2ⁿ", fontsize=10.5)
        fig.tight_layout()

    animate(OUT / "dichotomie_anim.gif", (11, 4.3), draw, len(frames), duration_ms=1000, hold_last_ms=3000)


def main() -> int:
    print("R7 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    secant_tangent()
    bisection()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
