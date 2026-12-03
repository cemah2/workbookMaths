"""Shared helpers for the animated figures (GIF) of the fiches.

A fiche embeds an animation like a figure (``![…](figures/nom.gif)``): GitHub, JupyterLab and VS Code play a GIF
in Markdown, with no plug-in. The scripts ``tools/chapters/anim_<id>.py`` write them into ``chapitres/<dir>/figures/``
with :func:`save_gif`, which keeps the files small (a shared 128-colour palette, a modest size, few frames): the
infrastructure test refuses a GIF above 1,5 Mo.

    python tools/chapters/anim_m05b.py          # one chapter
    python tools/chapters/anim_all.py           # every animation (≈ 1 min)

Conventions (same as the static figures): the workbook palette (``wbm.plot``), a French decimal comma in the tick
labels and the titles, a true minus sign, and a last frame held for a second or two so that the eye can read it.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Callable

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.ticker import FuncFormatter, ScalarFormatter  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from wbm import plot as wbplot  # noqa: E402

C = wbplot.CATEGORICAL
DPI = 90                 # a GIF is read at a glance: a lower resolution than the PNG figures (110) keeps it light
MAX_BYTES = 1_500_000    # the infrastructure test checks the same bound


def french_number(value: float, _pos=None) -> str:
    """Tick label with a French decimal comma and a true minus sign: 0,5 and −2."""
    return f"{value:g}".replace(".", ",").replace("-", "−")


def fr(value: float, digits: int = 2) -> str:
    """A number for a title: ``fr(3.14159, 2)`` → ``3,14`` ; ``fr(-2.0, 1)`` → ``−2,0``."""
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


def french_axes(fig) -> None:
    for ax in fig.axes:
        if getattr(ax, "name", "") == "3d":
            continue
        for axis in (ax.xaxis, ax.yaxis):
            # only the default numeric formatter is replaced: text tick labels (set_xticklabels) are kept
            if axis.get_scale() == "linear" and type(axis.get_major_formatter()) is ScalarFormatter:
                axis.set_major_formatter(FuncFormatter(french_number))


def ease(t: float) -> float:
    """Smooth 0 → 1 (slow start and end), for a parameter that moves continuously."""
    return 0.5 - 0.5 * np.cos(np.pi * t)


def render(fig) -> Image.Image:
    """The current state of ``fig`` as an RGB image."""
    fig.canvas.draw()
    rgba = np.asarray(fig.canvas.buffer_rgba())
    return Image.fromarray(rgba[:, :, :3].copy(), "RGB")


def save_gif(path: Path, frames: list[Image.Image], *, duration_ms: int = 120, hold_last_ms: int = 1500,
             colors: int = 128) -> int:
    """Write ``frames`` as a looping GIF with one shared palette; return the size in bytes.

    ``duration_ms`` is the time of each frame; the last frame stays ``hold_last_ms`` so that the final state can be
    read before the loop restarts.
    """
    if not frames:
        raise ValueError("no frame to save")
    path.parent.mkdir(parents=True, exist_ok=True)
    # One palette for the whole animation (computed on a mosaic of a few frames): no flicker, smaller file.
    sample = frames[:: max(1, len(frames) // 6)]
    w, h = frames[0].size
    mosaic = Image.new("RGB", (w, h * len(sample)))
    for i, im in enumerate(sample):
        mosaic.paste(im, (0, i * h))
    palette_image = mosaic.quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
    quantized = [im.quantize(palette=palette_image, dither=Image.Dither.NONE) for im in frames]
    durations = [duration_ms] * len(quantized)
    durations[-1] = hold_last_ms
    quantized[0].save(path, save_all=True, append_images=quantized[1:], duration=durations, loop=0,
                      optimize=True, disposal=1)
    size = path.stat().st_size
    flag = "" if size <= MAX_BYTES else "  ⚠️ above the 1,5 Mo bound: fewer frames or a smaller figure"
    print(f"  {path.relative_to(ROOT)}  {len(frames)} frames, {size / 1000:.0f} ko{flag}")
    return size


def animate(path: Path, figsize: tuple[float, float], draw: Callable[[object, int], None], n_frames: int, *,
            duration_ms: int = 120, hold_last_ms: int = 1500, hold_first_ms: int | None = None,
            dpi: int = DPI) -> int:
    """Draw ``n_frames`` frames with ``draw(fig, k)`` on a fresh figure each time, and save the GIF.

    ``draw`` receives an empty figure (same size every time) and the frame index ``k`` (0 ≤ k < n_frames), draws the
    whole frame, and returns nothing. Clearing between frames keeps every frame independent and simple to write.
    """
    wbplot.set_style()
    frames = []
    fig = plt.figure(figsize=figsize, dpi=dpi)
    for k in range(n_frames):
        fig.clf()
        draw(fig, k)
        french_axes(fig)
        frames.append(render(fig))
    plt.close(fig)
    if hold_first_ms:
        frames.insert(0, frames[0])    # a first frame held longer: the duration list below gives it hold_first_ms
        size = _save_with_first_hold(path, frames, duration_ms, hold_last_ms, hold_first_ms)
    else:
        size = save_gif(path, frames, duration_ms=duration_ms, hold_last_ms=hold_last_ms)
    return size


def _save_with_first_hold(path, frames, duration_ms, hold_last_ms, hold_first_ms) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    sample = frames[:: max(1, len(frames) // 6)]
    w, h = frames[0].size
    mosaic = Image.new("RGB", (w, h * len(sample)))
    for i, im in enumerate(sample):
        mosaic.paste(im, (0, i * h))
    palette_image = mosaic.quantize(colors=128, method=Image.Quantize.MEDIANCUT)
    quantized = [im.quantize(palette=palette_image, dither=Image.Dither.NONE) for im in frames]
    durations = [duration_ms] * len(quantized)
    durations[0] = hold_first_ms
    durations[-1] = hold_last_ms
    quantized[0].save(path, save_all=True, append_images=quantized[1:], duration=durations, loop=0,
                      optimize=True, disposal=1)
    size = path.stat().st_size
    flag = "" if size <= MAX_BYTES else "  ⚠️ above the 1,5 Mo bound: fewer frames or a smaller figure"
    print(f"  {path.relative_to(ROOT)}  {len(frames)} frames, {size / 1000:.0f} ko{flag}")
    return size


def chapter_dir(chapter_id: str) -> Path:
    """``chapitres/<dir>`` of a chapter id (``M05b`` → ``chapitres/m05b_gradient``)."""
    from wbm import chapters

    prefix = chapters.dir_prefix(chapters.canonical_id(chapter_id)) + "_"
    matches = sorted(p for p in (ROOT / "chapitres").iterdir() if p.is_dir() and p.name.startswith(prefix))
    if len(matches) != 1:
        raise FileNotFoundError(f"{chapter_id}: {len(matches)} folders match chapitres/{prefix}*")
    return matches[0]
