#!/usr/bin/env python
"""Animated figures of chapter M28 (used by Claude).

    python tools/chapters/anim_m28.py

Writes into chapitres/m28_gram_echantillonnage/figures/:

* ``montee_projetee.gif`` : the drone of §3 in the hangar [0, 10]², maximising f(x) = ‖x − c‖² with c = (4, 6) by a
  projected gradient ascent : four starts, one per region, and after each step the point is clipped back into the
  square ; each path slides along a wall once a coordinate is saturated and ends at the corner of its own region,
  72, 52, 52 or 32 m² : a local maximum, not always the best.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M28") / "figures"
CENTRE = np.array([4.0, 6.0])


def montee() -> None:
    starts = [np.array([3.4, 5.2]), np.array([4.6, 5.3]), np.array([3.3, 6.8]), np.array([4.7, 6.6])]
    eta, n = 0.09, 26
    paths = []
    for s in starts:
        x = s.copy()
        pts = [x.copy()]
        for _ in range(n):
            x = np.clip(x + eta * 2 * (x - CENTRE), 0, 10)
            pts.append(x.copy())
        paths.append(np.array(pts))
    g = np.linspace(0, 10, 201)
    X, Y = np.meshgrid(g, g)
    F = (X - CENTRE[0]) ** 2 + (Y - CENTRE[1]) ** 2

    def draw(fig, k):
        ax = fig.add_subplot()
        ax.contourf(X, Y, F, levels=20, cmap="YlOrRd", alpha=0.75)
        ax.contour(X, Y, F, levels=10, colors="white", linewidths=0.5)
        ax.axvline(CENTRE[0], color="#52514e", ls="--", lw=1)
        ax.axhline(CENTRE[1], color="#52514e", ls="--", lw=1)
        ax.plot(*CENTRE, "x", color="black", ms=12, mew=2.5)
        ax.text(CENTRE[0] + 0.15, CENTRE[1] - 0.5, "c = (4, 6)", fontsize=9)
        for j, pts in enumerate(paths):
            shown = pts[: k + 1]
            ax.plot(shown[:, 0], shown[:, 1], "-o", color=C[j], ms=3.5, lw=1.6)
            ax.plot(*shown[-1], "o", color=C[j], ms=9, mec="white", mew=1.5, zorder=5)
        for corner, val in (((10, 0), 72), ((0, 0), 52), ((10, 10), 52), ((0, 10), 32)):
            ax.text(corner[0] + (0.3 if corner[0] == 0 else -0.3), corner[1] + (0.3 if corner[1] == 0 else -0.6),
                    f"{val} m²", ha="left" if corner[0] == 0 else "right", fontsize=10, fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.8))
        ax.set(xlim=(0, 10), ylim=(0, 10), aspect="equal", xlabel="x₁ (m)", ylabel="x₂ (m)")
        vals = ", ".join(fr(float(((p[k] - CENTRE) ** 2).sum()), 1) for p in paths)
        ax.set_title(f"Montée projetée sur f(x) = ‖x − c‖², pas {k} : x ← clip(x + η ∇f, 0, 10)\nf aux quatre points : {vals} m²",
                     fontsize=10)

    animate(OUT / "montee_projetee.gif", (6.4, 6.6), draw, n + 1, duration_ms=200, hold_last_ms=2800, hold_first_ms=1000)


def main() -> int:
    print("M28 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    montee()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
