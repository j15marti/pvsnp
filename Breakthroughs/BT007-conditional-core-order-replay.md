# BT007 · Fast replay of a guarded 26-owner core

**Historical identifier** T3 ordered core replay

**Scope** Finite guarded refutation and replay rule

**Assistant wording recovered from conversation search** “Conditional-core verification breakthrough” (2026-11-28 00:22 UTC)

## Statement and proof

After normalizing the signed equality carriers, keep all original signed transport and equality constraints and the designated original B owners. For each retained guarded core, replay the acquired full-network elimination order on these exact remaining factors, skipping absent pivots. At a pivot, collect every live factor mentioning that variable. For each tuple on the remaining bucket coordinates, retain it iff some pivot value satisfies every factor in the bucket. This is exact existential projection. It follows by distributing the existential quantifier past factors independent of that pivot, and remains valid after deleting other factors. Check the complete scopes and rows on each bucket of the reduced system. A proof from the stronger full network is never treated as evidence about the weakened core.

After this exact projection, replay unit propagation under the original specified guard. Each derived unit is forced by a verified surviving clause and the already established assignments. The contradiction proves that the reduced guarded system has no extension. Adding the omitted owner constraints preserves infeasibility, so the original network also excludes the guard. The original artifact supplies owner IDs, signed carrier provenance, guard information, and the proof trace. The two RANDOM cores retained 26 and 18 owners, with 62 and 46 terminal literal visits. The 62 count excludes source normalization, order acquisition, bucket replay and reason extraction. This is a guarded certificate and conditional reuse of a supplied order, with no generic bound on finding such an order.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-finite-groups/2026-11-27_1616_T3_residue_covariance/report.md)
- [cores-minrep.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-finite-groups/2026-11-27_1616_T3_residue_covariance/cores-minrep.json)
- [core-minrep-audit.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-finite-groups/2026-11-27_1616_T3_residue_covariance/core-minrep-audit.js)
- [identities.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-finite-groups/2026-11-27_1616_T3_residue_covariance/identities.json)
