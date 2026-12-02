# Four Communicating Kernels and a Charged Clock

**Jeremy Martinez. Revised 2 December 2026. Research manuscript prepared with AI assistance.**

**Status:** A research framework with proved scoped lemmas and conditional implications. Universal constructive progress and the nonrelativizing quantitative compiler remain open. **P versus NP is not resolved. No actual unrestricted forbidden-region entry is established.**

## Read the updated paper

- [Compiled research paper](manuscript.pdf)
- [Complete LaTeX source](manuscript.tex) and [BibTeX references](references.bib)
- [Primary-source and internal-lemma review record](SOURCE_AUDIT.md)
- [Reproducible finite audit](audit_framework.py) and [recorded results](audit_results.json)

The revision makes the Boolean structural component G explicit, adds the scoped cumulative-memory/rejection region, and distinguishes PH-depth doubling from circuit-hardness doubling. Complete strategy compression is separated from deciding a game's truth, with discovery, dependencies, decoding, and retained state charged.

## Architecture and accounting

![Four communicating kernels, explicit Boolean structural component G, and a charged CLOCK](figures/charged_network.png)

The four workflow kernels are **Delta** (extract structure), **Sigma** (propose progress), **Theta** (compile and share), and **Pi** (verify semantics). Every pair can communicate. Their Greek names are not complexity-class assignments. The component G acts on explicit ordinary Boolean descriptions and must provide a verified structural gain.

CLOCK records handoffs separately from total time, peak workspace, cumulative memory, communication, and ordinary Boolean gate count. The original encoded input length N is retained through every transformation. The ledger includes discovery, failed routes, query construction and evaluation, addressing, source transport, shared-DAG construction, decoding, reconstruction, and bit costs. Resource coordinates must hold simultaneously for the same implementation or, in the rejection theorem, the same successful certificate and run.

## The additional forbidden region

![Published-derived time-space region and scoped additional cumulative-memory region](figures/forbidden_regions.png)

For a compatible all-input deterministic QSAT solver with k quantifier blocks, the published alternating simulation and local reduction exclude

$$
\tau+(k-1)\sigma<k.
$$

The revised paper reconstructs a separate, scoped rejection-certificate exclusion:

$$
\max\left\{\lambda,\sigma,\frac{\mu+(k-2)\sigma}{k}\right\}<1.
$$

Here lambda bounds certificate length, sigma bounds peak serialized live state, and mu bounds cumulative memory. The verifier must be sound for every certificate and cover every sufficiently large false instance. The certificate and checkpoint bank are chosen before the universal replay interval. Canonical complete state serialization, polynomial addresses/clocks, capped exact replay, and the near-linear bit-local source reduction are explicit hypotheses.

This is an internally reconstructed lemma using a published simulation, **not a published FLMV cumulative-memory theorem**. An empty certificate gives the deterministic CM corollary. Tape-space and live-state memory are not interchangeable without a charged simulation.

The graph uses the hypothetical slice k=10, lambda=0.8, and mu <= tau+0.1. At (tau,sigma,mu,lambda)=(5,0.6,5.1,0.8):

| Test | Exact value | Interpretation |
| --- | --- | --- |
| Time-space score | 26/25 = 1.04 | Outside that strict excluded region |
| Scoped CM/rejection score | 99/100 = 0.99 | Inside the additional region if every contract holds |

The generic estimate CM <= T S gives only mu <= tau+sigma, which reproduces the original weighted inequality and adds no region. The orange area requires an independently established tighter CM cap. No solver achieving the illustrated caps is supplied. Unshaded points are not asserted to be attainable.

### Supplementary fixed-saving slice (PR #1)

The [alternate transparent PNG](figures/additional_forbidden_region.png), [vector PDF](figures/additional_forbidden_region.pdf), and [reproducible Python generator](figures/render_additional_forbidden_region.py) illustrate the same scoped exclusion under a different assumed cap, `mu <= tau+sigma-0.5`, with `k=10`, `lambda=0.8`, and `sigma<1`. On this slice the additional band is `10 <= tau+9 sigma < 10.5`. Both illustrations share the same hypothetical point; neither establishes achievable resource caps. To regenerate this supplementary figure, run `python3 figures/render_additional_forbidden_region.py`.

## Separate proof targets

