#!/usr/bin/env python
"""Animated figures of chapter M12c (used by Claude).

    python tools/chapters/anim_m12c.py

Writes into chapitres/m12c_valeurs_propres/figures/:

* ``vecteurs_propres_tour.gif`` : a unit vector x turns around the circle ; the arrow A x turns with it, with
  A = [[1, 2], [3, 2]] (the matrix of the static figures: eigenvalues 4 and −1, eigenvectors (2, 3) and (1, −1)).
  Most of the time A x points elsewhere than x; four times per turn the two arrows line up: x is then an eigenvector,
  and A x = λ x.
* ``puissance_iteree.gif`` : the power method on the same A from x₀ = (1, 0): the iterates x ← A x / ‖A x‖ swing
  towards the direction of the dominant eigenvector v₁ ∝ (2, 3).
* ``formes_quadratiques_anim.gif`` : the quadratic form Q(x) = λ₁ (q₁ · x)² + λ₂ (q₂ · x)² with the eigenvectors of
  the matrix S of §6 (q₁ ∝ (1, 3), q₂ ∝ (3, −1)), λ₁ = 11 fixed, while λ₂ glides from 1 to 0 and on to −4 : the level
  lines are ellipses (definite positive), then parallel lines (semi-definite), then hyperbolas (indefinite) ; on the
  right, the surface z = Q(x, y) goes from a bowl to a gutter to a saddle. §7 of the fiche.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M12c") / "figures"
A = np.array([[1.0, 2.0], [3.0, 2.0]])
V1 = np.array([2.0, 3.0]) / np.sqrt(13)
V2 = np.array([1.0, -1.0]) / np.sqrt(2)
CIRCLE = np.column_stack([np.cos(np.linspace(0, 2 * np.pi, 200)), np.sin(np.linspace(0, 2 * np.pi, 200))])


def arrow(ax, vec, color, lw=2.2, ls="-", alpha=1.0, label=None):
    ax.annotate("", xy=vec, xytext=(0, 0),
                arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw, "ls": ls, "alpha": alpha,
                            "shrinkA": 0, "shrinkB": 0})
    if label:
        ax.plot([], [], color=color, lw=lw, ls=ls, label=label)


def tour() -> None:
    n = 72
    thetas = np.linspace(0, np.pi, n, endpoint=False)      # half a turn is enough: A(−x) = −A x
    ellipse = CIRCLE @ A.T
    eig_angles = [np.arctan2(3, 2), np.arctan2(-1, 1) % np.pi]

    def draw(fig, k):
        th = thetas[k]
        x = np.array([np.cos(th), np.sin(th)])
        ax_ = A @ x
        ax = fig.subplots()
        ax.plot(CIRCLE[:, 0], CIRCLE[:, 1], color="0.75", lw=1)
        ax.plot(ellipse[:, 0], ellipse[:, 1], color="0.75", lw=1, ls="--")
        for v, lam in ((V1, 4), (V2, -1)):
            ax.plot([-4.5 * v[0], 4.5 * v[0]], [-4.5 * v[1], 4.5 * v[1]], color="0.85", lw=1, ls=":")
        arrow(ax, x, C[0], label="x (sur le cercle unité)")
        arrow(ax, ax_, C[1], label="A x")
        aligned = min(abs((th - e + np.pi / 2) % np.pi - np.pi / 2) for e in eig_angles) < np.pi / n * 0.6
        cross = x[0] * ax_[1] - x[1] * ax_[0]
        if aligned:
            lam = float(ax_ @ x)
            ax.set_title(f"θ = {fr(np.degrees(th), 0)}° : A x est aligné avec x ! A x = λ x avec λ = {fr(lam, 1)}",
                         fontsize=11, color=C[3])
            ax.plot(x[0], x[1], "o", color=C[3], ms=9, zorder=6)
        else:
            ax.set_title(f"θ = {fr(np.degrees(th), 0)}° : A x n'est pas sur la droite de x (il tourne "
                         f"{'à gauche' if cross > 0 else 'à droite'})", fontsize=11)
        ax.set(xlim=(-4.6, 4.6), ylim=(-4.6, 4.6), aspect="equal", xlabel="x₁", ylabel="x₂")
        ax.axhline(0, color="0.6", lw=0.7)
        ax.axvline(0, color="0.6", lw=0.7)
        ax.text(-4.4, 4.1, "A = [[1, 2], [3, 2]]\npointillés : les deux droites propres\n"
                "tirets : l'image du cercle (une ellipse)", fontsize=8.5, va="top", color="0.35")
        ax.legend(loc="lower right", fontsize=9)
        fig.tight_layout()

    animate(OUT / "vecteurs_propres_tour.gif", (6.4, 6.4), draw, n, duration_ms=90, hold_last_ms=800)


def power() -> None:
    xs = [np.array([1.0, 0.0])]
    for _ in range(8):
        y = A @ xs[-1]
        y = y / np.linalg.norm(y)
        xs.append(-y if y[np.argmax(np.abs(y))] < 0 else y)
    frames = [(k, s) for k in range(8) for s in ("x", "Ax")] + [(8, "x")]

    def draw(fig, i):
        k, stage = frames[i]
        ax = fig.subplots()
        ax.plot(CIRCLE[:, 0], CIRCLE[:, 1], color="0.75", lw=1)
        ax.plot([0, 4.6 * V1[0]], [0, 4.6 * V1[1]], color=C[1], lw=1.2, ls="--", label="la direction de v₁ ∝ (2, 3)")
        for j in range(k):
            arrow(ax, xs[j], C[0], lw=1.4, alpha=0.18 + 0.08 * j)
        arrow(ax, xs[k], C[0], label=f"x{'₀₁₂₃₄₅₆₇₈'[k]}")
        if stage == "Ax":
            y = A @ xs[k]
            arrow(ax, y, C[2], ls="--", label=f"A xₖ, de longueur {fr(np.linalg.norm(y), 2)}")
            arrow(ax, xs[k + 1], C[2], lw=2.2, label="xₖ₊₁ = A xₖ / ‖A xₖ‖ (ramené sur le cercle)")
        angle = np.degrees(np.arccos(np.clip(abs(xs[k] @ V1), 0, 1)))
        ax.set_title(f"Méthode de la puissance : x ← A x / ‖A x‖ ; pas {k}, angle avec v₁ = {fr(angle, 1)}°",
                     fontsize=10.5)
        ax.set(xlim=(-1.2, 4.3), ylim=(-0.5, 4.3), aspect="equal", xlabel="x₁", ylabel="x₂")
        ax.legend(loc="lower right", fontsize=8.5)
        fig.tight_layout()

    animate(OUT / "puissance_iteree.gif", (6.4, 6.0), draw, len(frames), duration_ms=800, hold_last_ms=2500)


Q1 = np.array([1.0, 3.0]) / np.sqrt(10)
Q2 = np.array([3.0, -1.0]) / np.sqrt(10)


def formes() -> None:
    lam2 = np.concatenate([np.linspace(1, 0, 14), np.linspace(0, -4, 14)[1:]])
    n = len(lam2)
    g = np.linspace(-1.6, 1.6, 161)
    X, Y = np.meshgrid(g, g)
    P1 = Q1[0] * X + Q1[1] * Y
    P2 = Q2[0] * X + Q2[1] * Y
    gs = np.linspace(-1.2, 1.2, 41)
    Xs, Ys = np.meshgrid(gs, gs)
    P1s = Q1[0] * Xs + Q1[1] * Ys
    P2s = Q2[0] * Xs + Q2[1] * Ys

    def draw(fig, k):
        l2 = lam2[k]
        Z = 11 * P1 ** 2 + l2 * P2 ** 2
        ax = fig.add_subplot(1, 2, 1)
        levels = [-6, -4, -2, -1, -0.5, 0.5, 1, 2, 4, 6, 9]
        ax.contour(X, Y, Z, levels=[lv for lv in levels if lv > 0], colors=C[0], linewidths=1.1)
        if l2 < -1e-9:
            ax.contour(X, Y, Z, levels=[lv for lv in levels if lv < 0], colors=C[1], linewidths=1.1)
            ax.contour(X, Y, Z, levels=[0], colors="black", linewidths=1.6, linestyles="--")
        for q, col, name in ((Q1, C[0], "q₁ (λ₁ = 11)"), (Q2, C[1], f"q₂ (λ₂ = {fr(l2, 1)})")):
            ax.annotate("", xy=q * 1.4, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=2.2))
            ax.text(*(q * 1.4 + ((0.05, 0.05) if q is Q1 else (-0.55, -0.22))), name, color=col, fontsize=9.5)
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), aspect="equal", xticks=[], yticks=[])
        kind = ("Q définie positive : des ellipses" if l2 > 1e-9 else
                "Q semi-définie positive : des droites parallèles" if abs(l2) <= 1e-9 else
                "Q indéfinie : des hyperboles, Q = 0 en pointillés")
        ax.set_title(kind, fontsize=9.5)

        ax3 = fig.add_subplot(1, 2, 2, projection="3d")
        Zs = 11 * P1s ** 2 + l2 * P2s ** 2
        ax3.plot_surface(Xs, Ys, Zs, cmap="coolwarm", vmin=-6, vmax=12, alpha=0.9, rstride=2, cstride=2,
                         linewidth=0, antialiased=False)
        ax3.set(zlim=(-6, 14), xticks=[], yticks=[], zticks=[])
        ax3.view_init(elev=24, azim=-50)
        ax3.set_title("z = Q(x, y) : " + ("une cuvette" if l2 > 1e-9 else "une gouttière" if abs(l2) <= 1e-9 else "une selle"),
                      fontsize=9.5)
        fig.suptitle(f"Q(x) = 11 (q₁ · x)² + λ₂ (q₂ · x)², avec λ₂ = {fr(l2, 1)}", fontsize=11)

    animate(OUT / "formes_quadratiques_anim.gif", (9.0, 4.4), draw, n, duration_ms=170, hold_last_ms=2200,
            hold_first_ms=1200)


def main() -> int:
    print("M12c animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    tour()
    power()
    formes()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
