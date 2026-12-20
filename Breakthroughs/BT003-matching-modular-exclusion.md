# BT003 · Matching-conditioned modular exclusion

**Historical identifier** L05-12

**Scope** Scoped refutation theorem and growing family

**Assistant wording recovered from conversation search** “Hybrid breakthrough: matching-conditioned modular exclusion” (2026-11-27 02:42 UTC)

## Statement and proof

For an exact 3D cover with owner vertex prices modulo h, sum the three prices on selected tuples. Every owner is covered once, so the total tuple weight W has a fixed residue. The same cover projects to a labeled bipartite perfect matching on any two owner classes. A verified minimum and maximum projected matching weight bound W. If the resulting integer interval contains no value of the required residue, no cover exists.

For the archived family, h = k² with k a power of two at least four. The owner classes P, Q, R are copies of Z_h. Base tuples (i,i+d,2i+d) have price r-p-q = 0. The exceptional tuples listed in the report have residue 1. Summing all owner prices gives W ≡ -h(h-1)/2 ≡ h/2 (mod h). In the P–Q projection the exceptional edges form h/8 disjoint pairs of stars. Their two centers per pair are a vertex cover of size h/4, so any projected matching contains at most h/4 exceptional edges. Thus 0 ≤ W ≤ h/4, a contradiction. Checking the bound uses the original tuple indices and an explicit vertex cover.

The report separately proves that signed-integer feasibility survives and gives a strict positive rational solution. Its native strict symmetric C adapter is an unpinned constant-arity construction on distinct variable names: each Boolean wire is restricted to two values using the anchor frame, and owner exactly-one conditions use the checked Boolean gates and private helpers. The report gives the full source-to-native and native-to-source correspondence. The certificate applies to the indexed family after that verified adapter; it supplies no general method to discover suitable modular prices.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/strict-t5-csp/2026-11-26_1840_L05_12/report.md)
- [audit.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/strict-t5-csp/2026-11-26_1840_L05_12/audit.js)
- [results.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/strict-t5-csp/2026-11-26_1840_L05_12/results.json)
