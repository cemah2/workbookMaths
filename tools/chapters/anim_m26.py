#!/usr/bin/env python
"""Animated figures of chapter M26 (used by Claude).

    python tools/chapters/anim_m26.py

Writes into chapitres/m26_markov_bellman/figures/:

* ``markov_oubli.gif`` : the shelf chain of §1 (0, 1 or 2 articles on Saturday evening; the matrix of the static figures): a
  start concentrated on one state, then the law μₙ = μ₀ Pⁿ after n steps, shown as three bars, converging to the
  stationary law π (dashed) whatever the start; the small graph on the right recalls the transitions.
* ``bellman_iteres.gif`` : the value iteration V ← r + γ P V of §6 on the same shop, γ = 0,85, from V = 0 : the three
  values climb towards 23,46, 28,13 and 33,48 ; on the right, the error ‖V_k − V*‖∞ in log scale, under the a priori
  bound ‖V*‖∞ γᵏ ; the graph carries the current values.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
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


R = np.array([-5.0, 7.0, 9.0])
GAMMA = 0.85


def bellman() -> None:
    v_star = np.linalg.solve(np.eye(3) - GAMMA * P, R)
    n = 40
    vs = [np.zeros(3)]
    for _ in range(n):
        vs.append(R + GAMMA * P @ vs[-1])
    vs = np.array(vs)
    errs = np.abs(vs - v_star).max(axis=1)
    pos = {0: (0.0, 0.0), 1: (1.0, 0.0), 2: (0.5, 0.8)}

    def draw(fig, k):
        ax = fig.add_subplot(1, 3, 1)
        for (a, b), p in np.ndenumerate(P):
            if p == 0 or a == b:
                continue
            xa, ya = pos[a]
            xb, yb = pos[b]
            ax.annotate("", xy=(xb, yb), xytext=(xa, ya),
                        arrowprops=dict(arrowstyle="-|>", color="#9a9893", lw=1 + 2 * p, shrinkA=22, shrinkB=22,
                                        connectionstyle="arc3,rad=0.18"))
        for s_, (x, y) in pos.items():
            ax.add_patch(plt.Circle((x, y), 0.17, color=C[s_], alpha=0.9))
            ax.text(x, y + 0.03, SHORT[s_], ha="center", va="center", color="white", fontsize=13, fontweight="bold")
            ax.text(x, y - 0.06, f"V = {fr(vs[k][s_], 2)}", ha="center", va="center", color="white", fontsize=7.5)
            ax.text(x + (0.3 if s_ == 2 else 0), y - (0.0 if s_ == 2 else 0.3), f"r = {fr(R[s_], 0)}", ha="left" if s_ == 2 else "center", fontsize=8.5, color="#52514e")
        ax.set(xlim=(-0.4, 1.4), ylim=(-0.5, 1.15), aspect="equal")
        ax.axis("off")
        ax.set_title(f"Itération {k} : V ← r + γ P V, γ = 0,85", fontsize=10)
        ax = fig.add_subplot(1, 3, 2)
        for s_ in range(3):
            ax.plot(range(k + 1), vs[: k + 1, s_], "-o", color=C[s_], ms=3, lw=1.5, label=f"V({s_})")
            ax.axhline(v_star[s_], color=C[s_], ls=":", lw=1)
        ax.set(xlim=(0, n), ylim=(0, 36), xlabel="itération k", title="Les trois valeurs montent vers V*")
        ax.title.set_fontsize(10)
        ax.legend(loc="lower right", fontsize=8)
        ax = fig.add_subplot(1, 3, 3)
        ax.plot(range(k + 1), errs[: k + 1], "-o", color="black", ms=3, lw=1.5, label="‖Vₖ − V*‖∞")
        ax.plot(range(n + 1), np.abs(v_star).max() * GAMMA ** np.arange(n + 1), "--", color=C[1], lw=1.2,
                label="borne ‖V*‖∞ · 0,85ᵏ")
        ax.set(yscale="log", xlim=(0, n), ylim=(1e-3, 60), xlabel="itération k", title="L'erreur en échelle log :\ndivisée par au moins 1/γ à chaque pas")
        ax.title.set_fontsize(10)
        ax.legend(loc="upper right", fontsize=8)
        fig.tight_layout()

    animate(OUT / "bellman_iteres.gif", (10.2, 3.6), draw, n + 1, duration_ms=260, hold_last_ms=2800, hold_first_ms=1000)


def main() -> int:
    print("M26 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    forgetting()
    bellman()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
