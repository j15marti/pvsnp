# BT002 · Protected factor extraction in frontier DAGs

**Historical identifier** C02-11

**Scope** Scoped representation theorem

**Assistant wording recovered from conversation search** “Asymptotic breakthrough within the restricted representation” (2026-11-27 01:06 UTC)

## Statement and proof

Represent a finite Boolean support by a typed DAG. Its leaves are affine cosets over GF(2), its union children have the same scope, and its Cartesian-product children have disjoint scopes. Restriction to a fixed partial word and existential projection commute with union. They also commute with these products because every coordinate belongs to exactly one factor. If all alternative products contain the same exact factor C, distributivity gives union_i (C × D_i) = C × union_i D_i. Equality of exact immutable factor keys suffices to apply this identity.

For a new factor with explicit rows, iterate over those rows. Restrict the old frontier by the row on the shared coordinates, project away coordinates absent from the new frontier, and append the row's new coordinates as a singleton factor. Take the union. Every admitted frontier word lifts by gluing the two assignments along their complete overlap. Every satisfying prefix survives in the branch for its actual row. To replay a witness, retain the earlier roots and original rows. At each reverse step try the row that agrees with the current frontier and test the old DAG under the required restriction.

For the separating example take k factors {0,1} × NAND on (x_i,y_i,z_i), one factor requiring exactly one x_i to be true, and full unary suffix factors retaining y_i,z_i. After the exactly-one join the target support is NAND^k, of size 3^k. Projection of any contained affine coset onto block i is an affine subset of the three-point NAND relation and has size at most two. Therefore the whole coset has at most 2^k words and a flat exact affine list requires at least (3/2)^k records. The displayed factorization stores k constant-size factors, visits O(k) of them per one-hot row and reuses the common product. The explicit construction and replay use O(k²) primitive work and history arcs, plus ordinary bit and source-table costs. This is an abstract Boolean family under the stated representations. Realizing this particular family inside native planar 3DM remains open.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-cooperative-contraction/2026-11-26_1708_C02_11_factored_frontier/report.md)
- [independent_audit.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-cooperative-contraction/2026-11-26_1708_C02_11_factored_frontier/independent_audit.js)
- [independent_results.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-cooperative-contraction/2026-11-26_1708_C02_11_factored_frontier/independent_results.json)
