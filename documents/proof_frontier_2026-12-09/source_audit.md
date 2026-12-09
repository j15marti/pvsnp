# Source and proof audit

## Snapshot

This iteration uses `j15marti/pvsnp` at base commit `287b863cc64da90295e62eeff8d8336dca47cf91`. Earlier manuscripts remain unchanged. The current review revisits selected relevant research, not every historical file or every related chat in full.

## Primary literature checked

| Source | Version and exact relevant location | Use in the manuscript |
| --- | --- | --- |
| Kabanets and Kolokolova, *Kolmogorov's Approach to P vs. NP: Chain Rules for Time-Bounded Kolmogorov Complexity* | ECCC TR25-089, Revision 1, March 13, 2026; forward proof of Theorem 7.6 | P=NP supplies the forward conditional chain rule. The separate NP-hardness premise belongs to the reverse implication. Conditional inputs and the relaxed decoder clock must still match. |
| McKay, Murray and Williams, *Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes* | STOC 2019, DOI 10.1145/3313276.3316396; author PDF Theorems 1.2 and 1.3, Sections 4 and 5; KT/Kt definitions on PDF p. 4 | Oracle streaming costs, simultaneous polynomial space/update consequences under collapse, and distinction between indexed KT and Levin Kt. The manuscript also gives a self-contained ordinary-machine prefix proof. |
| Cheraghchi, Hirahara, Myrisiotis and Yoshida, *One-Tape Turing Machine and Branching Program Lower Bounds for MCSP* | STACS 2021, DOI 10.4230/LIPIcs.STACS.2021.23; published Theorem 16, p. 23:11; ECCC TR20-103 Revision 1 numbers it Theorem 15 | General threshold 1/2 < mu' < mu < 1; time N^{2(mu'-o(1))}; N^{o(1)} oracle-query-length restriction. |
| Same CHMY paper | Section 2.2; published Lemma 10; Section 1.1.1; Appendix A; published Corollary 18 and Remark 19; local PRG Theorem 21 | Tape model, streaming simulation, explicit threshold mismatch, small-threshold magnification, and square-root-time dependence of the generator. The raw-table convention is distinguished from the supplied-header convention. |
| Chen, Hirahara, Oliveira, Pich, Rajgopal and Santhanam, *Beyond Natural Proofs: Hardness Magnification and Locality* | ITCS 2020, DOI 10.4230/LIPIcs.ITCS.2020.70; ECCC TR19-168 | Locality limits on transferring certain existing lower-bound methods. No universal impossibility claim is inferred. |
| Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables* | JASA 58(301), 1963, DOI 10.1080/01621459.1963.10500830 | Bounded independent-sum tail estimate. The fair-sign exponential-moment derivation is included in the proof. |

Primary URLs are preserved in the BibTeX file. Web search results or unreviewed claimed separations were not imported as proved premises.

## What was recovered from recent work

The indexed FWLD manuscript supplied the event-history representation and its earlier scalar Levin inequality. Testing admission directly removes that inequality's fractional index-saving requirement. The finite-history and Delta-LexSAT manuscripts preserve complete query-writing and reconstruction costs. The coverage and Williams manuscript supplies the earlier exact-hard canonical language and circuit-to-time composition. This iteration defines and reproves the stronger H-star language instead of assigning an unproved approximation property to the old language.

The December 6 prefix-avoidance note distinguishes prefix lengths whose decision problems are trivial, NP-complete, or Sigma-2-complete. It does not prove that a fixed PH search can acquire its explicit large query below the cost of writing it. The December 7 rank-bounded-pruning note remains a semantic-representation result with its own acquisition conditions. Neither is treated as an unrestricted lower bound. The prior audited ledger retains the relevant time-space, cumulative-memory, information-transfer, rank, chain-rule, finite-audit, and ZFC interfaces.

The `j15marti/pnp` finite-audit-starvation note was fetched directly from `research/agents/nonrelativizing/2026-12-06_SYNTHESIS_FINITE_AUDIT_STARVATION.md`, Git blob `2840f25eeaf5059f5568985e76678a6266a0d0f8`. Its finite sound audit may legitimately reject a correct solver's representation. This supports the need to distinguish semantic truth from bounded-format coverage; it does not establish SAT hardness.

## Derivation and scope checks

The direct-admission theorem fixes the ordinary simulation exponent before selecting one finite exclusion exponent b, and takes large output lengths only afterward. Its event-history lemma includes T <= W. All index, parameter, advice, query-writing, preprocessing, interpretation, and output costs are charged. The known unary-cap implementation fails the sufficient acquisition inequality, but this is not claimed as a lower bound on every possible alternative implementation.

