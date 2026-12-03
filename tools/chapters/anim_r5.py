#!/usr/bin/env python
"""Animated figures of chapter R5 (used by Claude).

    python tools/chapters/anim_r5.py

Writes into chapitres/r5_suites/figures/:

* ``geometrique_raison.gif`` : the terms u_n = q^n for n = 0 … 12 while the ratio q glides from 1,3 down to −1,2,
  through 1 (constant), 0,6 (crushed towards 0), 0 and −0,7 (alternating signs) : the five behaviours of §3 in one
  film, with the name of the behaviour written as q changes.
* ``lissage_anim.gif`` : the moving average of width 3 of the six values 14, 11, 17, 20, 23, 14 of §6, the window
  sliding one step at a time, then the exponential moving average with β = 0,8 built term by term.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("R5") / "figures"


def behaviour(q: float) -> str:
    if q > 1.001:
        return "q > 1 : la suite explose"
    if abs(q - 1) <= 0.001:
        return "q = 1 : la suite est constante"
    if q > 0.001:
        return "0 < q < 1 : la suite s'écrase vers 0"
    if abs(q) <= 0.001:
        return "q = 0 : tout est nul après u₀"
    if q > -1:
        return "−1 < q < 0 : les signes alternent, la suite s'écrase vers 0"
    if abs(q + 1) <= 0.001:
        return "q = −1 : 1, −1, 1, −1, …"
    return "q < −1 : les signes alternent et la suite explose"


def ratio() -> None:
    stops = [1.3, 1.0, 0.6, 0.0, -0.7, -1.0, -1.2]
    qs = []
    for a, b in zip(stops, stops[1:]):
        qs += [a + (b - a) * ease(t) for t in np.linspace(0, 1, 12, endpoint=False)]
        qs += [b] * 5                      # a pause on each remarkable value
    n = np.arange(13)

    def draw(fig, k):
        q = qs[k]
        ax = fig.subplots()
        u = q ** n
        colour = C[0] if q >= 0 else C[1]
        ax.axhline(0, color="0.5", lw=0.8)
        ax.vlines(n, 0, np.clip(u, -4.5, 4.5), color=colour, lw=2, alpha=0.6)
        ax.plot(n, np.clip(u, -4.5, 4.5), "o", color=colour, ms=6)
        for i, v in zip(n, u):
            if abs(v) > 4.5:
                ax.annotate("", xy=(i, np.sign(v) * 4.5), xytext=(i, np.sign(v) * 3.9),
                            arrowprops={"arrowstyle": "-|>", "color": colour})
        ax.set(xlim=(-0.5, 12.5), ylim=(-4.8, 4.8), xlabel="n", ylabel="uₙ = qⁿ", xticks=n)
        ax.set_title(f"q = {fr(q, 2)} — {behaviour(q)}", fontsize=11)
        ax.text(12.3, 4.4, f"u₁₂ = {q ** 12:,.4g}".replace(",", " ").replace(".", ","), ha="right", fontsize=10,
                color="0.3")
        fig.tight_layout()

    animate(OUT / "geometrique_raison.gif", (8.5, 4.2), draw, len(qs), duration_ms=110, hold_last_ms=2000,
            hold_first_ms=1500)


def smoothing() -> None:
    x = [14, 11, 17, 20, 23, 14]
    k = 3
    ma = [sum(x[i - k + 1:i + 1]) / k for i in range(k - 1, len(x))]
    beta = 0.8
    ema = [x[0]]
    for v in x[1:]:
        ema.append(beta * ema[-1] + (1 - beta) * v)
    frames = [("ma", i) for i in range(len(ma))] + [("ema", i) for i in range(len(x))]

    def draw(fig, f):
        stage, i = frames[f]
        ax = fig.subplots()
        t = np.arange(1, 7)
        ax.plot(t, x, "o-", color="0.55", lw=1.2, ms=7, label="la série x₁ … x₆")
        for tt, v in zip(t, x):
            ax.text(tt, v + 0.7, str(v), ha="center", fontsize=10, color="0.35")
        if stage == "ma":
            lo, hi = i + 1, i + k
            ax.axvspan(lo - 0.3, hi + 0.3, color=C[0], alpha=0.15, label=f"la fenêtre de {k} valeurs")
            ax.plot(t[k - 1:k + i], ma[:i + 1], "s-", color=C[0], lw=2.2, ms=8, label="moyenne mobile mₜ")
            ax.text(hi, ma[i] - 2.2, f"m{'₃₄₅₆'[i]} = ({' + '.join(str(v) for v in x[i:i + k])}) / 3 = {fr(ma[i], 0)}",
                    ha="right", fontsize=10.5, color=C[0])
            ax.set_title(f"Moyenne mobile : la fenêtre glisse, une valeur entre, la plus ancienne sort (t = {hi})",
                         fontsize=10.5)
        else:
            ax.plot(t[:i + 1], ema[:i + 1], "D-", color=C[1], lw=2.2, ms=7, label="moyenne exponentielle eₜ, β = 0,8")
            if i == 0:
                ax.text(1, ema[0] - 2.2, "e₁ = x₁ = 14", fontsize=10.5, color=C[1])
            else:
                ax.text(t[i], ema[i] - 2.4, f"e{'₁₂₃₄₅₆'[i]} = 0,8 × {fr(ema[i - 1], 2)} + 0,2 × {x[i]} = {fr(ema[i], 2)}",
                        ha="right" if i > 2 else "left", fontsize=10.5, color=C[1])
            ax.set_title("Moyenne exponentielle : chaque valeur pèse 20 %, le passé 80 % (il s'oublie peu à peu)",
                         fontsize=10.5)
        ax.set(xlim=(0.5, 6.5), ylim=(8, 27), xlabel="t", ylabel="valeur", xticks=t)
        ax.legend(loc="upper left", fontsize=9)
        fig.tight_layout()

    animate(OUT / "lissage_anim.gif", (9, 4.2), draw, len(frames), duration_ms=1300, hold_last_ms=3000)


def main() -> int:
    print("R5 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    ratio()
    smoothing()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
