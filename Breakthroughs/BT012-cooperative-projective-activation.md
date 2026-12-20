# BT012 · Cooperative GF(3) projective-line activation

**Historical identifier** T3-24

**Scope** Exact inference rule and finite activation result

**Assistant wording recovered from conversation search** “Cooperative activation breakthrough” (2026-11-29 09:38 to 10:42 UTC)

## Statement and proof

After signed equality normalization, let Hx=0 over GF(3) represent the four-port balances with spins x_i ∈ {1,2}. A signed sum of four ±1 spins takes values -4,-2,0,2,4, so zero modulo 3 is equivalent to zero over the integers. Write x=Gz using a kernel basis. Each row of G gives an original spin as a linear form required to be nonzero.

Take nonproportional forms f and g. If a required nonzero spin form is proportional to f+g, then f(z) and g(z) must be equal: the only alternative for two nonzero values in GF(3) is opposition. If a required form is proportional to f-g, then the two values must be opposite. Both conditions together are impossible. The rule produces a signed equality in original coordinates, and each admitted row is checked by the row-space identities locating the four projective forms. A new independent row shrinks the kernel and allows a fresh exact scan.

In the reported activation run, p10=p233 and p16=p233 were each authenticated by refuting both unequal Boolean assignments on the same source. Their guard discharges turn them into scoped root consequences. The recorded rank changed 368 → 370 after direct seeds and 370 → 378 after activation, with 24 checked pair equations. Independence here is relative to the explicit initial row space plus seeds. The benchmark was already UNSAT via another checked method and the activated lane still returned UNKNOWN; the achieved result is certified inference and rank gain. The proof and checked IDs are in cooperative.json.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-29_0125_T3_projective_line/report.md)
- [cooperative.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-29_0125_T3_projective_line/cooperative.json)
- [guarded-line.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-29_0125_T3_projective_line/guarded-line.js)
- [line.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-29_0125_T3_projective_line/line.js)
