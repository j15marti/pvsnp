# P versus NP: Exact Interfaces and Charged Computation

**Research status: P versus NP remains open.** This repository contains proved intermediate results, conditional separation criteria, and documented obstructions. It does not contain an independently verified proof of P ≠ NP or P = NP.

Last curated: December 10, 2026 (Pacific Time).

## Active proof frontier

The following manuscripts are the recommended starting points. They are prioritized by relevance to the current research program, precision of the remaining hypotheses, and strength of the established intermediate results, not by a claim that a separation has been achieved.

| Priority | Manuscript | Main contribution | Status |
|---|---|---|---|
| 1 | [Semantic Acceptance, Shared Indexing, and Density Diagonalization](latex/semantic_acceptance_frontier_2026-12-10.tex) | Positive-density and finite-coalition diagonal obstruction; one-slowdown nondeterministic hierarchy; asymmetric shared-index verification; relational acceptance contraction (SACL). | New consolidated LaTeX; conditional separation, source structure checked. |
| 2 | [Indexed History Diagonalization (IHD)](latex/indexed_history_diagonalization_2026-12-10.tex) | Source-bound exact history admission; fixed-prefix obstruction; output-preserving IDC-1 circuit characterization; spectral and parity controls. | Conditional; companion 10-page PDF compiled. |
| 3 | [Time-Indexed Computation and Uniform Exponent Scalability](latex/time_indexing_scalability_2026-12-10.tex) · [BibTeX](latex/time_indexing_scalability_2026-12-10.bib) | Charged history indexing; checkpoint/replay optimization; systematic prefix-parity bound; time hierarchy and USTI. | Proved scoped results and conditional separation. |
| 4 | [Strengthened Proof Chains and Low-Threshold MCSP](documents/proof_frontier_2026-12-09/proof_frontier_2026-12-09.pdf) · [LaTeX](latex/proof_frontier_2026-12-09.tex) | Independent streaming magnification target; canonical hard table; compact-PH coverage deficit; direct admission. | Compiled; open time-sensitive lower bound. |
| 5 | [Williams Methods and Sharpened Resource Transfers](documents/williams_resource_transfer_2026-12-09/williams_resource_transfer_2026-12-09.pdf) · [LaTeX](latex/williams_resource_transfer_2026-12-09.tex) | Model-matched circuit-to-time transfer, conditional hard tables, acquisition and compiler bounds. | Compiled; transfer remains open. |
| 6 | [Levin-Bounded Matching, Algebraic Witnesses, and Streaming Magnification](latex/levin_matching_reflection.tex) | Search-MCSP transfer, one-output nonhit certificates, Barrington sharing, bounded reflection and Levin acquisition. | Conditional separation routes. |

## Strongest current theorem chain

Let N be the encoded input length, d the source computation's fixed time exponent, and gamma a uniform exponent for eliminating nondeterminism under the relevant collapse assumption. Let b denote the index-description exponent, q the lookup and local-verification exponent, and a = max(1,b,q). All model conversions, source authentication, construction (unless explicitly guessed), and space/communication are charged.

- **Unconditional indexing controls.** Sparse local-update histories admit a nearly linear-in-horizon event index. Forward replay with K stored checkpoints satisfies (K+1)(Q+1) ≥ H+1. Systematic prefix-parity indexing satisfies (B+1)(q+1) ≥ N/4 in its bit-probe model; parity also refutes the proposed universal enhanced two-block speedup with efficiency greater than one.
- **Deterministic conditional barrier.** Under P=NP, a sound two-block index admission decider runs in time N^(gamma² a+o(1)). When gamma² a < d−1, a clocked diagonal source has a fixed positive-density prefix cylinder of accepting inputs missed by that admission system at all sufficiently large lengths. A fixed finite coalition can be diagonalized against jointly.
- **Nondeterministic conditional barrier.** Under NP=coNP, retaining the outer existential guess costs only one slowdown. A complete index for an appropriate hierarchy-hard source must obey gamma a ≥ d. This is a different source class from the deterministic density theorem.
- **Shared boundary verification.** With exact gluing, shared index exponent b, extraction exponent p, and local formula-length exponent ell, the conditional nondeterministic simulation exponent is gamma max(1,b,p,gamma ell). The raw chain-separator model has a finite golden-ratio threshold; a compressed interface must improve it without uncharged extraction or source access.
- **Hard-table obstruction.** Under P=NP there is a language in E with ordinary circuit complexity Omega(2^m/m) at all sufficiently large lengths. Exact history or boundary reconstruction of arbitrary outputs can therefore inherit a strong circuit-size lower bound. Semantic acceptance certificates need not recover irrelevant output fields.

