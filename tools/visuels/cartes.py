#!/usr/bin/env python
"""Concept maps of the course, drawn from the syllabus data (used by Claude).

    python tools/visuels/cartes.py          # writes visuels/cartes/*.svg (and the .dot sources next to them),
                                            # and refreshes the tables of docs/PARCOURS_THEMATIQUE.md

The maps step outside the study order of workbookIA: the chapters are grouped into **fils rouges** (the mathematical
threads of the course, ``TRACKS`` below) and linked by the prerequisites declared in ``docs/syllabus/data``
(``requires`` : notion, chapter). Within a thread, the prerequisite graph is reduced to its transitive reduction, so
that an arrow means « the next step that needs this one », and labelled by the notion that creates the dependency.

Files:
* ``carte_globale.svg`` : every chapter, one cluster per thread, the strongest links;
* ``fil_<thread>.svg`` : one map per thread, with the notion on each arrow.

Graphviz (``dot``) draws the SVG; without it, only the ``.dot`` sources are written. The Markdown of
``docs/PARCOURS_THEMATIQUE.md`` embeds the SVG files.
"""

from __future__ import annotations

import collections
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import syllabus  # noqa: E402
from wbm import chapters  # noqa: E402

OUT = ROOT / "visuels" / "cartes"

# The threads (fils rouges). A chapter belongs to one thread; the global map shows the links between threads.
TRACKS: dict[str, dict] = {
    "algebre": {"title": "Algèbre linéaire et géométrie", "color": "#2a78d6", "light": "#dbe8fa",
                "chapters": ["R9", "M07", "M09a", "M12a", "M12b", "M12c", "M12d", "M16", "M20", "M22", "M28", "MB3",
                             "MB4"]},
    "analyse": {"title": "Analyse et optimisation", "color": "#eb6834", "light": "#fbe3d8",
                "chapters": ["R1", "R2", "R3", "R5", "R6", "R7", "M05a", "M05b", "M09b", "M10", "M13b", "M17", "M18",
                             "M19", "M21"]},
    "proba": {"title": "Probabilités et statistique", "color": "#1baf7a", "light": "#d6f1e6",
              "chapters": ["R8", "M02a", "M02b", "M02c", "M03", "M04", "M08", "M11", "M13a", "M14", "M25a", "M25b",
                           "M26", "M27", "MB5", "MB8"]},
    "info": {"title": "Logique, information et raisonnement", "color": "#4a3aa7", "light": "#e3dff3",
             "chapters": ["R4", "M06", "MB2", "MB6"]},
}
OUTSIDE = ["R0", "POS", "CP0", "CP1", "CP2", "CP3", "CP4", "CP5", "CP6", "PS"]   # tools, exams: not on the maps

# The bridges between threads shown on the global map (a curated list; each one must exist in the syllabus data).
BRIDGES = [("R7", "M02a"), ("R9", "M05b"), ("M09a", "M09b"), ("M05b", "M09b"), ("M07", "M10"), ("M12c", "M19"),
           ("M12c", "M25a"), ("M12d", "MB4"), ("M05b", "M13a"), ("M06", "M13a"), ("M06", "M27"), ("R4", "M11"),
           ("M02b", "M21"), ("M12a", "M17"), ("M17", "M22"), ("M12c", "M22"), ("M06", "MB2"), ("M21", "MB3"),
           ("M12c", "M13b"), ("M12d", "M25b"), ("M09b", "M25a"), ("M18", "MB8")]

SHORT_TITLES = {
    "R1": "Nombres et calcul", "R2": "Calcul littéral, équations", "R3": "Fonctions", "R4": "Logique, ensembles, Σ",
    "R5": "Suites", "R6": "Exp et log", "R7": "Limites, dérivée", "R8": "Probabilités de base",
    "R9": "Vecteurs du plan, trigo", "M02a": "Intégrales, densités", "M02b": "Variables aléatoires",
    "M02c": "Échantillons, estimation", "M03": "Probas conditionnelles", "M04": "Bayes, loi Beta",
    "M05a": "Taylor, Newton, flottants", "M05b": "Gradient", "M06": "Information, entropie",
    "M07": "Géométrie de ℝⁿ", "M08": "Tests statistiques", "M09a": "Matrices, systèmes",
    "M09b": "Moindres carrés, ridge", "M10": "Convexité, séparabilité", "M11": "Concentration, bandits",
    "M12a": "Espaces vectoriels", "M12b": "Orthogonalité, projections", "M12c": "Valeurs propres",
    "M12d": "SVD, ACP", "M13a": "Vraisemblance, logistique", "M13b": "Lagrange, SVM", "M14": "Maths des ensembles",
    "M16": "Affines, graphes", "M17": "Jacobienne, chaîne", "M18": "Autodiff, calcul matriciel",
    "M19": "Hessienne, convergence", "M20": "Tenseurs, axes", "M21": "Convolution", "M22": "Récurrences, rayon spectral",
    "M25a": "Gaussienne multivariée, KL", "M25b": "Variables latentes, ELBO", "M26": "Markov, Bellman",
    "M27": "Jeux, distances entre lois", "M28": "Gram, montée, troncatures", "MB2": "Cooccurrences, PMI",
    "MB3": "Rotations, attention", "MB4": "Rang faible, recherche", "MB5": "Diffusion", "MB6": "Shapley, équité",
    "MB8": "Gradient de politique",
}


