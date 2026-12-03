#!/usr/bin/env python
"""Animated figures of chapter M20 (used by Claude).

    python tools/chapters/anim_m20.py

Writes into chapitres/m20_tenseurs_normalisation/figures/:

* ``axes_tenseur.gif`` : a block of shape (3, 4, 5) drawn as little cubes ; for axis = 0, then 1, then 2, the slices
  along that axis light up one after the other, then the block collapses along that axis into a slab : the shape loses
  the summed axis, (4, 5), (3, 5) or (3, 4). The picture of §2 (reductions along an axis).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from matplotlib.colors import to_rgba

from anim_kit import C, animate, chapter_dir, ease

OUT = chapter_dir("M20") / "figures"
SHAPE = (3, 4, 5)
FACE = {0: "#2a78d6", 1: "#eb6834", 2: "#1baf7a"}


def axes_tenseur() -> None:
    frames = []
    for axis in range(3):
        frames.append(("show", axis, 0))
        for i in range(SHAPE[axis]):
            frames.append(("slice", axis, i))
        for j in range(6):
            frames.append(("collapse", axis, j / 5))
        frames.append(("done", axis, 0))

    def draw(fig, k):
        mode, axis, val = frames[k]
        ax = fig.add_subplot(projection="3d")
        filled = np.ones(SHAPE, dtype=bool)
        colours = np.zeros(SHAPE + (4,))
        colours[...] = (0.894, 0.890, 0.875, 1.0)                 # #e4e3df
        if mode == "slice":                       # the other cubes become translucent so that the slice shows through
            colours[...] = (0.9, 0.9, 0.88, 0.12)
            idx = [slice(None)] * 3
            idx[axis] = val
            colours[tuple(idx)] = to_rgba(FACE[axis])
        if mode in ("collapse", "done"):
            t = ease(val) if mode == "collapse" else 1.0
            keep = max(1, int(round(SHAPE[axis] * (1 - t))))
            idx = [slice(None)] * 3
            idx[axis] = slice(0, keep)
            filled = np.zeros(SHAPE, dtype=bool)
            filled[tuple(idx)] = True
            colours[...] = to_rgba(FACE[axis])
        ax.voxels(filled, facecolors=colours, edgecolor=(0.32, 0.32, 0.31, 0.5 if mode == "slice" else 1.0), linewidth=0.4)
        ax.set(xlim=(0, 5), ylim=(0, 5), zlim=(0, 5), xticks=[], yticks=[], zticks=[])
        ax.set_xlabel("axis 0 (taille 3)", fontsize=8.5, labelpad=-8)
        ax.set_ylabel("axis 1 (taille 4)", fontsize=8.5, labelpad=-8)
        ax.set_zlabel("axis 2 (taille 5)", fontsize=8.5, labelpad=-8)
        ax.view_init(elev=24, azim=-58)
        rest = [s for a, s in enumerate(SHAPE) if a != axis]
        titles = {
            "show": f"Un tableau de forme (3, 4, 5) : on va sommer le long de axis = {axis}",
            "slice": f"axis = {axis} : la tranche d'indice {val} (sur {SHAPE[axis]}) le long de cet axe, forme ({rest[0]}, {rest[1]})",
            "collapse": f"T.sum(axis={axis}) : les {SHAPE[axis]} tranches s'additionnent terme à terme",
            "done": f"Résultat : forme ({rest[0]}, {rest[1]}), l'axe sommé a disparu, les autres gardent leur ordre",
        }
        ax.set_title(titles[mode], fontsize=10, color=FACE[axis] if mode != "show" else "black")

    animate(OUT / "axes_tenseur.gif", (6.6, 5.2), draw, len(frames), duration_ms=420, hold_last_ms=2500, hold_first_ms=1200)


def main() -> int:
    print("M20 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    axes_tenseur()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
