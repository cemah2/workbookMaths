#!/usr/bin/env python
"""Animated figures of chapter M10 (used by Claude).

    python tools/chapters/anim_m10.py

Writes into chapitres/m10_separabilite_convexite/figures/:

* ``enveloppe_convexe.gif`` : the convex hull of the cloud A of §2 wrapped step by step (the gift-wrapping walk) :
  from the lowest point, turn the string until it touches the next point, and so on ; the inner points are never
  touched. Then a point is added inside the hull of B as well, and the two hulls meet : no line can separate them.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir

OUT = chapter_dir("M10") / "figures"
A = np.array([[4, 3], [8, 3], [8, 7], [5, 7], [6, 3], [6, 5]], dtype=float)
B = np.array([[-1, 0], [3, 0], [0, 4], [1, 2], [1, 0]], dtype=float)


def wrap(points):
    """Gift wrapping: the hull vertices in order, starting from the lowest (then leftmost) point."""
    pts = [tuple(p) for p in points]
    start = min(pts, key=lambda p: (p[1], p[0]))
    hull, cur = [start], start
    while True:
        cand = None
        for p in pts:
            if p == cur:
                continue
            if cand is None:
                cand = p
                continue
            cross = (cand[0] - cur[0]) * (p[1] - cur[1]) - (cand[1] - cur[1]) * (p[0] - cur[0])
            if cross < 0 or (cross == 0 and np.hypot(p[0] - cur[0], p[1] - cur[1]) > np.hypot(cand[0] - cur[0], cand[1] - cur[1])):
                cand = p
        cur = cand
        if cur == start:
            break
        hull.append(cur)
    return np.array(hull)


def hull_anim() -> None:
    hullA, hullB = wrap(A), wrap(B)
    frames = [("start", 0)] + [("edge", i) for i in range(1, len(hullA) + 1)] + [("done", 0)] * 2 + [("B", 0)] * 2 + [("meet", 0)] * 3

    def draw(fig, k):
        stage, i = frames[k]
        ax = fig.subplots()
        ax.scatter(A[:, 0], A[:, 1], color=C[0], s=60, zorder=5, label="nuage A")
        ax.scatter(B[:, 0], B[:, 1], color=C[1], s=60, marker="s", zorder=5, label="nuage B")
        if stage == "edge":
            closed = np.vstack([hullA[: i + 1]]) if i < len(hullA) else np.vstack([hullA, hullA[:1]])
            ax.plot(closed[:, 0], closed[:, 1], color=C[0], lw=2)
            if i < len(hullA):
                ax.plot([hullA[i][0]], [hullA[i][1]], "o", color=C[3], ms=14, mfc="none", mew=2)
            ax.set_title(f"On enroule la ficelle autour de A : sommet {min(i, len(hullA))} sur {len(hullA)}", fontsize=11)
        elif stage in ("done", "B", "meet"):
            ax.fill(hullA[:, 0], hullA[:, 1], color=C[0], alpha=0.15)
            ax.plot(np.r_[hullA[:, 0], hullA[0, 0]], np.r_[hullA[:, 1], hullA[0, 1]], color=C[0], lw=2)
            if stage == "done":
                ax.set_title("conv(A) : le plus petit convexe qui contient A ; les points intérieurs n'y changent rien",
                             fontsize=10.5)
            else:
                ax.fill(hullB[:, 0], hullB[:, 1], color=C[1], alpha=0.15)
                ax.plot(np.r_[hullB[:, 0], hullB[0, 0]], np.r_[hullB[:, 1], hullB[0, 1]], color=C[1], lw=2)
                if stage == "B":
                    ax.plot([-1.5, 9], [7.5, -3], color="0.3", lw=1.5, ls="--")
                    ax.set_title("Deux enveloppes disjointes : une droite les sépare (ici x₁ + x₂ = 6)", fontsize=10.5)
                else:
                    P = np.array([7.0, 5.0])
                    hb2 = wrap(np.vstack([B, P]))
                    ax.fill(hb2[:, 0], hb2[:, 1], color=C[1], alpha=0.12)
                    ax.plot(np.r_[hb2[:, 0], hb2[0, 0]], np.r_[hb2[:, 1], hb2[0, 1]], color=C[1], lw=2, ls=":")
                    ax.scatter([P[0]], [P[1]], color=C[1], s=90, marker="s", zorder=6)
                    ax.annotate("on ajoute (7, 5) à B", P, xytext=(7.4, 6.2), fontsize=10, color=C[1],
                                arrowprops={"arrowstyle": "->", "color": C[1]})
                    ax.set_title("Les deux enveloppes se chevauchent : aucune droite ne sépare plus A et B", fontsize=10.5)
        else:
            ax.set_title("Deux nuages de points du plan", fontsize=11)
        ax.set(xlim=(-2, 9.6), ylim=(-1, 8.2), aspect="equal", xlabel="x₁", ylabel="x₂")
        ax.legend(loc="upper left", fontsize=9)
        fig.tight_layout()

    animate(OUT / "enveloppe_convexe.gif", (7, 5.6), draw, len(frames), duration_ms=1000, hold_last_ms=3500,
            hold_first_ms=1500)


def main() -> int:
    print("M10 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    hull_anim()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
