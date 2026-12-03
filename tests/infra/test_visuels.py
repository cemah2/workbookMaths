"""Guards on the visuals: explorers of visuels/ (self-contained HTML), animated figures (GIF) and concept maps."""

import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools" / "visuels"))

from wbm.visuels import CATALOGUE  # noqa: E402

VISUELS = ROOT / "visuels"
GIF_MAX_BYTES = 1_500_000
IMG = re.compile(r"!\[(.*?)\]\(figures/([^)]+\.gif)\)")


def html_files() -> list[Path]:
    return sorted(VISUELS.glob("*.html"))


def test_catalogue_and_files_agree():
    names = {p.stem for p in html_files()}
    assert names == set(CATALOGUE), f"catalogue ≠ fichiers : {names ^ set(CATALOGUE)}"


@pytest.mark.parametrize("path", html_files(), ids=lambda p: p.stem)
def test_explorer_is_self_contained(path):
    text = path.read_text(encoding="utf-8")
    assert "wbm-visuel : style commun" in text, "style commun absent"
    assert "<script src=" not in text and "<link " not in text, "ressource externe"
    assert not re.search(r"""(src|href)=["']https?://""", text), "lien http dans une ressource"
    assert text.lstrip().startswith("<!DOCTYPE html>")
    assert '<html lang="fr">' in text
    assert "À observer" in text, "la liste « À observer » manque"
    for m in re.finditer(r"""href=["'](\.\./chapitres/[^"']+)["']""", text):
        assert (VISUELS / m.group(1)).resolve().exists(), f"lien cassé : {m.group(1)}"


@pytest.mark.parametrize("name", list(CATALOGUE), ids=list(CATALOGUE))
def test_catalogue_chapters_exist_and_first_fiche_points_to_the_explorer(name):
    from wbm import chapters

    _, chaps, _ = CATALOGUE[name]
    for cid in chaps:
        assert cid in chapters.CHAPTER_ORDER, cid
    first = chaps[0].lower() + "_"
    folder = next(p for p in (ROOT / "chapitres").iterdir() if p.name.startswith(first))
    fiche = (folder / "01_fiche.md").read_text(encoding="utf-8")
    assert f'wbm.visuel("{name}")' in fiche, f"la fiche {chaps[0]} ne renvoie pas à visuels/{name}.html"


def gifs() -> list[Path]:
    return sorted((ROOT / "chapitres").glob("*/figures/*.gif"))


@pytest.mark.parametrize("gif", gifs(), ids=lambda p: f"{p.parts[-3]}/{p.name}")
def test_gif_is_light_and_embedded_in_its_fiche(gif):
    assert gif.stat().st_size <= GIF_MAX_BYTES, f"{gif.stat().st_size / 1000:.0f} ko > 1,5 Mo"
    fiche = (gif.parents[1] / "01_fiche.md").read_text(encoding="utf-8")
    embedded = {name: alt for alt, name in IMG.findall(fiche)}
    assert gif.name in embedded, "GIF non référencé par la fiche"
    assert len(embedded[gif.name]) >= 40, "légende (texte alternatif) trop courte"


def test_every_gif_reference_of_a_fiche_exists():
    missing = []
    for fiche in (ROOT / "chapitres").glob("*/01_fiche.md"):
        for _, name in IMG.findall(fiche.read_text(encoding="utf-8")):
            if not (fiche.parent / "figures" / name).exists():
                missing.append(f"{fiche.parent.name}/figures/{name}")
    assert not missing, missing


def test_animation_scripts_match_gifs():
    """Every chapter with GIF files has its anim_<id>.py script, and the kit's 'all' runner exists."""
    assert (ROOT / "tools" / "chapters" / "anim_kit.py").exists()
    assert (ROOT / "tools" / "chapters" / "anim_all.py").exists()
    for gif in gifs():
        cid = gif.parts[-3].split("_", 1)[0]
        assert (ROOT / "tools" / "chapters" / f"anim_{cid}.py").exists(), f"anim_{cid}.py manque"


