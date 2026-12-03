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
    "derivee": ("La dérivée : de la sécante à la tangente", ("R7", "M05a"),
                "une sécante qui pivote quand h → 0 ; la courbe de f' se construit en déplaçant le point"),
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
}


def visuels_dir() -> Path:
    return repo_root() / "visuels"


def path(name: str) -> Path:
    """The file of an explorer; ``KeyError`` with the list of names if it does not exist."""
    if name not in CATALOGUE:
        raise KeyError(f"visuel inconnu : {name!r}. Disponibles : {', '.join(CATALOGUE)}")
    return visuels_dir() / f"{name}.html"


def liste() -> None:
    """Print the catalogue."""
    for name, (title, chaps, _) in CATALOGUE.items():
        print(f"{name:20s} {title}  ({', '.join(chaps)})")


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
