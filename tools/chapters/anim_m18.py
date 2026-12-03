#!/usr/bin/env python
"""Animated figures of chapter M18 (used by Claude).

    python tools/chapters/anim_m18.py

Writes into chapitres/m18_retropropagation/figures/:

* ``modes_direct_inverse.gif`` : the computation graph of y = v t sin θ − 5 t² at (20 ; π/6 ; 0,5), the example of §1,
  swept twice. Forward mode (§3) : the seed ṫ = 1 on the input t, and the tangents u̇ flow with the values from the
  inputs to y, giving ∂y/∂t = 5 only (one input per sweep : three sweeps for three inputs). Reverse mode (§4) : ȳ = 1,
  and the adjoints ū flow back from y to the inputs, giving ∂y/∂v, ∂y/∂θ and ∂y/∂t in a single sweep.
"""

from __future__ import annotations

from pathlib import Path

from matplotlib.patches import FancyBboxPatch

from anim_kit import C, animate, chapter_dir

OUT = chapter_dir("M18") / "figures"

# node : (x, y, label, value, tangent with seed on t, adjoint)
NODES = {
    "v": (0, 2.0, "v", "20", "0", "0,25"),
    "θ": (0, 1.0, "θ", "π/6", "0", "8,66"),
    "t": (0, 0.0, "t", "0,5", "1 (graine)", "5"),
    "u1": (1.4, 1.0, "u₁ = sin θ", "0,5", "0", "10"),
    "u2": (1.4, 2.0, "u₂ = v · t", "10", "20", "0,5"),
    "u4": (1.4, 0.0, "u₄ = t²", "0,25", "1", "−5"),
    "u3": (2.8, 1.6, "u₃ = u₂ · u₁", "5", "10", "1"),
    "u5": (2.8, 0.3, "u₅ = 5 u₄", "1,25", "5", "−1"),
    "y": (4.2, 1.0, "y = u₃ − u₅", "3,75", "5", "1"),
}
EDGES = [("θ", "u1", "cos θ = 0,87"), ("v", "u2", "t = 0,5"), ("t", "u2", "v = 20"), ("t", "u4", "2t = 1"),
         ("u2", "u3", "u₁ = 0,5"), ("u1", "u3", "u₂ = 10"), ("u4", "u5", "5"), ("u3", "y", "1"), ("u5", "y", "−1")]
FORWARD = ["t", "u1", "u2", "u4", "u3", "u5", "y"]           # order of the forward sweep (v, θ have tangent 0)
REVERSE = ["y", "u3", "u5", "u1", "u2", "u4", "v", "θ", "t"]


def modes() -> None:
    frames = [("intro", 0)] + [("fwd", i) for i in range(1, len(FORWARD) + 1)] + [("fwd_done", 0)] \
        + [("rev", i) for i in range(1, len(REVERSE) + 1)] + [("rev_done", 0)]

    def draw(fig, k):
        mode, i = frames[k]
        ax = fig.add_subplot()
        lit = set()
        if mode == "fwd":
            lit = set(FORWARD[:i])
        elif mode == "fwd_done":
            lit = set(FORWARD)
        elif mode == "rev":
            lit = set(REVERSE[:i])
        elif mode == "rev_done":
            lit = set(REVERSE)
        colour = C[0] if mode.startswith("fwd") else C[1]
        for a, b, lab in EDGES:
            xa, ya = NODES[a][:2]
            xb, yb = NODES[b][:2]
            active = (a in lit and b in lit) if mode.startswith("fwd") else (a in lit and b in lit)
            ax.annotate("", xy=(xb - 0.34, yb), xytext=(xa + 0.34, ya),
                        arrowprops=dict(arrowstyle="-|>" if mode.startswith("fwd") or mode == "intro" else "<|-",
                                        color=colour if active else "#b8b6b1", lw=2 if active else 1.2))
            ax.text(xa + 0.62 * (xb - xa), ya + 0.62 * (yb - ya) + 0.09, lab, fontsize=7.5, color="#52514e", ha="center",
                    bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.85))
        for name, (x, y, lab, val, tan, adj) in NODES.items():
            on = name in lit
            ax.add_patch(FancyBboxPatch((x - 0.32, y - 0.13), 0.64, 0.26, boxstyle="round,pad=0.02",
                                                                            fc=(colour if on else "white"), ec="black" if not on else colour,
                                                                            lw=1.2, alpha=0.9 if on else 1))
            ax.text(x, y + 0.02, lab, ha="center", va="center", fontsize=8.5, color="white" if on else "black", fontweight="bold" if on else None)
            ax.text(x, y - 0.22, f"valeur {val}", ha="center", va="top", fontsize=7.5, color="#52514e")
            if on and mode.startswith("fwd"):
                ax.text(x, y - 0.34, f"tangente {tan}", ha="center", va="top", fontsize=8.5, color=C[0], fontweight="bold")
            if on and mode.startswith("rev"):
                ax.text(x, y - 0.34, f"adjoint {adj}", ha="center", va="top", fontsize=8.5, color=C[1], fontweight="bold")
        ax.set(xlim=(-0.5, 4.7), ylim=(-0.7, 2.5))
        ax.axis("off")
        titles = {
            "intro": "y = v t sin θ − 5 t² en (20 ; π/6 ; 0,5) : le graphe de calcul, ses valeurs et ses dérivées locales",
            "fwd": "Mode direct (§3) : graine « tangente de t = 1 », les tangentes suivent le sens du calcul",
            "fwd_done": "Mode direct : une passe donne ∂y/∂t = 5, et rien sur v ni θ : il en faudrait trois",
            "rev": "Mode inverse (§4) : adjoint de y = 1, les adjoints ∂y/∂u remontent le graphe",
            "rev_done": "Mode inverse : UNE passe donne ∂y/∂v = 0,25, ∂y/∂θ = 8,66 et ∂y/∂t = 5",
        }
        ax.set_title(titles[mode], fontsize=10)

    animate(OUT / "modes_direct_inverse.gif", (8.2, 4.6), draw, len(frames), duration_ms=700, hold_last_ms=3000,
            hold_first_ms=1500)


def main() -> int:
    print("M18 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    modes()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
