# BT011 · Reverse-trigger screening on RANDOM-40

**Historical identifier** T2 reverse cover

**Scope** Exact screening rule and finite checked refutation

**Assistant wording recovered from conversation search** “Experimental breakthrough on RANDOM-40” (2026-11-27 to 28 UTC)

## Statement and proof

For a fixed explicit CNF and base guard, let U(a) be a consistent saturated unit-propagation closure after assuming a. Consider a pair of distinct, noncomplementary free literals a,b. If U(a) ∪ U(b) is consistent, falsifies no clause and leaves no unsatisfied clause with one unassigned literal, it is a consistent UP-closed extension of the pair. By induction each forced literal in actual pair propagation must lie in that union. Thus every genuine pair-UP contradiction is screened in by an inconsistent union, a falsified clause or a newly activated unit.

Index singleton closures by the assumptions assigning each literal false. For each a, combine the relevant bitsets to find inconsistent unions and clause triggers touched by literals falsified by U(a). An untouched row cannot newly become unit or false without having already done so in U(b). The union of candidate masks has no false negatives, and each proposed pair is still verified by actual propagation. Rebuild or validate the index after changing the clause set. A contradictory pair supplies the RUP clause ¬a ∨ ¬b. The same reasoning handles singleton units, and a replay of the ordered trace ending at the empty clause proves UNSAT.

In the pinned EB-RANDOM-3CNF-40 follow-up, exhaustive pair screening used 1,646 pair calls and the indexed version used 340 (79.3% fewer), with the same 47-clause trace. The linked certificate includes original source, projection and gauge information. A scalar independent replay checked the ordered clauses. The measured reduction concerns pair calls, not full bit-time. The report's Fano control shows that even complete unary/binary saturation can stall.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-27_1818_T2_reverse_cover/report.md)
- [RANDOM-3CNF-40.certificate.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-27_1818_T2_reverse_cover/RANDOM-3CNF-40.certificate.json)
- [replay.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-27_1818_T2_reverse_cover/replay.js)
- [trigger-results.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-27_1818_T2_reverse_cover/trigger-results.json)
- [sparse-results.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-27_1818_T2_reverse_cover/sparse-results.json)