def track_of() -> dict[str, str]:
    return {cid: name for name, t in TRACKS.items() for cid in t["chapters"]}


def load_edges() -> dict[tuple[str, str], list[str]]:
    """(prerequisite chapter, chapter) → notions, from the syllabus."""
    data = syllabus.load()
    edges: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
    for cid, ch in data.items():
        for notion, src in ch.get("requires", []):
            if src.startswith("IA:") or src == cid or src in OUTSIDE or cid in OUTSIDE:
                continue
            edges[(src, cid)].append(notion)
    return edges


def transitive_reduction(edges: set[tuple[str, str]]) -> set[tuple[str, str]]:
    succ: dict[str, set[str]] = collections.defaultdict(set)
    for s, t in edges:
        succ[s].add(t)

    def reachable(start: str) -> set[str]:
        seen, stack = set(), list(succ[start])
        while stack:
            x = stack.pop()
            if x not in seen:
                seen.add(x)
                stack.extend(succ[x])
        return seen

    return {(s, t) for s, t in edges if not any(t in reachable(m) for m in succ[s] if m != t)}


def short(notion: str, n: int = 34) -> str:
    notion = notion.split(" (")[0].split(" :")[0]
    return notion if len(notion) <= n else notion[: n - 1].rstrip() + "…"


def esc(text: str) -> str:
    return text.replace('"', '\\"')


def node_line(cid: str, color: str, light: str, external: bool = False) -> str:
    title = SHORT_TITLES.get(cid, chapters.TITLES.get(cid, cid))
    label = f"<<B>{cid}</B><BR/><FONT POINT-SIZE=\"9\">{title}</FONT>>"
    if external:
        return (f'  "{cid}" [label={label}, shape=box, style="rounded,dashed", color="#9a9893", fontcolor="#52514e", '
                f'fontsize=11];')
    return (f'  "{cid}" [label={label}, shape=box, style="rounded,filled", fillcolor="{light}", color="{color}", '
            f'fontsize=11, penwidth=1.6, URL="../../chapitres/", tooltip="{esc(chapters.TITLES.get(cid, cid))}"];')


def thread_dot(name: str, edges: dict[tuple[str, str], list[str]]) -> str:
    t = TRACKS[name]
    inside = set(t["chapters"])
    local = {e for e in edges if e[0] in inside and e[1] in inside}
    kept = transitive_reduction(local)
    # the main external prerequisites of the thread: the other-thread chapters most often required
    ext_count: collections.Counter = collections.Counter()
    for (s, c), notions in edges.items():
        if c in inside and s not in inside:
            ext_count[(s, c)] += len(notions)
    ext_edges = {e for e, n in ext_count.items() if n >= 3}
    ext_nodes = {s for s, _ in ext_edges}
    lines = [f'digraph "{name}" {{', '  rankdir=TB; nodesep=0.3; ranksep=0.45; bgcolor="transparent"; splines=true;',
             '  node [fontname="Helvetica,Arial,sans-serif", margin="0.12,0.05"];',
             '  edge [fontname="Helvetica,Arial,sans-serif", fontsize=8.5, color="#52514e", arrowsize=0.7];',
             f'  label=<<B>{t["title"]}</B><BR/><FONT POINT-SIZE="10">les chapitres du fil, dans l\'ordre des '
             f'dépendances ; sur chaque flèche, la notion qui crée la dépendance</FONT>>; labelloc=t; fontsize=14;']
    for cid in t["chapters"]:
        lines.append(node_line(cid, t["color"], t["light"]))
    for cid in sorted(ext_nodes):
        other = track_of().get(cid)
        lines.append(node_line(cid, TRACKS[other]["color"] if other else "#9a9893",
                               TRACKS[other]["light"] if other else "#f3f2ee", external=True))
    for s, c in sorted(kept, key=lambda e: (t["chapters"].index(e[1]), t["chapters"].index(e[0]))):
        notions = edges[(s, c)]
        label = short(notions[0]) + (f" (+{len(notions) - 1})" if len(notions) > 1 else "")
        lines.append(f'  "{s}" -> "{c}" [label="{esc(label)}", color="{t["color"]}", fontcolor="#52514e"];')
    for s, c in sorted(ext_edges):
        lines.append(f'  "{s}" -> "{c}" [style=dashed, color="#9a9893", arrowsize=0.6];')
    lines.append("}")
    return "\n".join(lines)


