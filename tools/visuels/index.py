#!/usr/bin/env python
"""Write (or check) ``visuels/README.md``, the index of every visual of the course (used by Claude).

    python tools/visuels/index.py           # rewrite the index
    python tools/visuels/index.py --check   # exit 1 if the index is not up to date (infrastructure test)

Sources: the catalogue of explorers in ``wbm.visuels`` (one self-contained HTML page each), the animated figures
``chapitres/<dir>/figures/*.gif`` (their caption is the alt text of the fiche that embeds them), and the concept maps
``visuels/cartes/*.svg``.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from wbm import chapters  # noqa: E402
from wbm.visuels import CATALOGUE  # noqa: E402

INDEX = ROOT / "visuels" / "README.md"
IMG = re.compile(r"!\[(.*?)\]\(figures/([^)]+\.gif)\)")


def chapter_of_dir(folder: Path) -> str:
    prefix = folder.name.split("_", 1)[0]
    return next(cid for cid in chapters.CHAPTER_ORDER if cid.lower() == prefix)


def gif_rows() -> list[tuple[str, str, str, str]]:
    """(chapter id, folder, gif name, caption) for every GIF embedded in a fiche, in study order."""
    rows = []
    for folder in sorted((ROOT / "chapitres").iterdir()):
        if not folder.is_dir():
            continue
        fiche = folder / "01_fiche.md"
        if not fiche.exists():
            continue
        captions = {name: alt for alt, name in IMG.findall(fiche.read_text(encoding="utf-8"))}
        for gif in sorted((folder / "figures").glob("*.gif")):
            rows.append((chapter_of_dir(folder), folder.name, gif.name, captions.get(gif.name, "")))
    rows.sort(key=lambda r: chapters.CHAPTER_ORDER.index(r[0]))
    return rows


def build() -> str:
    lines = ["# Visuels : explorateurs interactifs, animations et cartes", "",
             "*Index généré par `python tools/visuels/index.py` : ne pas modifier à la main. Le mode d'emploi est dans "
             "le README du dépôt (section « Visuels ») et le plan thématique dans "
             "[`docs/PARCOURS_THEMATIQUE.md`](../docs/PARCOURS_THEMATIQUE.md).*", "",
             "## Explorateurs interactifs", "",
             "Un fichier HTML autonome chacun (aucune connexion, aucune bibliothèque) : **double-clique** dessus, ou "
             "dans un notebook `wbm.visuel(\"nom\")`. Sur Colab, le notebook [`tour.ipynb`](tour.ipynb) les ouvre tous, "
             "dans l'ordre du parcours. Chaque page finit par une liste « À observer » : fais-la crayon en main, c'est un "
             "exercice.", "",
             "| Visuel | Ce qu'on manipule | Chapitres |", "|---|---|---|"]
    ordered = sorted(CATALOGUE.items(), key=lambda kv: chapters.CHAPTER_ORDER.index(kv[1][1][0]))
    for name, (title, chaps, what) in ordered:
        links = ", ".join(f"[{c}](../chapitres/{folder_of(c)}/01_fiche.md)" for c in chaps)
        lines.append(f"| [`{name}.html`]({name}.html) · **{title}** | {what} | {links} |")
    lines += ["", "## Animations des fiches", "",
              "Des GIF que GitHub, JupyterLab et VS Code jouent dans la fiche. Scripts : `tools/chapters/anim_<id>.py`"
              " (`python tools/chapters/anim_all.py` les régénère tous).", "",
              "| Chapitre | Animation | Ce qu'elle montre |", "|---|---|---|"]
    for cid, folder, gif, caption in gif_rows():
        lines.append(f"| [{cid}](../chapitres/{folder}/01_fiche.md) | [`{gif}`](../chapitres/{folder}/figures/{gif}) "
                     f"| {caption or '*(pas encore dans la fiche)*'} |")
    lines += ["", "## Cartes de notions", "",
              "Générées par `python tools/visuels/cartes.py` depuis les prérequis du syllabus ; "
              "commentées dans [`docs/PARCOURS_THEMATIQUE.md`](../docs/PARCOURS_THEMATIQUE.md).", "",
              "- [`cartes/carte_globale.svg`](cartes/carte_globale.svg) : les quatre fils rouges et leurs ponts ;"]
    for svg in sorted((ROOT / "visuels" / "cartes").glob("fil_*.svg")):
        lines.append(f"- [`cartes/{svg.name}`](cartes/{svg.name}) : le fil, avec la notion sur chaque flèche ;")
    lines[-1] = lines[-1].rstrip(" ;") + "."
    lines.append("")
    return "\n".join(lines)


def folder_of(cid: str) -> str:
    prefix = cid.lower() + "_"
    return next(p.name for p in (ROOT / "chapitres").iterdir() if p.name.startswith(prefix))


def main() -> int:
    text = build()
    if "--check" in sys.argv:
        ok = INDEX.exists() and INDEX.read_text(encoding="utf-8") == text
        print("visuels/README.md :", "à jour" if ok else "à régénérer (python tools/visuels/index.py)")
        return 0 if ok else 1
    INDEX.write_text(text, encoding="utf-8")
    print(f"  {INDEX.relative_to(ROOT)} écrit ({len(CATALOGUE)} explorateurs, {len(gif_rows())} animations)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