The canonical construction uses explicit finite constants for n >= 64. The prefix-extension lemma simultaneously controls exact-hardness failures and approximation failures. The PH construction works on the full N-bit table scale. Coverage statements quantify over each fixed scheme with its own starting length. The polynomial-time zero-prefix certifier is sound unconditionally. The upper coverage theorem assumes P=NP and never maximizes over a different hardcoded machine at each n.

The streaming invariant preserves all read bits semantically while allowing the next circuit's syntax to change. Its ordinary implementations use polynomial live workspace, allowing the claimed single-work-tape simulation while the input head pauses. The supplied length is promised correct; all time bounds and lower-bound targets concern well-formed tables, with no hidden claim about malformed length headers. The time-sensitive hitting property is explicitly unproved and quantified eventually for each fixed finite machine. The branching-program obstruction concerns free transition computation, not the time-sensitive model.

The final canonical-admission proposition explains why exact Boolean circuit hardness cannot be substituted for timed nonadmission. Under collapse, a full hard table has a short program with a fixed polynomial production time in its explicit table length, and becomes admitted once the fixed history exponent is sufficiently generous.

## Validation record

The finite parameter/counting check covers every integer 64 <= n <= 4096, including all ceiling-log discontinuities in that interval. All four exact-integer inequalities passed at 4,033 lengths. This validates constants at those lengths and does not replace the induction and counting proof.

Three mathematical review tasks checked the direct-admission transfer, coverage proofs, and streaming proofs, with cross-review and a separate primary-source comparison. These are AI-assisted checks, not independent peer review or formal certification. No review established any of the remaining separation premises.


## Pinned repository-source digests

| Path at the base commit | SHA-256 |
| --- | --- |
| `latex/proof_directions_2026-12-09/01_scope_and_fwld.tex` | `034ce02bd9b3261160624f6d42cb764bfd3e9926e4091126ec9f4da8e58238f2` |
| `latex/proof_directions_2026-12-09/02_indexed_levin.tex` | `4d1114233364f8307eabde93d53b7f07cbce8016c8967141d34ff0c53db71c0d` |
| `latex/proof_directions_2026-12-09/03_rank_and_clock.tex` | `e58cd756e464da7f20077ec32c5b019207d02c4db2fefa5318f96ba84b555449` |
| `latex/proof_directions_2026-12-09/04_chain_and_streaming.tex` | `f989f7da2b497cfc74ee469e6464302e845de52b0677f7904b069f5c476b7271` |
| `latex/proof_directions_2026-12-09/05_finite_and_zfc.tex` | `1e4af37931d16c6a172aa37b9b7f5719eed10c360d1707fabb7ba634df54dc7f` |
| `latex/proof_directions_2026-12-09/06_ledger_and_agenda.tex` | `227f52b8edc9a5a5c0078d2b56adc9fb48d3e1ce0b08b15b9f5d95109a0b3855` |
| `latex/williams_resource_transfer_2026-12-09.tex` | `c34cba0fcc69447bd1696c871187091a846016146310c040e3db5b2d12d02b05` |
| `latex/semantic_coverage_fwld.tex` | `4521c0b6a780e829f5900168f097a651bd3a8e99d4e2be0830d21409bc727c09` |
| `latex/finite_window_levin_forbidden_regions.tex` | `efc1d347c66f1d52c56fa2668d0d3a31513a2dbfcd8ec091e23847909cbbd681` |
| `documents/delta_lexsat_bidirectional_squeeze_2026-12-09/manuscript.tex` | `aa40eecc210863617fcaac77d8204e122d3ff86d558461197f100381b81e0c69` |
| `research/sequential_handoffs/2026-12-06_CVE_PAF_prefix_avoidance_frontier.md` | `c928ff42613467b83204abd0f9eefc565b04f1d12e041741bf12cb299f09beb4` |
| `research/sequential_handoffs/2026-12-07_CVE_RBP_rank_bounded_pruning.md` | `146e229412c66f36caeaca1f1bc2623a43a3342723a138b5a0c761778fc59ad5` |

## Final artifact checks

- PDF: 18 pages, 506,129 bytes.
- PDF SHA-256: `b2c070ffa8e5cfa0f0d29e9a1a67731df5ca76983b05411a9930d4d46d184a13`.
- Final pdfLaTeX/BibTeX build: no warnings, undefined references/citations, or overfull/underfull boxes.
- All final pages were rendered and reviewed; all three vector diagrams were inspected at higher resolution.
- The source archive contains all required TeX inputs and uses only standard installed TeX packages.
