#!/usr/bin/env python3
"""Render the exact four-kernel communication graph with a charged clock.

Run from any directory:
    python path/to/render_four_kernels_clock.py

Requires matplotlib and Pillow. The default output is the adjacent RGBA PNG.
All six pairs of kernels have a direct bidirectional communication edge.
Dashed spokes carry accounting updates and are not communication bottlenecks.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image


NAVY = "#233E50"
TEAL = "#176B73"
ORANGE = "#A4521E"
TEXT = "#203540"
MUTED = "#4A616C"
NODE_FILL = "#F5FAFB"
CLOCK_FILL = "#FFF6EA"


def arrow(ax, start, end, *, color=NAVY, width=2.3, zorder=2):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="<->",
            mutation_scale=19,
            linewidth=width,
            color=color,
            shrinkA=3,
            shrinkB=3,
            capstyle="round",
            zorder=zorder,
        )
    )


def bezier(points, n=240):
    points = np.array(points, dtype=float)
    t = np.linspace(0.0, 1.0, n)[:, None]
    return (
        (1 - t) ** 3 * points[0]
        + 3 * (1 - t) ** 2 * t * points[1]
        + 3 * (1 - t) * t ** 2 * points[2]
        + t**3 * points[3]
    )


def curved_arrow(ax, segments, *, bridge_gap=False):
    """Draw a two-ended curved edge; optionally leave a transparent crossing gap."""
    points = np.concatenate([bezier(segment) for segment in segments])
    if bridge_gap:
        # The other reflected curve crosses here. An actual gap, not a white
        # overpaint, makes the non-junction unambiguous on any background.
        cross = np.argmin(np.abs(points[:240, 0] - 7.25))
        gap = 8
        for part in (points[: cross - gap], points[cross + gap :]):
            ax.plot(part[:, 0], part[:, 1], color=NAVY, lw=2.3, zorder=2)
    else:
        ax.plot(points[:, 0], points[:, 1], color=NAVY, lw=2.3, zorder=2)
    for start, end in ((points[14], points[0]), (points[-15], points[-1])):
        ax.add_patch(
            FancyArrowPatch(
                start,
                end,
                arrowstyle="-|>",
                mutation_scale=18,
                linewidth=2.3,
                color=NAVY,
                shrinkA=0,
                shrinkB=2,
                zorder=2,
            )
        )


def kernel(ax, x, y, symbol, title, lines):
    width, height = 4.5, 2.0
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            width,
            height,
            boxstyle="round,pad=0,rounding_size=0.16",
            linewidth=2.3,
            edgecolor=TEAL,
            facecolor=NODE_FILL,
            zorder=5,
        )
    )
    ax.text(
        x + 0.32,
        y + 1.53,
        symbol,
        fontsize=32,
        color=TEAL,
        va="center",
        ha="left",
        zorder=6,
    )
    ax.text(
        x + 1.2,
        y + 1.53,
        title,
        fontsize=23,
        fontweight="bold",
        color=TEXT,
        va="center",
        ha="left",
        zorder=6,
    )
    ax.plot(
        [x + 0.3, x + width - 0.3],
        [y + 1.13, y + 1.13],
        color=TEAL,
        alpha=0.28,
        linewidth=1.0,
        zorder=6,
    )
    ax.text(
        x + width / 2,
        y + 0.62,
        "\n".join(lines),
        fontsize=19,
        linespacing=1.35,
        color=TEXT,
        va="center",
        ha="center",
        zorder=6,
    )


def render(output: Path, dpi: int):
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "mathtext.fontset": "dejavusans",
            "savefig.transparent": True,
        }
    )
    fig, ax = plt.subplots(figsize=(14.5, 10.0), dpi=dpi)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    fig.patch.set_alpha(0)
    ax.patch.set_alpha(0)
    ax.set(xlim=(0, 14.5), ylim=(0, 10.0), aspect="equal")
    ax.axis("off")

    ax.text(
        7.25,
        9.62,
        "Four communicating kernels with a charged clock",
        ha="center",
        va="center",
        fontsize=26,
        fontweight="bold",
        color=TEXT,
    )

    # Four perimeter connections plus two diagonal connections form K_4.
    arrow(ax, (5.4, 8.0), (9.1, 8.0))
    arrow(ax, (5.4, 2.9), (9.1, 2.9))
    arrow(ax, (3.15, 3.9), (3.15, 7.0))
    arrow(ax, (11.35, 3.9), (11.35, 7.0))
    delta_pi = [
        [(5.4, 7.30), (6.3, 7.30), (8.4, 6.50), (8.95, 6.50)],
        [(8.95, 6.50), (9.25, 6.50), (9.20, 4.40), (9.45, 3.90)],
    ]
    sigma_theta = [
        [(14.5 - x, y) for x, y in segment] for segment in delta_pi
    ]
    curved_arrow(ax, delta_pi, bridge_gap=True)
    curved_arrow(ax, sigma_theta)

    # Accounting spokes are visually separate from the direct handoff graph.
    for start, end in [
        ((5.15, 7.0), (5.75, 6.30)),
        ((9.35, 7.0), (8.75, 6.30)),
        ((5.15, 3.90), (5.75, 4.50)),
        ((9.35, 3.90), (8.75, 4.50)),
    ]:
        ax.plot(
            [start[0], end[0]],
            [start[1], end[1]],
            color=ORANGE,
            linewidth=2.2,
            linestyle=(0, (3.5, 2.5)),
            zorder=3,
        )

    kernel(
        ax, 0.90, 7.0, r"$\Delta_k$", "Extract structure",
        ["Constraints and dependencies", "Exact residual structure"],
    )
    kernel(
        ax, 9.10, 7.0, r"$\Sigma_k$", "Propose exits",
        ["Semantic contractions", "Verifiable exit candidates"],
    )
    kernel(
        ax, 0.90, 1.9, r"$\Theta_k$", "Compile sharing",
        ["Shared Boolean/query circuits", "Construction and replay costs"],
    )
    kernel(
        ax, 9.10, 1.9, r"$\Pi_k$", "Verify semantics",
        ["Soundness and coverage", "Proof scope and provenance"],
    )

    ax.add_patch(
        FancyBboxPatch(
            (5.75, 4.4),
            3.0,
            2.0,
            boxstyle="round,pad=0,rounding_size=0.18",
            linewidth=2.3,
            edgecolor=ORANGE,
            facecolor=CLOCK_FILL,
            zorder=5,
        )
    )
    ax.text(7.25, 6.01, "CLOCK", fontsize=25, fontweight="bold", color=ORANGE, ha="center", va="center", zorder=6)
    ax.text(7.25, 5.54, r"$H\;\longmapsto\;H+1$", fontsize=26, color=TEXT, ha="center", va="center", zorder=6)
    ax.text(7.25, 5.07, r"$T,\;S_{\max},\;\mathrm{CM},\;B$", fontsize=23, color=TEXT, ha="center", va="center", zorder=6)
    ax.text(7.25, 4.68, "Transfers and actual work", fontsize=14.5, color=MUTED, ha="center", va="center", zorder=6)

    # The exact topology remains apparent without relying on edge colors.
    arrow(ax, (1.15, 1.12), (2.05, 1.12), width=2.3)
    ax.text(2.25, 1.12, "Direct bidirectional handoff", fontsize=19, color=TEXT, va="center")
    ax.plot([8.2, 9.1], [1.12, 1.12], color=ORANGE, lw=2.2, linestyle=(0, (3.5, 2.5)))
    ax.text(9.3, 1.12, "Accounting update", fontsize=19, color=TEXT, va="center")
    ax.text(
        7.25,
        0.43,
        "Kernel labels name workflow roles, not polynomial-hierarchy classes.",
        ha="center",
        va="center",
        fontsize=17,
        color=MUTED,
    )

    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=dpi, transparent=True, metadata={"Software": "Matplotlib", "Description": "Complete four-kernel communication graph with central resource-accounting clock"})
    plt.close(fig)
    with Image.open(output) as im:
        alpha = im.getchannel("A")
        assert im.mode == "RGBA"
        assert im.width >= 2400
        assert alpha.getextrema() == (0, 255)
        assert im.getpixel((0, 0))[3] == 0
        print(f"Saved {output}")
        print(f"Dimensions: {im.width} x {im.height}; mode: {im.mode}; DPI: {im.info.get('dpi')}")
        print("True alpha transparency verified; six bidirectional kernel edges and four accounting spokes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().with_name("four_kernels_clock.png"))
    parser.add_argument("--dpi", type=int, default=300)
    args = parser.parse_args()
    if args.dpi < 166:
        parser.error("DPI must be at least 166 to preserve a width of 2400 pixels.")
    render(args.output.resolve(), args.dpi)


if __name__ == "__main__":
    main()
