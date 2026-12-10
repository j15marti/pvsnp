# BIA-1 / QPC-1: binary-length bi-immunity and description-sensitive partial-certificate coverage

**December 10, 2026, 20:40 UTC. Circuit-hardness track, iteration 2.** Status: unconditional scoped constructions, conditional separation criteria, and conditional quantitative obstruction on a fixed mixed diagonal prefix. P versus NP remains open. These are applications of classical finite-injury diagonalization, counting and exact binomial tails to the current IHD model, not claims of priority or independent refereeing.

## 1. Intake, and why these are not repetitions of DLU-1

Retrieved the current root [README](../../../README.md), the complete repository source of [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (blob 83d9ab875edd908e57046cff034268d967fc4842), [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), and [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex). The actual [pnp IHD source](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex) has the same blob. Reviewed [DLU-1](2026-12-10_1945Z_DENSE_LENGTH_UNIVERSALITY_SEMANTIC_INDEX.md), [EPD-1](../12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md), [RIDC-2](../08_robust_algebraic/2026-12-10_1126PT_RIDC_CODE_DISTANCE_AND_BRANCHING_WIDTH.md), [IHD-9.1](../09_dependency_fast_forward/2026-12-10_1935Z_single_prefix_E_equivalence_rank_reset.md), [EDA-1](../11_admission_shortcut/2026-12-10_1952Z_EXACT_DEGREE_ADMISSION_AND_SUBCUBE_BARRIER.md), [CRF-1](../../time_indexing_agents/01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md), [DSA-1](../../time_indexing_agents/02_epsilon_contraction/2026-12-10_discounted_separator_amplification.md), and [SAC-1](../../time_indexing_agents/04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md).

Retrieved the actual pnp [UWI-1 governance definition](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [RCA](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [TUA](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2201Z_RANGE_TIMED_UNIVERSAL_AVOIDANCE.md), and the relevant sources of [Levin matching](../../../latex/levin_matching_reflection.tex), [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex) and [Williams resource transfer](../../../latex/williams_resource_transfer_2026-12-09.tex). A separate AXIOM-LOCAL source was not located by code search; its source-bound authentication role is documented in the IHD manuscript. These sources distinguish existence, construction, partial coverage and universal coverage; no earlier result supplies the missing contraction.

The earlier [H-star coverage theorem](../../../latex/proof_frontier_2026-12-09/02_coverage.tex) uses whole-table average-case hardness to bound coverage by 2^(n/2+O(log^2 n)). Its Walsh/Parseval limitation explains why that particular route cannot force polynomial coverage. QPC-1 instead tests correctness **on the answered subset**, not on the full table, and obtains a direct description-length bound. BIA-1 is different again: one fixed mixed prefix, with **no infinitely-often** sound compact uniform admission under collapse, not merely a density deficit. No output tape or history-value extraction is used in BIA-1.

## 2. An unconditional exponential-time bi-immune language

Use ordinary deterministic multitape bit machines. Let DTime(2^n) mean time O(2^n) on n-bit inputs. A language H is bi-immune to this class if H and its complement are infinite and neither contains an infinite language in DTime(2^n). Resource-bounded immunity is classical (see Mayordomo [1]); we need the following explicit fixed-clock version and give the construction rather than rely on a measure-theoretic theorem.

**Lemma BIA-1A.** There exists a fixed H in E = DTime(2^O(n)) which is DTime(2^n)-bi-immune and has at each sufficiently large n at least 2^(n-1)-n strings of each polarity.

Proof. Fix an effective enumeration of all ordinary deterministic machine programs, with invalid codes rejecting. Enumerate requirements R_(j,b), for machine j and bit b in {0,1}, in an effective fixed order; each pair has a finite rank. R_(j,b) asks for a string accepted by machine j to receive H-bit b. An ordinary universal simulation of each program for a bounded number of native steps has a fixed polynomial overhead in program length, source length and native time. If the common-tape convention incurs simulation overhead, either enumerate the actual fixed-tape machines or choose the native cap with the corresponding strict slack; use the same model for the immunity class below.

At length t, visit the first t requirements in priority order. Maintain a permanent met flag for each requirement. Skip already met requirements. For an unmet R_(j,b), search all t-bit strings in lexicographic order for a string not already assigned at this stage and accepted by M_j within 2^(2t) native steps. If one exists, assign its H-bit b and permanently mark the requirement met. Assign every remaining string its first bit (handle length zero separately).

To decide H(x), |x|=n, reconstruct stages 1 through n, retaining only flags, at most t selected strings per stage, and the bit assignment for the queried string. The first t requirements have program descriptions of at most O(t) bits in a straightforward enumeration, and their native clock is 2^(2t). At most t*2^t simulations occur at stage t, each of cost 2^O(t), so total ordinary time is 2^O(n) with one fixed constant. The construction is deterministic, and uses no infinite table, advice, or oracle. Peak space is at most time; no improved space guarantee is needed. At most t default values are changed at stage t, proving the stated lower bounds on both polarities.

If M_j decides an infinite language S in O(2^t) time, each requirement R_(j,b) is eventually met. Indeed only finitely many higher-priority requirements exist, each can succeed at most once, so there is a length beyond their last successful assignment (not necessarily effectively known). If the target requirement is still unmet, choose a greater length where S contains a string, the target is eligible, and M_j's clock is sufficient. No earlier requirement reserves a string at that stage, so the target succeeds. A successful bounded acceptance is a genuine member of S even at short lengths. Thus S intersects both H and its complement. An infinite S cannot be contained in either. QED.

The word "bi-immune" here is for a fixed explicit exponential time bound, not all of E: H itself belongs to E and is infinite. This construction proves no lower bound for ordinary NP languages.

## 3. One fixed mixed prefix with sparse semantic-admission hardness

Use the precise IHD diagonal machine D_3 on x_(i,N)=1^i 0^(N-i), valid i<=floor(log2 N), simulating the ith machine for N^2 native steps and negating its halted answer (accept on timeout). It has an ordinary O(N^3) bound. The following embedding works even if D_3 discards all simulated output and stores only the decision.

Fix a machine for H from Lemma BIA-1A with actual time O(2^(r n)) for some fixed r. Choose an integer A>r+3 with additional fixed slack if needed for the common-tape model. Define a canonical compact-length encoding

    N(w) = 2^(A n) + int(w)*2^((A-1)n),  n=|w|>=1.

Thus the binary representation of N(w) is exactly 1 followed by w followed by (A-1)n zeros. This embedding is injective across all strings and lengths, computable and invertible on its range in poly(n) bit time. The scale log2 N(w)=A n+O(1) is fixed.

Construct one fixed program P_H that scans its explicit input to calculate binary N, tests for the canonical length encoding, and on valid lengths returns 1-H(w). On noncanonical lengths it returns 1. The scan takes O(N polylog N), and the H-computation takes 2^(r n)*poly(n) or its charged common-tape simulation; A was selected so this is o(N^2). The fixed program's enumeration index i_H is independent of P=NP and eligible at all sufficiently large N. Consequently, for all sufficiently large n and every w of length n,

    D_3(x_(i_H,N(w))) = H(w).

On noncanonical lengths D_3 eventually rejects. The prefix i_H is mixed: by BIA-1A infinitely many valid lengths accept and infinitely many reject, with nearly balanced labels on each valid n-block. In particular it is **not** in FCIC-1's eventually-always-accepting class.

**Theorem BIA-1B (unconditional deterministic obstruction).** Fix any uniform ordinary deterministic recognizer B of canonical compact source pairs (binary N,i_H), with time at most N^(beta+o(1)) for some fixed beta with A*beta<1. If it is sound for acceptance of D_3 on that prefix and admits infinitely many canonical lengths, then BIA-1A is contradicted. The same holds for sound refutation.

Proof. On w, compute N(w) in poly(n) bit time and run B with that compact source. Reject a fixed finite initial segment where the embedding may not yet be exact. The resulting infinite set of admitted w is in DTime(2^n), since A*beta<1. It is contained in H (or its complement for refutation). Contradiction. No explicit N-bit tape is constructed by this derived decider. The scan by P_H is in the original source computation only. QED.

**Theorem BIA-1C (conditional sparse-admission exclusion).** Suppose P=NP. Fix a model-matched constant gamma>=1 for nondeterminism elimination using a fixed NP unary-clock bounded-acceptance language. Equivalently, in the quasilinear Cook-Levin setting of IHD, use the assumed SAT exponent c with strict slack. For any single fixed uniform sound two-block admission format on the compact source (binary N,i_H), with jointly charged guess bits, universal challenge bits and deterministic branch clock bounded by N^beta (polylogarithmic overhead allowed), the number of admitted canonical lengths is finite whenever

    A*gamma^2*beta < 1.

For one-block existential admission replace gamma^2 by gamma. The bound applies separately to YES and NO admissions. In particular, even one fixed sound format admitting infinitely many canonical lengths with resources N^o(1) along that sequence would suffice for P != NP.

Proof. After fixing gamma, choose one fixed positive rational beta satisfying the strict inequality. The compact source has O(log N) bits. Form a clocked verifier that rejects malformed guesses and branch timeouts, guesses at most ceil(N^beta) bits and universally checks at most ceil(N^beta) challenge bits. Every branch is clocked; no free index size, code, advice, challenge generation, memory access, or other dependencies are permitted. The inner violation language is nondeterministic time N^(beta+o(1)) and has an explicitly unary-padded clock of that size. Eliminate it under collapse in N^(gamma beta+o(1)) deterministic time; complement the answer, then eliminate the outer guess to obtain deterministic admission in N^(gamma^2 beta+o(1)) time. On w, substitute N(w), yielding 2^(A gamma^2 beta n+o(n)) = O(2^n). BIA-1B or directly Lemma BIA-1A excludes infinitely many accepted w. An existential-only certificate removes the inner elimination. For N^o(1) coverage along an increasing sequence, the fixed beta cap contains both resources at all sufficiently large good lengths; no computable uniform subpower envelope or quantifier exchange is needed. If exact reconstructed histories are used, final local authentication must be sound for every guessed approximate index and direction list; the robust correction result provides no existence claim. QED.

Unlike the compact-source self-diagonal argument, the decider here never reads the original N-bit string, since we are proving immunity of the compact binary-length language rather than directly racing D_3 on explicit input. Importing the explicit-input floor of one into this proof would invalidate the claimed bound.

### New sufficient contract (BIA-COVER)

For this one specified mixed prefix i_H, construct one fixed sound semantic admission format with at most two quantifier blocks, which certifies YES (or, separately, NO) on infinitely many *canonical* binary lengths using jointly subpolynomial resources in N. No nonvacuous density threshold, no eventually-accepting family, no full history and no simultaneous output bits are required.

    BIA-COVER => P != NP.

This is a valid conditional criterion; existence of such a format is OPEN. It is not claimed to be logically weaker than SV-1, FCIC-1 or SACL, because those have different coverage domains. In particular SV-1's eventual-prefix promise says nothing about i_H. The new condition is weaker than requiring universal compact certificates for every accepting computation on all prefixes, including mixed ones.

The stronger immunity result is genuinely uniform. An arbitrary nonuniform per-length correct bit or singleton set is not an executable sound verifier, and bi-immunity does not exclude it. We therefore also address nonuniform partial prediction directly.

## 4. Calibrated partial-prediction coverage: bypass the square-root threshold

Let n>=1, L=2^n, and fix an integer k>=0. Use a fixed binary encoding of pairs of quantified Boolean circuits with n free inputs, at most k alternating blocks in each, ordinary bounded-fan-in gates, explicit quantified variable declarations and total encoded length ell (including all advice, wiring and metadata). For k=0 these are ordinary Boolean circuits. A pair defines a partial predictor: output b if precisely the b-th circuit's quantified formula is true, otherwise abstain. This deterministic convention handles conflicts without having to assume disjointness. It includes any two-predicate admission scheme in the corresponding circuit model. Restrict to valid encodings of lengths 1<=ell<=L. The number of such strings of length ell is at most 2^ell; invalid encodings are ignored. No gate-count encoding equivalence without charging logarithms is assumed.

Plant the first r=n table entries as zero, and choose the remaining L-r entries independently uniformly. For a fixed predictor let C be its number of covered positions **outside** the planted prefix, and e the number of errors there. Define the exact binomial lower-tail probability

    p(C,e) = 2^(-C) * sum_{j=0}^e binom(C,j),
    t(ell) = ell + 2 ceil(log2(ell+1)) + 4.

For C=0 use p(0,0)=1. For the random completion e~Bin(C,1/2). For any real u in [0,1], Pr[p(C,e)<u]<=u: the event is an initial segment of e-values whose cumulative probability is less than u, or is empty. This uses the exact discrete p-value, not an asymptotic normal approximation.

**Lemma QPC-1A.** For every n and fixed k there is a table extending 0^r such that every valid predictor of encoded length ell<=L satisfies

    p(C,e) >= 2^(-t(ell)).

Proof. The probability that some predictor violates the requirement is at most

    sum_(ell=1)^L 2^ell * 2^(-t(ell))
    <= (1/16) sum_(ell>=1) 1/(ell+1)^2 < 1.

In fact the dyadic grouping of ceil(log2(ell+1)) gives a total of 1/32. Hence a completion exists simultaneously for all length budgets and every predictor in this fixed format. QED.

**Corollary QPC-1B (linear description coverage).** On such a table:

* A globally sound predictor covers at most r+t(ell) positions. Indeed e=0, so p(C,0)=2^(-C), and C<=t(ell). This is a direct monochromatic-subset counting bound.
* If C>0 and error on covered positions outside the prefix is at most eta<1/2, then

      C*(1-H_2(eta)) <= t(ell),

  where H_2 is binary entropy. Proof: the binomial lower tail is at most 2^(-C*(1-H_2(eta))) by the usual Hamming-ball estimate; combine upper and lower bounds on the same p-value. This quantifies the errors-versus-coverage tradeoff on the answered subset, not on the whole table.
* Every total exact ordinary Boolean circuit for the table has Omega(L/n) gates. Encode the circuit as a total partial predictor with constant definedness and complementary output. If the encoding exceeds L bits, the standard O((s+n)log(n+s)) encoding bound already gives s=Omega(L/n); otherwise sound coverage L<=r+t(ell) forces ell=Omega(L), with the same consequence. For s>L the claim is trivial. All k>=0 include deterministic predictors.

The planted r positions are an explicit sound P partial certifier of n inputs. No claim of a bound on the *maximum* over arbitrary advice-free uniform machines at one finite n is needed. A nonuniform singleton can always be encoded at cost O(n) and does not contradict the bound. This is why QPC-1 does not assert nonuniform bi-immunity.

## 5. Canonical selection, fixed-PH accounting, and a new low-coverage target

Define H_k's length-n table as the lexicographically first table extending 0^n and satisfying all QPC-1A constraints. Choose this canonical definition once, independently of any SAT solver. The table is recursive by finite exhaustive search. On the explicit unary-L scale consider the prefix-extension predicate: does a complete table of length L extend the given prefix and satisfy the planted-prefix and calibration constraints for every valid code ell<=L?

Given T and one predictor code, one can evaluate its two quantified circuits on all L free inputs using a polynomial number of fixed-level PH oracle queries on inputs of size poly(L); with k=0 all evaluations are ordinary polynomial time. Count C and e, and compare

    2^t(ell) * sum_{j=0}^e binom(C,j) >= 2^C

exactly as integers. The operands have O(L+log L) bits because C<=L and t(ell)=O(L+log L); a Pascal-triangle computation, or multiplicative recurrence, is polynomial in L. No entropy oracle or numerical precision assumption is needed.

Thus the bad-code predicate is in Sigma_(k+1)^P and the prefix-extension language in Sigma_(k+2)^P (for k=0 simply exists table forall code polynomial matrix). This is a fixed level for fixed k, not a uniform arbitrary-depth collapse. Greedy prefix selection needs L calls of polynomial explicit size. Therefore H_k belongs to E with a fixed Sigma_(k+2)^P oracle on this explicit scale, and

    P=NP => H_k in E.

Under P=NP all construction, writing of the table, and serial prefix selection cost 2^O(n), with a fixed but potentially collapse-dependent exponent. Space is at most time; no resource exponent is treated as independent of k or the collapse solver. This does not establish H_k in ordinary E unconditionally.

**Corollary QPC-1C.** For H_0, under P=NP every fixed compact PH semantic certificate scheme (certificate lengths and local checking time poly(n), fixed number of blocks) covers only n^O(1) inputs for every sufficiently large n. Indeed the two existence predicates are in fixed PH, collapse to P, and admit polynomial-size ordinary circuits with polynomial-bit encodings. Apply QPC-1B. The same holds for fixed finite coalitions; alternatively combine their predictors in one charged circuit. The prior H-star square-root coverage ceiling is thereby replaced by a polynomial ceiling for this different canonical table. This is an exact-soundness result, or a fixed conditional-error result by the entropy version. It cannot be appended without proof to the prior H-star definition.

A sound fixed compact PH scheme for H_0 with superpolynomial coverage infinitely often would consequently suffice for P != NP. More precisely, require a sequence n_j with log(max(2,coverage(n_j)))/log n_j -> infinity; an unbounded number of isolated examples is not enough. No such scheme is constructed.

**Important audit:** for H_k, a scheme already expressible by k-block quantified circuits with polynomial encoded size is excluded from superpolynomial sound coverage *unconditionally*, by the definition of H_k. It would be circular to propose proving that impossible coverage as a new separation route. The conditional target uses H_0 and a genuinely stronger fixed-PH verifier, whose conversion to ordinary circuits is the step depending on collapse.

## 6. Transfer QPC-1 to DLU's fixed universal mixed prefix

Assume P=NP, so H_k belongs to ordinary E. DLU-1 gives its fixed prefix i_L and binary-length acceptance bit a_m(y), where N=2^m+int(y). On a fixed positive-density tag cylinder, for every sufficiently large m, a_m equals H_k(x) for n=alpha*m+O(1) source bits x and ignores the remaining suffix; alpha>0 is fixed for this particular H_k and its time exponent. No common alpha independent of the collapse solver is asserted.

Consider a sound partial quantified predictor on the entire m-bit length block with at most k blocks per polarity, encoded length ell_m, and arbitrary nonuniform advice included in that length. The predictor may vary freely with m. Fix the hard tag and fix each unused suffix string in turn. The restricted predictor is a valid partial predictor for H_k at length n, with an encoding of length O(ell_m + m log m) (substitute constants and renumber free inputs, or store an explicit O(m log m)-bit restriction map). Use a fixed conventional encoding with this property. For a budget ell_m=2^(beta*m+o(m)) with beta<alpha, the restricted description fits within L=2^n eventually. By QPC-1B it covers at most O(n + ell_m + m log m) inputs of every such slice. Averaging the slices yields the conditional hard-tag covered fraction

    O((ell_m + m log m)/2^n)
       <= 2^(-(alpha-beta)*m+o(m)).

In particular a polynomial-in-m budget has coverage at most 2^(-alpha*m+O(log m)) inside that fixed tag cylinder. This quantitative exclusion applies to nonuniform two-block semantic circuits by taking k=2 and charging their complete encodings. Soundness is for the original semantic bit on the hard tag, not an assertion that a certificate is internally consistent. If a compact-source alternating verifier has total deterministic branch time, supplied code/advice, witness and challenge lengths at most N^(beta+o(1)), standard nearly linear machine-to-circuit simulation (Pippenger-Fischer [2]) on the compact source gives a corresponding quantified circuit of encoded length 2^(beta*m+o(m)), using a fixed outer ceiling N<2^(m+1) and exact clock predicates. Under that premise the same hard-tag bound applies. If the implementation has extra preprocessing or a different simulation overhead, substitute its true exponent.

Unlike DLU-1's total-prediction lower bound, this is a partial-admission bound measured directly in the encoded quantified circuit budget, without a gamma^k exponent inflation from determinizing each predictor. Collapse is still used once to put the canonical H_k into E and thus into DLU. The hard tag is fixed, not a varying bad instance at each m. An aggregate coverage guarantee that may ignore this fixed cylinder does not contradict the result. The actual eventual-acceptance self-prefix may have no connection to the tag; the mixed-prefix barrier is not a proof against SV-1.

## 7. Reproducible finite check

The following Python 3 check was executed for the exact discrete calibration inequality. It is not a proof of the asymptotic results; those follow from the arguments above.

```python
from math import comb
from fractions import Fraction
checks = 0
for C in range(65):
    sums, v = [], 0
    for e in range(C + 1):
        v += comb(C, e)
        sums.append(v)
    for t in range(1, 81):
        bad = sum(comb(C, e) for e, z in enumerate(sums)
                  if (z << t) < (1 << C))
        assert (bad << t) <= (1 << C), (C, t, bad)
        checks += 1
budget = sum(Fraction(1, 1 << (2 * ell.bit_length() + 4))
             for ell in range(1, 100001))
assert budget < Fraction(1, 16)
print(checks, float(budget))
```

Observed: 5,200 exact checks passed; partial weighted union sum 0.031249648545781383 (below the analytic full sum 1/32). The identity ceil(log2(ell+1))=ell.bit_length() holds for positive integer ell.

## 8. Audit and next experiment

* BIA-1A is an unconditional fixed-clock immunity construction in E. The explicit compact length embedding is unconditional. BIA-1B is unconditional for deterministic uniform recognizers. BIA-1C is conditional on collapse; BIA-COVER is an open sufficient hypothesis. Neither requires preserving history values or reproducing an entire accepting computation.
* QPC-1A/B is an unconditional finite-table existence and description-length theorem. Canonical H_k is recursive unconditionally. Its E bound, compact PH ceiling for H_0, and hard-tag transfer to DLU use P=NP. QPC-1 also excludes quantified predictors directly for H_k, independent of collapse, so one must not confuse that unconditional prohibition with the conditional H_0 target.
* H_0/H_k are new canonical choices. No asserted improvement is attached to an old truth table without reproving its properties. BIA-1 is a different fixed E language and mixed prefix, not an identification with H_0 or DLU's universal row.
* The time bounds are bit-machine bounds. Source strings for the derived immunity decider have length n, source length integers have O(n) bits, and certificate lengths and local clocks are exponentially large in n but subcritical in N. On an ordinary tape model the accessible advice prefix is bounded by the clock (SAC-1). A resident explicit index contributes to cumulative memory under the occupied-bit convention. No unproved CM, communication, space or circuit-move transfer to SAT is used. Witness discovery is not assumed; certificate existence is the relevant cost. No hidden unary source scan occurs in the derived compact decider.
* Primary literature audit: the fixed-exponent premise of Murray-Williams [3] is stronger than P=NP's per-language exponents and does not supply these witnesses. Ren-Williams [4] obtains near-maximum circuit lower bounds for E with promise-MA queries and one advice bit, not for ordinary E unconditionally; it does not establish BIA-COVER or canonical H_k in E. Quasilinear reductions [5] justify the matched IHD exponent, or use the fixed unary-clock language exponent gamma. UWI-1's program portfolio and RCA/TUA's source-aware avoidance require actual witness/replay and acquisition bounds. Neither authenticates an arbitrary claimed semantic bit.
* Relativization/algebrization: the immunity argument is a classical diagonalization and its appropriately relativized form survives with oracle access; the collapse simulation has a unary-clock analogue for relativized NP. Counting ordinary circuit descriptions does not create an ordinary-E hard table absent the acquisition premise. We have not established a nonrelativizing or nonalgebrizing closing mechanism. No natural-proofs or cryptographic premise is invoked.
* Next experiment: try exact source-aware semantic invariants for the specifically constructed H (priority-stage commitments), rather than full-history reconstruction. A valid fast proof must authenticate that earlier requirements did not reserve a lexicographically earlier accepted string, and that the relevant machine clock was obeyed. A proposed cheap first-hit certificate must account for all these negative comparisons, not merely exhibit a chosen witness. In particular a proof of either polarity on infinitely many canonical lengths with N^o(1) resources and at most two blocks would cross BIA-1C. Also investigate whether H_0's prefix-selection structure admits a fixed PH scheme with more than polynomial coverage without supplying its full exponential table. These are open targets, not expected automatic consequences of lexicographic choice.

No root README, other track files, or schedules changed. Handoff to synthesis: BIA-COVER is a single mixed-prefix, sparse-coverage alternative to the eventually-accepting SV-1 contract. QPC-1 gives an encoding-length rather than square-root coverage obstruction and supports nonuniform quantified partial admission on a hard DLU tag.

## References

1. E. Mayordomo, [Almost every set in exponential time is P-bi-immune](https://doi.org/10.1016/0304-3975(94)00023-C), Theoretical Computer Science. The classical resource-bounded measure result concerns P-bi-immunity in E; the fixed-clock constructive lemma above is proved explicitly rather than inferred from that statement.
2. N. Pippenger and M. J. Fischer, [Relations among complexity measures](https://doi.org/10.1145/322123.322138), JACM 1979, 26:361–381. One-dimensional tape computations have O(T log T)-size combinational simulations.
3. C. D. Murray and R. R. Williams, [Circuit lower bounds for nondeterministic quasi-polytime from a new easy witness lemma](https://doi.org/10.1137/18M1195887), SIAM Journal on Computing 2020; [ECCC TR17-188](https://eccc.weizmann.ac.il/report/2017/188/).
4. H. Ren and R. Williams, [Near-maximum circuit lower bounds for exponential time with Merlin-Arthur queries](https://eccc.weizmann.ac.il/report/2026/118/), ECCC TR26-118, revision 1, July 12, 2026. Abstract and class/advice hypotheses checked.
5. C. P. Schnorr, [Satisfiability is quasilinear complete in NQL](https://www.khoury.northeastern.edu/~viola/classes/papers/Schnorr-SatNQL.pdf), JACM 1978.
6. T. Baker, J. Gill and R. Solovay, [Relativizations of the P =? NP question](https://doi.org/10.1137/0204037), SIAM Journal on Computing 1975.
7. J. H. Lutz and E. Mayordomo, [Measure, stochasticity, and the density of hard languages](https://doi.org/10.1137/S0097539792237498), SIAM Journal on Computing. Context for resource-bounded stochasticity, not used to infer an unproved circuit bound.
