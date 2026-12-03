#!/usr/bin/env python
"""Animated figures of chapter M05b (used by Claude).

    python tools/chapters/anim_m05b.py

Writes into chapitres/m05b_gradient/figures/:

* ``plan_tangent_3d.gif`` : the surface z = 2x² + y² and its tangent plane at (0,5 ; 1) (the example of §5), the camera
  turning around : the plane touches the surface at one point and follows its two slopes there.
* ``descente_pas.gif`` : gradient descent on f(x, y) = (x − 3)² + 2(y + 1)², the example of §8, from (0, 0), step
  by step, with two step sizes side by side: η = 0,1 (the fiche's value, a smooth path) and η = 0,45 (a path that
  zigzags across the valley before settling). The right panel follows f along the way. The two paths still converge:
  the step beyond which the iteration blows up is the matter of M19.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M05b") / "figures"


def f(p):
    return (p[0] - 3) ** 2 + 2 * (p[1] + 1) ** 2


def grad(p):
    return np.array([2 * (p[0] - 3), 4 * (p[1] + 1)])


def path(eta, steps):
    p = np.array([0.0, 0.0])
    out = [p.copy()]
    for _ in range(steps):
        p = p - eta * grad(p)
        out.append(p.copy())
    return np.array(out)


def descent() -> None:
    steps = 14
    etas = (0.1, 0.45)
    paths = {eta: path(eta, steps) for eta in etas}
    xs, ys = np.linspace(-1.2, 5.2, 160), np.linspace(-3.4, 1.6, 140)
    X, Y = np.meshgrid(xs, ys)
    Z = f((X, Y))
    levels = [0.25, 1, 2.5, 5, 8, 11, 15, 20, 26]

    def draw(fig, k):
        axes = fig.subplots(1, 3, width_ratios=[1, 1, 0.9])
        for ax, eta, color in zip(axes[:2], etas, (C[0], C[1])):
            ax.contour(X, Y, Z, levels=levels, cmap="viridis", linewidths=1)
            ax.plot(3, -1, "*", color="black", ms=11, zorder=6)
            pts = paths[eta][: k + 1]
            ax.plot(pts[:, 0], pts[:, 1], "-o", color=color, lw=1.6, ms=4.5, zorder=5)
            ax.plot(pts[-1, 0], pts[-1, 1], "o", color=color, ms=8, zorder=6, mec="black")
            if k < steps:
                g = grad(pts[-1])
                ax.annotate("", xy=pts[-1] - eta * g, xytext=pts[-1],
                            arrowprops={"arrowstyle": "-|>", "color": color, "lw": 1.3, "ls": "--", "alpha": 0.7})
            ax.set(xlim=(-1.2, 5.2), ylim=(-3.4, 1.6), aspect="equal", xlabel="x", ylabel="y")
            ax.set_title(f"η = {fr(eta, 2)} : après {k} pas, f = {fr(f(pts[-1]), 2)}", fontsize=10.5, color=color)
        ax = axes[2]
        for eta, color in zip(etas, (C[0], C[1])):
            vals = [f(p) for p in paths[eta][: k + 1]]
            ax.plot(range(len(vals)), vals, "-o", color=color, ms=4, lw=1.6, label=f"η = {fr(eta, 2)}")
        ax.set(xlim=(-0.3, steps + 0.3), ylim=(0, 12), xlabel="pas k", ylabel="f(xₖ)")
        ax.set_title("f baisse à chaque pas", fontsize=10.5)
        ax.legend(fontsize=9)
        fig.suptitle("Descente de gradient : xₖ₊₁ = xₖ − η ∇f(xₖ), depuis (0, 0) ; l'étoile est l'argmin (3, −1)",
                     fontsize=11)
        fig.tight_layout()

    animate(OUT / "descente_pas.gif", (12.5, 4.4), draw, steps + 1, duration_ms=650, hold_last_ms=2500,
            hold_first_ms=1200)


def tangent_plane() -> None:
    a, b = 0.5, 1.0
    fab = 2 * a * a + b * b
    fx, fy = 4 * a, 2 * b
    xs = np.linspace(-1.5, 1.5, 60)
    ys = np.linspace(-1.5, 2.0, 60)
    X, Y = np.meshgrid(xs, ys)
    Z = 2 * X ** 2 + Y ** 2
    px = np.linspace(a - 0.8, a + 0.8, 12)
    py = np.linspace(b - 0.8, b + 0.8, 12)
    PX, PY = np.meshgrid(px, py)
    PZ = fab + fx * (PX - a) + fy * (PY - b)
    azims = np.linspace(-60, 300, 30, endpoint=False)

    def draw(fig, k):
        ax = fig.add_subplot(projection="3d")
        ax.plot_surface(X, Y, Z, cmap="viridis", alpha=0.75, linewidth=0, rstride=3, cstride=3)
        ax.plot_surface(PX, PY, PZ, color=C[1], alpha=0.55, linewidth=0)
        ax.plot([a], [b], [fab], "o", color="black", ms=7, zorder=10)
        ax.view_init(elev=22 + 8 * np.sin(np.radians(azims[k])), azim=azims[k])
        ax.set(xlabel="x", ylabel="y", zlabel="z", zlim=(0, 6))
        ax.set_title("La surface z = 2x² + y² et son plan tangent en (0,5 ; 1)\nz = 1,5 + 2(x − 0,5) + 2(y − 1)",
                     fontsize=10)

    animate(OUT / "plan_tangent_3d.gif", (6.4, 5.0), draw, len(azims), duration_ms=160, hold_last_ms=800)


def main() -> int:
    print("M05b animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    tangent_plane()
    descent()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