### Principal open condition: SACL

The proposed **Semantic Acceptance Contraction and Coverage** condition asks for sound, source-bound two-block admission certificates on the fixed-prefix diagonal family, with retained exponent

```
a_J <= kappa * d * product_{j=1}^J (1 - epsilon_j) + K_J
sum_j epsilon_j = infinity
```

where the additive exponent K_J is independent of d for each fixed J, all resource costs are included, and missed accepting-input density tends to zero along an infinite sequence of lengths.

Under P=NP, first choose a finite J with gamma² kappa product(1−epsilon_j) < 1/2, then choose a sufficiently large fixed d. This yields a fast sound admission decider that contradicts the positive-density diagonal obstruction. The implication **SACL ⇒ P ≠ NP** is conditional; the existence of the contracted certificates and retained coverage is unproved. Pure value indexing, ordinary replay, and invoking the verifier's own soundness without an independent proof do not establish SACL.

## Integrated agent findings (December 10, 2026)

[Polarity-aligned cylinder diagonalization (PACD-1)](research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md) · verified source blob `9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1`.

**New conditional frontier:** choose a clocked co-nondeterministic source (C_d) that accepts iff its encoded ordinary nondeterministic machine has no accepting branch. Any sound nondeterministic admission of exponent (u<d-1) unconditionally misses a fixed positive-density cylinder. Under NP=coNP, a sound two-block semantic refutation verifier of charged exponent (a) costs only one slowdown; (gamma a<d-1) now gives the density obstruction. **CO-SACL ⇒ NP ≠ coNP ⇒ P ≠ NP** if retained global contraction and vanishing missed coverage for this *co-source* are proved. Certifying one rejecting branch is unsound; the analogous one-block finite-proof contraction for the co-source is already ruled out unconditionally. The complementary diagonal itself relativizes; CO-SACL is open.

The integration also reviews [CRF-1](research/time_indexing_agents/01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md) (compact cylinder proofs, single-slowdown deterministic-source frontier), [DSA-1](research/time_indexing_agents/02_epsilon_contraction/2026-12-10_discounted_separator_amplification.md) (discounted separator capacity), [SAC-1](research/time_indexing_agents/04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md) (sequential advice cutoff and circuit equivalence), and [PSE-1](research/time_indexing_agents/05_magnification_witnesses/2026-12-10_periodic_splice_entropy_cm.md) (low-threshold streaming CM lower bound). All remain scoped to their specified models.


### Effective-portfolio diagonalization (EPD-1), December 10, 2026

[Consolidated synthesis and proofs](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md) · verified blob `60d31c65a37cb88a70cd5d9f933ac5e0cf9e532a`.

**New scoped theorem:** a recursively enumerable, externally sound portfolio of ordinary admission machines (even partial recognizers) has a common eventual accepting diagonal prefix on which every fixed member fails to accept within `N^(d-1)/polylog(N)` for all sufficiently large lengths, with member-dependent thresholds. No common strict exponent gap is required. For deterministic D_d under P=NP this excludes each fixed two-block compact-source scheme with `c² a_R < d-1`; for the co-nondeterministic C_d under NP=coNP it excludes each with `gamma a_R < d-1` using one slowdown. The cylinder version gives positive-density failure, not just one compact string. A heterogeneous, effectively enumerable sound portfolio may select a different subcritical scheme on each accepting prefix; proving this coverage would suffice for separation, but it is open. Arbitrary noneffective per-prefix selection is vacuous and is not a substitute.

The synthesis audits FCIC-SU/RIDC-2, IHD-9.1, DLU-1, and EDA-1: fixed-clock universal output indexing (including robust code evaluation) retains E-wide infinitely-often circuit-easiness content, joint binary-length semantic prediction can also inherit it, and the explicit low-degree subcube scheme has an unconditional coverage counterexample. Prioritize exact, source-bound **partial semantic acceptance/refutation** and prove coverage independently; no claim of a nonrelativizing closure or P versus NP resolution.

### Paired-monomial refutation indices (PMR-1), December 10, 2026

[Integrated proof and resource audit](research/time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md) · verified source blob `15e7a5eec90215245c27ead2222b0a80256c7e9a`.

