# BT004 · Dot8 refutation by character feedback

**Historical identifier** FP35 / C03-12

**Scope** Finite certified refutation and scoped inference rule

**Assistant wording recovered from conversation search** “Computational breakthrough on a post-closure UNSAT instance” (2026-11-27 03:30 UTC)

## Statement and proof

For every cubic vertex, label its three incidences 0, 1, 2. A legal 3-edge-coloring over GF(3) gives a local permutation of the form s_v c + t_v with s_v ∈ {1,2}. Equate the two incidence colors at each edge and use a spanning forest to eliminate the translations t_v. Row reduction expresses pivot signs as linear forms L_i in free signs. Every legal coloring satisfies q_i = L_i² - 1 = 0. The unguarded color-reflection symmetry allows one free sign to be fixed. The report's affine guards are maintained in original Boolean sign coordinates.

Write χ_a(z) = (-1)^(a·z). Then χ_aχ_b = χ_(a XOR b), and every χ_a is nonzero. In each current affine quotient let W be the span of each simplified q_i multiplied by the constant and each selected coordinate character. All elements of W vanish on feasible words. If two character residues are proportional modulo W, then χ_a = cχ_b on every feasible word, giving an exact parity constraint. A zero character residue is impossible for a feasible word. Store and replay the originating linear combinations over GF(3), add only sound guards, and recompute the quotient.

The source-bound Dot8 replay begins with mask equations (1028,1) and (1794,0), where each pair is an original free-coordinate parity mask and its value. After exact reparameterization the next batch includes (16,1) and (16,0), which conflict. The retained provenance gives a replay of both equations in the same guarded coordinates. Baseline and static-lift comparisons remained open on this fixture, and other fixtures stalled under the selected multipliers. Admission and elimination are polynomial for the report's fixed multiplier order; general completeness remains open.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/flow-plateau-research/2026-11-26_1925_C03_12/report.md)
- [audit.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/flow-plateau-research/2026-11-26_1925_C03_12/audit.js)
- [dot8_js_results.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/flow-plateau-research/2026-11-26_1925_C03_12/dot8_js_results.json)
