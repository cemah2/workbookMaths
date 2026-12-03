#!/usr/bin/env python
"""Animated figures of chapter M13b (used by Claude).

    python tools/chapters/anim_m13b.py

Writes into chapitres/m13b_lagrange_svm/figures/:

* ``marge_souple_C.gif`` : the six examples of §6 plus one intruder of label −1 at (5, 2,5), inside the band ; the
  soft-margin SVM of §7 is solved (by its dual, §8) for C going from 0,02 to 50 : with a small C the band is wide
  and several points sit inside it (slack ξᵢ drawn as a segment to the border) ; with a large C the band narrows to
  avoid the intruder and the solution tends to the hard-margin one. Support vectors are circled.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M13b") / "figures"

X = np.array([[6, 1], [7, 3], [8, 0], [3, 2], [1, 4], [0, 2], [5, 2.5]], dtype=float)
Y = np.array([1, 1, 1, -1, -1, -1, -1], dtype=float)


def svm_dual(c: float):
    """Solve the soft-margin dual : max Σα − ½ αᵀ(yyᵀ∘XXᵀ)α, 0 ≤ α ≤ C, Σ αᵢ yᵢ = 0. Returns w, b, α."""
    K = (Y[:, None] * Y[None, :]) * (X @ X.T)
    n = len(Y)
    res = minimize(lambda a: 0.5 * a @ K @ a - a.sum(), np.full(n, min(c, 1.0) / 2), jac=lambda a: K @ a - 1,
                   bounds=[(0, c)] * n, constraints=[{"type": "eq", "fun": lambda a: a @ Y, "jac": lambda a: Y}],
                   method="SLSQP", options={"maxiter": 500, "ftol": 1e-12})
    a = res.x
    w = (a * Y) @ X
    free = (a > 1e-6 * c) & (a < c * (1 - 1e-6))
    sv = a > 1e-6 * c
    idx = free if free.any() else sv
    b = float(np.mean(Y[idx] - X[idx] @ w))
    return w, b, a


def marge_souple() -> None:
    cs = np.logspace(np.log10(0.02), np.log10(50), 30)
    sols = [svm_dual(c) for c in cs]

    def draw(fig, k):
        c = cs[k]
        w, b, a = sols[k]
        ax = fig.add_subplot()
        nw = np.linalg.norm(w)
        xs = np.linspace(-1.5, 9.5, 2)
        for lvl, ls, lw in ((0, "-", 2.2), (1, "--", 1.2), (-1, "--", 1.2)):
            if abs(w[1]) > 1e-9:
                ax.plot(xs, (lvl - b - w[0] * xs) / w[1], color="black", ls=ls, lw=lw)
        if nw > 1e-9:
            ax.fill_between(xs, (-1 - b - w[0] * xs) / w[1], (1 - b - w[0] * xs) / w[1], color="#9a9893", alpha=0.12)
        margins = Y * (X @ w + b)
        for i, (p, y) in enumerate(zip(X, Y)):
            col = C[0] if y > 0 else C[1]
            ax.plot(*p, "o" if y > 0 else "s", color=col, ms=9, zorder=5)
            if a[i] > 1e-6 * c:                       # support vector
                ax.plot(*p, "o", mfc="none", mec="black", ms=17, mew=1.5, zorder=6)
            xi = max(0.0, 1 - margins[i])
            if xi > 1e-6:                              # slack : from the point to its border
                foot = p + y * xi * w / nw ** 2
                ax.plot([p[0], foot[0]], [p[1], foot[1]], color=C[3], lw=2.5, zorder=4)
        ax.text(4.95, 2.75, "intrus", color=C[1], fontsize=9)
        ax.set(xlim=(-1.5, 9.5), ylim=(-1.2, 5.6), aspect="equal", xlabel="x₁", ylabel="x₂")
        n_in = int((margins < 1 - 1e-6).sum())
        ax.set_title(f"Marge souple, C = {fr(c, 2)} : largeur de bande 2/‖w‖ = {fr(2 / nw, 2)}, "
                     f"{n_in} point{'s' if n_in > 1 else ''} dans la bande, Σ ξᵢ = {fr(np.clip(1 - margins, 0, None).sum(), 2)}\n"
                     "ronds noirs : vecteurs de support (αᵢ > 0) ; segments jaunes : les ξᵢ, payés C fois chacun",
                     fontsize=9.5)

    animate(OUT / "marge_souple_C.gif", (7.2, 5.4), draw, len(cs), duration_ms=200, hold_last_ms=2500, hold_first_ms=1500)


def main() -> int:
    print("M13b animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    marge_souple()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