![Circuit-hardness and PH-depth doubling targets with distinct open hypotheses](figures/contradiction_targets.png)

| Route or ingredient | Established implication | First missing guarantee |
| --- | --- | --- |
| Exact interfaces and guarded affine terminal | Correct replacement and a scoped exact algorithm | Universal affordable acquisition of a suitable interface |
| Bounded-horizon geometric progress | Integer potential at most 2^(N^d), charged batch cost N^a, and factor 1-N^(-c) give O(N^(a+c+d)) total batch work | A successful contraction or terminal on every required residual, including failed work |
| PH-depth doubling | tau_(2k) <= tau_k+C_p and a common sigma_k <= s < 1 eventually cross the time-space exclusion at one fixed level | Both fully charged compiler bounds |
| Common rejection-resource caps | Common lambda(p)<1, sigma(p)<1, and finite mu(p) independent of depth eventually enter the scoped region | Sound complete false-instance coverage and those simultaneous bounds |
| Circuit-hardness doubling | The published hard family gives b(h)>=h; b(2h)<=b(h)+C_p at every dyadic hardness contradicts exponential growth versus linear accumulation | A source-dependent contraction with one common additive cost |
| Shared strategy DAGs | Supplied decoders admit an exact symbolic compatibility test; forced-label games and initialized checkpoint guards give scoped representation obstructions | Cheap decoder acquisition and a complete resource-bounded strategy compiler |

The circuit parameter h is independent of PH depth k. The argument uses b(h)>=h, not an unproved identity b(h)=h. In each marked contradiction argument, one actual hypothetical SAT implementation and its arbitrary finite exponent p are fixed first. A sufficiently large but fixed level or hardness index is chosen afterward, before input length tends to infinity.

The indispensable open step is a nonrelativizing quantitative guarantee derived from the ordinary Boolean SAT program. Connectivity, qualitative PH collapse, supplied certificate checking, and checkpoint existence do not provide it. The manuscript audits relativization, algebrization, natural proofs, and the scope of alternation-trading limitations without assuming ETH, SETH, cryptographic hardness, or FP=#P.

## Compile and reproduce

A complete TeX Live or MiKTeX installation can build the paper with the committed PNGs. Keep this directory and its figures subdirectory together.

```bash
cd documents/four_kernel_framework_2026-12-02
make
```

Tectonic is an alternative that runs the TeX and BibTeX passes automatically:

```bash
tectonic manuscript.tex
```

The exact standard-library audit and figure regeneration are separate targets:

```bash
make audit
make figures
make
```

The finite audit requires Python 3.10 or later. It reports 3,122 exact resource checks, 73,809 checkpoint-profile/window combinations, 1,500 integer-budget checks, and 1,458 endpoint-replay comparisons across 4,374 candidate banks, with zero discrepancies. These are finite controls, not SAT/QSAT performance measurements or substitutes for the missing universal theorem.

Figure regeneration requires Python 3, Matplotlib, NumPy, and Pillow. The scripts resolve outputs relative to their own paths. All three new PNGs use RGBA with true alpha transparency. The TeX document includes them directly with relative \includegraphics paths.

| PNG included in TeX | Generator |
| --- | --- |
| [charged_network.png](figures/charged_network.png) | [render_research_figures.py](figures/render_research_figures.py) |
| [forbidden_regions.png](figures/forbidden_regions.png) | [render_forbidden_regions.py](figures/render_forbidden_regions.py) |
| [contradiction_targets.png](figures/contradiction_targets.png) | [render_research_figures.py](figures/render_research_figures.py) |

The earlier [four-kernel PNG](figures/four_kernels_clock.png) and its [generator](figures/render_four_kernels_clock.py) are retained as historical material.

## Related project manuscripts

- [Charged recursive compilers](../../charged_recursive_compiler_2026-11-30.tex)
- [Quantitative hierarchy-collapse framework](../alternation_squeeze_2026-11-30/README.md)
- [Overlapping kernels and bounded-description clocks](../overlapping_kernel_clock_2026-12-01/Overlapping_Kernel_CLOCK_Proof.tex)
- [Semantic elimination and affine-image quotients](../semantic_elimination_2026-11-30/README.md)
- [Cumulative-cost pebbling audit](../pebbling_contraction_2026-12-01/README.md)
