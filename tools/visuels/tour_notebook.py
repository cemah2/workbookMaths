#!/usr/bin/env python
"""Write (or check) ``visuels/tour.ipynb``, the notebook that opens every explorer in turn (used by Claude).

    python tools/visuels/tour_notebook.py           # rewrite the notebook from the catalogue
    python tools/visuels/tour_notebook.py --check   # exit 1 if it is out of date (infrastructure test)

On Colab the HTML pages of ``visuels/`` cannot be double-clicked : this notebook is the way to open them there, one
``wbm.visuel("<nom>")`` cell per explorer, grouped by part of the course, in study order. Generated from
``wbm.visuels.CATALOGUE`` ; the check compares the cell sources only (outputs and ids are ignored).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from nbbuild import badge, code, md, setup_cell, write_notebook  # noqa: E402
from wbm import chapters  # noqa: E402
from wbm.visuels import CATALOGUE  # noqa: E402

NOTEBOOK = ROOT / "visuels" / "tour.ipynb"


def folder_of(cid: str) -> str:
    prefix = cid.lower() + "_"
    return next(p.name for p in (ROOT / "chapitres").iterdir() if p.name.startswith(prefix))


def cells() -> list:
    out = [md("# Le tour des visuels : tous les explorateurs, dans l'ordre du parcours\n"
              + badge("visuels/tour.ipynb") + "\n\n"
              "Chaque cellule ouvre un explorateur interactif de `visuels/` **dans le notebook** (sur Colab, c'est le seul moyen : "
              "les pages HTML ne s'y ouvrent pas d'un double-clic). Exécute la cellule de setup, puis seulement les cellules des "
              "explorateurs qui t'intéressent : chacun porte le nom du chapitre où sa liste « À observer » se fait, et cette liste "
              "est un exercice, à faire crayon en main. Le catalogue complet, avec les animations : `visuels/README.md`. "
              "Ce notebook est généré par `tools/visuels/tour_notebook.py` depuis `wbm.visuels.CATALOGUE`."),
           setup_cell("demo"),
           code("wbm.visuels.liste()  # les noms, avec leurs chapitres")]
    ordered = sorted(CATALOGUE.items(), key=lambda kv: chapters.CHAPTER_ORDER.index(kv[1][1][0]))
    current = None
    for name, (title, chaps, line) in ordered:
        part = chapters.PARTS[chaps[0]]
        if part != current:
            current = part
            label = "Partie 0 · Remise à niveau" if part == "0" else f"Partie {part} · {chapters.PART_TITLES[part]}"
            out.append(md(f"## {label}"))
        first = chaps[0]
        fiche = f"../chapitres/{folder_of(first)}/01_fiche.md"
        others = ", ".join(chaps[1:])
        out.append(md(f"### {title}\n\n{line[0].upper() + line[1:]}. Chapitre : [{first} · {chapters.TITLES[first]}]({fiche})"
                      + (f" ; sert aussi en {others}." if others else ".")
                      + f" Dans ta copie du dépôt : `visuels/{name}.html`."))
        out.append(code(f'wbm.visuel("{name}")'))
    out.append(md("## Et ensuite\n\nLes animations (GIF) sont dans les fiches, sous les figures qu'elles prolongent ; les cartes de notions "
                  "dans `visuels/cartes/` et `docs/PARCOURS_THEMATIQUE.md` ; le glossaire visuel dans `annexes/glossaire_visuel.md`."))
    return out


def sources(nb_json: dict) -> list[tuple[str, str]]:
    return [(c["cell_type"], "".join(c["source"]) if isinstance(c["source"], list) else c["source"]) for c in nb_json["cells"]]


def main(argv: list[str]) -> int:
    import nbformat

    wanted = cells()
    if "--check" in argv:
        if not NOTEBOOK.exists():
            print("visuels/tour.ipynb manque → python tools/visuels/tour_notebook.py")
            return 1
        have = sources(json.loads(NOTEBOOK.read_text(encoding="utf-8")))
        want = [(c["cell_type"], c["source"]) for c in wanted]
        if have != want:
            print("visuels/tour.ipynb périmé → python tools/visuels/tour_notebook.py")
            return 1
        print("visuels/tour.ipynb : à jour")
        return 0
    write_notebook(NOTEBOOK, wanted)
    print(f"  {NOTEBOOK.relative_to(ROOT)} écrit ({len(CATALOGUE)} explorateurs, {len(wanted)} cellules)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
