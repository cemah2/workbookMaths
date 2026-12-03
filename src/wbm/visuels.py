"""The interactive explorers of ``visuels/`` (self-contained HTML pages), displayed inside a notebook.

>>> import wbm
>>> wbm.visuel("descente_gradient")          # the explorer appears under the cell (Jupyter, Colab, VS Code)
>>> wbm.visuels.liste()                       # the names, with their chapters

Each page is one HTML file with no network resource: it can be opened directly in a browser (double-click on
``visuels/<nom>.html``) or, with this helper, inside a notebook through an ``<iframe srcdoc=…>`` whose styles do not
leak into the notebook. The catalogue below is the single list used by ``visuels/README.md`` (generated) and by the
infrastructure test.
"""

from __future__ import annotations

import html
import warnings
from pathlib import Path

from wbm.core import repo_root

# name → (title, chapters, one line)
CATALOGUE: dict[str, tuple[str, tuple[str, ...], str]] = {
    "balance_equation": ("Une équation est une balance : la même chose des deux côtés", ("R2", "M09a"),
                         "des boîtes x et des poids sur deux plateaux ; on retire, on ajoute, on divise des deux côtés, "
                         "ou d'un seul pour voir la balance pencher"),
    "transformer_courbe": ("Transformer une courbe : décaler, étirer, retourner", ("R3", "R6", "R9"),
                           "g(x) = k·f(c(x − a)) + b sur une fonction de référence, quatre curseurs, un point suivi"),
    "somme_sigma": ("Σ pas à pas : lire et calculer une somme", ("R4", "R5", "M02a"),
                    "le terme, les bornes m et n, la somme qui s'accumule terme après terme, la formule fermée"),
    "suites": ("Suites : u(n+1) = q·u(n) + r, pas à pas", ("R5", "R6", "M22", "M26"),
               "u₀, q et r ; arithmétique, géométrique, point fixe ; sommes partielles et toile d'araignée"),
    "echelle_log": ("Échelle logarithmique : voir le petit et le grand ensemble", ("R6", "R5", "M05a"),
                    "les mêmes données en axe linéaire ou logarithmique, la base, la pente d'une croissance géométrique"),
    "densite_repartition": ("Densité, aire et fonction de répartition", ("M02a", "M02b", "M04"),
                            "une densité au choix, l'aire d'un intervalle, F(x), les quantiles, la moyenne et la médiane"),
    "galerie_lois": ("La galerie des lois usuelles, paramètres en main", ("M02b", "R8", "M02c", "M13a"),
                     "Bernoulli, binomiale, géométrique, Poisson, uniforme, exponentielle, normale : curseurs, μ ± σ, tirages"),
    "contingence": ("Tableau de contingence : jointe, marginale, conditionnelle", ("M03", "M02b", "M08", "M06"),
                    "le tableau de la fiche modifiable, cinq vues (effectifs, jointe, par ligne, par colonne, indépendance), Simpson"),
    "pas_h": ("Le choix du pas h : troncature contre arrondi", ("M05a", "R7", "M05b", "M18"),
              "l'erreur d'une différence finie selon h, un bruit δ réglable, le V en log-log et le meilleur pas"),
    "derivee_directionnelle": ("La pente dans une direction : D_u f = ∇f · u", ("M05b", "R9", "M17"),
                               "un point au clic, une direction que l'on tourne, la tranche, le gradient, le cosinus de l'angle"),
    "derivee": ("La dérivée : de la sécante à la tangente", ("R7", "M05a"),
                "une sécante qui pivote quand h → 0 ; la courbe de f' se construit en déplaçant le point"),
    "arbre_probas": ("Arbre pondéré : multiplier le long d'un chemin, additionner entre les chemins", ("R8", "M03", "M04"),
                     "deux épreuves, trois curseurs, les quatre feuilles, P(B) par deux chemins, une simulation"),
    "produit_scalaire": ("Produit scalaire, angle et projection", ("R9", "M07", "M12b"),
                         "deux vecteurs à faire glisser : signe, angle, projection, demi-plan d'un classifieur"),
    "tcl": ("Loi des grands nombres et théorème central limite", ("M02c", "R8", "M08"),
            "la loi d'un tirage au choix, l'histogramme des moyennes de n tirages et la cloche annoncée"),
    "bayes_beta": ("Bayes et la loi Beta : une croyance qui se met à jour", ("M04", "M13a", "M11"),
                   "a priori Beta(a, b), tirages un par un, a posteriori, intervalle de crédibilité"),
    "descente_gradient": ("Descente de gradient : un pas contre la pente", ("M05b", "M19"),
                          "lignes de niveau, point de départ au clic, pas η, oscillation et divergence"),
    "entropie": ("Entropie, cross-entropy et divergence KL", ("M06", "M13a", "M25a"),
                 "deux lois p et q à régler : coût en bits de chaque issue, H(p), H(p, q), KL(p‖q) ≥ 0"),
    "matrice_2x2": ("Une matrice 2 × 2 vue comme une transformation du plan", ("M09a", "M12a", "M12c", "M12d"),
                    "colonnes à faire glisser : quadrillage, déterminant, cercle → ellipse, droites propres"),
    "convolution": ("Convolution 1D : glisser, multiplier, sommer", ("M21", "R5", "M02b"),
                    "un signal à redessiner, des noyaux tout faits, la fenêtre qui glisse, « same » et retournement"),
    "softmax": ("Softmax et température", ("M13a", "M28", "MB3"),
                "cinq scores, la température, l'invariance par translation, top-k et top-p"),
    "kmeans": ("k-means pas à pas : affecter, déplacer, recommencer", ("M07", "M12d", "M25b"),
               "des nuages au choix, k centres, les deux demi-pas, l'inertie qui baisse, les régions de Voronoï, les minimums locaux"),
    "moindres_carres": ("Les moindres carrés à la main : des carrés que l'on rétrécit", ("M09b", "M12b", "M13a"),
                        "une droite à régler, les carrés des résidus, Σ rᵢ = 0 à l'optimum, un point aberrant, la MAE en face"),
    "separabilite": ("Séparabilité linéaire et marge", ("M10", "M07", "M13b"),
                     "les deux nuages de la fiche, une droite w · x + b = 0 à tourner, les scores, les enveloppes, les bandes de marge"),
    "bandits": ("Bandits à trois bras : explorer ou exploiter", ("M11", "M02c", "M26"),
                "trois machines aux probabilités cachées, barres de Hoeffding, gloutonne / ε-gloutonne / UCB, le regret"),
    "projection_plan": ("Projeter un vecteur sur un plan de ℝ³", ("M12b", "M09b", "M12d"),
                        "le plan de la fiche, un vecteur v à régler, son projeté, la perpendiculaire, la base q₁, q₂ ; scène à tourner"),
    "acp_3d": ("L'ACP sur un nuage de ℝ³ : axes principaux, plan, variance expliquée", ("M12d", "M12c", "M12b"),
               "un nuage dont on règle l'étalement et l'orientation, ses trois axes, le plan (u₁, u₂), la part gardée, λ₃ perdue"),
    "logistique_1d": ("La régression logistique en une dimension : sigmoïde et log-loss", ("M13a", "M06", "M05b"),
                      "w et b à régler, la frontière −b/w, le coût −ln P(yᵢ | xᵢ) de chaque point, le minimum, les données séparables"),
    "lagrange": ("Lagrange : la ligne de niveau qui touche la contrainte", ("M13b", "M05b", "M12d"),
                 "x² + 3y² sous x + y = c, un point qui glisse, ∇f et ∇g, la tangence, λ, et KKT en inégalité"),
    "jacobienne": ("La jacobienne : un petit carré et son image", ("M17", "M05b", "M12c"),
                   "cinq applications de ℝ² dans ℝ², un carré de côté δ autour d'un point à déplacer, l'image exacte et le parallélogramme de J"),
    "richardson": ("L'itération de Richardson : le pas, les valeurs propres, le conditionnement", ("M19", "M12c", "M05b"),
                   "A x = b résolu par x ← x + ω (b − A x) : λ₁, λ₂, l'orientation, le pas, les facteurs 1 − ωλ, le zigzag et la divergence"),
    "convolution_2d": ("La convolution 2D : un noyau 3 × 3 sur une grille de mesures", ("M21", "M05b", "M17"),
                       "une grille d'altitudes, un noyau à éditer (moyenne, gradients, laplacien, relief), le retournement, « same » et « valid »"),
    "recurrence_lineaire": ("Récurrence linéaire du plan : trace, déterminant, rayon spectral", ("M22", "M19", "M12c"),
                            "xₜ₊₁ = A xₜ pour une matrice réglée par (tr, det) : spirales, orbites, directions propres, le triangle de stabilité"),
    "gaussienne_2d": ("La gaussienne à deux dimensions : covariance, ellipses, conditionnement", ("M25a", "M12c", "M09b"),
                      "les retards du bus : σ₂, σ₃ et ρ, les ellipses à 80 % et 98 %, les axes propres, la loi de x₃ sachant x₂"),
    "distances_lois": ("Quatre écarts entre deux lois : KL dans les deux sens, JS, variation totale, W₁", ("M27", "M06", "M02a"),
                       "deux lois sur huit valeurs à sculpter, KL(p‖q) et KL(q‖p), JS et son plafond, TV, W₁ comme aire entre les répartitions"),
    "pmi_table": ("La PMI d'une table jointe : signe, −∞, PPMI, lissage", ("MB2", "M03", "M06"),
                  "la table de la pompe éditable, PMI, lift, PPMI, effectifs attendus, information mutuelle, lissage α d'une marge"),
    "nadaraya_watson": ("Une moyenne pondérée par une softmax : Nadaraya-Watson et la largeur de bande", ("MB3", "M13a", "M28"),
                        "les cinq essais du vélo, une température demandée, les poids softmax, la courbe de prévision selon h"),
    "shapley": ("La valeur de Shapley à trois joueurs : ordres d'arrivée et contributions marginales", ("MB6", "R4", "R8"),
                "le concert de la fiche, v(S) éditable, les six ordres, le télescopage, φ, jeu additif, joueur nul, vote pondéré"),
    "ordres_de_grandeur": ("Les ordres de grandeur : une règle graduée par puissances de 10", ("R1", "R6", "M05a"),
                           "un curseur sur l'exposant, un sur la mantisse : notation scientifique, écriture décimale, préfixe, un objet par puissance de 10"),
    "bootstrap": ("Le bootstrap : rééchantillonner avec remise, sous les yeux", ("M02c", "M08", "M11"),
                  "vingt temps de réponse, des rééchantillons tirés un à un, la distribution bootstrap d'une statistique, l'erreur type, l'intervalle à 95 %"),
    "fusion_classements": ("Fusionner des classements : par les notes, par Borda, par la somme des 1/(c + rang)", ("MB4", "MB6", "M02c"),
                           "quatre juges et quatre photos, les notes éditables, trois fusions côte à côte, le curseur c et le basculement en 4,27"),
}