def global_dot(edges: dict[tuple[str, str], list[str]]) -> str:
    tof = track_of()
    within = set()
    for name, t in TRACKS.items():
        inside = set(t["chapters"])
        within |= transitive_reduction({e for e in edges if e[0] in inside and e[1] in inside})
    missing = [e for e in BRIDGES if e not in edges]
    if missing:
        raise SystemExit(f"BRIDGES absent from the syllabus data: {missing}")
    cross_kept = {e for e in BRIDGES if tof.get(e[0]) != tof.get(e[1])}
    lines = ['digraph "workbookMaths" {', '  rankdir=TB; nodesep=0.22; ranksep=0.32; bgcolor="transparent"; compound=true; newrank=true;',
             '  node [fontname="Helvetica,Arial,sans-serif", margin="0.1,0.04"];',
             '  edge [color="#52514e", arrowsize=0.6];',
             '  label=<<B>Les quatre fils rouges de workbookMaths</B><BR/><FONT POINT-SIZE="10">flèches pleines : la '
             'dépendance suivante dans un fil ; pointillés : quelques ponts entre fils (un chapitre en emprunte '
             'souvent plusieurs)</FONT>>; '
             'labelloc=t; fontsize=15;']
    for name, t in TRACKS.items():
        lines.append(f'  subgraph "cluster_{name}" {{ label=<<B>{t["title"]}</B>>; fontsize=12; color="{t["color"]}"; '
                     f'style="rounded"; penwidth=1.2; fontcolor="{t["color"]}";')
        for cid in t["chapters"]:
            lines.append("  " + node_line(cid, t["color"], t["light"]))
        lines.append("  }")
    for s, c in sorted(within):
        lines.append(f'  "{s}" -> "{c}" [color="{TRACKS[tof[s]]["color"]}", penwidth=1.3];')
    for s, c in sorted(cross_kept):
        lines.append(f'  "{s}" -> "{c}" [style=dashed, color="#8a8884", constraint=false, arrowsize=0.55];')
    lines.append("}")
    return "\n".join(lines)


def render(dot_text: str, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    dot_file = OUT / f"{name}.dot"
    dot_file.write_text(dot_text, encoding="utf-8")
    exe = shutil.which("dot")
    if not exe:
        print(f"  {dot_file.relative_to(ROOT)} (Graphviz absent : SVG non régénéré)")
        return
    svg = OUT / f"{name}.svg"
    subprocess.run([exe, "-Tsvg", str(dot_file), "-o", str(svg)], check=True)
    print(f"  {svg.relative_to(ROOT)}  ({svg.stat().st_size // 1000} ko)")


def thread_markdown(edges: dict[tuple[str, str], list[str]]) -> str:
    """One table per thread: chapter, what it brings, what it needs from earlier chapters (any thread)."""
    data = syllabus.load()
    out = []
    for name, t in TRACKS.items():
        out.append(f"### {t['title']}\n")
        out.append("| Chapitre | Ce qu'il apporte | Ce qu'il réutilise |")
        out.append("|---|---|---|")
        for cid in t["chapters"]:
            ch = data[cid]
            brings = " · ".join(short(x, 48) for x in ch.get("teaches", [])[:4])
            needs = collections.OrderedDict()
            for notion, src in ch.get("requires", []):
                if src.startswith("IA:") or src in OUTSIDE:
                    continue
                needs.setdefault(src, []).append(short(notion, 42))
            needs_txt = " · ".join(f"**{src}** ({', '.join(ns[:2])})" for src, ns in list(needs.items())[:4])
            out.append(f"| **{cid}** · {chapters.TITLES[cid]} | {brings} | {needs_txt or '—'} |")
        out.append("")
    return "\n".join(out)


DOC = ROOT / "docs" / "PARCOURS_THEMATIQUE.md"
START, END = "<!-- wbm:fils -->", "<!-- wbm:end fils -->"


def update_doc(edges: dict[tuple[str, str], list[str]]) -> None:
    """Rewrite the generated tables of docs/PARCOURS_THEMATIQUE.md (between the markers); the prose is kept."""
    if not DOC.exists():
        print(f"  {DOC.relative_to(ROOT)} absent : tables non écrites")
        return
    text = DOC.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit(f"{DOC}: markers {START} / {END} missing")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    body = "\n\n*Tables générées par `python tools/visuels/cartes.py` depuis `docs/syllabus/data` : ne pas modifier à la main.*\n\n" + thread_markdown(edges)
    DOC.write_text(head + START + body + END + tail, encoding="utf-8")
    print(f"  {DOC.relative_to(ROOT)} : tables mises à jour")


def check_doc(edges: dict[tuple[str, str], list[str]]) -> bool:
    """True when the tables of the doc are up to date (used by the infrastructure test)."""
    text = DOC.read_text(encoding="utf-8")
    current = text.split(START, 1)[1].split(END, 1)[0]
    return thread_markdown(edges).strip() in current


def main() -> int:
    edges = load_edges()
    if "--check" in sys.argv:
        ok = check_doc(edges)
        print("PARCOURS_THEMATIQUE.md :", "à jour" if ok else "à régénérer (python tools/visuels/cartes.py)")
        return 0 if ok else 1
    print("cartes →", OUT.relative_to(ROOT))
    render(global_dot(edges), "carte_globale")
    for name in TRACKS:
        render(thread_dot(name, edges), f"fil_{name}")
    update_doc(edges)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
