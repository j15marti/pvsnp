# BT010 · Exact nonlinear interface compression by Hall slack

**Historical identifier** UCAC robust Hall shell

**Scope** Scoped exact compression and lifting theorem

**Assistant wording recovered from conversation search** “UCAC research breakthrough: Exact nonlinear interface compression through Hall slack” (2026-11-28 08:49 UTC)

## Statement and proof

The region consists exactly of disjoint positive demand clauses, disjoint bins with complete pairwise exclusions inside each bin, and selectors that each block an injectively assigned bin. Demand clauses partition the interior variables; bin membership gives a second partition. Form a bipartite graph H between the d demands and q bins, joining each demand to bins containing one of its variables. A boundary word extends iff, after deleting the blocked bins, H admits a matching saturating the demands. A satisfying word provides one true variable per demand and distinct bins. Conversely choose an actual variable on every matching edge and set all other interior variables to zero.

Suppose min_(∅≠S⊆demands) (|N_H(S)|-|S|) = q-d ≥ 0. If k ≤ q-d selectors are true, at most k bins are removed, so |N_H(S)|-k ≥ |S| for every nonempty S. Hall's theorem supplies the matching. If k > q-d, the remaining q-k bins cannot fill d demands. Since the selector-bin map is injective, k is the boundary Hamming weight. This proves the exact inequality and a constructive lift.

To certify the slack without enumerating subsets, do one max-flow computation per distinguished demand i. Give source-to-demand arcs unit capacity except i, which has capacity greater than d+q; give demand-to-bin arcs that same large capacity and bin-to-sink arcs unit capacity. Any minimum cut must keep i and all neighbors of its chosen demand set S, and its canonical capacity is d-|S|+|N_H(S)|. Flow q for each i therefore proves the slack condition, with the all-demand set attaining equality. Verify the grammar, arc capacities and conservation. The original certificates admit witness replay. The theorem concerns a supplied and verified region; finding such a region uniformly in arbitrary stalled networks remains open.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/monotone-exact-22/2026-11-28_0044_T1_fractional_boundary/report.md)
- [YES.count-cert.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/monotone-exact-22/2026-11-28_0044_T1_fractional_boundary/YES.count-cert.json)
- [YES.robust-shell.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/monotone-exact-22/2026-11-28_0044_T1_fractional_boundary/YES.robust-shell.json)
- [NO.count-cert.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/monotone-exact-22/2026-11-28_0044_T1_fractional_boundary/NO.count-cert.json)
- [NO.robust-shell.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/monotone-exact-22/2026-11-28_0044_T1_fractional_boundary/NO.robust-shell.json)
- [check-robust-shell.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/monotone-exact-22/2026-11-28_0044_T1_fractional_boundary/check-robust-shell.js)
