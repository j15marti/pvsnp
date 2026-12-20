# BT015 · Sharp guard bound and even-support NAE contraction

**Historical identifier** C08-15

**Scope** Scoped sharp bound and exact regional contraction

**Assistant wording recovered from conversation search** “A constructive breakthrough at the extremal bound” (2026-11-27 about 02:20 UTC)

## Statement and proof

Consider linear positive NAE triples on n Boolean variables in four perfect clause partitions, each variable appearing exactly four times. A consistent explicit even-row affine guard has row space W of rank q. Let f count clauses already forced NAE by the guard. A clause is forced NAE exactly when one of its three pair differences is assigned value 1 by the guard. Indeed the guard's affine image under two independent pair differences is an affine subset of GF(2)². It avoids (0,0) exactly when one nonzero linear form is identically 1; these three forms are the original pair differences.

Declare u and v equivalent if e_u+e_v ∈ W. Within a class of s vertices, relative bits are fixed and the class uses s-1 independent guard directions. Select one forced opposite pair for each forced clause. Linearity means the pairs are distinct, they cross the two relative colors within each class, and their graph has maximum degree four. A class contributes at most min(floor(s²/4),2s) ≤ 16(s-1)/7 pairs. Summing gives 7f ≤ 16q. Equality in a nontrivial class occurs at s=8 with all edges of a K_{4,4}. Those pairs exhaust every occurrence of the eight variables, so assigning the two parts opposite values satisfies every touched clause independently of its remaining variable. The GF(4) indexed four-partition example in the report attains q=7 and f=16.

More generally, on an unguarded current formula take a support meeting each clause in zero or two variables. If the graph of touched variable pairs is bipartite, the same opposite assignments satisfy all touched clauses regardless of the outside assignment. Restrict any full solution to the untouched clauses, or extend any untouched solution with the stored two-coloring. This proves exact deletion. To discover a small support, start at an original variable and, whenever a clause has just one chosen member, branch on which other member to include. Reject any branch meeting a clause in all three variables. At each candidate with no singleton check bipartiteness. This uses O(n 2^L poly(N)) work for size cap L, including failed branches; any feasible connected support of size ≤ L has a branch consistent with it. Original owner IDs and witness bits are retained. With cap eight the archived fourteen connected controls reduced to 24 clauses on at most 19 active variables, including both 786-variable instances. The original reports give exact SAT lifts and NO certificates. Other connected graphs in the report have no nonempty even support.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-26_1818_C08-15_rank_discharge/report.md)
- [audit.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-26_1818_C08-15_rank_discharge/audit.js)
- [redteam.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-26_1818_C08-15_rank_discharge/redteam.js)
- [results.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/four-partition-nae/2026-11-26_1818_C08-15_rank_discharge/results.json)