**New unconditional scoped constructions:** the actual PACD co-source has an on-demand constant-width Cook–Levin tableau accessor in near-linear original-input time, without materializing its quadratic-site tableau. A Boolean-quotient Nullstellensatz identity can be checked via one shared index of monomial-multiplier records and a fixed-point-free equal-monomial pairing, leaving exactly one constant occurrence unpaired. The verifier is exact, two-block, and does not need general PIT. For fixed degree and polynomially many virtual records, its charged exponent is `a=max(1,b,q)` on the ordinary local tableau. Under NP=coNP, `gamma*a<d-1` forces a missed PACD cylinder; vanishing missed coverage with `a=o(d)` would suffice for separation but is unproved.

A constructive accessible Tseitin example has all vertex-row groups indispensable to every deletion-only UNSAT core yet a polylogarithmic pairing index on locally accessible graph families with a single odd charge. Exhaustive finite control: 771 connected simple graphs, 35,435 monomial occurrences, 55,894 assignments, 3,806 deleted-row witnesses, no discrepancies. This bypasses the SRC deletion-only obstacle on a structured family, not on the actual general diagonal computation. The note also audits CRF-2, SSC/SRC, HRI-1, RTA-1, and PLE-1. No general small-degree or succinct pairing coverage, nonrelativizing closure, or separation is claimed.

### Randomness-efficient semantic admission (RMA-1), December 10, 2026

[Consolidated proof and resource audit](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md) · verified report blob `6769cf41078b5f73faf48ce92db205676c8d7d6b`.

**New conditional frontier:** for a fixed statistically gap-sound semantic verifier with proof length B, native verification time Q, and r random bits, expander-walk amplification and Lautemann covering give exact two-block admission on the gap promise, with proof length B+O(r+1), universal seed length O(r+1), and charged sequential matrix time soft-O(M+B+(r+1)(Q+r+1)). M is the compact source description length or actual explicit input length. In the bounded-word RAM variant, a sorted rejecting-trace bundle inside the universal challenge preserves the same time exponent without claiming deterministic quasilinear RAM simulation. With B=N^b, Q=N^q, r+1=N^tau, let a=max(b,q+tau,2tau). The compact-source co-diagonal under NP=coNP excludes coverage by any fixed gap-sound scheme with gamma*a<d-1; D_d under P=NP uses c²*a<d-1. The fixed-clock RMA-FCIC premise would suffice using subpolynomial proof, time and randomness, without reconstructing the history. A correctly aligned gap on all but a vanishing fraction of explicit inputs also suffices for the two-sided density diagonal. Perfect completeness preserves max(b,q,tau) with no amplification.

**Status:** the charged compilation and gap-preservation argument are established for the stated model; the existence of short, fast, statistically sound certificates covering the diagonal sources is unproved. Raw history spot checks can miss a single altered final transition, and sampling rejecting branches cannot rule out a single accepting branch. These invalidate free gap amplification. The synthesis cross-reviews VAD-1, RIDC-3, SSC/SRC, CRF-2, HRI-1, TDQ-1, RTA-1 and the earlier FCIC-SU/DLU/EDA results. Classical covering/diagonalization alone does not bypass relativization or algebrization; **P versus NP remains open.**

### Degree-independent incidence pairing (IPR-1), December 10, 2026

[Proof, address barrier and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-10_2156Z_incidence_paired_refutation_address_barrier.md) · verified source blob `7461ae297d7acefc8bf548d737b60e9b28e050e5`.

**New scoped construction and obstruction:** replace PMR's full monomial lists with a shared variable-incidence decoder and universally check one occurrence/variable pair. Exact two-block verification has charged time soft-O(N+B+Q+G+J+k), with complete metadata lookup Q, source access G, record-address length J and variable-address length k, independently of monomial degree. For polynomially many virtual records and the ordinary PACD tableau this retains a=max(1,b,q), with the same conditional crossing gamma*a<d−1. However, an extension-free R-record identity expands to an ordinary polynomial-calculus proof of size O_w(R²+Rn²). Mikša–Nordström's constant-width graph FPHP lower bound therefore forces R=2^{Omega(n)} and J=Omega(n) on some CNFs, even with free incidence evaluation. Polynomial-record coverage of arbitrary CNFs is false; the transfer to the actual co-diagonal and the escape via conservative extension rules remain open. The mandatory audit records the exact Buss–Williams achievable-triple criterion, general Circuit-SAT and ACC hypotheses, and the Williams 2025/Shalunov 2026 space bounds without combining separately optimized implementations. No separation claimed.


