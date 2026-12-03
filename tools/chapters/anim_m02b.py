#!/usr/bin/env python
"""Animated figures of chapter M02b (used by Claude).

    python tools/chapters/anim_m02b.py

Writes into chapitres/m02b_variables_aleatoires/figures/:

* ``binomiale_n.gif`` : the binomial law B(n ; 0,2) for n = 1, 2, 3, …, 100 : from a two-bar Bernoulli to a bell ;
  the normal law N(np, np(1 − p)) is drawn from n = 10 on. The reason why the bell appears is the central limit
  theorem of M02c (a binomial is a sum of n Bernoulli) : here, only the picture.
* ``poisson_lambda.gif`` : the Poisson law while λ glides from 0,5 to 12 : the bars move to the right and spread
  (mean λ, variance λ), and the shape becomes symmetric.
"""

from __future__ import annotations

from math import comb, exp, factorial
from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("M02b") / "figures"


def binomial() -> None:
    p = 0.2
    ns = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100]

    def draw(fig, i):
        n = ns[i]
        ax = fig.subplots()
        ks = np.arange(0, n + 1)
        probs = np.array([comb(n, k) * p ** k * (1 - p) ** (n - k) for k in ks])
        mu, sd = n * p, (n * p * (1 - p)) ** 0.5
        lo, hi = (-0.7, n + 0.7) if n <= 12 else (max(-0.7, mu - 4.5 * sd), min(n + 0.7, mu + 4.5 * sd))
        ax.bar(ks, probs, width=0.8 if n <= 30 else 0.9, color=C[0], alpha=0.8, label=f"B({n} ; 0,2) : P(X = k)")
        if n >= 10:
            xs = np.linspace(lo, hi, 300)
            ax.plot(xs, np.exp(-0.5 * ((xs - mu) / sd) ** 2) / (sd * (2 * np.pi) ** 0.5), color="black", lw=1.6,
                    label=f"N({fr(mu, 0)} ; {fr(sd, 2)}²), la cloche de même moyenne et même variance")
        ax.set(xlim=(lo, hi), ylim=(0, max(probs) * 1.25), xlabel="k, le nombre de succès", ylabel="probabilité")
        if n <= 12:
            ax.set_xticks(ks)
        ax.set_title(f"n = {n} épreuves, p = 0,2 : espérance np = {fr(mu, 1)}, écart type √(np(1 − p)) = {fr(sd, 2)}",
                     fontsize=10.5)
        ax.legend(fontsize=9, loc="upper right")
        fig.tight_layout()

    animate(OUT / "binomiale_n.gif", (8.5, 4.2), draw, len(ns), duration_ms=650, hold_last_ms=3000, hold_first_ms=1500)


def poisson() -> None:
    lams = [0.5 + 11.5 * ease(t) for t in np.linspace(0, 1, 40)]

    def draw(fig, i):
        lam = lams[i]
        ax = fig.subplots()
        ks = np.arange(0, 26)
        probs = np.array([exp(-lam) * lam ** k / factorial(k) for k in ks])
        ax.bar(ks, probs, width=0.8, color=C[1], alpha=0.85)
        ax.axvline(lam, color="black", ls="--", lw=1.2)
        ax.annotate(f"λ = {fr(lam, 2)}", (lam, max(probs) * 1.05), ha="center", fontsize=11)
        ax.set(xlim=(-0.7, 25.7), ylim=(0, 0.65), xlabel="k", ylabel="P(X = k)")
        ax.set_title(f"Loi de Poisson : espérance λ = {fr(lam, 2)}, variance λ aussi, écart type √λ = {fr(lam ** 0.5, 2)}",
                     fontsize=10.5)
        fig.tight_layout()

    animate(OUT / "poisson_lambda.gif", (8.5, 4), draw, len(lams), duration_ms=120, hold_last_ms=2500,
            hold_first_ms=1200)


def main() -> int:
    print("M02b animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    binomial()
    poisson()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
