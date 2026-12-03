#!/usr/bin/env python
"""Animated figures of chapter M21 (used by Claude).

    python tools/chapters/anim_m21.py

Writes into chapitres/m21_convolution/figures/:

* ``glisser_anim.gif`` : the sliding window of §2 as a film, on the signal x = (2, 5, −1, 3, 0, 4) and the kernel
  w = (3, 1, −2) of the static figure ``glisser_retourner.png`` (cross-correlation, the kernel as the libraries read
  it): at each position, the three products, their sum, and the output filling up cell by cell.
* ``lissage_anim.gif`` : a noisy signal smoothed by a moving average, the window sliding along it and the output
  curve drawn as it goes: convolution = « glisser, multiplier, sommer », on a signal long enough to see the effect.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M21") / "figures"
X_SIG = [2, 5, -1, 3, 0, 4]
W_SIG = [3, 1, -2]


def signed(v: float) -> str:
    return f"{v:g}".replace("-", "−")


def cell(ax, x0, y0, text, fc="white", ec="0.3", alpha=1.0, fontsize=12):
    ax.add_patch(Rectangle((x0, y0), 1, 0.8, facecolor=fc, edgecolor=ec, alpha=alpha, lw=1.2))
    ax.text(x0 + 0.5, y0 + 0.4, text, ha="center", va="center", fontsize=fontsize)


def sliding() -> None:
    x, w = np.array(X_SIG, float), np.array(W_SIG, float)
    n_out = len(x) - len(w) + 1
    out = [float(np.dot(w, x[i:i + 3])) for i in range(n_out)]
    frames = [(i, s) for i in range(n_out) for s in ("place", "multiply", "sum")] + [(n_out, "done")]

    def draw(fig, k):
        i, stage = frames[k]
        ax = fig.subplots()
        ax.set_axis_off()
        ax.set(xlim=(-2.6, 7.4), ylim=(-0.6, 4.2))
        ax.text(-2.5, 3.6, "signal x", fontsize=11, va="center")
        pos = min(i, n_out - 1)
        for j, v in enumerate(x):
            hl = stage != "done" and pos <= j < pos + 3
            cell(ax, j, 3.2, signed(v), fc=C[0] if hl else "white", alpha=0.3 if hl else 1.0)
            ax.text(j + 0.5, 4.05, f"{j}", ha="center", fontsize=9, color="0.4")
        ax.text(-2.5, 2.4, "noyau w = (3, 1, −2)", fontsize=11, va="center")
        if stage != "done":
            for u, v in enumerate(w):
                cell(ax, pos + u, 2.0, signed(v), fc=C[0], alpha=0.5)
            ax.annotate("", xy=(pos + 1.5, 3.2), xytext=(pos + 1.5, 2.85),
                        arrowprops={"arrowstyle": "-", "color": "0.5", "lw": 0})
        if stage in ("multiply", "sum"):
            def paren(v):
                return f"({signed(v)})" if v < 0 else signed(v)
            prods = [f"{paren(w[u])}·{paren(x[pos + u])}" for u in range(3)]
            ax.text(-2.5, 1.3, "produits", fontsize=11, va="center")
            for u in range(3):
                cell(ax, pos + u, 0.9, prods[u], fc=C[1], alpha=0.25, fontsize=10)
        if stage == "sum":
            ax.text(pos + 3.3, 1.3, f"somme = {signed(out[pos])}", fontsize=12, va="center", color=C[1],
                    fontweight="bold")
        ax.text(-2.5, 0.2, "sortie (valide)", fontsize=11, va="center")
        for j in range(n_out):
            known = j < i or (j == i and stage == "sum")
            cell(ax, j + 1, -0.2, signed(out[j]) if known else "", fc=C[1] if known else "white",
                 alpha=0.45 if known else 1.0)
        titles = {"place": f"position {pos} : poser le noyau sur x[{pos}], x[{pos + 1}], x[{pos + 2}]",
                  "multiply": f"position {pos} : multiplier terme à terme",
                  "sum": f"position {pos} : sommer, écrire la sortie n° {pos}",
                  "done": "Quatre positions, quatre nombres : la sortie a 6 − 3 + 1 = 4 cases"}
        ax.set_title(f"Glisser, multiplier, sommer — {titles[stage]}", fontsize=11)
        fig.tight_layout()

    animate(OUT / "glisser_anim.gif", (9.5, 4.3), draw, len(frames), duration_ms=800, hold_last_ms=3000)


def smoothing() -> None:
    rng = np.random.default_rng(21)
    t = np.arange(60)
    signal = 3 * np.sin(t / 9) + 0.5 * np.cos(t / 2.1) + rng.normal(0, 0.7, 60)
    k = 7
    kernel = np.ones(k) / k
    out = np.convolve(signal, kernel, "valid")
    positions = list(range(0, len(out), 2)) + [len(out) - 1]

    def draw(fig, j):
        i = positions[j]
        ax = fig.subplots()
        ax.plot(t, signal, "o-", color="0.6", ms=3, lw=1, label="signal x (bruité)")
        ax.axvspan(i - 0.5, i + k - 0.5, color=C[0], alpha=0.15, label=f"la fenêtre : {k} valeurs")
        ax.plot(t[i:i + k], signal[i:i + k], "o", color=C[0], ms=5)
        centre = t[i + k // 2]
        ax.plot(t[k // 2:k // 2 + i + 1], out[:i + 1], "-", color=C[1], lw=2.4, label=f"sortie : moyenne de la fenêtre")
        ax.plot(centre, out[i], "o", color=C[1], ms=8, mec="black")
        ax.annotate("", xy=(centre, out[i]), xytext=(centre, signal[i:i + k].max() + 0.6),
                    arrowprops={"arrowstyle": "-|>", "color": C[1], "lw": 1.2})
        ax.set(xlim=(-1, 60), ylim=(-5.5, 5.5), xlabel="indice", ylabel="valeur")
        ax.set_title(f"Moyenne mobile = convolution par w = (1/7, …, 1/7) : position {i}, sortie = {fr(out[i], 2)}",
                     fontsize=10.5)
        ax.legend(loc="lower left", fontsize=9, ncol=3)
        fig.tight_layout()

    animate(OUT / "lissage_anim.gif", (9.5, 3.9), draw, len(positions), duration_ms=160, hold_last_ms=2500)


def main() -> int:
    print("M21 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    sliding()
    smoothing()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
