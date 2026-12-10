# Shifted checkpoints for cumulative memory and a complementary SAT tradeoff (SCM-1)

**December 10, 2026. Resource-barriers iteration 3.** Status: unconditional two-block certificate construction for variable-footprint deterministic computations; unconditional joint resource exclusion for ordinary SAT algorithms in a specified bounded-word random-access model. The exclusion is a new derivation for this research track, not a priority claim about the literature. It does not resolve P versus NP.

## 1. Intake and precise model

Reviewed the current [README](../../../README.md), [time-indexing manuscript](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic acceptance manuscript](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [resource-clock ledger](../../../latex/resource_clock_adversarial_model.tex), [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [PMR-1](../06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [RMA-1](../../indexed_history_agents/12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md), and the preceding [RTA-1](2026-12-10_2036Z_RAM_sparse_trace_admission.md). PMR-1 and RMA-1 provide exact admission conditional on suitably small representations, not a general coverage theorem. This iteration uses a separate deterministic checkpoint construction and one complementary slowdown; no PCP gap, algebraic assumption, or circuit hardness is needed.

Let the input length be N (encoded bits). Use an ordinary bounded-word RAM with fixed finite instruction set, O(log N)-bit words for any fixed polynomial clock, and read-only random-access source input. Instructions are constant arity and have polylogarithmic-bit-time implementations. Work memory initially has default zero values. A configuration consists of the finite control, registers, and the sparse dictionary of nonzero work cells, including any allocation/control state influencing future steps. No external uncharged mutable storage, precomputed advice, giant-word operations, or free output tape readback. Work footprint s_t is a count of charged words before step t, with a baseline of one. It may count all visited work cells (the repository's monotone-footprint convention), or live cells provided all nonzero cells and allocation metadata are counted. A full snapshot, including addresses, fits in O((1+s_t) polylog N) bits. The results apply to the usual bit-footprint convention up to polylog factors. Input is excluded from the work footprint; it is not free to read.

For a halting execution of length T, write

    M = CM = sum_{t=0}^{T-1} max(1,s_t).

M >= T. A worst-case polynomial upper budget is denoted M_bar(N); the actual run may halt much sooner. All rational exponent bounds below can be rounded with fixed strict slack. Write soft-O for suppression of polylog factors, never an unbounded polynomial exponent. For a virtual read-only input, assume its length and requested bits can be computed in polylog N time and workspace by a fixed source-bound random-access procedure from the actual input. This is only used below with the FLMV local SAT reduction.

## 2. Shifted checkpoint lemma: charge actual cumulative memory, not peak times time

**Lemma SCM-1A (unconditional).** For any positive integer L and deterministic run with T<=M_bar, there is a full-checkpoint certificate, including its schedule, of bit length

    B <= soft-O(1 + M_bar/L)

such that all consecutive replay intervals are at most L steps long. The initial state is specified from the actual source, and the final endpoint needs only a claimed halting decision, not a full stored final snapshot. The certificate is existential, not cheaply constructed.

Proof. For each residue r in {1,...,L}, consider all internal checkpoint times t in {1,...,T-1} congruent to r modulo L (r=L represents residue zero). Each internal time belongs to exactly one such schedule. Define

    W_r = sum_{1<=t<T, t congruent r (mod L)} max(1,s_t).

Then sum_r W_r <= M. Some r has W_r<=M/L. Use that residue and include the actual complete configurations at its internal times. The first and last intervals also have length <=L; when T<=L no internal checkpoint is needed for at least one residue. If T=0 verify the initial halt directly. Each checkpoint's sparse dictionary, registers and time fields have encoding length soft-O(max(1,s_t)); the number of checkpoints is also bounded by W_r. Store T and r in a charged logarithmic header. Thus the total bits have the asserted bound. The terminal snapshot is unnecessary: the last replay checks the halting decision. No assumption that s_t is monotone or that high-space times are evenly spread is needed. QED.

This is a weighted averaging variant of ordinary checkpoint speedup. It is not legitimate to replace T*S by CM in an existing alternation-trading theorem without deriving the new speedup. The averaging supplies that missing argument for this particular two-block construction.

**Lemma SCM-1B (unconditional, exact semantic admission).** Fix a deterministic clocked decision procedure A and a known uniform CM budget M_bar. For either desired decision bit e, there is a uniform two-block certificate relation

    A(x)=e  iff  exists w forall j: V(x,e,w,j)=1

with outer certificate length B=soft-O(1+M_bar/L). In the bounded-word RAM model, each deterministic matrix invocation costs

    K = soft-O(N + B + L),

including reading and parsing the actual source and full certificate. In the ordinary sequential multitape model the *existence of a violation* for fixed x,e,w has a nondeterministic test of the same time order. In particular a near-linear deterministic RAM-to-tape simulation is not claimed.

Proof. The guessed header gives a proposed T, residue r, and the full snapshots. Enforce T<=M_bar, 1<=r<=L, the canonical schedule of internal times, legal register and address encodings, sorted distinct dictionary keys with default zero elsewhere, and the overall bit budget. The schedule depends only on these checked header fields; a universal challenge selects any interval, including the first and last, and malformed extra challenges are ignored only after checking header validity. Parse the entire certificate in soft-O(B+N) time, not by assuming free pointers to arbitrary strings. Reject a malformed certificate independently of the challenge.

For the selected interval, restore its start configuration from the snapshot, or initialize the genuine machine if it is the first interval. Simulate at most L actual transitions, accessing the original source or the fixed local generator. The intermediate mutable dictionary is initialized from the snapshot, not from uncharged retained memory. In a RAM, replay uses a disjoint work-memory namespace and records every written address; compare the resulting full nonzero dictionary against the claimed end snapshot by sorting the union of initial keys, touched keys, and claimed end keys, reading final values and checking equality. There are O(B+L) such records. Compare control and registers as well. For the final interval, check a valid halt with decision e. Require no illicit transition after a halt, or use a fixed absorbing-halt convention. In the latter case a guessed later T cannot change the decision. Costs of copying, restoring, sorting, and all address metadata are included. This proves the displayed RAM time bound.

Soundness follows by induction across intervals from the genuine initial state. Determinism forces every checked endpoint to be the true endpoint, so the final claimed decision is correct. Completeness follows from Lemma SCM-1A on the genuine run. The verifier need not prove that the guessed execution meets the CM bound independently: the clock and certificate bound are checked, and soundness holds even for a run with larger CM. The worst-case CM hypothesis supplies completeness.

For the sequential nondeterministic violation test, guess one interval and a proposed complete chronological replay trace, then check it. Either use the Gurevich-Shelah nondeterministic RAM simulation [1, Theorem 3.3], or explicitly sort read/write records by address and time, merge against the genuine starting snapshot and the actual source, and compare the ending dictionary. Include every generator invocation and source read if the input is virtual. All instruction operands have polylog bit widths, and all added read/write records cost soft-O(N+B+L) bits/time. There exists a consistent trace of a bad interval iff that interval is actually bad. This is the same deterministic-trace uniqueness principle as RTA-1. Illegal guesses are not counted as violations. Thus validity is a co-nondeterministic time-K test, and the outer guess remains one existential block. QED.

Take L=ceil(sqrt(M_bar)). Then both the certificate and replay scale as

    B, L <= soft-O(1+sqrt(M_bar)),
    K <= soft-O(N+sqrt(M_bar)).

For M_bar=N^(m+o(1)), the exponent of charged admission before slowdown is max(1,m/2). This statement concerns a final-decision proof, not a fast lookup for every history bit; it is an exact semantic certificate with raw checkpoints and replay.

## 3. Model-matched complementary time--cumulative-memory tradeoff

**Theorem SCM-1C (unconditional exclusion of a pair of algorithms).** In the ordinary bounded-word random-access model above, suppose

    (i) SAT has an exact co-nondeterministic algorithm of worst-case time n^(alpha+o(1)),
    (ii) SAT has an exact deterministic algorithm of worst-case cumulative work memory n^(mu+o(1)).

Here n is the encoded SAT input bit length, alpha,mu>=1, the algorithms may be different, and the co-nondeterministic bound is on every branch. Then

    alpha * mu >= 2.

Proof. Suppose alpha*mu<2. Fix an arbitrary large integer d and a language K_d in coNTIME(N^d) on the ordinary multitape model. Its complement has a nondeterministic clocked computation of length O(N^d). The local quasilinear SAT reduction [1, Theorem 3.4 and proof; 2] maps the complement to a formula of encoded length n=N^(d+o(1)), with each formula bit computable from x in polylog N time and space on a random-access machine. One may apply the linear-time theorem to an implicitly padded N^d-bit source with an explicit delimiter and computable padding; the padded source is not materialized. This is the same on-demand simulation used in the FLMV time-space transfer, not an arbitrary succinct SAT assumption.

Run algorithm (ii) against the virtual read-only formula, negating its decision to recognize K_d. At each original step, the simulator keeps the charged work state of (ii), using at most polylog N additional workspace for address translation, counters and bit generation, and at most polylog N additional time. In the original run sum_t max(1,s_t) bounds both the time and total footprint sum. Multiplying each step by a polylog factor and adding polylog workspace therefore gives a bound soft-O(M(n)), not n times M(n). A one-time O(N polylog N) input scan using polylog work space is harmless for large fixed d, or use the ordinary length metadata. The virtual formula is never stored, and there is no O(n) preprocessing on the original N scale. Consequently this deterministic decider for K_d has CM bound

    M_bar(N) <= N^(mu*d+o(1)).

Apply SCM-1B at L=ceil(sqrt(M_bar)). A certificate for decision 1 exists exactly for K_d. For a fixed certificate w, a violation is a nondeterministic predicate with charged time and complete input length at most

    N^(max(1,mu*d/2)+o(1)).

By quasilinear nondeterministic-time completeness of SAT on the ordinary models [1, Theorems 3.1--3.4; 2], construct an explicit SAT instance for existence of a violation. The construction is charged at this smaller time scale, not N^d. Because SAT has the co-nondeterministic solver (i), UNSAT of that instance has a nondeterministic algorithm running in time N^(alpha*max(1,mu*d/2)+o(1)). Guess w and run this latter algorithm. Its nondeterministic choices merge with the initial certificate guess. Total time, including guessing the witness, generating the explicit local reduction, and all input/certificate access, is bounded by the same expression. Translate nondeterministic RAM time to ordinary multitape time using [1, Theorem 3.3] if necessary. No claim of a corresponding deterministic simulation or simultaneous small peak space is made.

Thus, for every fixed d, we would have

    coNTIME(N^d) subset NTIME(N^(alpha*max(1,mu*d/2)+o(1))).

Choose d sufficiently large to make mu*d/2>=1. Then the final exponent is alpha*mu*d/2<d. Choose a fixed strict slack, giving a uniform simulation in o(N^d) for each fixed source. The complementary time diagonalization theorem [1, Theorem 2.1, complemented] rules this out. Equivalently, take the fixed-prefix PACD co-source with clock N^(d-1) and choose d large enough that alpha*mu*d/2<d-1; its exact admission would contradict PACD-1A on the self-indexed cylinder. Hence alpha*mu>=2. QED.

The theorem is unconditional in the sense of ruling out the simultaneous resource bounds; it does not assume P=NP or NP=coNP. Equality is not ruled out by this proof. No lower bound from a restricted proof system is transferred. The deterministic CM upper bound and co-nondeterministic time upper bound must be worst-case bounds on the same SAT decision problem in compatible models; they may be attained by separate algorithms.

### Consequences

* A deterministic SAT algorithm with cumulative-memory exponent mu itself gives a co-nondeterministic SAT algorithm of time exponent at most mu (determinism and T<=CM). Therefore every such deterministic algorithm obeys **mu>=sqrt(2)**. This rules out CM=O(n^(sqrt(2)-delta)) for any fixed delta>0 in this model.
* If SAT has a deterministic time bound n^c and a possibly different deterministic CM bound n^mu, then c*mu>=2. For c>=sqrt(2), this constraint may be redundant with other resource facts; do not claim a new general SAT time lower bound.
* If SAT is in coNTIME(n^(1+o(1))), every deterministic SAT algorithm must have CM exponent at least 2. More generally, a co-nondeterministic SAT time exponent approaching 1 forces the required deterministic CM exponent toward 2, independently of how much peak work space the deterministic algorithm can use.
* If a deterministic solver has time n^c and peak space n^s, the trivial CM upper envelope is n^(c+s), yielding alpha*(c+s)>=2, a familiar style of alternation-trading inequality. The CM result is not obtained by treating CM as identical to this upper envelope. Other FLMV/Williams/master-theorem exclusions may be stronger in portions of the peak-space plane and remain separate constraints.

| co-nondeterministic time exponent alpha | required deterministic CM exponent (at least) |
|---:|---:|
| 1.00 | 2.0000 |
| 1.10 | 1.8182 |
| 1.25 | 1.6000 |
| sqrt(2) | sqrt(2) |
| 2.00 | 1.0000 (baseline) |

## 4. Source-scale corollary and retained epsilon

For a particular PACD co-source C_d, suppose an exact deterministic algorithm for it has cumulative memory N^(m_d+o(1)). SCM-1B gives complete exact two-block admission at exponent

    a_d <= max(1,m_d/2).

Under NP=coNP, the fixed co-nondeterminism-to-nondeterminism slowdown exponent gamma then implies

    gamma * max(1,m_d/2) >= d-1.

Indeed a strict violation gives a nondeterministic complete decider below the PACD clock, contradicting its soundness diagonal. This source-scale statement is conditional on NP=coNP and on the availability of the deterministic decider; NP=coNP alone does not supply that decider.

Under P=NP the deterministic SAT solver provides some polynomial CM upper bound, but neither collapse guarantees m_d=o(d), a subcritical CM exponent, or a near-linear co-nondeterministic SAT solver. For example, a deterministic SAT solver with time n^5 and CM n^8 is not excluded by SCM-1C. A retained CM contraction with m_d=o(d) on an unbounded family of actual deterministic co-source deciders would close the proof, but such a construction is already an extremely strong computational simulation premise. One cannot assume it by iterating the square-root checkpoint lemma: the output is a quantified verifier, not a new deterministic source computation with squared-down CM.

This is a distinct sufficient condition for semantic coverage and is not claimed to establish CO-SACL.

## 5. Hostile controls and complete ledger

**Peak-versus-CM control.** A local-write machine can spend N^3 steps with logarithmic workspace (a counter) and then write N^2 work cells immediately before halting. Up to polylog factors the time is N^3, peak space N^2, cumulative memory N^4, and time-times-peak N^5. It may simply return a constant decision. This shows that inferring a cumulative lower bound by multiplying peak space with total time is invalid even in a monotone visited-footprint model. Conversely, if a raw full-snapshot schedule traverses a long interval of T steps with nearly constant footprint S, maximum replay length L requires on the order of T/L distinct internal checkpoints when T>>L, each of width Omega(S). Its raw table cost is Omega(T*S/L)=Omega(CM/L) in the regime where this interval accounts for CM. Thus the averaging lemma is tight in order for its representation class; no retained subpower contraction of arbitrary computations follows. This is not a lower bound on compressed semantic certificates or alternative fast-forwarding algorithms.

Resource accounting for the construction:

* Construction: generating the honest checkpoint table by replay costs the original run time plus copying its selected snapshots; finding a best offset by scanning every footprint may cost additional time. No fast constructor is needed because w is existentially guessed. If deterministic construction is required, charge the original computation and the actual table acquisition.
* Admission: guess B bits once; charge scanning/copying and local replay; collapse the entire local failure language with its complete encoding. No free advice, no implicit giant universal challenge, no free random access in the sequential reduction.
* Space: actual matrix or trace-checker workspace is at most soft-O(N+B+L) in a straightforward implementation; the subsequent co-nondeterministic SAT solver may use its full polynomial-time workspace. No claim of preserving the original peak bound.
* Cumulative memory: the verifier's branch CM is at most soft-O((N+B+L)^2) by its actual time and space bounds; if all B bits are held in charged memory across R steps, the resident contribution is at least B*R. The inner slowdown solver's CM is separately charged and at most the square of its charged time up to model factors. Counterfactual universal branches are not executed simultaneously.
* Circuit size: local violation checks have quasilinear Cook--Levin encodings by the explicit completeness theorem, not a free circuit for the entire deterministic history. No deterministic circuit lower bound or deterministic RAM-to-circuit conversion is invoked.
* Information transfer: each replay begins with the full chosen snapshot; all dictionary and address data copied are charged. On-demand source reads use the fixed reduction and original x, not new independent information. No claim that total snapshot length is an entropy lower bound.
* Uniformity: algorithms, generators and verifier are fixed for each d; d is chosen before N tends to infinity. All strict polynomial gaps absorb fixed clock slack and polylog overhead. The argument relies on an ordinary local reduction and complementary hierarchy, not on an asserted nonrelativizing or nonalgebrizing mechanism.

## 6. Next experiment

Investigate an asymmetric, variable-length replay scheme that charges the total saved boundary records only once but uses smaller local source-bound failure instances, with worst-case long high-footprint intervals explicitly handled. The aim is a rigorously justified improvement over the normalized factor alpha*mu/2, not merely replacing peak space with average space in an existing FLMV recurrence. Check whether an on-demand low-space trace evaluator can help without paying the full virtual formula length or adding alternations. The present construction has a finite threshold and does not establish mandatory forbidden-region entry for every polynomial SAT solver.

## References

1. L. Fortnow, R. Lipton, D. van Melkebeek, A. Viglas. Time-Space Lower Bounds for Satisfiability. JACM 52(6), 835–865 (2005). [Author manuscript](https://lance.fortnow.com/papers/files/tst.pdf), especially Theorems 2.1, 3.1, 3.3 and 3.4. [DOI](https://doi.org/10.1145/1101821.1101822).
2. S. A. Cook. Short propositional formulas represent nondeterministic computations. Information Processing Letters 26, 269–270 (1988). See the local generation discussion in [1].
3. S. R. Buss, R. Williams. Limits on Alternation-Trading Proofs for Time-Space Lower Bounds. Computational Complexity 24, 533–600 (2015). [DOI](https://doi.org/10.1007/s00037-015-0104-9).
4. P. Beame, N. Kornerup. Cumulative Memory Lower Bounds for Randomized and Quantum Computation. ICALP 2023, Article 17. [DOI](https://doi.org/10.4230/LIPIcs.ICALP.2023.17). Their general cumulative-memory lower-bound framework motivates distinguishing peak and cumulative resources; no sorting or random-oracle bound is transferred here.
5. R. Williams. Inductive Time-Space Lower Bounds for Sat and Related Problems. Computational Complexity 15, 433–470 (2006). [DOI](https://doi.org/10.1007/s00037-007-0221-1).

**Status:** intermediate proof and resource exclusion under stated ordinary models; independent mathematical review pending. P versus NP remains open.
