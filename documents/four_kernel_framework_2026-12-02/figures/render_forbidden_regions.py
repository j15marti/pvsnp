#!/usr/bin/env python3
"""Plot a conditional cumulative-memory extension of the QSAT exclusion.

The slice assumes k=10, certificate exponent lambda=0.8, and a separately
certified same-run cumulative-memory cap mu=tau+omega with omega=0.1.
These are hypothetical resource caps, not observed solver measurements.
The blue region uses the published-derived time-space criterion. Orange
adds the manuscript's scoped serialization-and-replay criterion only.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np
from PIL import Image

K = 10
LAMBDA = 0.8
OMEGA = 0.1
BLUE = "#27738B"
ORANGE = "#B46725"
TEXT = "#203540"
MUTED = "#526572"


def boundaries(tau):
    classical = (K - tau) / (K - 1)
    cumulative = (K - tau - OMEGA) / (K - 2)
    return classical, cumulative


def panel(ax, xlim, ylim, title, *, zoom=False):
    tau = np.linspace(*xlim, 1200)
    old, new = boundaries(tau)
    floor = np.full_like(tau, ylim[0])
    ax.fill_between(tau, floor, np.clip(old, *ylim),
                    where=old > ylim[0], color=BLUE, alpha=0.23, linewidth=0)
    lo = np.maximum(old, ylim[0])
    hi = np.minimum(new, min(1.0, ylim[1]))
    ax.fill_between(tau, lo, hi, where=hi > lo,
                    color=ORANGE, alpha=0.36, linewidth=0)
    ax.plot(tau, old, color=BLUE, lw=2.2, linestyle=(0, (5, 3)))
    ax.plot(tau, new, color=ORANGE, lw=2.2, linestyle=(0, (2, 2)))
    if ylim[1] >= 1:
        ax.axhline(1, color=MUTED, lw=1.1, ls=":")
    ax.scatter([5], [.6], s=55, marker="D", c=TEXT, zorder=7)
    text_xy = (5.18, .638) if zoom else (5.6, .75)
    ax.annotate("Hypothetical caps\n" + r"$(\tau,\sigma)=(5,0.60)$",
                (5, .6), xytext=text_xy, fontsize=11.2, color=TEXT,
                arrowprops={"arrowstyle": "->", "color": TEXT, "lw": 1.1},
                ha="left", va="center")
    ax.set(xlim=xlim, ylim=ylim, xlabel=r"Time exponent $\tau$",
           ylabel=r"Peak-space exponent $\sigma$")
    ax.set_title(title, color=TEXT, fontsize=14, loc="left", pad=13)
    ax.grid(alpha=.16, color=MUTED)
    ax.set_axisbelow(True)
    ax.spines[["right", "top"]].set_visible(False)
    for side in ("bottom", "left"):
        ax.spines[side].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=10)
    ax.xaxis.label.set_color(TEXT)
    ax.yaxis.label.set_color(TEXT)
    ax.patch.set_alpha(0)


def render(output: Path, dpi: int = 300):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12,
                         "mathtext.fontset": "dejavusans"})
    fig, axes = plt.subplots(1, 2, figsize=(13, 7.3), dpi=dpi)
    fig.patch.set_alpha(0)
    fig.subplots_adjust(left=.075, right=.975, top=.77, bottom=.34, wspace=.28)
    panel(axes[0], (1, 10), (.1, 1.02), "A. Sufficient exclusion regions")
    panel(axes[1], (4.35, 5.95), (.49, .685), "B. Detail of the added region", zoom=True)
    fig.text(.5, .95, "Additional cumulative-memory exclusion", ha="center",
             color=TEXT, fontsize=22, weight="bold")
    fig.text(.5, .89,
             r"Fixed slice: $k=10$, $\lambda=0.8$, certified $\mu\leq\tau+0.1$",
             ha="center", color=MUTED, fontsize=15)
    fig.text(.5, .835,
             "The cumulative-memory cap is an additional hypothesis on the same run.",
             ha="center", color=MUTED, fontsize=12)
    handles = [Patch(facecolor=BLUE, alpha=.23, label="Published-derived time-space region"),
               Patch(facecolor=ORANGE, alpha=.36, label="Additional scoped CM / rejection region"),
               Line2D([0], [0], color=MUTED, linestyle="--", label="Strict boundary, not included")]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, .17),
               frameon=False, ncol=2, fontsize=11.2, labelcolor=TEXT)
    fig.text(.5, .105,
             r"Example: $z_{TS}=1.04$; $z_{RCA}=\max\{0.8,0.6,0.99\}=0.99$.",
             ha="center", fontsize=14, color=TEXT)
    fig.text(.5, .058,
             "Orange requires faithful live-state serialization, capped replay, and sound complete rejection coverage.",
             ha="center", fontsize=10.7, color=MUTED)
    fig.text(.5, .022,
             "No actual QSAT solver with these caps is known here. A point outside shading is not proved feasible.",
             ha="center", fontsize=10.7, color=MUTED)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, transparent=True, dpi=dpi,
                metadata={"Software": "Matplotlib", "Description":
                          "Hypothetical time-space and scoped cumulative-memory exclusion, k=10"})
    plt.close(fig)
    with Image.open(output) as im:
        assert im.mode == "RGBA"
        assert im.getchannel("A").getextrema() == (0, 255)
        assert im.getpixel((0, 0))[3] == 0
        print(f"{output.name}: {im.width} x {im.height}, RGBA, true alpha")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("forbidden_regions.png"))
    parser.add_argument("--dpi", type=int, default=300)
    args = parser.parse_args()
    if args.dpi < 200:
        parser.error("Use at least 200 dpi for the manuscript figure.")
    render(args.output.resolve(), args.dpi)


if __name__ == "__main__":
    main()
