#!/usr/bin/env python
"""Animated figures of chapter M12d (used by Claude).

    python tools/chapters/anim_m12d.py

Writes into chapitres/m12d_svd_acp/figures/:

* ``rang_faible_k.gif`` : the synthetic image of the static figure ``rang_faible.png`` rebuilt from its first k
  singular triplets, k = 1, 2, 3, …, 40: the picture sharpens while the share of energy kept climbs towards 1 and the
  number of stored values stays small. Left: the rank-k image; right: the energy curve with the current k.
* ``svd_cercle.gif`` : the geometry of the SVD of a 2 × 2 matrix M = U Σ Vᵀ: the unit circle is first rotated
  (Vᵀ), then stretched along the axes (Σ), then rotated again (U). The three steps are played one after the other.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

from anim_kit import C, animate, chapter_dir, ease, fr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figures_m12d import synthetic_image  # noqa: E402

OUT = chapter_dir("M12d") / "figures"


def low_rank() -> None:
    image = synthetic_image()
    mean = image.mean()
    U_, s, Vt = np.linalg.svd(image - mean, full_matrices=False)
    energy = np.cumsum(s ** 2) / np.sum(s ** 2)
    m, n = image.shape
    ks = list(range(1, 13)) + [15, 20, 25, 30, 40]

    def draw(fig, i):
        k = ks[i]
        left, right = fig.subplots(1, 2, width_ratios=[1.25, 1])
        approx = (U_[:, :k] * s[:k]) @ Vt[:k] + mean
        left.imshow(approx, cmap="gray", vmin=0, vmax=1)
        left.set_xticks([])
        left.set_yticks([])
        left.grid(False)
        stored = k * (m + n + 1)
        left.set_title(f"Rang {k} : {stored} nombres au lieu de {m * n} ({stored / (m * n):.0%})", fontsize=10.5)
        right.plot(np.arange(1, 41), energy[:40], "-", color="0.7", lw=1.2)
        right.plot(np.arange(1, k + 1), energy[:k], "o-", color=C[1], ms=3.5, lw=1.8)
        right.plot(k, energy[k - 1], "o", color=C[1], ms=9, mec="black")
        right.set(xlim=(0, 41), ylim=(0.4, 1.005), xlabel="rang k", ylabel="part de l'énergie gardée")
        right.set_title(f"(s₁² + ⋯ + sₖ²) / Σ sᵢ² = {fr(100 * energy[k - 1], 1)} %", fontsize=10.5)
        fig.suptitle("Approximation de rang faible (Eckart-Young) : les k premières valeurs singulières de l'image centrée",
                     fontsize=10.5)
        fig.tight_layout()

    animate(OUT / "rang_faible_k.gif", (10.5, 4.3), draw, len(ks), duration_ms=600, hold_last_ms=2500,
            hold_first_ms=1500)


def svd_circle() -> None:
    M = np.array([[2.0, 1.0], [0.5, 1.5]])
    U_, s, Vt = np.linalg.svd(M)
    if np.linalg.det(U_) < 0:          # keep two rotations (no reflection) for the picture
        U_[:, 1] *= -1
        Vt[1, :] *= -1
    circle = np.column_stack([np.cos(np.linspace(0, 2 * np.pi, 160)), np.sin(np.linspace(0, 2 * np.pi, 160))])
    v1, v2 = Vt[0, :], Vt[1, :]        # the right singular vectors: Vᵀ sends them onto e₁ and e₂
    n_per = 16

    def rot(angle):
        return np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])

    ang_v = np.arctan2(Vt[1, 0], Vt[0, 0])     # Vᵀ is a rotation by this angle
    ang_u = np.arctan2(U_[1, 0], U_[0, 0])

    def transform(stage, t):
        if stage == 0:
            return rot(ang_v * t)
        if stage == 1:
            return np.diag(1 + (s - 1) * t) @ Vt
        return rot(ang_u * t) @ np.diag(s) @ Vt

    labels = ["1. Vᵀ : une rotation", "2. Σ : étirer les axes de s₁ et s₂", "3. U : une rotation"]

    def draw(fig, i):
        stage, t = divmod(i, n_per)
        tt = ease(t / (n_per - 1))
        T = transform(stage, tt)
        ax = fig.subplots()
        ax.plot(circle[:, 0], circle[:, 1], color="0.8", lw=1)
        final = circle @ M.T
        ax.plot(final[:, 0], final[:, 1], color="0.8", lw=1, ls="--")
        shape = circle @ T.T
        ax.plot(shape[:, 0], shape[:, 1], color=C[0], lw=2.2)
        names = [("v₁", "v₂"), ("e₁", "e₂"), ("s₁e₁", "s₂e₂"), ("s₁u₁", "s₂u₂")][stage + (1 if tt > 0.999 else 0)]
        for e, colour, name in ((v1, C[1], names[0]), (v2, C[2], names[1])):
            v = T @ e
            ax.annotate("", xy=v, xytext=(0, 0), arrowprops={"arrowstyle": "-|>", "color": colour, "lw": 2.2})
            ax.text(v[0] * 1.12 + 0.05, v[1] * 1.12, name, color=colour, fontsize=10)
        ax.set(xlim=(-2.6, 2.6), ylim=(-2.6, 2.6), aspect="equal", xlabel="x₁", ylabel="x₂")
        ax.set_title(f"M = U Σ Vᵀ, avec M = [[2, 1], [0,5, 1,5]], s₁ = {fr(s[0], 2)}, s₂ = {fr(s[1], 2)}\n"
                     f"{labels[stage]}", fontsize=10.5)
        ax.text(-2.5, -2.45, "en pointillés : l'image finale du cercle, l'ellipse M(cercle)\n"
                "on suit v₁ et v₂ (les vecteurs singuliers à droite) : Vᵀ les envoie sur e₁ et e₂", fontsize=8.5,
                color="0.35")
        fig.tight_layout()

    animate(OUT / "svd_cercle.gif", (6.2, 6.0), draw, 3 * n_per, duration_ms=110, hold_last_ms=2500)


def main() -> int:
    print("M12d animations →", OUT.relative_to(Path.cwd()) if OUT.is_relative_to(Path.cwd()) else OUT)
    low_rank()
    svd_circle()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