### Transcript-consistent admission and logarithmic-randomness frontier (TCR-1), December 10, 2026

[Consolidated proof, resource audit and finite checker](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2206Z_TRANSCRIPT_CONSISTENCY_RANDOMNESS_FRONTIER.md) · verified report blob `7975034637c5bb6ba224ca8a5bf4e147ecb425c6`.

**New scoped result:** for a fixed classical interactive verifier with hard charged time Q and r random bits, enumerate seeds, guess actual transcripts and enforce a single causal strategy by lexicographically sorting local prover conversations and checking adjacent conflicts. This works for private coins and a fixed number of separated classical provers without any strategy-size bound; for immutable PCPs use equal-address consistency instead. On ordinary multitape machines with logarithmic r, exact threshold admission takes nondeterministic time soft-O(N+2^r(Q+1)), including source handling; bounded-word RAM executions can be checked with charged sorted traces. Consequently a uniformly gap-sound protocol with r=lambda log N+O(log log N) and Q=N^(q+o(1)) for PACD's co-source C_d must miss its own eventual accepting prefix if lambda+q<d-1, **unconditionally**. The explicit-source version misses a positive-density cylinder. For D_d under P=NP, one slowdown suffices, with compact-source exponent max(1,c*(lambda+q)). No compact strategy assumption is needed in this randomness regime. General RMA remains relevant for superlogarithmic randomness. Exhaustive finite consistency checks: 65,536 candidate families each for one- and two-prover games, zero mismatches.

**Closing obligation:** derive a subcritical gap-sound protocol from the collapse assumption itself, not merely postulate one; the generic quasilinear PCP compiler applied to a co-source decider of time N^(gamma*d) has randomness budget about gamma*d log N, not the needed subcritical bound. The new obstruction does not rule out general RMA/SACL certificates or prove separation. The mandatory Williams audit checks the exact Buss–Williams master test, general Circuit-SAT and ACC implications, the square-root-space and circuit-evaluation results, and the December 9 fine-grained RAM preprint. No separately optimized resources are combined, and no nonrelativizing or nonalgebrizing closing transfer is proved. **P versus NP remains open.**

### Integer tensor rank admission (ITRA-1), December 10, 2026

[Consolidated proof and joint-width audit](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2300Z_INTEGER_TENSOR_RANK_ADMISSION.md) · verified report blob `cf87d17c6a786296108fdffcea520d2a858c8756`.

**New scoped construction:** rank-labelled resolution can be authenticated by arbitrary signed integer factor networks. Nonzero active weights imply a genuine axiom or a legal lower-rank support; no Boolean-range test or common linear variable order is required. Exact equality of the active function and the sum of its legal supports reduces to six scalar integer partition functions via a nonnegative squared residual. A supplied joint tree decomposition of width `w` lifts to pair networks of width at most `2w+1`. With all descriptions, decompositions and source generation charged to `S`, a conservative ordinary multitape deterministic verifier takes `soft-O((S+1)^8 2^(2w+2))` time. For compact fixed-prefix sources with `S<=N^b` and `w<=kappa log_2 N`, a single SAT slowdown under P=NP yields the conditional coverage exclusion `c(8b+2kappa)<d-1`; the complementary co-source has the unconditional coverage exclusion `8b+2kappa<d-1`. The actual deterministic source admits width-three resolution proofs, but this does not imply small joint factor width. Fixed-clock simultaneous subpolynomial description and sublogarithmic joint width would suffice for separation. **Challenge to completing the proof:** establish this coverage on every relevant eventually accepting prefix infinitely often, or derive a subcritical co-source scheme from NP=coNP. Independently small widths do not compose (horizontal and vertical grid paths); unrestricted exact integer contraction can compute #SAT. No unrestricted resource crossing or nonrelativizing/nonalgebrizing transfer is proved. The report includes the mandatory Williams audit and 2,500 finite signed-rank sanity cases with zero discrepancies; full tensor implementation and independent review remain pending. **P versus NP remains open.**

### Auxiliary-state lifting and quantified clean-cut complexity (ASL-1), December 10, 2026

[Integrated proof and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-10_2301Z_auxiliary_state_lifting_and_quantified_cut.md) · verified source blob `ded6b63b7942a2c3943cd0b21426ea674f43c79c`.

