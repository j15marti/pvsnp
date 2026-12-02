#!/usr/bin/env python3
"""Reproduce the charged network and conditional proof-target diagrams.

Run from any working directory with Python 3, Matplotlib, NumPy, and Pillow:
    python3 path/to/render_research_figures.py

These are exact schematic diagrams, not data or empirical proof evidence.
Both outputs are RGBA PNGs with true alpha transparency and a 300-dpi default.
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
PALE = "#F5FAFB"
WARM = "#FFF6EA"


def setup(width: float, height: float, dpi: int):
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
        "savefig.transparent": True,
    })
    fig, ax = plt.subplots(figsize=(width, height), dpi=dpi)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    fig.patch.set_alpha(0)
    ax.patch.set_alpha(0)
    ax.set(xlim=(0, width), ylim=(0, height), aspect="equal")
    ax.axis("off")
    return fig, ax


def box(ax, xy, width, height, *, color=TEAL, fill=PALE, dashed=False, lw=2.0):
    patch = FancyBboxPatch(xy, width, height,
        boxstyle="round,pad=0,rounding_size=0.14", linewidth=lw,
        edgecolor=color, facecolor=fill, linestyle=(0, (5, 3)) if dashed else "-",
        zorder=5)
    ax.add_patch(patch)
    return patch


def text(ax, x, y, label, *, size=21, color=TEXT, weight="normal", ha="center", va="center", **kw):
    return ax.text(x, y, label, fontsize=size, color=color, weight=weight,
                   ha=ha, va=va, zorder=7, linespacing=1.3, **kw)


def arrow(ax, start, end, *, color=NAVY, both=False, dashed=False, lw=2.2):
    patch = FancyArrowPatch(start, end, arrowstyle="<->" if both else "-|>",
        mutation_scale=19, linewidth=lw, color=color, shrinkA=4, shrinkB=4,
        linestyle=(0, (4, 3)) if dashed else "-", zorder=3)
    ax.add_patch(patch)


def bezier(points, n=240):
    points = np.asarray(points, dtype=float)
    t = np.linspace(0, 1, n)[:, None]
    return ((1-t)**3*points[0] + 3*(1-t)**2*t*points[1]
            + 3*(1-t)*t*t*points[2] + t**3*points[3])


def curve(ax, segments, gap=False):
    pts = np.concatenate([bezier(segment) for segment in segments])
    if gap:
        cross = int(np.argmin(abs(pts[:240, 0]-7.25)))
        for part in (pts[:cross-8], pts[cross+8:]):
            ax.plot(part[:,0], part[:,1], color=NAVY, lw=2.2, zorder=2)
    else:
        ax.plot(pts[:,0], pts[:,1], color=NAVY, lw=2.2, zorder=2)
    for start, end in [(pts[14], pts[0]), (pts[-15], pts[-1])]:
        arrow(ax, start, end, lw=2.2)


def kernel(ax, x, y, symbol, title, details):
    box(ax, (x,y), 4.5, 2.0)
    text(ax, x+.34, y+1.50, symbol, size=30, color=TEAL, ha="left")
    text(ax, x+1.28, y+1.50, title, size=22, weight="bold", ha="left")
    ax.plot([x+.30,x+4.20], [y+1.12,y+1.12], color=TEAL, alpha=.25, lw=1, zorder=6)
    text(ax, x+2.25, y+.61, details, size=19)


def save(fig, out: Path, dpi: int, description: str):
    fig.savefig(out, dpi=dpi, transparent=True,
                metadata={"Software":"Matplotlib", "Description":description})
    plt.close(fig)
    with Image.open(out) as im:
        assert im.mode == "RGBA", (out, im.mode)
        assert min(im.size) >= 2400, (out, im.size)
        assert im.getchannel("A").getextrema() == (0,255)
        assert im.getpixel((0,0))[3] == 0
        print(f"{out.name}: {im.width} x {im.height}, RGBA, true alpha transparency")


def network(out: Path, dpi: int):
    fig, ax = setup(14.5, 13.2, dpi)
    text(ax, 7.25, 12.75, "Four communicating kernels and explicit structural kernel G",
         size=25, weight="bold")
    # Every pair is connected: four perimeter edges and two curved diagonals.
    arrow(ax, (5.4,11.1), (9.1,11.1), both=True)
    arrow(ax, (5.4,6.0), (9.1,6.0), both=True)
    arrow(ax, (3.15,7.0), (3.15,10.1), both=True)
    arrow(ax, (11.35,7.0), (11.35,10.1), both=True)
    diag = [
        [(5.4,10.40),(6.3,10.40),(8.4,9.60),(8.95,9.60)],
        [(8.95,9.60),(9.25,9.60),(9.20,7.50),(9.45,7.0)],
    ]
    curve(ax, diag, gap=True)
    curve(ax, [[(14.5-x,y) for x,y in seg] for seg in diag])
    for start,end in [((5.15,10.1),(5.75,9.4)), ((9.35,10.1),(8.75,9.4)),
                      ((5.15,7.0),(5.75,7.6)), ((9.35,7.0),(8.75,7.6))]:
        ax.plot([start[0],end[0]], [start[1],end[1]], color=ORANGE,
                linestyle=(0,(3.5,2.5)), lw=2, zorder=3)
    kernel(ax,.9,10.1,r"$\Delta_k$","Extract", "Source structure\nChronological dependencies")
    kernel(ax,9.1,10.1,r"$\Sigma_k$","Propose", "Candidate contractions\nWitnesses and exits")
    kernel(ax,.9,5.0,r"$\Theta_k$","Compile", "Shared Boolean DAGs\nPaid decoding and replay")
    kernel(ax,9.1,5.0,r"$\Pi_k$","Verify", "Exact semantics and scope\nCoverage and provenance")
    box(ax,(5.62,7.35),3.26,2.15,color=ORANGE,fill=WARM)
    text(ax,7.25,9.07,"CLOCK",size=25,color=ORANGE,weight="bold")
    text(ax,7.25,8.58,r"$H\mapsto H+1$",size=25)
    text(ax,7.25,8.09,r"$T,\ S_{\max},\ \mathrm{CM}$",size=22)
    text(ax,7.25,7.64,r"$B_{\mathrm{comm}},\ g_{\mathrm{circ}}$",size=22)
    # G is an ordinary algorithm, with a checked return path through Pi.
    box(ax,(.9,1.65),3.50,1.75,color=NAVY)
    text(ax,2.65,2.74,"Source + certificates",size=20,weight="bold")
    text(ax,2.65,2.08,"Original encoded N",size=19)
    box(ax,(5.05,1.65),4.40,1.75,color=TEAL)
    text(ax,7.25,2.92,r"Structural kernel $G$",size=24,color=TEAL,weight="bold")
    text(ax,7.25,2.23,"Explicit Boolean contraction\nDiscovery and execution charged",size=18)
    arrow(ax,(4.4,2.53),(5.05,2.53),color=TEAL)
    arrow(ax,(9.45,2.53),(11.35,2.53),color=TEAL)
    arrow(ax,(11.35,2.53),(11.35,5.0),color=TEAL)
    text(ax,11.65,3.75,"Check, then\nreturn to\nthe network",size=18,ha="left",color=TEAL)
    # Every component, including G, is charged. G's dashed accounting path is
    # routed to the central clock without changing the K4 communication graph.
    ax.plot([7.25,7.25],[3.40,5.72],color=ORANGE,ls=(0,(3.5,2.5)),lw=2,zorder=3)
    ax.plot([7.25,7.25],[6.27,7.35],color=ORANGE,ls=(0,(3.5,2.5)),lw=2,zorder=3)
    text(ax,6.92,4.23,"accounting",size=16,color=ORANGE,ha="right")
    arrow(ax,(1.15,.95),(2.05,.95),both=True)
    text(ax,2.23,.95,"Six direct kernel links",size=18,ha="left")
    ax.plot([8.15,9.05],[.95,.95],color=ORANGE,lw=2,ls=(0,(3.5,2.5)))
    text(ax,9.25,.95,"Charged work",size=18,ha="left")
    text(ax,7.25,.35,"Workflow names are not complexity classes; topology does not prove a resource bound.",
         size=17,color=MUTED)
    save(fig,out,dpi,"Complete K4 communication graph, central CLOCK, and explicit ordinary Boolean structural kernel G")


def targets(out: Path, dpi: int):
    fig,ax = setup(14.5,12.4,dpi)
    text(ax,7.25,11.94,"Two conditional routes to a contradiction",size=26,weight="bold")
    box(ax,(1.3,9.85),11.9,1.45,color=NAVY)
    text(ax,7.25,10.82,r"MARKED ASSUMPTION: $\mathsf{P}=\mathsf{NP}$",size=24,weight="bold")
    text(ax,7.25,10.30,r"Fix one SAT decider and one arbitrary finite exponent $p$.",size=21)
    for x in [3.85,10.65]:
        arrow(ax,(x,9.85),(x,9.51),color=TEAL)
    text(ax,3.85,9.20,r"Circuit hardness: $h$",size=23,color=TEAL,weight="bold")
    text(ax,10.65,9.20,r"Hierarchy depth: $k$",size=23,color=TEAL,weight="bold")
    box(ax,(.65,7.05),6.4,1.80,color=TEAL)
    text(ax,3.85,8.42,"KNOWN HARD-FAMILY LOWER BOUND",size=19,color=TEAL,weight="bold")
    text(ax,3.85,7.87,r"$\forall h\ \exists L_h\notin\mathrm{SIZE}(N^h)$",size=23)
    text(ax,3.85,7.37,"Fixed PH depth; evaluator cost may depend on h",size=17)
    box(ax,(7.45,7.05),6.4,1.80,color=ORANGE,fill=WARM,dashed=True)
    text(ax,10.65,8.42,"OPEN RESOURCE COMPILER",size=20,color=ORANGE,weight="bold")
    text(ax,10.65,7.84,"All-input coverage and same-run bounds",size=20)
    text(ax,10.65,7.35,"Original N; all discovery and decoding charged",size=17)
    arrow(ax,(3.85,7.05),(3.85,6.38),color=ORANGE,dashed=True)
    arrow(ax,(10.65,7.05),(10.65,6.38),color=ORANGE,dashed=True)
    box(ax,(.65,4.12),6.4,2.20,color=ORANGE,fill=WARM,dashed=True)
    text(ax,3.85,5.91,"OPEN STRUCTURAL CONTRACTION",size=19,color=ORANGE,weight="bold")
    text(ax,3.85,5.40,r"$b(2h)\leq b(h)+C(p)$",size=24)
    text(ax,3.85,4.89,"One common C(p) at every fixed dyadic h",size=18)
    text(ax,3.85,4.43,r"$b(2^r h_0)\leq b(h_0)+rC(p)$",size=22)
    box(ax,(7.45,4.12),6.4,2.20,color=TEAL)
    text(ax,10.65,5.91,"MATCHED EXCLUSIONS",size=20,color=TEAL,weight="bold")
    text(ax,10.65,5.38,r"$\tau_k+(k-1)\sigma_k<k$",size=24)
    text(ax,10.65,4.87,"CM / rejection-certificate extension",size=20)
    text(ax,10.65,4.42,"Only with its replay and polarity hypotheses",size=17)
    for x in [3.85,10.65]:
        arrow(ax,(x,4.12),(x,3.43),color=ORANGE,dashed=True)
    box(ax,(1.05,1.99),12.4,1.38,color=NAVY)
    text(ax,7.25,2.96,"A valid upper bound below its matched lower bound",size=24,weight="bold")
    text(ax,7.25,2.42,"would contradict the marked assumption.",size=22)
    ax.plot([1.05,2.05],[1.36,1.36],color=TEAL,lw=2.4)
    text(ax,2.25,1.36,"Established ingredient",size=18,ha="left",color=TEAL)
    ax.plot([8.3,9.3],[1.36,1.36],color=ORANGE,lw=2.4,ls=(0,(5,3)))
    text(ax,9.5,1.36,"Unproved bridge",size=18,ha="left",color=ORANGE)
    text(ax,7.25,.70,"No simultaneous compiler caps have been derived from the fixed SAT decider.",size=19,color=MUTED)
    text(ax,7.25,.28,"Actual unrestricted forbidden-region entry: none.  P versus NP remains open.",size=19,weight="bold")
    save(fig,out,dpi,"Fixed SAT exponent with distinct circuit-hardness and hierarchy-resource conditional contradiction lanes")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dpi",type=int,default=300)
    parser.add_argument("--output-dir",type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    if args.dpi<200:
        parser.error("Use at least 200 dpi for publication-quality output.")
    args.output_dir.mkdir(parents=True,exist_ok=True)
    network(args.output_dir/"charged_network.png",args.dpi)
    targets(args.output_dir/"contradiction_targets.png",args.dpi)


if __name__=="__main__":
    main()
