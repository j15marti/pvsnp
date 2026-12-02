#!/usr/bin/env python3
"""Render the additional cumulative-memory forbidden region.

Run from any working directory:
    python path/to/render_additional_forbidden_region.py

Requires Python 3.10+, matplotlib, numpy, and Pillow. By default the complete
figure is saved beside this script as an RGBA PNG (300 dpi) and vector PDF.
The chart is an explicitly conditional slice: k=10, certificate exponent
lambda=4/5, and an independently established cumulative-memory saving of 1/2.
No solver or derivation of those resource caps from P=NP is asserted.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


NAVY = "#233E50"
TEAL = "#176B73"
RED = "#9B4C4C"
TEXT = "#203540"
MUTED = "#4A616C"
GRID = "#8AA0A9"


def validate_parameters() -> dict[str, Fraction | int]:
    """Check the example and projected boundaries using exact rational values."""
    k = 10
    tau = Fraction(5)
    sigma = Fraction(3, 5)
    mu = Fraction(51, 10)
    label = Fraction(4, 5)
    delta = Fraction(1, 2)
    old_score = (tau + (k - 1) * sigma) / k
    cm_score = max(label, sigma, (mu + (k - 2) * sigma) / k)
    assert old_score == Fraction(26, 25)
    assert cm_score == Fraction(99, 100)
    assert tau + sigma - mu == delta
    assert sigma < 1 and label < 1
    assert k <= tau + (k - 1) * sigma < k + delta
    assert mu + (k - 2) * sigma < k
    return {
        "k": k,
        "tau": tau,
        "sigma": sigma,
        "mu": mu,
        "lambda": label,
        "delta": delta,
        "old_score": old_score,
        "cm_score": cm_score,
    }


def render(output_dir: Path, dpi: int = 300) -> tuple[Path, Path]:
    """Write a publication figure with transparent outer and plotting areas."""
    data = validate_parameters()
    output_dir.mkdir(parents=True, exist_ok=True)
    png = output_dir / "additional_forbidden_region.png"
    pdf = output_dir / "additional_forbidden_region.pdf"
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "mathtext.fontset": "dejavusans",
            "font.size": 12,
            "text.color": TEXT,
            "axes.labelcolor": TEXT,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "savefig.transparent": True,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )
    fig, ax = plt.subplots(figsize=(11, 7.5))
    fig.subplots_adjust(left=0.10, right=0.97, bottom=0.23, top=0.78)
    fig.patch.set_alpha(0)
    ax.patch.set_alpha(0)
    fig.text(
        0.10,
        0.955,
        "Additional cumulative-memory forbidden region",
        ha="left",
        va="top",
        fontsize=19,
        fontweight="bold",
        color=NAVY,
    )
    fig.text(
        0.10,
        0.903,
        r"Fixed slice: $k=10$, $\delta=1/2$; rejection-certificate exponent $\lambda=0.8$",
        ha="left",
        va="top",
        fontsize=12.7,
        color=MUTED,
    )
    fig.text(
        0.10,
        0.853,
        r"Separate assumption: $\mathrm{CM}\leq N^{\tau+\sigma-1/2+o(1)}$"
        r"  (so $\mu\leq\tau+\sigma-1/2$).",
        ha="left",
        va="top",
        fontsize=12.7,
        color=TEAL,
    )

    x = np.linspace(0.50, 0.98, 1000)
    old = 10 - 9 * x
    extra = 10.5 - 9 * x
    lower, upper = 1.6, 6.5
    ax.set(xlim=(0.50, 0.98), ylim=(lower, upper))
    ax.set_axisbelow(True)
    ax.grid(color=GRID, linewidth=0.55, alpha=0.23)
    ax.fill_between(
        x, lower, old, where=old >= lower, interpolate=True,
        color="#EEDFE0", linewidth=0, zorder=1,
    )
    ax.fill_between(
        x, np.maximum(old, lower), extra,
        where=extra >= lower, interpolate=True,
        color="#CEE3E4", linewidth=0, zorder=2,
    )
    ax.plot(
        x, old, color=RED, linewidth=2.1, linestyle=(0, (5, 3)), zorder=3,
        label=r"Original boundary: $\tau+9\sigma=10$",
    )
    ax.plot(
        x, extra, color=TEAL, linewidth=2.3, linestyle=(0, (5, 3)), zorder=4,
        label=r"CM boundary on this slice: $\tau+9\sigma=10.5$",
    )

    ax.text(
        0.565, 2.65, "Time-space exclusion\n" + r"$\tau+9\sigma<10$",
        color=RED, fontsize=14, ha="left", va="center", linespacing=1.45,
    )
    ax.text(
        0.862, 5.66, "Not excluded\nby these tests",
        color=MUTED, fontsize=14, ha="center", va="center", linespacing=1.35,
    )
    ax.annotate(
        "Additional CM exclusion\n" + r"$10\leq\tau+9\sigma<10.5$",
        xy=(0.780, 3.23), xytext=(0.802, 4.24),
        ha="left", va="center", fontsize=12.6, color=TEAL,
        linespacing=1.45,
        arrowprops={
            "arrowstyle": "-", "color": TEAL, "linewidth": 1.2,
            "connectionstyle": "angle3,angleA=0,angleB=85",
            "shrinkA": 4, "shrinkB": 3,
        },
        zorder=6,
    )

    px, py = float(data["sigma"]), float(data["tau"])
    ax.scatter(
        [px], [py], s=65, marker="o", facecolors=NAVY,
        edgecolors="white", linewidths=1.1, zorder=8,
    )
    ax.annotate(
        "Hypothetical point\n"
        + r"$(\sigma,\tau)=(0.6,5.0)$; $\mu=5.1$" + "\n"
        + "Old score: 1.04   CM score: 0.99",
        xy=(px, py), xytext=(0.640, 6.30),
        ha="left", va="top", fontsize=11.9, color=NAVY,
        linespacing=1.45,
        arrowprops={
            "arrowstyle": "-", "color": NAVY, "linewidth": 1.1,
            "connectionstyle": "angle3,angleA=0,angleB=90",
            "shrinkA": 5, "shrinkB": 6,
        },
        zorder=7,
    )

    ax.set_xlabel(r"Peak-space exponent $\sigma$", fontsize=13.5, labelpad=10)
    ax.set_ylabel(r"Time exponent $\tau$", fontsize=13.5, labelpad=12)
    ax.set_xticks(np.arange(0.5, 1.0, 0.1))
    ax.set_yticks([2, 3, 4, 5, 6])
    ax.tick_params(length=4, width=0.8)
    for name in ("top", "right"):
        ax.spines[name].set_visible(False)
    for name in ("left", "bottom"):
        ax.spines[name].set_color(MUTED)
        ax.spines[name].set_linewidth(0.85)

    ax.legend(
        loc="upper left", bbox_to_anchor=(-0.009, -0.205),
        frameon=False, fontsize=10.9, ncol=2, handlelength=2.8,
        columnspacing=1.6, borderaxespad=0,
    )
    fig.text(
        0.10,
        0.086,
        r"All plotted $\sigma<1$. The additional test is $\mu+8\sigma<10$;"
        " the upper dashed boundary is not excluded.",
        ha="left", va="top", fontsize=10.5, color=MUTED,
    )
    fig.text(
        0.10,
        0.047,
        "The CM-saving assumption and complete solver or false-certificate coverage must be proved separately.",
        ha="left", va="top", fontsize=10.5, color=MUTED,
    )

    fig.savefig(png, dpi=dpi, transparent=True)
    fig.savefig(
        pdf, transparent=True,
        metadata={
            "Title": "Additional cumulative-memory forbidden region",
            "Author": "Jeremy Martinez",
            "Subject": "Conditional fixed slice of cumulative-memory and time-space exclusions",
            "Keywords": "QSAT, cumulative memory, time-space, forbidden region",
            "CreationDate": None,
            "ModDate": None,
        },
    )
    plt.close(fig)

    with Image.open(png) as picture:
        if picture.mode != "RGBA":
            raise RuntimeError(f"Expected RGBA PNG, found {picture.mode}")
        alpha = picture.getchannel("A")
        lo, hi = alpha.getextrema()
        if lo != 0 or hi != 255:
            raise RuntimeError(f"Unexpected alpha range: {lo}, {hi}")
        if picture.width < 3000 or picture.height < 2000:
            raise RuntimeError("PNG resolution is below the publication target")
        dimensions = f"{picture.width} x {picture.height}"

    print(
        "Validated exact scores: old=26/25 (1.04), CM=99/100 (0.99), delta=1/2.\n"
        f"Wrote {png.name} ({dimensions}, RGBA alpha 0..255) and {pdf.name}."
    )
    return png, pdf


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir", type=Path, default=Path(__file__).resolve().parent,
        help="Directory for the PNG and PDF (default: this script's directory)",
    )
    parser.add_argument(
        "--dpi", type=int, default=300,
        help="PNG resolution, at least 300 dpi (default: 300)",
    )
    args = parser.parse_args()
    if args.dpi < 300:
        parser.error("--dpi must be at least 300")
    render(args.output_dir, args.dpi)


if __name__ == "__main__":
    main()
