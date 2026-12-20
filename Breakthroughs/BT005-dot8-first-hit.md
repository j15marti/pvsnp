# BT005 · Dot8 disjoint first-hit matching refutation

**Historical identifier** C04-15

**Scope** Finite certified refutation and scoped method

**Assistant wording recovered from conversation search** “Experimental breakthrough on the 26-vertex Dot8 residual” (2026-11-27 05:25 UTC)

## Statement and proof

A cubic graph is properly 3-edge-colorable exactly when a perfect matching M has an all-even complementary 2-factor. Any color class gives a matching and the other colors alternate around each cycle. Conversely alternate two colors around each even complementary cycle and assign the third color to M.

A guard (P,F) prescribes matching edges P and forbids edges F. If P is a matching disjoint from F, guard feasibility is ordinary matching after dropping F and deleting vertices incident to P. For an actual odd cycle C = (e_1,…,e_k), every guarded matching avoiding C has C as an odd component of its complement. The matchings hitting C split disjointly according to the first e_i in M. Child i requires e_i and forbids e_1,…,e_(i-1), preserving P and F. Thus if the child guards are all infeasible or recursively refuted, the parent cannot contain a matching with even complement.

In the archived proof, each internal node supplies an original odd cycle and every child is present. Each leaf is independently checked for matching infeasibility. From the empty guard this proves the claim for the exact 39-edge indexed Dot8 fixture. The original run reported 463 matching calls and 434 checked proof nodes. The repository replay embeds the full graph and independently verifies leaf feasibility by exhaustive residual matching. Counts from certificate discovery may depend on the perfect-matching implementation. The independent census of 59 perfect matchings is a finite cross-check. FP35 is a separate refutation of this same graph. For fixed depth d the guard search has a polynomial cap O(n^(d+1)) on matching calls; coverage at a common fixed depth for arbitrary cubic graphs remains open.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/cubic-edge-coloring/2026-11-26_C04-15_disjoint_odd_cycle/report.md)
- [replay.py](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/cubic-edge-coloring/2026-11-26_C04-15_disjoint_odd_cycle/replay.py)
