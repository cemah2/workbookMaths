#!/usr/bin/env python
"""Animated figures of chapter M26 (used by Claude).

    python tools/chapters/anim_m26.py

Writes into chapitres/m26_markov_bellman/figures/:

* ``markov_oubli.gif`` : the shelf chain of §1 (0, 1 or 2 articles on Saturday evening; the matrix of the static figures): a
  start concentrated on one state, then the law μₙ = μ₀ Pⁿ after n steps, shown as three bars, converging to the
  stationary law π (dashed) whatever the start; the small graph on the right recalls the transitions.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M26") / "figures"
P = np.array([[0.0, 0.0, 1.0], [0.7, 0.3, 0.0], [0.2, 0.5, 0.3]])
STATES = ["0 article", "1 article", "2 articles"]
SHORT = ["0", "1", "2"]


def stationary(P):
    w, v = np.linalg.eig(P.T)
    pi = np.real(v[:, np.argmin(np.abs(w - 1))])
    return pi / pi.sum()


def forgetting() -> None:
    pi = stationary(P)
    starts = {"départ : étagère vide (0)": np.array([1.0, 0.0, 0.0]),
              "départ : étagère pleine (2)": np.array([0.0, 0.0, 1.0])}
    n_steps = 14
    laws = {name: [mu] for name, mu in starts.items()}
    for name in laws:
        for _ in range(n_steps):
            laws[name].append(laws[name][-1] @ P)
    pos = {0: (0.0, 0.0), 1: (2.0, 0.0), 2: (1.0, 1.6)}

    def draw(fig, n):
        axes = fig.subplots(1, 3, width_ratios=[1, 1, 0.9])
        for ax, (name, seq), colour in zip(axes[:2], laws.items(), (C[0], C[1])):
            mu = seq[n]
            ax.bar(range(3), pi, color="none", edgecolor="black", ls="--", lw=1.3, label="loi stationnaire π")
            ax.bar(range(3), mu, color=colour, alpha=0.75, label=f"μₙ, {name}")
            for j, p in enumerate(mu):
                ax.text(j, p + 0.02, fr(p, 2), ha="center", fontsize=9)
            ax.set(xticks=range(3), xticklabels=STATES, ylim=(0, 1.08), ylabel="probabilité")
            dist = float(np.abs(mu - pi).sum()) / 2
            ax.set_title(f"n = {n} : écart à π = {fr(dist, 3)}", fontsize=10.5, color=colour)
            ax.legend(fontsize=8.5, loc="upper right")
        ax = axes[2]
        ax.set_axis_off()
        ax.set(xlim=(-0.6, 2.6), ylim=(-0.6, 2.2), aspect="equal")
        for i, (x, y) in pos.items():
            ax.add_patch(__import__("matplotlib").patches.Circle((x, y), 0.32, fc="white", ec="0.2", lw=1.5))
            ax.text(x, y, SHORT[i], ha="center", va="center", fontsize=13)
        edges = {(0, 2): (0.3, (-0.42, 0.0)), (2, 0): (0.3, (0.42, 0.0)), (2, 1): (0.25, (0.38, 0.05)),
                 (1, 0): (0.0, (0.0, -0.22))}
        for (i, j), (rad, (dx, dy)) in edges.items():
            (x0, y0), (x1, y1) = pos[i], pos[j]
            d = np.array([x1 - x0, y1 - y0])
            d = d / np.linalg.norm(d)
            start, end = np.array([x0, y0]) + 0.36 * d, np.array([x1, y1]) - 0.36 * d
            ax.annotate("", xy=end, xytext=start,
                        arrowprops={"arrowstyle": "-|>", "color": "0.3", "lw": 1.2,
                                    "connectionstyle": f"arc3,rad={rad}"})
            mid = (start + end) / 2 + rad * 0.5 * np.linalg.norm(end - start) * np.array([d[1], -d[0]])
            ax.text(mid[0] + dx, mid[1] + dy, fr(P[i, j], 1), fontsize=9, ha="center", va="center", color="0.3")
        for i in (1, 2):
            ax.annotate(f"↻ {fr(P[i, i], 1)}", pos[i], xytext=(pos[i][0] + 0.42, pos[i][1] + 0.4), ha="left",
                        fontsize=9, color="0.3")
        ax.set_title("La boutique : articles restants", fontsize=10.5)
        fig.suptitle("Une chaîne de Markov oublie son point de départ : μₙ = μ₀ Pⁿ tend vers π", fontsize=11)
        fig.tight_layout()

    animate(OUT / "markov_oubli.gif", (11.5, 4.2), draw, n_steps + 1, duration_ms=700, hold_last_ms=2500,
            hold_first_ms=1500)


def main() -> int:
    print("M26 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    forgetting()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
