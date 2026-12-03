#!/usr/bin/env python
"""Animated figures of chapter R6 (used by Claude).

    python tools/chapters/anim_r6.py

Writes into chapitres/r6_exp_log/figures/:

* ``croissances_zoom.gif`` : x⁵ against 1,1ˣ (the example of §5) while the camera zooms out, from x ≤ 12 to
  x ≤ 400 : the power leads for a long time, the exponential catches up near x ≈ 299 and then crushes it. Right
  panel : the same two curves on a logarithmic axis, a logarithm against a straight line, where the crossing is
  obvious from the start.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("R6") / "figures"


SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def sci(v: float) -> str:
    """3,6 × 10¹⁶, in French, for a title."""
    if v < 1e4:
        return fr(v, 0 if v >= 100 else 1)
    e = int(np.floor(np.log10(v)))
    return f"{fr(v / 10 ** e, 1)} × 10{str(e).translate(SUP)}"


def zoom_out() -> None:
    x_max = [12 * (400 / 12) ** ease(t) for t in np.linspace(0, 1, 40)]
    cross = 298.6      # x⁵ = 1,1ˣ near 298,6 (and near 1,1 on the left, irrelevant here)

    def draw(fig, k):
        xm = x_max[k]
        left, right = fig.subplots(1, 2)
        x = np.linspace(0.5, xm, 400)
        p, e = x ** 5, 1.1 ** x
        left.plot(x, p, color=C[0], lw=2.2, label="x⁵ (une puissance)")
        left.plot(x, e, color=C[1], lw=2.2, label="1,1ˣ (une exponentielle)")
        ymax = max(p.max(), e.max())
        left.set(xlim=(0, xm), ylim=(0, ymax * 1.05), xlabel="x", yticks=[])
        if xm > cross:
            left.axvline(cross, color="0.5", ls=":", lw=1)
            left.text(cross, ymax * 0.5, " x ≈ 299 : l'exponentielle rattrape", fontsize=9, color="0.3")
        who = "la puissance mène" if xm < cross else "l'exponentielle a gagné"
        left.set_title(f"Jusqu'à x = {fr(xm, 0)} : {who}\nx⁵ = {sci(xm ** 5)} ; 1,1ˣ = {sci(1.1 ** xm)}", fontsize=10.5)
        left.legend(loc="upper left", fontsize=9)
        right.semilogy(x, p, color=C[0], lw=2.2)
        right.semilogy(x, e, color=C[1], lw=2.2)
        right.set(xlim=(0, xm), xlabel="x", ylabel="échelle logarithmique")
        right.set_title("En échelle log : un logarithme contre une droite", fontsize=10.5)
        if xm > cross:
            right.axvline(cross, color="0.5", ls=":", lw=1)
        fig.suptitle("Croissances comparées : x⁵ contre 1,1ˣ, la caméra recule", fontsize=11)
        fig.tight_layout()

    animate(OUT / "croissances_zoom.gif", (10.5, 4.2), draw, len(x_max), duration_ms=130, hold_last_ms=3000,
            hold_first_ms=1500)


def main() -> int:
    print("R6 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    zoom_out()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
