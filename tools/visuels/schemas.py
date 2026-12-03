#!/usr/bin/env python
"""Write (or check) the idea diagrams of the fiches, ``chapitres/<dir>/figures/schema_<nom>.svg`` (used by Claude).

    python tools/visuels/schemas.py           # redraw the four diagrams
    python tools/visuels/schemas.py --check   # exit 1 if one is out of date (infrastructure test)

A « schéma d'idée » is a drawing that cannot be generated from the syllabus (unlike the chapter cards) and that is
not a figure of an example (unlike the PNG figures): it shows how to *think* a notion. Five of them, from
``docs/AMELIORATION.md`` §3 : a machine inside a machine (R3), the logical square (R4), one table read three ways (M03), one matrix seen four ways
(M09a), kernel / image / rank in one picture (M12a). Deterministic SVG (no date), so that a test can check freshness.
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
BLUE, ORANGE, GREEN, YELLOW, GREY, BLACK, PALE = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#9a9893", "#0b0b0b", "#f3f2ef"


def box(ax, x, y, w, h, text, fc="white", ec=GREY, fs=10, bold=False, tc=BLACK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold" if bold else None, linespacing=1.4)


def arrow(ax, p, q, color=GREY, lw=1.6, style="-|>", text=None, dy=0.015, fs=8.5, ls="-"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, color=color, lw=lw, mutation_scale=14, linestyle=ls, shrinkA=4, shrinkB=4))
    if text:
        ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + dy, text, ha="center", va="bottom", fontsize=fs, color=color,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))


def bare(ax):
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")


# ------------------------------------------------------------------ R4 : the logical square
def carre_logique(fig):
    ax = fig.add_subplot()
    bare(ax)
    ax.set_title("Le carré logique : quatre énoncés à partir de « si P alors Q », deux paires jumelles", fontsize=11)
    box(ax, 0.03, 0.6, 0.42, 0.24, "P ⇒ Q\nsi n finit par 0, alors 5 divise n\nvraie", fc="#e3edfa", ec=BLUE, fs=9.5)
    box(ax, 0.55, 0.6, 0.42, 0.24, "réciproque : Q ⇒ P\nsi 5 divise n, alors n finit par 0\nfausse (n = 35)", fc="#fde7df", ec=ORANGE, fs=9.5)
    box(ax, 0.03, 0.14, 0.42, 0.24, "contraposée : non Q ⇒ non P\nsi 5 ne divise pas n, n ne finit pas par 0\nvraie", fc="#e3edfa", ec=BLUE, fs=9.5)
    box(ax, 0.55, 0.14, 0.42, 0.24, "contraire : non P ⇒ non Q\nsi n ne finit pas par 0, 5 ne divise pas n\nfausse (n = 35)", fc="#fde7df", ec=ORANGE, fs=9.5)
    arrow(ax, (0.24, 0.6), (0.24, 0.38), color=BLUE, style="<|-|>")
    ax.text(0.225, 0.49, "équivalentes", ha="right", va="center", fontsize=9, color=BLUE, rotation=90)
    arrow(ax, (0.76, 0.6), (0.76, 0.38), color=ORANGE, style="<|-|>")
    ax.text(0.775, 0.49, "équivalentes", ha="left", va="center", fontsize=9, color=ORANGE, rotation=90)
    arrow(ax, (0.45, 0.72), (0.55, 0.72), color=GREY, style="-", ls="--")
    ax.text(0.5, 0.745, "≠", ha="center", va="bottom", fontsize=13, color=GREY, fontweight="bold")
    arrow(ax, (0.45, 0.26), (0.55, 0.26), color=GREY, style="-", ls="--")
    ax.text(0.5, 0.285, "≠", ha="center", va="bottom", fontsize=13, color=GREY, fontweight="bold")
    ax.text(0.5, 0.49, "P ⇔ Q :\nles deux\ncolonnes vraies", ha="center", va="center", fontsize=8.5, color=BLACK,
            bbox=dict(boxstyle="round,pad=0.3", fc=PALE, ec=GREY))
    ax.text(0.5, 0.03, "Pour démontrer P ⇒ Q, on a le droit de démontrer sa contraposée (R4 §6) ; on n'a jamais le droit de la remplacer par sa réciproque.",
            ha="center", fontsize=8.5, color="#52514e")


# ------------------------------------------------------------------ M03 : one table, three readings
def table_trois_lectures(fig):
    rows, cols = ["mobile", "ordinateur"], ["gratuit", "standard", "premium"]
    N = [[180, 90, 30], [70, 80, 50]]
    rt = [sum(r) for r in N]
    ct = [sum(N[i][j] for i in range(2)) for j in range(3)]
    total = 500
    views = [("la loi jointe  p(x, y) = n / 500", lambda i, j: N[i][j] / total, "divisé par le total :\nles six nombres somment à 1", BLUE, None),
             ("sachant la ligne  p(y | x) = n / n(x)", lambda i, j: N[i][j] / rt[i], "divisé par le total de sa ligne :\nchaque ligne somme à 1", ORANGE, "row"),
             ("sachant la colonne  p(x | y) = n / n(y)", lambda i, j: N[i][j] / ct[j], "divisé par le total de sa colonne :\nchaque colonne somme à 1", GREEN, "col")]
    fig.suptitle("Un seul tableau de contingence, trois lectures : on choisit par quoi on divise", fontsize=11)
    for k, (title, f, sub, col, hl) in enumerate(views):
        ax = fig.add_subplot(1, 3, k + 1)
        bare(ax)
        ax.set_title(title, fontsize=9.5, color=col)
        x0, y0, cw, ch = 0.2, 0.3, 0.24, 0.2
        for j, c in enumerate(cols):
            ax.text(x0 + j * cw + cw / 2, y0 + 2 * ch + 0.04, c, ha="center", fontsize=8, color="#52514e")
        for i, r in enumerate(rows):
            ax.text(x0 - 0.02, y0 + (1 - i) * ch + ch / 2, r, ha="right", va="center", fontsize=8.5, color="#52514e")
            for j in range(3):
                v = f(i, j)
                emph = (hl == "row" and i == 0) or (hl == "col" and j == 1) or hl is None
                ax.add_patch(Rectangle((x0 + j * cw, y0 + (1 - i) * ch), cw, ch, fc=col if emph else PALE, alpha=0.75 if emph else 1, ec="white", lw=1.5))
                ax.text(x0 + j * cw + cw / 2, y0 + (1 - i) * ch + ch / 2 + 0.02, f"{v:.2f}".replace(".", ","), ha="center", va="center",
                        fontsize=10, color="white" if emph else BLACK, fontweight="bold")
                ax.text(x0 + j * cw + cw / 2, y0 + (1 - i) * ch + ch / 2 - 0.045, f"({N[i][j]})", ha="center", va="center", fontsize=7,
                        color="white" if emph else GREY)
        if hl == "row":
            ax.text(x0 + 3 * cw + 0.02, y0 + ch + ch / 2, "= 1", va="center", fontsize=9, color=col, fontweight="bold")
            ax.text(x0 + 3 * cw + 0.02, y0 + ch / 2, "= 1", va="center", fontsize=9, color=col, fontweight="bold")
        elif hl == "col":
            for j in range(3):
                ax.text(x0 + j * cw + cw / 2, y0 - 0.05, "= 1", ha="center", fontsize=9, color=col, fontweight="bold")
        else:
            ax.text(x0 + 3 * cw + 0.02, y0 + ch, "Σ = 1", va="center", fontsize=9, color=col, fontweight="bold")
        ax.text(0.5, 0.11, sub, ha="center", va="center", fontsize=8.5, color="#52514e")
    fig.text(0.5, 0.02, "La même case (mobile, standard : 90 utilisateurs) vaut 0,18, 0,30 ou 0,53 selon la question posée : « sachant quoi ? »",
             ha="center", fontsize=9, color=BLACK)


# ------------------------------------------------------------------ M09a : one matrix, four ways
def matrice_quatre_facons(fig):
    import numpy as np

    fig.suptitle("Une même matrice A = (2 1 ; 1 3), vue de quatre façons", fontsize=11)
    A = np.array([[2.0, 1.0], [1.0, 3.0]])
    # 1. a table of numbers
    ax = fig.add_subplot(2, 2, 1)
    bare(ax)
    ax.set_title("1 · un tableau de nombres", fontsize=10, color=BLUE)
    for i in range(2):
        for j in range(2):
            ax.add_patch(Rectangle((0.3 + j * 0.2, 0.35 + (1 - i) * 0.2), 0.2, 0.2, fc=PALE, ec="white", lw=2))
            ax.text(0.4 + j * 0.2, 0.45 + (1 - i) * 0.2, f"{int(A[i, j])}", ha="center", va="center", fontsize=16, fontweight="bold")
    ax.text(0.5, 0.2, "aᵢⱼ : ligne i, colonne j · forme (2, 2)", ha="center", fontsize=8.5, color="#52514e")
    # 2. a transformation of the plane
    ax = fig.add_subplot(2, 2, 2)
    ax.set_title("2 · une transformation du plan", fontsize=10, color=ORANGE)
    for k in range(-1, 5):
        ax.plot([k, k], [-1, 5], color="#d8d6d1", lw=0.8)
        ax.plot([-1, 5], [k, k], color="#d8d6d1", lw=0.8)
    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]])
    im = sq @ A.T
    ax.plot(sq[:, 0], sq[:, 1], color=GREY, lw=1.2, ls="--")
    ax.fill(im[:, 0], im[:, 1], color=ORANGE, alpha=0.25)
    ax.plot(im[:, 0], im[:, 1], color=ORANGE, lw=1.6)
    ax.annotate("", xy=A[:, 0], xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    ax.annotate("", xy=A[:, 1], xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    ax.text(2.1, 0.8, "A e₁", fontsize=9, color=ORANGE)
    ax.text(0.9, 3.05, "A e₂", fontsize=9, color=ORANGE)
    ax.set(xlim=(-0.6, 4.4), ylim=(-0.6, 4.4), aspect="equal", xticks=[], yticks=[])
    ax.set_xlabel("les colonnes sont les images de e₁ et e₂", fontsize=8.5, color="#52514e")
    # 3. a system of equations
    ax = fig.add_subplot(2, 2, 3)
    bare(ax)
    ax.set_title("3 · un système d'équations", fontsize=10, color=GREEN)
    ax.text(0.5, 0.62, "2x + y = 5\n x + 3y = 10", ha="center", va="center", fontsize=13, family="monospace")
    ax.text(0.5, 0.32, "A x = b : une ligne par équation,\nune colonne par inconnue ; solution x = (1, 3)", ha="center", va="center", fontsize=8.5, color="#52514e")
    # 4. a table of data
    ax = fig.add_subplot(2, 2, 4)
    bare(ax)
    ax.set_title("4 · un tableau de données", fontsize=10, color=YELLOW)
    ax.text(0.26, 0.78, "taille (m)", ha="center", fontsize=8.5, color="#52514e")
    ax.text(0.56, 0.78, "âge (ans)", ha="center", fontsize=8.5, color="#52514e")
    for i, (lab, row) in enumerate((("chêne A", "2    1"), ("chêne B", "1    3"))):
        ax.text(0.08, 0.6 - i * 0.2, lab, va="center", fontsize=9)
        ax.add_patch(Rectangle((0.16, 0.52 - i * 0.2), 0.52, 0.16, fc=PALE, ec="white"))
        ax.text(0.42, 0.6 - i * 0.2, row, ha="center", va="center", fontsize=13, family="monospace")
    ax.text(0.5, 0.15, "une ligne par exemple, une colonne par feature :\nXᵀX, X − x̄… (M09a §1, §4)", ha="center", va="center", fontsize=8.5, color="#52514e")
    fig.text(0.5, 0.02, "Quatre lectures, un seul objet : le produit A x est à la fois une combinaison des colonnes (2), un système (3) et une mesure par exemple (4).",
             ha="center", fontsize=9, color=BLACK)


# ------------------------------------------------------------------ M12a : kernel, image, rank
def noyau_image_rang(fig):
    ax = fig.add_subplot()
    bare(ax)
    ax.set_title("Noyau, image et théorème du rang : dim V = dim ker f + rang f", fontsize=11)
    # domain V
    ax.add_patch(FancyBboxPatch((0.05, 0.2), 0.38, 0.6, boxstyle="round,pad=0.02", fc="#e3edfa", ec=BLUE, lw=1.4))
    ax.text(0.24, 0.84, "espace de départ V, dimension n", ha="center", fontsize=9.5, color=BLUE, fontweight="bold")
    ax.add_patch(FancyBboxPatch((0.08, 0.24), 0.15, 0.52, boxstyle="round,pad=0.01", fc="#fde7df", ec=ORANGE, lw=1.3))
    ax.text(0.155, 0.5, "ker f\n\ntout ce qui\nest envoyé\nsur 0\n\ndimension\nn − r", ha="center", va="center", fontsize=8.5, color=ORANGE)
    ax.add_patch(FancyBboxPatch((0.25, 0.24), 0.15, 0.52, boxstyle="round,pad=0.01", fc="#e2f5ec", ec=GREEN, lw=1.3))
    ax.text(0.325, 0.5, "un\nsupplémentaire\n\nenvoyé\nbijectivement\nsur l'image\n\ndimension r", ha="center", va="center", fontsize=8.5, color=GREEN)
    # codomain W
    ax.add_patch(FancyBboxPatch((0.6, 0.2), 0.35, 0.6, boxstyle="round,pad=0.02", fc=PALE, ec=GREY, lw=1.4))
    ax.text(0.775, 0.84, "espace d'arrivée W, dimension m", ha="center", fontsize=9.5, color="#52514e", fontweight="bold")
    ax.add_patch(FancyBboxPatch((0.64, 0.3), 0.27, 0.34, boxstyle="round,pad=0.01", fc="#e2f5ec", ec=GREEN, lw=1.3))
    ax.text(0.775, 0.47, "Im f = Vect(colonnes)\n\ndimension r = rang f\n(≤ m)", ha="center", va="center", fontsize=8.5, color=GREEN)
    ax.plot(0.775, 0.26, "o", color=BLACK, ms=4)
    ax.text(0.79, 0.26, "0", fontsize=9, va="center")
    arrow(ax, (0.155, 0.24), (0.77, 0.25), color=ORANGE, lw=1.6)
    ax.text(0.47, 0.13, "f écrase tout le noyau sur 0", ha="center", fontsize=8.5, color=ORANGE)
    arrow(ax, (0.4, 0.62), (0.64, 0.55), color=GREEN, lw=1.8)
    ax.text(0.52, 0.64, "f, bijective ici", ha="center", fontsize=8.5, color=GREEN)
    ax.text(0.5, 0.92, "f linéaire : V → W, de matrice m × n", ha="center", fontsize=9.5)
    ax.text(0.5, 0.03, "Ce que f perd (le noyau) et ce qu'elle garde (l'image) se partagent la dimension de départ : "
            "r = n ⇔ noyau nul ⇔ f injective ;  r = m ⇔ f surjective.", ha="center", fontsize=8.5, color="#52514e")


# ------------------------------------------------------------------ R3 : a machine inside a machine
def machine_dans_machine(fig):
    ax = fig.add_subplot()
    bare(ax)
    ax.set_title("Composer, c'est brancher une machine à la sortie d'une autre : l'ordre compte", fontsize=11)

    def machine(x, y, text):
        plus = "ajouter" in text
        box(ax, x, y - 0.075, 0.19, 0.15, text, fc="#e3edfa" if plus else "#fde7df", ec=BLUE if plus else ORANGE, fs=10)

    def chain(y, first, second, mid, out, col, frame_text):
        ax.add_patch(FancyBboxPatch((0.14, y - 0.14), 0.56, 0.3, boxstyle="round,pad=0.02", fill=False, ec=col, lw=1, ls="--"))
        ax.text(0.42, y + 0.19, frame_text, ha="center", fontsize=9.5, color=col, fontweight="bold")
        ax.text(0.06, y, "x = 1", ha="center", va="center", fontsize=12)
        arrow(ax, (0.09, y), (0.17, y), color=GREY)
        machine(0.17, y, first)
        arrow(ax, (0.36, y), (0.48, y), color=GREY)
        ax.text(0.42, y + 0.025, mid, ha="center", va="bottom", fontsize=9, color="#52514e")
        machine(0.48, y, second)
        arrow(ax, (0.67, y), (0.76, y), color=GREY)
        ax.text(0.77, y, out, va="center", fontsize=11, color=col, fontweight="bold")

    chain(0.66, "g : ajouter 4", "f : prendre l'inverse", "5", "1/(x + 4) = 1/5", BLUE, "f ∘ g : g d'abord, puis f  —  une seule machine, x ↦ 1/(x + 4)")
    chain(0.26, "f : prendre l'inverse", "g : ajouter 4", "1", "1/x + 4 = 5", ORANGE, "g ∘ f : f d'abord, puis g  —  une autre machine, x ↦ 1/x + 4")
    ax.text(0.5, 0.02, "(f ∘ g)(x) = f(g(x)) se lit de droite à gauche : la machine la plus proche de x travaille la première. "
            "Même entrée, 1 : sorties 1/5 et 5.", ha="center", fontsize=8.5, color="#52514e")

SCHEMAS = [
    ("R3", "schema_machine_dans_machine", (8.6, 4.4), machine_dans_machine),
    ("R4", "schema_carre_logique", (8.4, 4.8), carre_logique),
    ("M03", "schema_trois_lectures", (10.0, 3.9), table_trois_lectures),
    ("M09a", "schema_quatre_facons", (9.0, 6.6), matrice_quatre_facons),
    ("M12a", "schema_noyau_image_rang", (9.0, 4.8), noyau_image_rang),
]


def folder_of(cid: str) -> Path:
    prefix = cid.lower() + "_"
    return next(p for p in (ROOT / "chapitres").iterdir() if p.name.startswith(prefix))


def render(figsize, draw) -> str:
    with matplotlib.rc_context({"svg.hashsalt": "workbookmaths", "font.family": "DejaVu Sans"}):
        fig = plt.figure(figsize=figsize, dpi=100)
        draw(fig)
        buf = io.StringIO()
        fig.savefig(buf, format="svg", metadata={"Date": None, "Creator": None}, facecolor="white", bbox_inches="tight")
        plt.close(fig)
    return buf.getvalue()


def all_schemas() -> dict[str, tuple[Path, str]]:
    return {name: (folder_of(cid) / "figures" / f"{name}.svg", render(figsize, draw)) for cid, name, figsize, draw in SCHEMAS}


def main(argv: list[str]) -> int:
    check = "--check" in argv
    stale = []
    for name, (path, text) in all_schemas().items():
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(path.relative_to(ROOT).as_posix())
        else:
            path.write_text(text, encoding="utf-8")
            print(f"  {path.relative_to(ROOT)}  {len(text) // 1024} ko")
    if check:
        if stale:
            print("périmés :", ", ".join(stale), "→ python tools/visuels/schemas.py")
            return 1
        print("schémas d'idée : à jour")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
