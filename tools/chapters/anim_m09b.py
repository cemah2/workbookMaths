#!/usr/bin/env python
"""Animated figures of chapter M09b (used by Claude).

    python tools/chapters/anim_m09b.py

Writes into chapitres/m09b_moindres_carres/figures/:

* ``projection_3d.gif`` : the picture of §3 seen from all sides : y, the plane of the columns of X, the projection
  ŷ = Hy and the residual r = y − ŷ, perpendicular to the plane. The camera turns ; at one moment the plane is seen
  edge-on and the right angle is obvious.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir

OUT = chapter_dir("M09b") / "figures"


def projection() -> None:
    a1, a2 = np.array([2.0, 0.0, 0.0]), np.array([0.6, 2.0, 0.0])
    y = np.array([1.6, 1.4, 1.8])
    y_hat = np.array([1.6, 1.4, 0.0])
    azims = np.linspace(-62, 298, 32, endpoint=False)
    elevs = 20 + 16 * np.sin(np.linspace(0, 2 * np.pi, 32, endpoint=False))  # from 4° (edge-on) to 36°

    def draw(fig, k):
        ax = fig.add_subplot(projection="3d")
        s, t = np.meshgrid(np.linspace(-0.2, 1.2, 2), np.linspace(-0.2, 1.1, 2))
        plane = s[..., None] * a1 + t[..., None] * a2
        ax.plot_surface(plane[..., 0], plane[..., 1], plane[..., 2], color=C[0], alpha=0.18, edgecolor="none")
        o = np.zeros(3)
        for start, end, colour, lw, ls in ((o, a1, C[0], 1.6, "-"), (o, a2, C[0], 1.6, "-"), (o, y, "black", 2.2, "-"),
                                           (o, y_hat, C[1], 2.2, "-"), (y_hat, y, C[3], 2.0, "--")):
            ax.quiver(*start, *(end - start), color=colour, lw=lw, linestyle=ls, arrow_length_ratio=0.08)
        # the right angle between r and the plane, drawn in the plane spanned by r and ŷ
        u = y_hat / np.linalg.norm(y_hat) * 0.22
        corner = np.array([y_hat - u, y_hat - u + np.array([0, 0, 0.22]), y_hat + np.array([0, 0, 0.22])])
        ax.plot(corner[:, 0], corner[:, 1], corner[:, 2], color=C[3], lw=1.2)
        ax.text(*(y + np.array([0.0, 0.0, 0.12])), "y", fontsize=12, fontweight="bold")
        ax.text(*(y_hat + np.array([0.12, -0.25, 0.0])), "ŷ = Hy", color=C[1], fontsize=11)
        ax.text(*(y_hat + np.array([0.12, 0.0, 1.1])), "r = y − ŷ", color=C[3], fontsize=11)
        ax.text(1.2, 2.0, 0.0, "plan des colonnes de X", color=C[0], fontsize=9)
        ax.set(xlim=(-0.2, 2.4), ylim=(-0.4, 2.2), zlim=(0, 2), xticks=[], yticks=[], zticks=[])
        ax.view_init(elev=elevs[k], azim=azims[k])
        ax.set_title("ŷ est le point du plan le plus proche de y :\nle résidu r est perpendiculaire au plan (équations normales)",
                     fontsize=10.5)

    animate(OUT / "projection_3d.gif", (6.4, 5.4), draw, len(azims), duration_ms=160, hold_last_ms=800)


def main() -> int:
    print("M09b animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    projection()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
