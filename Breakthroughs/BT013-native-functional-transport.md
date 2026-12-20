# BT013 · Functional transport for native planar exact-one SAT

**Historical identifier** DPT16; related later register entry U2572

**Scope** Scoped deterministic algorithm

**Assistant wording recovered from conversation search** “Stronger breakthrough: the native transport graph is functional” (2026-12-01 16:22 UTC)

## Statement and proof

Suppose two same-side vertices of a connected simple planar cubic bipartite graph share their three neighbors. Their five-vertex K_{2,3} has three boundary edges, all from the three-neighbor side. For a component H of the complement, degree counting shows its boundary size is three times the difference between its two bipartition counts, because all boundary edges reach the same side. Every component meets the boundary, so the complement has one component. Contracting it makes a K_{3,3} minor, a contradiction. Apply the result in both orientations.

Fix a disjoint packing of selected variable triples. A double-overlap replacement covers two clauses of its packing owner and one external clause. Draw an arc from the missing own clause to the external clause. Two competing replacements from one missing clause would give three variable vertices sharing two clause neighbors, the forbidden K_{2,3}. The directed transport graph is therefore functional. Fix legal disjoint rainbow and orphan sets and remove their ineligible owner arcs as specified in DPT16. Let f be a binary arc-flow vector. At clause j require outflow minus inflow equal to fixed rainbow coverage minus the indicator that j belongs to a packing orphan or is an original defect. Also forbid a pair of active replacements for one owner. These conditions are equivalent to exact-one coverage. Select active replacements, fixed rainbow variables, and non-orphan owners with no active replacement; the balance then gives coverage one, and the construction also works in reverse.

Peel indegree-zero vertices to force outgoing flows and test balances at sinks. The remainder is a disjoint union of directed cycles. Try the two initial bits on each cycle and retain its lesser feasible assignment. If both are feasible they differ by a unit circulation, so the lesser is all zero. The result is componentwise least among all binary flows solving the balances. If it violates an exclusion pair, every feasible flow violates that pair. Otherwise it reconstructs a certified branch solution. All cycles, original identifier checks, packing and guard validation, and witness replay are paid. Reachability also bounds the eligible orphan candidates by floor(3o/2) for o required orphans, as proved in the source. The archive gives an exact fixed-branch algorithm; unrestricted rainbow selection remains open.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/semantic-tetrahedral-dynamics/defect-transport-agents/2026-12-01_0819_DPT16_functional_transport.md)
