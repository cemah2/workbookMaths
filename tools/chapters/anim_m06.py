#!/usr/bin/env python
"""Animated figures of chapter M06 (used by Claude).

    python tools/chapters/anim_m06.py

Writes into chapitres/m06_information/figures/:

* ``entropie_piece.gif`` : the entropy of a biased coin, H(p) = −p log₂ p − (1 − p) log₂ (1 − p), traced while p
  goes from 0 to 1 ; on the left, the two informations −log₂ p and −log₂ (1 − p) as bars, each weighted by its
  probability : the rare face carries a lot of information but rarely shows up, and the average peaks at 1 bit
  for p = 1/2 (§2 of the fiche).
* ``code_prefixe.gif`` : the binary tree of the prefix code {00, 01, 10, 110, 111} of §7 filled one word at a time ;
  each word lights its leaf and takes the share 2^(−ℓ) of the segment [0, 1] below, and the Kraft sum climbs to 1 ;
  a sixth word then finds no room : the inequality Σ 2^(−ℓ) ≤ 1 is tight.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle

from anim_kit import C, animate, chapter_dir, ease, fr

OUT = chapter_dir("M06") / "figures"


def h2(p: float) -> float:
    return float(-sum(q * np.log2(q) for q in (p, 1 - p) if q > 0))


def coin() -> None:
    ps = [0.02 + 0.96 * ease(t) for t in np.linspace(0, 1, 44)]
    grid = np.linspace(0.001, 0.999, 300)

    def draw(fig, k):
        p = ps[k]
        left, right = fig.subplots(1, 2, width_ratios=[1, 1.3])
        info = [-np.log2(p), -np.log2(1 - p)]
        left.bar([0, 1], info, width=0.5, color=[C[0], C[1]], alpha=0.35, label="information −log₂ P (bits)")
        left.bar([0, 1], [p * info[0], (1 - p) * info[1]], width=0.5, color=[C[0], C[1]],
                 label="pondérée par la probabilité")
        for x, v, w in zip([0, 1], info, [p * info[0], (1 - p) * info[1]]):
            left.text(x, min(v, 6.2) + 0.12, f"{fr(v, 2)} bit", ha="center", fontsize=9.5, color="0.3")
            left.text(x, w / 2, f"{fr(w, 2)}", ha="center", va="center", fontsize=10, color="white",
                      fontweight="bold")
        left.set(xticks=[0, 1], xticklabels=[f"pile, P = {fr(p, 2)}", f"face, P = {fr(1 - p, 2)}"], ylim=(0, 6.5),
                 ylabel="bits")
        left.set_title(f"H = {fr(p * info[0], 2)} + {fr((1 - p) * info[1], 2)} = {fr(h2(p), 3)} bit", fontsize=10.5)
        left.legend(fontsize=8.5, loc="upper center")
        right.plot(grid, [h2(q) for q in grid], color="0.75", lw=1.2)
        shown = [q for q in ps[: k + 1]]
        right.plot(shown, [h2(q) for q in shown], color=C[2], lw=2.4)
        right.plot(p, h2(p), "o", color=C[2], ms=9, mec="black")
        right.axhline(1, color="0.5", ls=":", lw=1)
        right.axvline(0.5, color="0.5", ls=":", lw=1)
        right.set(xlim=(0, 1), ylim=(0, 1.1), xlabel="p, la probabilité de pile", ylabel="H(p) en bits")
        right.set_title("L'entropie d'une pièce : nulle si la pièce est truquée à coup sûr,\nmaximale (1 bit) si elle est équilibrée",
                        fontsize=10.5)
        fig.tight_layout()

    animate(OUT / "entropie_piece.gif", (10.5, 4.3), draw, len(ps), duration_ms=110, hold_last_ms=2500,
            hold_first_ms=1200)


WORDS = ["00", "01", "10", "110", "111"]


def code_prefixe() -> None:
    # tree layout : node for each prefix, depth d at y = -d, x spread by its binary value
    def xpos(word):
        depth = len(word)
        return (int(word, 2) + 0.5) / 2 ** depth if depth else 0.5

    prefixes = sorted({w[:i] for w in WORDS for i in range(len(w) + 1)}, key=lambda t: (len(t), t))
    frames = [("intro", 0)] + [("word", i) for i in range(1, len(WORDS) + 1)] + [("full", 0), ("sixth", 0)]

    def draw(fig, k):
        mode, i = frames[k]
        placed = WORDS[: (i if mode == "word" else (len(WORDS) if mode in ("full", "sixth") else 0))]
        ax = fig.add_subplot(3, 1, (1, 2))
        for node in prefixes:
            if node == "":
                continue
            parent = node[:-1]
            on = any(w.startswith(node) for w in placed)
            ax.plot([xpos(parent), xpos(node)], [-len(parent), -len(node)], color=C[0] if on else "#d8d6d1", lw=2 if on else 1)
            ax.text((xpos(parent) + xpos(node)) / 2 + (-0.02 if node[-1] == "0" else 0.02), -len(parent) - 0.45, node[-1],
                    fontsize=8, color="#52514e", ha="right" if node[-1] == "0" else "left")
        for node in prefixes:
            is_word = node in placed
            colour = C[1] if is_word else ("white")
            ax.plot(xpos(node), -len(node), "o", ms=14 if is_word else 8, color=colour, mec=C[0] if any(w.startswith(node) for w in placed) else "#b8b6b1", mew=1.5, zorder=5)
            if is_word:
                ax.text(xpos(node), -len(node) - 0.42, node, ha="center", fontsize=9, color=C[1], fontweight="bold")
        if mode == "sixth":
            ax.text(0.5, -3.9, "un sixième mot ? toute feuille libre serait sur le chemin d'un mot existant : plus de place", ha="center",
                    fontsize=9.5, color="#c62828")
        ax.set(xlim=(0, 1), ylim=(-4.3, 0.4))
        ax.axis("off")
        titles = {"intro": "L'arbre binaire : à chaque bit, une branche (0 à gauche, 1 à droite)",
                  "word": f"On place le mot {placed[-1] if placed else ''} : une feuille, aucun mot sur son chemin",
                  "full": "Le code préfixe {00, 01, 10, 110, 111} : cinq feuilles, aucune sur le chemin d'une autre",
                  "sixth": "L'inégalité de Kraft est serrée : Σ 2^(−ℓ) = 1, l'arbre est plein"}
        ax.set_title(titles[mode], fontsize=10.5)
        ax2 = fig.add_subplot(3, 1, 3)
        left = 0.0
        total = 0.0
        for w in placed:
            share = 2 ** (-len(w))
            ax2.add_patch(Rectangle((left, 0), share, 1, color=C[1], alpha=0.35 + 0.1 * len(w), ec="white", lw=2))
            ax2.text(left + share / 2, 0.5, f"{w}\n1/{2 ** len(w)}", ha="center", va="center", fontsize=9)
            left += share
            total += share
        ax2.add_patch(Rectangle((0, 0), 1, 1, fill=False, ec="#52514e", lw=1.2))
        ax2.set(xlim=(-0.02, 1.02), ylim=(-0.6, 1.3), xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[])
        ax2.set_title(f"Chaque mot de longueur ℓ possède la part 2^(−ℓ) de [0, 1] : somme de Kraft = {fr(total, 3)}", fontsize=10)
        fig.tight_layout()

    animate(OUT / "code_prefixe.gif", (7.2, 5.4), draw, len(frames), duration_ms=1100, hold_last_ms=3000, hold_first_ms=1200)


def main() -> int:
    print("M06 animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    coin()
    code_prefixe()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
