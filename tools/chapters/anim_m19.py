#!/usr/bin/env python
"""Animated figures of chapter M19 (used by Claude).

    python tools/chapters/anim_m19.py

Writes into chapitres/m19_hessienne_convergence/figures/:

* ``richardson_pas.gif`` : the two-spring system of §4, A = [[5, −2], [−2, 2]], b = (2, 1), x* = (1 ; 1,5), eigenvalues
  1 and 6, solved by the Richardson iteration x ← x + ω (b − A x) from 0 for three step sizes : ω = 0,25 (converges, factor
  0,75), ω = 0,32 (just under the critical step 2/6 : the stiff component changes sign at each step and barely shrinks),
  ω = 0,35 (beyond : it diverges). The iterates appear one by one on the level lines of ½ xᵀA x − bᵀx.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, fr

OUT = chapter_dir("M19") / "figures"
A = np.array([[5.0, -2.0], [-2.0, 2.0]])
B = np.array([2.0, 1.0])
XS = np.linalg.solve(A, B)


def richardson() -> None:
    omegas = [0.25, 0.32, 0.35]
    n_steps = 20
    paths = []
    for w in omegas:
        x = np.zeros(2)
        pts = [x.copy()]
        for _ in range(n_steps):
            x = x + w * (B - A @ x)
            pts.append(x.copy())
        paths.append(np.array(pts))
    g = np.linspace(-1.5, 3.5, 161)
    X, Y = np.meshgrid(g, g)
    F = 0.5 * (A[0, 0] * X ** 2 + 2 * A[0, 1] * X * Y + A[1, 1] * Y ** 2) - B[0] * X - B[1] * Y
    lam = np.linalg.eigvalsh(A)

    def draw(fig, k):
        for j, (w, pts) in enumerate(zip(omegas, paths)):
            ax = fig.add_subplot(1, 3, j + 1)
            ax.contour(X, Y, F, levels=np.linspace(F.min(), 6, 10), colors="#b8b6b1", linewidths=0.8, linestyles="solid")
            shown = pts[: k + 1]
            ax.plot(shown[:, 0], shown[:, 1], "-o", color=C[j], ms=4, lw=1.4)
            ax.plot(*shown[-1], "o", color=C[j], ms=8)
            ax.plot(*XS, "*", color="black", ms=12, zorder=5)
            ax.set(xlim=(-1.5, 3.5), ylim=(-1.5, 3.5), aspect="equal", xticks=[0, 1, 2, 3], yticks=[0, 1, 2, 3])
            f1, f2 = 1 - w * lam[0], 1 - w * lam[1]
            verdict = ("converge" if max(abs(f1), abs(f2)) < 1 else "diverge")
            ax.set_title(f"ω = {fr(w, 2)} : 1 − ωλ = {fr(f1, 2)} et {fr(f2, 2)}\n"
                         f"ρ = {fr(max(abs(f1), abs(f2)), 2)} : {verdict}", fontsize=9, color=C[j])
            err = np.linalg.norm(shown[-1] - XS)
            ax.text(0.03, 0.03, f"pas {k} : ‖xₖ − x*‖ = {fr(err, 3) if err < 100 else fr(err, 0)}", transform=ax.transAxes, fontsize=8.5)
        fig.suptitle("Richardson sur le système des deux ressorts : A x = b, valeurs propres 1 et 6, pas critique 2/6 ≈ 0,33",
                     fontsize=10.5)
        fig.tight_layout()

    animate(OUT / "richardson_pas.gif", (9.0, 3.7), draw, n_steps + 1, duration_ms=380, hold_last_ms=2800, hold_first_ms=800)


def main() -> int:
    print("M19 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    richardson()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
