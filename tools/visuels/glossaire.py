#!/usr/bin/env python
"""Write (or check) the visual glossary ``annexes/glossaire_visuel.md`` and its thirty stamp-sized drawings (used by Claude).

    python tools/visuels/glossaire.py           # redraw annexes/glossaire/*.svg and rewrite the page
    python tools/visuels/glossaire.py --check   # exit 1 if a stamp or the page is out of date (infrastructure test)

Each entry of ``NOTIONS`` is a notion of the course that deserves a picture one can keep in mind: a slug, a title, one
sentence, the chapter that teaches it, the explorer of ``wbm.visuels`` or the animation that shows it, and a small
drawing function. The drawings are deliberately tiny and wordless: a glance should bring the idea back.
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from wbm import chapters  # noqa: E402
from wbm.visuels import CATALOGUE  # noqa: E402

OUT_DIR = ROOT / "annexes" / "glossaire"
PAGE = ROOT / "annexes" / "glossaire_visuel.md"
BLUE, ORANGE, GREEN, YELLOW, GREY, BLACK = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#9a9893", "#0b0b0b"


# ---------------------------------------------------------------- the drawings (each gets a bare axes, limits 0..1)

def d_derivee(ax):
    x = np.linspace(0.05, 0.95, 60)
    ax.plot(x, 0.2 + 0.8 * (x - 0.1) ** 2, color=BLUE, lw=2)
    ax.plot([0.25, 0.95], [0.26 + 0.64 * 0.4 * (0.25 - 0.5), 0.26 + 0.64 * 0.4 * (0.95 - 0.5)], color=ORANGE, lw=1.8)
    ax.plot(0.5, 0.2 + 0.8 * 0.16, "o", color=BLACK, ms=5)


def d_integrale(ax):
    x = np.linspace(0.05, 0.95, 80)
    y = 0.35 + 0.3 * np.sin(3 * x) + 0.2 * x
    ax.plot(x, y, color=BLUE, lw=2)
    sel = (x > 0.3) & (x < 0.75)
    ax.fill_between(x[sel], 0.05, y[sel], color=ORANGE, alpha=0.5)
    ax.axhline(0.05, color=GREY, lw=1)


def d_gradient(ax):
    t = np.linspace(0, 2 * np.pi, 100)
    for r in (0.12, 0.24, 0.36):
        ax.plot(0.5 + r * 1.3 * np.cos(t), 0.5 + r * np.sin(t), color=GREY, lw=1)
    ax.annotate("", xy=(0.5 + 0.47, 0.5 + 0.28), xytext=(0.5 + 0.31, 0.5 + 0.17), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    ax.plot(0.5 + 0.31, 0.5 + 0.17, "o", color=BLACK, ms=4)


def d_descente(ax):
    t = np.linspace(0, 2 * np.pi, 100)
    for r in (0.12, 0.24, 0.36):
        ax.plot(0.5 + r * 1.3 * np.cos(t), 0.5 + r * np.sin(t), color=GREY, lw=1)
    pts = np.array([[0.92, 0.85], [0.75, 0.3], [0.62, 0.66], [0.55, 0.42], [0.51, 0.53], [0.5, 0.5]])
    ax.plot(pts[:, 0], pts[:, 1], "-o", color=BLUE, ms=3.5, lw=1.5)
    ax.plot(0.5, 0.5, "*", color=ORANGE, ms=9)


def d_produit_scalaire(ax):
    ax.annotate("", xy=(0.9, 0.3), xytext=(0.1, 0.3), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2))
    ax.annotate("", xy=(0.6, 0.85), xytext=(0.1, 0.3), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    ax.plot([0.6, 0.6], [0.85, 0.3], color=GREY, lw=1, ls="--")
    ax.plot([0.1, 0.6], [0.3, 0.3], color=ORANGE, lw=4, alpha=0.4)


def d_norme(ax):
    ax.plot([0.15, 0.85], [0.2, 0.8], color=BLUE, lw=2)
    ax.plot([0.15, 0.85, 0.85], [0.2, 0.2, 0.8], color=ORANGE, lw=2)
    ax.plot([0.15, 0.85], [0.2, 0.8], "o", color=BLACK, ms=4)


def d_matrice(ax):
    for k in np.linspace(0, 1, 5):
        ax.plot([k, k + 0.35], [0, 0.6], color=BLUE, lw=0.8, alpha=0.7)
        ax.plot([0, 1], [0.6 * k, 0.6 * k], color=ORANGE, lw=0.8, alpha=0.7)
    ax.plot([0.2, 0.55, 0.9, 0.55, 0.2], [0.0, 0.6, 0.6, 0.0, 0.0], color=BLACK, lw=1.6)


def d_determinant(ax):
    ax.fill([0.1, 0.6, 0.9, 0.4], [0.15, 0.25, 0.75, 0.65], color=BLUE, alpha=0.35)
    ax.annotate("", xy=(0.6, 0.25), xytext=(0.1, 0.15), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2))
    ax.annotate("", xy=(0.4, 0.65), xytext=(0.1, 0.15), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))


def d_valeurs_propres(ax):
    t = np.linspace(0, 2 * np.pi, 100)
    ax.plot(0.5 + 0.2 * np.cos(t), 0.5 + 0.2 * np.sin(t), color=GREY, lw=1)
    A = np.array([[1.6, 0.6], [0.6, 1.0]]) * 0.2
    e = A @ np.vstack([np.cos(t), np.sin(t)])
    ax.plot(0.5 + e[0], 0.5 + e[1], color=BLUE, lw=1.5)
    w, v = np.linalg.eigh(A)
    for i, col in ((1, ORANGE), (0, GREEN)):
        ax.annotate("", xy=(0.5 + w[i] * v[0, i], 0.5 + w[i] * v[1, i]), xytext=(0.5, 0.5),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=2))


def d_svd(ax):
    t = np.linspace(0, 2 * np.pi, 80)
    ax.plot(0.22 + 0.14 * np.cos(t), 0.5 + 0.14 * np.sin(t), color=BLUE, lw=1.5)
    ax.annotate("", xy=(0.48, 0.5), xytext=(0.38, 0.5), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.2))
    a, b, th = 0.24, 0.1, 0.6
    x, y = a * np.cos(t), b * np.sin(t)
    ax.plot(0.72 + x * np.cos(th) - y * np.sin(th), 0.5 + x * np.sin(th) + y * np.cos(th), color=ORANGE, lw=1.5)


def d_projection(ax):
    ax.fill([0.05, 0.75, 0.95, 0.25], [0.15, 0.1, 0.4, 0.45], color=BLUE, alpha=0.2)
    ax.annotate("", xy=(0.62, 0.85), xytext=(0.3, 0.3), arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=2))
    ax.annotate("", xy=(0.62, 0.28), xytext=(0.3, 0.3), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    ax.plot([0.62, 0.62], [0.28, 0.85], color=ORANGE, lw=1.2, ls="--")


def d_base(ax):
    for k in range(-2, 4):
        ax.plot([0.1 + 0.2 * k - 0.1, 0.1 + 0.2 * k + 0.4], [0.0, 1.0], color=BLUE, lw=0.7, alpha=0.6)
        ax.plot([0, 1], [0.25 * k + 0.05, 0.25 * k - 0.15], color=ORANGE, lw=0.7, alpha=0.6)
    ax.annotate("", xy=(0.62, 0.78), xytext=(0.3, 0.35), arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=2.2))


def d_rang_faible(ax):
    rng = np.random.default_rng(1)
    u, v = rng.random(6), rng.random(8)
    ax.imshow(np.outer(u, v), extent=(0.05, 0.95, 0.1, 0.9), cmap="Blues", aspect="auto")
    ax.plot([0.05, 0.95, 0.95, 0.05, 0.05], [0.1, 0.1, 0.9, 0.9, 0.1], color=GREY, lw=0.8)


def d_conditionnelle(ax):
    ax.add_patch(plt.Rectangle((0.1, 0.15), 0.8, 0.7, fill=False, color=GREY, lw=1))
    ax.add_patch(plt.Rectangle((0.1, 0.15), 0.35, 0.7, color=BLUE, alpha=0.25))
    ax.add_patch(plt.Rectangle((0.1, 0.5), 0.35, 0.35, color=ORANGE, alpha=0.6))
    ax.plot([0.45, 0.45], [0.15, 0.85], color=GREY, lw=1)
    ax.plot([0.1, 0.9], [0.5, 0.5], color=GREY, lw=1)


def d_bayes(ax):
    x = np.linspace(0, 1, 100)
    ax.plot(x, 0.1 + 0.3 * np.exp(-((x - 0.4) ** 2) / 0.08), color=GREY, lw=1.5, ls="--")
    ax.plot(x, 0.1 + 0.75 * np.exp(-((x - 0.62) ** 2) / 0.012), color=BLUE, lw=2)
    ax.plot([0.7, 0.7], [0.08, 0.14], color=ORANGE, lw=3)


def d_loi(ax):
    xs = np.arange(7)
    p = np.array([0.03, 0.1, 0.22, 0.3, 0.22, 0.1, 0.03])
    ax.bar(0.15 + xs * 0.117, p * 2.6, width=0.08, color=BLUE)
    ax.plot([0.15 + 3 * 0.117] * 2, [0, 0.9], color=ORANGE, lw=1.5, ls="--")


def d_tcl(ax):
    rng = np.random.default_rng(2)
    m = rng.random((4000, 12)).mean(axis=1)
    ax.hist(m, bins=24, color=BLUE, alpha=0.7, density=True)
    x = np.linspace(0.2, 0.8, 100)
    ax.plot(x, np.exp(-((x - 0.5) ** 2) / (2 / 144)) / np.sqrt(2 * np.pi / 144), color=ORANGE, lw=2)
    ax.set_xlim(0.2, 0.8)
    ax.set_ylim(0, 6)


def d_confiance(ax):
    x = np.linspace(0.02, 1, 100)
    r = 0.25 / np.sqrt(x * 20)
    ax.fill_between(x, 0.5 - r, 0.5 + r, color=BLUE, alpha=0.25)
    ax.plot(x, 0.5 + 0.05 * np.sin(13 * x) / np.sqrt(x * 20), color=BLUE, lw=1.5)
    ax.axhline(0.5, color=ORANGE, lw=1.2, ls="--")


def d_test(ax):
    rng = np.random.default_rng(3)
    ax.hist(rng.normal(0.45, 0.12, 2000), bins=25, color=GREY, alpha=0.6, density=True)
    ax.axvline(0.78, color=ORANGE, lw=2.5)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 4.2)


def d_entropie(ax):
    p = np.linspace(0.001, 0.999, 100)
    h = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
    ax.plot(p, 0.1 + 0.8 * h, color=BLUE, lw=2)
    ax.plot(0.5, 0.9, "o", color=ORANGE, ms=5)


def d_vraisemblance(ax):
    pts = [0.25, 0.4, 0.45, 0.55, 0.7]
    x = np.linspace(0, 1, 100)
    ax.plot(x, 0.1 + 0.7 * np.exp(-((x - 0.47) ** 2) / 0.04), color=BLUE, lw=2)
    for p in pts:
        ax.plot([p, p], [0.1, 0.1 + 0.7 * np.exp(-((p - 0.47) ** 2) / 0.04)], color=ORANGE, lw=2.5)
        ax.plot(p, 0.1, "o", color=BLACK, ms=4)


def d_sigmoide(ax):
    x = np.linspace(0, 1, 100)
    ax.plot(x, 0.1 + 0.8 / (1 + np.exp(-12 * (x - 0.5))), color=BLUE, lw=2)
    ax.axhline(0.5, color=GREY, lw=0.8, ls="--")
    ax.plot([0.15, 0.25, 0.38], [0.1, 0.1, 0.1], "o", color=ORANGE, ms=4)
    ax.plot([0.6, 0.72, 0.85], [0.9, 0.9, 0.9], "o", color=BLUE, ms=4)


def d_lagrange(ax):
    t = np.linspace(0, 2 * np.pi, 100)
    for r in (0.1, 0.2, 0.3):
        ax.plot(0.45 + r * 1.4 * np.cos(t), 0.45 + r * np.sin(t), color=GREY, lw=1)
    ax.plot([0.2, 1.0], [0.95, 0.25], color=BLACK, lw=1.8)
    ax.plot(0.72, 0.5, "o", color=ORANGE, ms=6)


def d_jacobienne(ax):
    ax.add_patch(plt.Rectangle((0.1, 0.35), 0.25, 0.25, color=GREEN, alpha=0.5))
    ax.annotate("", xy=(0.52, 0.5), xytext=(0.4, 0.5), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.2))
    ax.fill([0.58, 0.9, 0.98, 0.66], [0.3, 0.38, 0.7, 0.62], color=ORANGE, alpha=0.5)


def d_retropropagation(ax):
    nodes = {0: (0.1, 0.75), 1: (0.1, 0.25), 2: (0.45, 0.65), 3: (0.45, 0.3), 4: (0.85, 0.5)}
    for a, b in ((0, 2), (1, 2), (1, 3), (2, 4), (3, 4)):
        ax.annotate("", xy=nodes[b], xytext=nodes[a], arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.2, shrinkA=6, shrinkB=6))
    for k, (x, y) in nodes.items():
        ax.plot(x, y, "o", color=ORANGE if k == 4 else BLUE, ms=9)
    ax.annotate("", xy=(0.5, 0.08), xytext=(0.85, 0.08), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))


def d_conditionnement(ax):
    t = np.linspace(0, 2 * np.pi, 100)
    for r in (0.25, 0.5, 0.75, 1.0):
        ax.plot(0.5 + 0.45 * r * np.cos(t), 0.5 + 0.11 * r * np.sin(t), color=GREY, lw=1)
    zz = np.array([[0.9, 0.9], [0.82, 0.18], [0.75, 0.76], [0.69, 0.3], [0.64, 0.64], [0.6, 0.4], [0.57, 0.56], [0.55, 0.46]])
    ax.plot(zz[:, 0], zz[:, 1], "-o", color=BLUE, ms=3, lw=1.3)
    ax.plot(0.5, 0.5, "*", color=ORANGE, ms=8)


def d_convolution(ax):
    x = np.linspace(0, 1, 60)
    ax.plot(x, 0.6 + 0.25 * np.sin(9 * x) * np.exp(-2 * x), color=GREY, lw=1.2)
    ax.add_patch(plt.Rectangle((0.42, 0.3), 0.16, 0.62, fill=False, color=ORANGE, lw=2))
    ax.plot([0.46, 0.5, 0.54], [0.15, 0.22, 0.15], "s", color=ORANGE, ms=5)


def d_recurrence(ax):
    t = np.linspace(0, 5 * np.pi, 200)
    r = 0.42 * np.exp(-0.13 * t)
    ax.plot(0.5 + r * np.cos(t), 0.5 + r * np.sin(t), color=BLUE, lw=1.5)
    ax.plot(0.5, 0.5, "o", color=ORANGE, ms=4)


def d_markov(ax):
    nodes = [(0.2, 0.3), (0.8, 0.3), (0.5, 0.8)]
    for i, (x, y) in enumerate(nodes):
        ax.plot(x, y, "o", color=[BLUE, ORANGE, GREEN][i], ms=16)
    for a, b in ((0, 2), (2, 1), (1, 0)):
        ax.annotate("", xy=nodes[b], xytext=nodes[a],
                    arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.5, shrinkA=10, shrinkB=10, connectionstyle="arc3,rad=0.25"))


def d_gaussienne(ax):
    t = np.linspace(0, 2 * np.pi, 100)
    for c in (0.6, 1.2, 1.8):
        x, y = c * 0.2 * np.cos(t), c * 0.1 * np.sin(t)
        ax.plot(0.5 + x * np.cos(0.7) - y * np.sin(0.7), 0.5 + x * np.sin(0.7) + y * np.cos(0.7), color=BLUE, lw=1.3)
    ax.plot(0.5, 0.5, "+", color=ORANGE, ms=8, mew=2)


# ---------------------------------------------------------------- the thirty notions
# (slug, title, one sentence, chapter, visual: ("x", explorer name) or ("a", "<dir>/figures/<gif>"), drawing)
NOTIONS = [
    ("derivee", "La dérivée", "La pente de la tangente, limite des pentes des sécantes : zoome assez, toute courbe lisse devient une droite.", "R7", ("x", "derivee"), d_derivee),
    ("integrale", "L'intégrale", "Une aire sous une courbe, somme de tranches si fines que la hauteur n'y varie plus ; une probabilité est une aire sous une densité.", "M02a", ("x", "densite_repartition"), d_integrale),
    ("gradient", "Le gradient", "Le vecteur des dérivées partielles : perpendiculaire aux lignes de niveau, il pointe vers la plus forte montée.", "M05b", ("x", "derivee_directionnelle"), d_gradient),
    ("descente", "La descente de gradient", "Un pas contre la pente, répété ; trop petit on rampe, trop grand on diverge.", "M05b", ("x", "descente_gradient"), d_descente),
    ("produit_scalaire", "Le produit scalaire et la projection", "Longueur de l'ombre d'un vecteur sur un autre, fois sa longueur : nul quand ils sont perpendiculaires.", "M07", ("x", "produit_scalaire"), d_produit_scalaire),
    ("norme", "Norme et distance", "La longueur d'un vecteur par Pythagore, et la distance entre deux points comme norme de leur différence.", "M07", ("x", "produit_scalaire"), d_norme),
    ("matrice", "Une matrice est une transformation", "Elle envoie le quadrillage sur un quadrillage penché : ses colonnes sont les images des vecteurs de base.", "M09a", ("x", "matrice_2x2"), d_matrice),
    ("determinant", "Le déterminant", "Le facteur par lequel la transformation multiplie les aires, avec un signe pour l'orientation ; nul quand elle écrase.", "M12c", ("x", "matrice_2x2"), d_determinant),
    ("valeurs_propres", "Valeurs propres et vecteurs propres", "Les directions que la matrice ne tourne pas : elle s'y contente d'étirer, du facteur λ.", "M12c", ("a", "m12c_valeurs_propres/figures/vecteurs_propres_tour.gif"), d_valeurs_propres),
    ("svd", "La décomposition en valeurs singulières", "Toute matrice est une rotation, puis un étirement le long des axes, puis une rotation : le cercle unité devient une ellipse.", "M12d", ("a", "m12d_svd_acp/figures/svd_cercle.gif"), d_svd),
    ("projection", "La projection orthogonale et les moindres carrés", "L'ombre portée d'un vecteur sur un sous-espace, le point le plus proche ; le résidu est perpendiculaire.", "M09b", ("x", "projection_plan"), d_projection),
    ("base", "Base et coordonnées", "Un quadrillage posé sur l'espace ; changer de base change les adresses des points, pas les points.", "M12a", ("a", "m12a_espaces_vectoriels/figures/changement_base.gif"), d_base),
    ("rang_faible", "L'approximation de rang faible", "Une grande table résumée par quelques colonnes fois quelques lignes : l'essentiel de l'image, pour une fraction du stockage.", "M12d", ("a", "m12d_svd_acp/figures/rang_faible_k.gif"), d_rang_faible),
    ("conditionnelle", "La probabilité conditionnelle", "La même case d'un tableau, divisée par la ligne ou par la colonne : conditionner, c'est choisir ce qui devient l'univers.", "M03", ("x", "contingence"), d_conditionnelle),
    ("bayes", "La règle de Bayes", "Filtrer les cas compatibles avec l'observation, puis compter : l'a priori, pesé par la vraisemblance, devient l'a posteriori.", "M04", ("x", "bayes_beta"), d_bayes),
    ("loi", "Variable aléatoire, espérance, variance", "Une loi est une machine à un ou deux réglages ; l'espérance est son centre de gravité, la variance son étalement.", "M02b", ("x", "galerie_lois"), d_loi),
    ("tcl", "Loi des grands nombres et théorème central limite", "Une moyenne de n tirages se concentre en 1/√n, et sa loi devient une cloche quelle que soit la loi de départ.", "M02c", ("x", "tcl"), d_tcl),
    ("confiance", "L'intervalle de confiance", "Une mesure avec une barre d'erreur qui rétrécit en 1/√n ; Hoeffding la donne sans connaître la loi.", "M11", ("a", "m11_logique_concentration/figures/rayon_confiance_anim.gif"), d_confiance),
    ("test", "Le test et la p-valeur", "La loi d'une statistique si rien ne se passe, et la place de la valeur observée dans sa queue.", "M08", ("a", "m08_tests/figures/permutation_anim.gif"), d_test),
    ("entropie", "Entropie et divergence KL", "Le nombre moyen de questions oui/non pour connaître l'issue ; la KL, le surcoût de croire q quand la vérité est p.", "M06", ("x", "entropie"), d_entropie),
    ("vraisemblance", "La vraisemblance", "La loi est réglée, les données sont clouées : on cherche le réglage qui rend le produit des hauteurs le plus grand.", "M13a", ("a", "m13a_vraisemblance_logistique/figures/vraisemblance_gaussienne.gif"), d_vraisemblance),
    ("sigmoide", "Sigmoïde et softmax", "Un score réel devenu probabilité ; à plusieurs classes, des exponentielles normalisées, avec une température.", "M13a", ("x", "logistique_1d"), d_sigmoide),
    ("lagrange", "Les multiplicateurs de Lagrange", "Au minimum sous contrainte, la ligne de niveau touche la contrainte : les deux gradients sont colinéaires.", "M13b", ("x", "lagrange"), d_lagrange),
    ("jacobienne", "La jacobienne et la règle de la chaîne", "La loupe : un petit carré devient un petit parallélogramme ; composer des fonctions, c'est multiplier leurs jacobiennes.", "M17", ("x", "jacobienne"), d_jacobienne),
    ("retropropagation", "Le graphe de calcul et le mode inverse", "Une formule devient un graphe ; remonter le graphe depuis la sortie donne toutes les dérivées en une passe.", "M18", ("a", "m18_retropropagation/figures/modes_direct_inverse.gif"), d_retropropagation),
    ("conditionnement", "Hessienne et conditionnement", "Les courbures d'une cuvette ; quand l'une est bien plus forte que l'autre, la descente zigzague et le pas est borné par la plus raide.", "M19", ("x", "richardson"), d_conditionnement),
    ("convolution", "La convolution", "Un tampon de poids pressé à chaque position ; la sortie dit à quel point le signal ressemble au motif, là.", "M21", ("x", "convolution"), d_convolution),
    ("recurrence", "Récurrence linéaire et rayon spectral", "Chaque pas tourne et zoome ; le plus grand module des valeurs propres dit si tout rentre vers 0 ou s'échappe.", "M22", ("x", "recurrence_lineaire"), d_recurrence),
    ("markov", "Chaîne de Markov et loi stationnaire", "Un graphe de transitions probabilistes ; la chaîne oublie son départ et la loi se fige sur π = πP.", "M26", ("a", "m26_markov_bellman/figures/markov_oubli.gif"), d_markov),
    ("gaussienne", "La gaussienne à plusieurs dimensions", "Une boule de bruit blanc déformée par une matrice : ses lignes de niveau sont des ellipses, alignées sur les axes propres de Σ.", "M25a", ("x", "gaussienne_2d"), d_gaussienne),
]


def stamp_svg(draw) -> str:
    fig = plt.figure(figsize=(1.6, 1.2), dpi=100)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    draw(ax)                      # a drawing may set its own limits after these defaults
    ax.set_xticks([])
    ax.set_yticks([])
    for side in ax.spines.values():
        side.set_visible(False)
    buf = io.StringIO()
    fig.savefig(buf, format="svg", metadata={"Date": None, "Creator": None}, facecolor="white")
    plt.close(fig)
    return buf.getvalue()


def folder_of(cid: str) -> Path:
    prefix = cid.lower() + "_"
    return next(p for p in (ROOT / "chapitres").iterdir() if p.name.startswith(prefix))


def build_page() -> str:
    lines = [
        "# Glossaire visuel : trente images à garder en tête",
        "",
        "*Trente notions du parcours, chacune avec un dessin de la taille d'un timbre, une phrase, la fiche qui l'enseigne et le "
        "visuel qui la fait bouger. À relire d'un coup d'œil avant un examen blanc, ou quand un mot ne dit plus rien. Les dessins "
        "sont volontairement muets : si l'image revient, la définition suit. Page et dessins générés par `tools/visuels/glossaire.py` ; "
        "le glossaire des mots est [`glossaire.md`](glossaire.md), le catalogue des visuels [`../visuels/README.md`](../visuels/README.md).*",
        "",
        "| | Notion | En une phrase | Fiche | Visuel |",
        "|---|---|---|---|---|",
    ]
    for slug, title, sentence, cid, (kind, ref), _ in NOTIONS:
        fiche = f"[{cid} · {chapters.TITLES[cid]}](../{folder_of(cid).relative_to(ROOT).as_posix()}/01_fiche.md)"
        if kind == "x":
            vis = f"[`{ref}.html`](../visuels/{ref}.html) (`wbm.visuel(\"{ref}\")`)"
        else:
            gif = Path(ref).name
            vis = f"[{gif}](../chapitres/{ref}) (animation)"
        lines.append(f"| ![{title}](glossaire/{slug}.svg) | **{title}** | {sentence} | {fiche} | {vis} |")
    lines += ["", "*Les timbres sont des SVG de 160 × 120 pixels ; sur GitHub, agrandis la page si les dessins paraissent petits.*", ""]
    return "\n".join(lines)


def all_stamps() -> dict[str, str]:
    import matplotlib as mpl

    with mpl.rc_context({"svg.hashsalt": "workbookmaths"}):
        return {slug: stamp_svg(draw) for slug, *_, draw in NOTIONS}


def main(argv: list[str]) -> int:
    check = "--check" in argv
    stamps = all_stamps()
    page = build_page()
    stale = []
    if check:
        for slug, text in stamps.items():
            path = OUT_DIR / f"{slug}.svg"
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(path.relative_to(ROOT).as_posix())
        if not PAGE.exists() or PAGE.read_text(encoding="utf-8") != page:
            stale.append(PAGE.relative_to(ROOT).as_posix())
        if stale:
            print("périmés :", ", ".join(stale), "→ python tools/visuels/glossaire.py")
            return 1
        print("glossaire visuel : à jour")
        return 0
    OUT_DIR.mkdir(exist_ok=True)
    for slug, text in stamps.items():
        (OUT_DIR / f"{slug}.svg").write_text(text, encoding="utf-8")
    PAGE.write_text(page, encoding="utf-8")
    print(f"  {PAGE.relative_to(ROOT)} écrit ({len(NOTIONS)} notions, {len(stamps)} timbres dans {OUT_DIR.relative_to(ROOT)}/)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
