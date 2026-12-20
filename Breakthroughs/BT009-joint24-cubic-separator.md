# BT009 · Cubic separator for the JOINT-24 boundary

**Historical identifier** T2 exact feature-space interface separation / AB02

**Scope** Exact separator theorem and finite refutation

**Assistant wording recovered from conversation search** “Experimental breakthrough on JOINT-24” (2026-11-28 07:54 UTC)

## Statement and proof

Let A and B be nonempty exact regional supports on the same complete Boolean separator. Lift a boundary word w to v_d(w), its list of all square-free monomial values through degree d over GF(2), including the constant. A coefficient vector c with dot products zero on v_d(A) and one on v_d(B) gives a polynomial separator. Each global model would have to extend both regional constraints on one common word, so opposite values prove infeasibility.

If the linear system is inconsistent, elimination supplies a subset of actual rows whose lifted vectors XOR to zero but whose requested outputs XOR to one. The constant coordinate forces an even total number of rows, so the selected counts from each side are both odd. The XORs on the two sides are affine combinations giving the same lifted point. Conversely, an intersection of the lifted affine hulls obstructs distinct target values. These XOR certificates therefore exactly explain degree-specific refusal.

On the checked JOINT-24 native chart, the complete separator has 15 coordinates and the two exact supports have 3,105 and 127 words. The archived dual certificates use eight and 30 words at degrees one and two. The cubic has 30 terms and was checked on all 3,232 support words. On the negative binary side, the 116 feasible words of weight at most three give a compact degree-three basis: any monomial appearing on a feasible word has a feasible support word because the region is downward closed, and the evaluations on those support words form a triangular subset matrix with diagonal ones. The proof still pays for the left support and source projection. The separate seven-cut consumer experiment reduced terminal DPLL nodes from 23 to 17, with acquisition and replay charged separately.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/affine-bijunctive-sat/2026-11-27_2347_T2_interface/report.md)
- [JOINT-feature.certificate.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/affine-bijunctive-sat/2026-11-27_2347_T2_interface/JOINT-feature.certificate.json)
- [JOINT-interface.certificate.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/affine-bijunctive-sat/2026-11-27_2347_T2_interface/JOINT-interface.certificate.json)
- [regional-consumer.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/affine-bijunctive-sat/2026-11-27_2347_T2_interface/regional-consumer.js)