**New scoped theorem:** an explicit auxiliary-state invariant and shared witness-update circuit can be checked exactly with two quantifier blocks and charged ordinary multitape branch time soft-O(N+B+log H), without materializing the full configuration. Every local lifting certificate projects to a native inductive invariant via existential quantification of its auxiliary state. Under NP=coNP, counting and canonical hard-table selection give a function in NE intersect coNE with size Omega(2^m/m) against bounded-fan-in circuits with any fixed number of quantified input blocks (total quantified width charged). The clean-cut PACD construction then forces B >= N^(floor((d-2)/r)-o(1)) on an entire positive-density accepted cylinder, for fixed r independent of d. This is a conditional lower bound for local state-lifting certificates, not arbitrary semantic refutations. The finite projection check enumerated 131,072 cases with zero discrepancies.

**Challenge to completing the proof:** mixed relational refutations must avoid exposing this projected cut predicate and still authenticate all independent native nondeterministic branches. **Factor pushing an algorithm into a forbidden region:** RCA-1's separate joint work-CM/time inequality alpha*(mu-1)>=1 applies under its explicit compatible ordinary RAM hypotheses; ASL adds no unrestricted SAT resource crossing. The audit integrates CRF-4, SRI-1, SPI-1, RCA-1, FDR-1 and TCR-1; it checks the exact Buss-Williams master criterion, general Circuit-SAT and ACC implications, Williams 2025, Shalunov 2026 and newer RAM/range-avoidance work. No separation or nonrelativizing closure established.


### Sampled-core refutation (SCR-1), December 10, 2026

[Proof, linear-core counterexample, and Williams audit](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2303Z_SAMPLED_CORE_REFUTATION.md) · verified report blob `2a113fc9dc65525aefe0efba6258971b58f51a35`.

**New scoped result:** start from a fixed perfectly complete classical verifier of the complementary bounded nondeterministic source U_d. Guess k random seeds, and certify that no single causal strategy accepts all of them. TCR-style transcript consistency gives the inner NP predicate in charged time soft-O(M+k(Q+r+1)); NP=coNP converts its complement with one uniform unary-clock slowdown gamma. With compact descriptors, k=N^kappa, Q=N^q, r=N^tau, the resulting zero-randomness admission for C_d has exponent max(1,gamma*(kappa+max(q,tau))). Thus subcritical coverage on every eventually accepting compact prefix would contradict PACD when gamma*(kappa+max(q,tau))<d-1. Exact soundness holds for every guessed seed list; no strategy-size or seed-discovery premise. **New obstruction:** a probabilistically constructed 3-XOR family has constant gap, 12 proof queries and logarithmic randomness, yet every inconsistent seed core needs Omega(n) seeds. Thus gap amplification and polynomial deciders alone do not imply small cores for an arbitrary verifier. The example is explicit-input, not a compact PACD transfer. Source-specific algebraic aggregation of inconsistent seed constraints remains open; no nonrelativizing/nonalgebrizing closure. **P versus NP remains open.**

### Reverse-weight bridge pairing (RWB-1), December 10, 2026

[Proof, FPHP record separation and mandatory resource audit](research/time_indexing_agents/06_proof_integration/2026-12-10_reverse_weight_bridge_pairing.md) · verified source blob `bef6d869bc4075c25b8732a087d596d912e5b456`.

**New unconditional scoped transfer:** an indexed extended-resolution (WIR) proof with L virtual lines over U signed literals compiles into a bounded-degree static Nullstellensatz identity with conservative extension variables and O((L(U+1)+1)^2+E) virtual records. Reverse-weight gate definitions remove proof-DAG expansion; duplicate extension-axiom bridge records give direct local monomial mates without traversing long cancellation paths or invoking PIT. With polynomial virtual counts, the same shared index and charged exponent `a=max(1,b,q)` suffice on the PACD local tableau, with two quantifier blocks. On the very constant-degree expander FPHP family of IPR-1C, Cook's polynomial extended-resolution proof (missing edge variables defined false) yields polynomial extended paired-record counts and O(log n) addresses, versus exponential counts and Omega(n) addresses without extensions. This separates certificate formats, not general algorithms. **Open:** uniform subpower WIR coverage for actual co-diagonal sources, retained contraction of B and Q, and a nonrelativizing closing transfer. Full decoder implementation and independent review pending; P versus NP remains open.

### One-sided extension interfaces (OEI-1), December 10, 2026