def visuels_dir() -> Path:
    return repo_root() / "visuels"


def path(name: str) -> Path:
    """The file of an explorer; ``KeyError`` with the list of names if it does not exist."""
    if name not in CATALOGUE:
        raise KeyError(f"visuel inconnu : {name!r}. Disponibles : {', '.join(CATALOGUE)}")
    return visuels_dir() / f"{name}.html"


def liste() -> None:
    """Print the catalogue, in the study order of each explorer's first chapter."""
    from wbm import chapters

    for name, (title, chaps, _) in sorted(CATALOGUE.items(), key=lambda kv: chapters.CHAPTER_ORDER.index(kv[1][1][0])):
        print(f"{name:24s} {title}  ({', '.join(chaps)})")


def visuel(name: str, height: int = 760):
    """Display an explorer inside the notebook (returns the ``IPython.display.HTML`` object).

    Outside a notebook, prints the path to open in a browser instead.
    """
    file = path(name)
    source = file.read_text(encoding="utf-8")
    try:
        from IPython.display import HTML
    except ImportError:          # a plain Python session
        print(f"Ouvre ce fichier dans un navigateur : {file}")
        return None
    frame = (f'<iframe srcdoc="{html.escape(source, quote=True)}" style="width:100%;height:{int(height)}px;'
             f'border:1px solid #e4e3df;border-radius:10px;background:#fff" sandbox="allow-scripts" '
             f'title="{html.escape(CATALOGUE[name][0])}"></iframe>')
    with warnings.catch_warnings():        # IPython suggests IFrame for any "<iframe": srcdoc needs HTML
        warnings.simplefilter("ignore")
        return HTML(frame)
