# BT008 · Degree-four certificates for twisted Fano rings

**Historical identifier** T3-10

**Scope** Scoped family theorem and executable certificate

**Assistant wording recovered from conversation search** “The breakthrough within this construction is to multiply the grouped quadratic indicators by selected monomials of degree at most two before applying Gaussian elimination.” (2026-11-28 06:21 UTC)

## Statement and proof

Use t ≥ 3 blocks, each on seven local positions. Positions 0 and 1 are adjacent ring links, the other five private. Each block imposes NAE on the six triples (0,3,4), (0,5,6), (1,3,5), (1,4,6), (2,3,6), (2,4,5) via complementary ternary clauses. Twist one block by complementing its position 1. A 128-word local check shows that on each untwisted block the two links agree and both equal assignments extend. The twisted block gives disagreement. XOR of the link equalities around the ring therefore gives 0 = 1.

For the degree-four certificate, form each quadratic grouped violation polynomial by adding the two complementary clause indicators in the square-free Boolean ring over GF(2). Multiply the six group polynomials by every square-free monomial of degree at most two and reduce in the 99-dimensional basis of monomials of degree at most four. There are 174 candidate rows per block. The archived exact elimination places x_0 + x_1 in the resulting span for the untwisted block. Boolean substitution x_1 → 1+x_1 transfers the identity to the twisted block with constant 1 and does not increase degree. The checker verifies the local identities on all 128 assignments and the global telescoping sum. The t=12 artifact has 361 product terms. Run the linked verifier with the manifest as its input to replay the three archived family members.

For the two stalls, each variable pair occurs in at most one NAE scope. With two consistent pins, propagation can fill at most that one triple, after which no other triple shares two assigned positions. No width-two RUP clause can begin a derivation. For the raw ANF span, cubic terms cancel only by choosing both complementary clauses on a scope. Each resulting group has three quadratic terms whose variable pairs occur nowhere else. Thus no nonzero unmultiplied affine consequence is available. These statements are specific to those proof procedures and the given encodings.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-27_2215_T3_nonlinear_correction/report.md)
- [ring12.cert.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-27_2215_T3_nonlinear_correction/ring12.cert.json)
- [verify-hostile.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-27_2215_T3_nonlinear_correction/verify-hostile.js)
- [hostile.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-27_2215_T3_nonlinear_correction/hostile.js)
- [hostile-manifest.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/closure-exceptional-syndrome/2026-11-27_2215_T3_nonlinear_correction/hostile-manifest.json)