[Proof and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0000Z_one_sided_extension_interface.md) · verified source blob `2ebd60e16ad81997935ecf55511e75700178cd03`.

**New scoped theorem:** even an arbitrary number of mixed conservative extension gates can be included in PSI's indexed interpolation game when the A-pure inputs to all B-assigned gates form a charged interface of h variables. Promote only these inputs to shared variables v. The B half remains satisfiable for every v whenever the original B half is satisfiable, and the A half remains satisfiable for some v whenever the original A half is satisfiable. Existential projection of the proof-game separator recovers the original decision using at most k+2 quantified blocks for fixed k private-pivot ownership runs. On the split complementary hard-table sources under NP=coNP, if the charged index, metadata lookup, proof depth and interface width have exponents b,q,delta,xi on original scale N, respectively, necessarily `max(1,b,delta+max(q,xi)) >= r` for m=r floor(log2 N) shared input bits. This extends PSI to a precise mixed-gate regime without assuming ordinary interpolation for unrestricted ER.

**Challenge to completing the proof:** establish genuinely subpower source-bound refutation admission without forcing a small interface, shallow proof and bounded polarity runs simultaneously. **Factor pushing an algorithm into a forbidden region:** the above inequality is conditional and applies to the specified proof extraction only; it does not charge path traversal to a local admission checker or establish an unrestricted SAT crossing. PURC's independent joint CM/time condition remains scoped to its own RAM hypotheses. No separation or nonrelativizing closure. Independent review pending.


### Affine dual rank admission (ADRA-1/2), December 10, 2026 Pacific

[Proof, compact-source complexity characterization, reproducible check and Williams audit](research/indexed_history_agents/12_synthesis_audit/2026-12-11_0002Z_AFFINE_DUAL_RANK_ADMISSION.md) · verified report blob `4e6b60282bb937466e933fa282412473af937b93`.

**New scoped theorem:** an inconsistent GF(2) system of coefficient rank rho has a contradiction obtained from at most rho+1 actual rows. With authenticated complete-row retrieval time Q, row address length r, and K guessed rows, explicit XOR checking via sorted labels takes nondeterministic ordinary multitape time soft-O(N+K(Q+r+1)). For compact PACD co-source C_d, the coverage exclusion `kappa+max(q,tau)<d-1` is unconditional when K=N^kappa, Q=N^q, r+1=N^tau; no NP=coNP slowdown is needed for the explicit affine witness. A clocked version on its own fixed prefix forces either failed coverage or a rank/retrieval budget above the subcritical threshold, with polylog slack. Dense coefficient-wise pairing avoids full-row retrieval with two-block authentication, so rank alone does not bound compressed dual indices (the odd cycle has linear minimum explicit support and polylogarithmic local pairing).

**Challenge to completing the proof:** the compact co-source is coNEXP-complete on binary descriptors. Succinct GF(2) inconsistency is PSPACE-complete; an explicit weighted-determinant identity and uniform circuit coefficient recursion establish membership. A globally sound, all-input complete polylogarithmic-description affine compiler, even with an existential index and polylogarithmic address lengths, is equivalent to PSPACE=EXP=NEXP. NP=coNP does not establish that equality; weaker infinitely-often prefix coverage is not equivalent by this argument. Pure affine local gadgets, even with existential auxiliary variables, cannot express AND, whereas mixed nonlinear extensions may escape. No unrestricted SAT resource crossing or nonrelativizing/nonalgebrizing closure is established. Exhaustive finite checks: 682 matrices, 5,036 augmented systems, 1,905 inconsistent systems, zero discrepancies. Independent review pending. **P versus NP remains open.**

### Simultaneous affine signature interpolation (SASI-1), December 10, 2026 Pacific

[Proof, exact information-transfer bound and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0058Z_simultaneous_affine_signature_interpolation.md) · verified source blob `59689d319cb0326d0df7f72a86bff0ecdfcc120f`.

