# Four Communicating Kernels and a Charged Clock

**Jeremy Martinez. 2 December 2026. Research manuscript prepared with AI assistance.**

**Status:** Research framework with scoped results and conditional implications. Universal constructive progress and the quantitative separation compiler remain open. P versus NP is not resolved.

## Read the paper

- [Compiled research paper](manuscript.pdf)
- [LaTeX source](manuscript.tex)
- [BibTeX references](references.bib)
- [Four-kernel and clock diagram, transparent PNG](figures/four_kernels_clock.png)
- [Reproducible figure generator](figures/render_four_kernels_clock.py)

![Four communicating kernels and their central charged clock](figures/four_kernels_clock.png)

## Scope

The paper explains the common architecture behind the project's constructive and separation approaches. Four modules extract structure, propose contractions, compile shared computations, and verify semantic contracts. Every pair can communicate. A central clock counts handoffs and separately accounts for actual work, peak workspace, cumulative memory, and communication.

The Greek kernel names denote workflow roles, not polynomial-hierarchy complexity classes. The paper distinguishes exact interfaces from isolated satisfiability, certificate checking from acquisition, and a short description from a short execution.

| Component | What the paper establishes |
| --- | --- |
| Four-kernel protocol | Explicit module roles, complete communication topology, authenticated residuals, and a charged execution model. |
| Constructive route | Contextual replacement, an exact guarded ternary-affine terminal, and sufficient aggregate-progress or timed-witness conditions for a polynomial algorithm. Universal acquisition remains open. |
| Fixed-exponent route | One arbitrary hypothetical SAT exponent is retained throughout; qualitative PH collapse does not supply a common exponent or sublinear workspace. |
| Hierarchy squeeze | A complete conditional implication from simultaneous bounds satisfying `tau_k + (k-1) sigma_k < k`, using the matched random-access theorem and local reduction. |
| Doubling target | `tau_(2k) <= tau_k + C_p`, together with one common `sigma_k <= s < 1`, would eventually cross the exclusion at a fixed dyadic level. Both compiler guarantees remain open. |
| Circuit and description tests | Quantifier accounting for Kannan's theorem and a clock-sensitive missing-block reconstruction obstruction. |
| Proof barriers | Relativization, algebrization, natural proofs, and the scope of existing alternation-trading limitations. |

No new solver benchmark measurements are claimed in this overview. The numerical example is explicitly hypothetical.

## Compile

A standard TeX Live or MiKTeX installation with the packages named in the preamble is sufficient. Keep this directory and its `figures` subdirectory together.

```bash
cd documents/four_kernel_framework_2026-12-02
make
```

Equivalent commands:

```bash
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
bibtex manuscript
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
```

Alternatively, Tectonic runs the required TeX and BibTeX passes automatically:

```bash
tectonic manuscript.tex
```

The paper loads the committed PNG directly:

```latex
\includegraphics[width=\linewidth]{figures/four_kernels_clock.png}
```

## Regenerate the figure

The committed PNG can be used without Python. Regeneration requires Python 3, Matplotlib, NumPy, and Pillow. The script uses bundled Matplotlib fonts and writes its output beside the script, independent of the current working directory.

```bash
python3 figures/render_four_kernels_clock.py
```

The PNG uses an RGBA color mode with genuine alpha transparency. Solid double arrows show all six pairwise kernel links; dashed spokes carry accounting updates to the clock. The handoff counter `H` is explicitly separate from the resource ledger `T`, `S_max`, `CM`, and `B`.

## Related project manuscripts

- [Charged recursive compilers](../../charged_recursive_compiler_2026-11-30.tex)
- [Quantitative hierarchy-collapse framework](../alternation_squeeze_2026-11-30/README.md)
- [Overlapping kernels and bounded-description clocks](../overlapping_kernel_clock_2026-12-01/Overlapping_Kernel_CLOCK_Proof.tex)
- [Semantic elimination and affine-image quotients](../semantic_elimination_2026-11-30/README.md)
- [Cumulative-cost pebbling audit](../pebbling_contraction_2026-12-01/README.md)
