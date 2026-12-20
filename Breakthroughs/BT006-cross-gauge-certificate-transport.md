# BT006 · Cross-gauge certificate transport

**Historical identifier** T4-02

**Scope** Exact transport rule and finite benchmark

**Assistant wording recovered from conversation search** “Cooperative breakthrough: exchanging certificates across different gauges” (2026-11-27 18:51 UTC)

## Statement and proof

Let F be an original Boolean relation invariant under simultaneous global complement, let g label an original gauge carrier, and suppose F ∧ (g=0) entails a clause C. For any model of F with g=1, complementing all bits gives a model with g=0, so C evaluated on the complemented word is true. This is exactly the clause C̄ on the original word, with every literal's polarity reversed. Hence F entails (g ∨ C) and (¬g ∨ C̄). These are valid unconditional consequences of F. Exact existential projection retains any such clause whose carrier and gauge coordinates survive, using the checked source-index and sign maps.

For EB-JOINT-24 and EB-RANDOM-3CNF-40 the archived producer proofs and their projection steps were replayed before import. The hybrid imported five and 25 live nonempty producer clauses, obtaining ten and 50 unconditional clauses. It then proved the corresponding consumer charts UNSAT with 3 and 31 branch jobs, compared with 43 and 119 on the source-only arms. The original report gives the source identities, source and parent maps, entailment checks, and proof-work counters. Producer proof acquisition and replay remain charged. The lower branch counts establish an effect on terminal search for these instances; the archived measurements do not establish a reduction in total work.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/cooperative-proof-synthesis/2026-11-27_1044_T4_bounded_bucket_credit/report.md)
- [JOINT-24.hybrid-certificate.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/cooperative-proof-synthesis/2026-11-27_1044_T4_bounded_bucket_credit/JOINT-24.hybrid-certificate.json)
- [RANDOM-3CNF-40.hybrid-certificate.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/cooperative-proof-synthesis/2026-11-27_1044_T4_bounded_bucket_credit/RANDOM-3CNF-40.hybrid-certificate.json)
- [certificate-check.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-2026-11-26/cooperative-proof-synthesis/2026-11-27_1044_T4_bounded_bucket_credit/certificate-check.js)
