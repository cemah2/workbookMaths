#!/usr/bin/env python
"""Animated figures of chapter M05a (used by Claude).

    python tools/chapters/anim_m05a.py

Writes into chapitres/m05a_derivees_taylor/figures/:

* ``newton_pas.gif`` : Newton's method on f(x) = eˣ − 3 from x₀ = 2 (the example of the static figure ``newton.png``),
  one tangent at a time: at xₖ, draw the tangent, follow it to the axis, land on xₖ₊₁. The right panel shows the
  error |xₖ − ln 3| on a logarithmic scale: the number of correct digits roughly doubles at each step.
* ``taylor_ordres.gif`` : the Taylor polynomials of cos x at 0, of growing order, hugging the curve further and
  further from 0.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M05a") / "figures"


def newton() -> None:
    f = lambda x: math.exp(x) - 3  # noqa: E731
    xs = [2.0]
    for _ in range(4):
        xk = xs[-1]
        xs.append(xk - f(xk) / math.exp(xk))
    root = math.log(3)
    errors = [abs(x - root) for x in xs]
    x = np.linspace(0.8, 2.15, 300)
    # frames: for each k, (a) the point on the curve, (b) the tangent, (c) the landing on the axis
    frames = []
    for k in range(3):
        frames += [(k, "point"), (k, "tangent"), (k, "land")]
    frames.append((3, "done"))

    def draw(fig, i):
        k, stage = frames[i]
        left, right = fig.subplots(1, 2, width_ratios=[1.4, 1])
        left.plot(x, np.exp(x) - 3, color=C[0], lw=2.2, label="f(x) = eˣ − 3")
        left.axhline(0, color="black", lw=0.8)
        left.plot(root, 0, "*", color=C[3], ms=13, label="la racine ln 3 ≈ 1,0986", zorder=6)
        for j in range(k + 1):
            xj = xs[j]
            done = j < k or stage in ("land", "done")
            left.plot([xj, xj], [0, f(xj)], ":", color="gray", lw=1)
            left.plot(xj, f(xj), "o", color=C[1], ms=6)
            left.annotate(f"x{'₀₁₂₃'[j]}", (xj, 0), xytext=(xj, -0.5), ha="center", fontsize=10)
            if j < k or stage in ("tangent", "land", "done"):
                if j < 3:
                    xx = np.linspace(min(xs[j + 1], xj) - 0.15, xj + 0.12, 50)
                    left.plot(xx, f(xj) + math.exp(xj) * (xx - xj), "--", color=C[1], lw=1.4)
            if done and j < 3 and (j < k or stage != "point"):
                left.plot(xs[j + 1], 0, "o", color=C[1], ms=6, mfc="white")
        sub = "₀₁₂₃₄"
        if stage == "point":
            title = f"k = {k} : on est en x{sub[k]} = {fr(xs[k], 4)}, f vaut {fr(f(xs[k]), 3)}"
        elif stage == "tangent":
            title = f"k = {k} : la tangente en x{sub[k]}, de pente f'(x{sub[k]}) = e^x{sub[k]}"
        elif stage == "land":
            title = f"k = {k} : elle coupe l'axe en x{sub[k + 1]} = {fr(xs[k + 1], 4)}"
        else:
            title = f"Trois pas : x₃ = {fr(xs[3], 6)} ; ln 3 = {fr(root, 6)} (un pas de plus : 7 décimales)"
        left.set(xlim=(0.8, 2.15), ylim=(-1, 4.6), xlabel="x")
        left.set_title(title, fontsize=10.5)
        left.legend(fontsize=8.5, loc="upper left")

        shown = k + 1 if stage != "land" else k + 2
        shown = 5 if stage == "done" else shown
        right.semilogy(range(shown), [max(e, 1e-13) for e in errors[:shown]], "o-", color=C[2], ms=6)
        for j in range(shown):
            label = fr(errors[j], 4) if errors[j] >= 1e-3 else f"{errors[j]:.0e}".replace("e-0", "e−")
            right.annotate(label, (j, errors[j]), xytext=(6, 4), textcoords="offset points", fontsize=8.5)
        right.set(xlim=(-0.3, 4.6), ylim=(1e-8, 3), xlabel="pas k", ylabel="|xₖ − ln 3| (échelle log)",
                  xticks=range(5))
        right.set_title("L'erreur s'écrase : convergence quadratique", fontsize=10.5)
        fig.tight_layout()

    animate(OUT / "newton_pas.gif", (11, 4.2), draw, len(frames), duration_ms=900, hold_last_ms=3000)


def taylor() -> None:
    x = np.linspace(-7, 7, 600)
    orders = [0, 2, 4, 6, 8, 10, 12, 14]
    coefs = {}
    for n in orders:
        c = np.zeros(n + 1)
        for j in range(0, n + 1, 2):
            c[j] = (-1) ** (j // 2) / math.factorial(j)
        coefs[n] = c

    def poly(n, t):
        return sum(c * t ** j for j, c in enumerate(coefs[n]))

    def draw(fig, k):
        n = orders[k]
        ax = fig.subplots()
        ax.plot(x, np.cos(x), color=C[0], lw=2.4, label="cos x")
        for m in orders[:k]:
            ax.plot(x, poly(m, x), color=C[1], lw=0.8, alpha=0.25)
        ax.plot(x, poly(n, x), color=C[1], lw=2.2, label=f"polynôme de Taylor d'ordre {n}")
        ax.set(xlim=(-7, 7), ylim=(-2.2, 2.2), xlabel="x")
        terms = " ".join(("− " if (j // 2) % 2 else "+ ") + (f"x^{j}/{j}!" if j else "1") for j in range(0, n + 1, 2))
        ax.set_title(f"T{n}(x) = {terms[2:] if terms.startswith('+ ') else terms}", fontsize=10.5)
        ax.legend(loc="lower center", ncol=2, fontsize=9)
        ax.axhline(0, color="0.5", lw=0.6)
        fig.tight_layout()

    animate(OUT / "taylor_ordres.gif", (8.5, 4), draw, len(orders), duration_ms=1000, hold_last_ms=2500)


def main() -> int:
    print("M05a animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    newton()
    taylor()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
