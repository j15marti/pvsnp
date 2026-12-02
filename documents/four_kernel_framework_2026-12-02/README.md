# Four Communicating Kernels and a Charged Clock

**Jeremy Martinez. 2 December 2026. Research manuscript prepared with AI assistance.**

**Status:** Research framework with scoped results and conditional implications. Universal constructive progress and the quantitative separation compiler remain open. P versus NP is not resolved.

## Read the paper

- [Compiled research paper](manuscript.pdf)
- [LaTeX source](manuscript.tex)
- [BibTeX references](references.bib)
- [Four-kernel and clock diagram, transparent PNG](figures/four_kernels_clock.png)
- [Reproducible figure generator](figures/render_four_kernels_clock.py)
- [Additional forbidden-region comparison, transparent PNG](figures/additional_forbidden_region.png)
- [Forbidden-region comparison, vector PDF](figures/additional_forbidden_region.pdf)
- [Reproducible forbidden-region generator](figures/render_additional_forbidden_region.py)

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
| Additional cumulative-memory region | Under faithful configuration serialization and capped replay, a complete deterministic solver cannot have `sigma < 1` and `mu + (k-2) sigma < k`, where `CM <= N^(mu+o(1))`. The paper includes the derivation. |
| Rejection-certificate extension | A sound verifier cannot cover every sufficiently large false instance with one certificate and accepting run satisfying `max(lambda, sigma, [mu+(k-2)sigma]/k) < 1`. Certificate length, peak space, and cumulative memory refer to the same run. |
| Doubling target | `tau_(2k) <= tau_k + C_p`, together with one common `sigma_k <= s < 1`, would eventually cross the exclusion at a fixed dyadic level. Both compiler guarantees remain open. |
| Circuit and description tests | Quantifier accounting for Kannan's theorem and a clock-sensitive missing-block reconstruction obstruction. |
| Proof barriers | Relativization, algebrization, natural proofs, and the scope of existing alternation-trading limitations. |

No new solver benchmark measurements are claimed in this overview. The numerical examples are explicitly hypothetical.

## Additional forbidden area included in this revision

Section 8 now includes the cumulative-memory checkpoint argument and its RCA-1 rejection-certificate extension. Let `T <= N^(tau+o(1))`, `S <= N^(sigma+o(1))`, and `CM <= N^(mu+o(1))`. For fixed `k >= 2`, the added deterministic exclusion is

$$
\sigma<1,\qquad \mu+(k-2)\sigma<k.
$$

The certificate version also charges the full rejection certificate, with length exponent `lambda`:

$$
\max\left\{\lambda,\sigma,\frac{\mu+(k-2)\sigma}{k}\right\}<1.
$$

The result uses faithful complete-configuration serialization, polynomial clock and address bounds, a total capped segment-replay procedure, and the matched bit-local QSAT reduction. The certificate must be fixed before the universal interval choice and certify **falsity**. The proof checks exact replay for arbitrary guessed banks; the memory cap guarantees that a short genuine bank exists. These are model-scoped derivations, with the published checkpoint foundation cited separately.

![Time-space exclusion and the additional cumulative-memory band](figures/additional_forbidden_region.png)

The figure fixes `k=10`, `lambda=0.8`, and the separately assumed saving `CM <= N^(tau+sigma-0.5+o(1))`. Under those assumptions, the extra band is

$$
10\leq\tau+9\sigma<10.5,\qquad\sigma<1.
$$

For the hypothetical point `tau=5`, `sigma=0.6`, `mu=5.1`, the time-space score is **1.04** while the cumulative-memory score is **0.99**. This point demonstrates the additional excluded parameter area. The upper boundary is strict, and the unshaded region is not asserted feasible. Deriving complete coverage and the required simultaneous caps from `P=NP` remains open.

The additional derivation incorporates [RCA-1 at its pinned source revision](https://github.com/j15marti/pnp/blob/afb4167204e55ff0ebedb83f9af550503e25d871/research/agents/nonrelativizing/2026-12-02_071015_FLMV_REJECTION_CERTIFICATE_ABSORPTION.md) and the earlier [cumulative-memory checkpoint manuscript](../alternation_squeeze_2026-11-30/manuscript.tex).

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

## Regenerate the figures

The committed PNGs can be used without Python. Regeneration requires Python 3, Matplotlib, NumPy, and Pillow. The scripts use bundled Matplotlib fonts and write their outputs beside the scripts, independent of the current working directory.

```bash
python3 figures/render_four_kernels_clock.py
python3 figures/render_additional_forbidden_region.py
```

Both PNGs use RGBA color mode with true alpha transparency. In the architecture figure, solid double arrows show all six pairwise kernel links; dashed spokes carry accounting updates to the clock. The handoff counter `H` is explicitly separate from the resource ledger `T`, `S_max`, `CM`, and `B`. The forbidden-region script also writes a vector PDF and validates the illustrated exponents with exact rational arithmetic. Run `make figures` to regenerate both figures.

## Related project manuscripts

- [Charged recursive compilers](../../charged_recursive_compiler_2026-11-30.tex)
- [Quantitative hierarchy-collapse framework](../alternation_squeeze_2026-11-30/README.md)
- [Overlapping kernels and bounded-description clocks](../overlapping_kernel_clock_2026-12-01/Overlapping_Kernel_CLOCK_Proof.tex)
- [Semantic elimination and affine-image quotients](../semantic_elimination_2026-11-30/README.md)
- [Cumulative-cost pebbling audit](../pebbling_contraction_2026-12-01/README.md)