def test_concept_maps_exist():
    import cartes

    for name in ["carte_globale", *(f"fil_{t}" for t in cartes.TRACKS)]:
        assert (VISUELS / "cartes" / f"{name}.svg").exists(), name
    from wbm import chapters

    assigned = set(cartes.track_of()) | set(cartes.OUTSIDE)
    assert set(chapters.CHAPTER_ORDER) <= assigned, set(chapters.CHAPTER_ORDER) - assigned
    assert len(cartes.track_of()) == sum(len(t["chapters"]) for t in cartes.TRACKS.values()), "un chapitre dans deux fils"


def test_thematic_parcours_tables_are_up_to_date():
    import cartes

    assert cartes.check_doc(cartes.load_edges()), "python tools/visuels/cartes.py"
    text = cartes.DOC.read_text(encoding="utf-8")
    for name in ["carte_globale", *(f"fil_{t}" for t in cartes.TRACKS)]:
        assert f"cartes/{name}.svg" in text, name


def test_visuels_index_is_up_to_date():
    import index

    assert index.INDEX.read_text(encoding="utf-8") == index.build(), "python tools/visuels/index.py"


def test_chapter_cards_exist_are_fresh_and_embedded():
    import cartes_chapitre

    cards = cartes_chapitre.all_cards()
    assert len(cards) == 49, len(cards)
    for cid, (path, text) in cards.items():
        assert path.exists(), f"{cid}: carte absente ({path.relative_to(ROOT)})"
        assert path.read_text(encoding="utf-8") == text, f"{cid}: carte périmée : python tools/visuels/cartes_chapitre.py"
        fiche = (path.parents[1] / "01_fiche.md").read_text(encoding="utf-8")
        assert "](figures/carte_chapitre.svg)" in fiche, f"{cid}: la fiche n'affiche pas sa carte"
        assert text.count("<rect") >= 2 and "<svg" in text and "</svg>" in text, cid


def test_visual_glossary_is_fresh_and_complete():
    import glossaire

    assert len(glossaire.NOTIONS) == 30, len(glossaire.NOTIONS)
    page = glossaire.PAGE.read_text(encoding="utf-8")
    assert page == glossaire.build_page(), "python tools/visuels/glossaire.py"
    for slug, title, sentence, cid, (kind, ref), _ in glossaire.NOTIONS:
        assert (glossaire.OUT_DIR / f"{slug}.svg").exists(), slug
        assert f"glossaire/{slug}.svg" in page, slug
        if kind == "x":
            assert ref in CATALOGUE, (slug, ref)
        else:
            assert (ROOT / "chapitres" / ref).exists(), (slug, ref)
    stamps = glossaire.all_stamps()
    for slug, text in stamps.items():
        assert (glossaire.OUT_DIR / f"{slug}.svg").read_text(encoding="utf-8") == text, f"{slug}: timbre périmé : python tools/visuels/glossaire.py"


def test_idea_diagrams_are_fresh_and_embedded():
    import schemas

    diagrams = schemas.all_schemas()
    assert len(diagrams) == 5, len(diagrams)
    for name, (path, text) in diagrams.items():
        assert path.exists(), f"{name}: schéma absent ({path.relative_to(ROOT)})"
        assert path.read_text(encoding="utf-8") == text, f"{name}: schéma périmé : python tools/visuels/schemas.py"
        fiche = (path.parents[1] / "01_fiche.md").read_text(encoding="utf-8")
        assert f"](figures/{name}.svg)" in fiche, f"{name}: la fiche n'affiche pas le schéma"
        assert "<dc:date>" not in text, f"{name}: un SVG daté n'est pas reproductible"


def test_tour_notebook_is_fresh():
    import tour_notebook

    assert tour_notebook.NOTEBOOK.exists(), "python tools/visuels/tour_notebook.py"
    have = tour_notebook.sources(__import__("json").loads(tour_notebook.NOTEBOOK.read_text(encoding="utf-8")))
    want = [(c["cell_type"], c["source"]) for c in tour_notebook.cells()]
    assert have == want, "visuels/tour.ipynb périmé : python tools/visuels/tour_notebook.py"
    assert sum(1 for kind, src in have if src.startswith("wbm.visuel(")) == len(CATALOGUE)