**New scoped theorem:** for split complementary CNFs with honest indexed ER proofs, recover both promoted wires and one side's private pivot values from independent simultaneous summaries of the original private witnesses. One side fixes its summary existentially; the other summary and all opposing path choices are universal. This gives a two-block extraction with no cap on interface or private-pivot ownership switches. For globally affine recovered variables the exact minimum separate summary widths are the ranks of the two private coefficient matrices; total recovery is surjective in the summary coordinates. The nonlinear multiplexer requires a full private message even to recover one output, so small rank/width is not universal. On split hard-table sources under NP=coNP, with original-scale description, lookup, depth, signature width and recovery exponents b,q,delta,rho,p, necessarily `max(1,b,delta+max(q,p,rho)) >= r`. For sparse rows with retrieval exponent p_s and support exponent lambda, a batched three-block extraction gives `max(1,b,rho,delta+max(q,p_s,lambda)) >= r`. Here r is proportional to d for a fixed hard-function verifier, independent of the number of ownership switches.

**Challenge to completing the proof:** establish compact exact signatures and inexpensive recovery for sufficient real nonlinear refutations, or independently prove local semantic admission coverage. The conditional inequalities concern proof extraction on the split source, not unrestricted SAT time or the cost of local admission. The report integrates CRF-6, SMM/MSG, BII, RBC and MGS, with exact Buss–Williams and algorithmic lower-bound audit. Finite affine checks: 200 matrix pairs, 19,132 joint assignments, zero discrepancies; full decoder and independent review pending. No separation or nonrelativizing closure.

## Independent research tracks

| Track | Research material and unresolved obligation |
|---|---|
| Relational acceptance and reflection | [Semantic acceptance manuscript](latex/semantic_acceptance_frontier_2026-12-10.tex), [Levin matching and reflection](latex/levin_matching_reflection.tex). Establish a compact sound semantic proof without assuming same-system reflection. |
| Shared indexes and epsilon amplification | [IHD](latex/indexed_history_diagonalization_2026-12-10.tex), [charged time indexing](latex/time_indexing_scalability_2026-12-10.tex). Establish retained compression without quantifier inflation or hard-output reconstruction. |
| Resource transfer and forbidden regions | [Resource-clock reference model](latex/resource_clock_adversarial_model.tex), [Williams resource transfer](latex/williams_resource_transfer_2026-12-09.tex), [chain-rule squeeze](latex/chain_rule_lipschitz_squeeze.tex). Prove a model-matched mandatory transfer, not merely a restricted lower bound. |
| Streaming hardness magnification | [Low-threshold MCSP frontier](documents/proof_frontier_2026-12-09/proof_frontier_2026-12-09.pdf). Establish the requisite time-sensitive lower bound at the correct small-circuit threshold and streaming model. |
| Levin, range avoidance and semantic coverage | [Audited directions](documents/proof_directions_2026-12-09/proof_directions_2026-12-09.pdf), [semantic coverage and FWLD](latex/semantic_coverage_fwld.tex), [finite-window forbidden regions](latex/finite_window_levin_forbidden_regions.tex). Prove subcritical acquisition or a mandatory coverage property. |
| Maze reductions and restricted models | [Boolean letter-linked maze](boolean_letter_linked_maze.tex). Explicit NP-completeness and scoped strategy models do not establish an unrestricted separation. |

## Repository organization

- [`latex/`](latex/): current and earlier formal manuscripts, source sections and bibliographies.
- [`documents/`](documents/): compiled PDFs, source packages, and document-specific audit material where available.
- [`research/`](research/): research notes and intermediate arguments. New staggered research runs use separate dated track directories under `research/time_indexing_agents/` when they have a substantive result.
- [`verification/`](verification/): computational checks and verification artifacts.
- [`archive/`](archive/): historical catalogs and superseded material. Existing manuscript paths are deliberately retained to preserve citations, builds and cross-repository links.
- [Full historical research catalog through December 10, 2026](archive/research_history_through_2026-12-10.md): all prior README entries, with relative document links rebased to their existing locations.
- [Core companion repository](https://github.com/j15marti/pnp): research registry, experiments and agent notes.

## Build the current manuscript

From the repository root, with a standard TeX Live installation:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error latex/semantic_acceptance_frontier_2026-12-10.tex
```

The new semantic acceptance manuscript has been checked for matching labels, citation keys and LaTeX environments. PDF compilation and independent mathematical review are pending. Prior compiled papers are linked individually above.

## Research and publication standard

Keep claims scoped to the computational model and source input length. Explicitly label conjectures and conditional implications. Charge all preprocessing, admission, decoding, circuit representation, cumulative memory and information transfer; do not combine unrelated worst-case resource bounds without a transfer theorem. Preserve independent counterexamples and prior versions. No ETH/SETH premise, uncharged oracle, or unverified claim of a P-versus-NP separation is used in the current frontier.
