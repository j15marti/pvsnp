# Polarity-aligned cylinder diagonalization (PACD-1): a single-slowdown density frontier

**December 10, 2026. Proof integration, iteration 1.** Status: unconditional diagonal obstruction for sound nondeterministic admissions to a co-nondeterministic source; conditional two-block density obstruction under NP=coNP; a new sufficient contraction contract, not a separation proof. This is a source-family refinement of the classical no-complementary-speedup diagonal, not a new claim of priority for the hierarchy principle.

## 1. Audit of the current frontier and agent notes

Read the [curated README](../../../README.md) (reviewed blob 6a2190638200afc0974b97ae194804ec5384ef6a), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842), and [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f). Four new agent notes were available:

| Note | Integrated result and scope |
|---|---|
| [CRF-1](../01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md) | A compact finite arithmetic cylinder sentence enables one existential proof check. For a deterministic source under P=NP, max(1,gamma k b)<d-1 excludes proofs of length N^b for a fixed sound checker of exponent k. A uniform eventual-cylinder theorem need not be provable in the same theory. |
| [DSA-1](../02_epsilon_contraction/2026-12-10_discounted_separator_amplification.md) | The optimistic multilevel raw separator capacity is S_k=sum_i gamma^(-(2i-1))+gamma^(-2k); optimum normalized simulation ceiling is 1/S_k. Constant local compression or divergent harmonic local epsilon does not imply retained global contraction. This is an accounting obstruction, not an unrestricted lower bound. |
| [SAC-1](../04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md) | An ordinary sequential Q-step decoder cannot reach past O(Q) index bits; exact history-address circuit size and sequential lookup time agree in their polynomial exponents by standard circuit simulations. Do not import free RAM lookup or combine separate time- and space-efficient evaluators. |
| [PSE-1](../05_magnification_witnesses/2026-12-10_periodic_splice_entropy_cm.md) | Exact periodic splice entropy yields Omega(N s log s) expected CM for deterministic one-pass MCSP[s] on periodic YES inputs, with all cuts on the same executions. At s=(log N)^2 this is still N polylog N. A lower bound excluding every N polylog N CM envelope would suffice under the existing short-prefix maintenance theorem; this is not proved. |

I independently checked the central exponent calculations, CRF's soundness diagonal, the sequential prefix truncation argument, and the PSE splice chain-rule proof. The four results are compatible but do not imply one another. In particular, CRF's proof-length theorem must not be interpreted as a lower bound for ordinary propositional proofs of an O(log N)-size formula. PSE's periodic input family itself has an easy periodicity test and cannot supply a superpolylogarithmic time factor by its entropy alone. The algebraic track had no published directory at the time of the repository listing; no result is attributed to it. This review is mathematical inspection, not independent formal certification.

## 2. Move the diagonal into the correct complementary polarity

The current semantic manuscript has two distinct strengths:

* A deterministic source gives a positive-density missed cylinder, but a two-block admission under P=NP costs gamma^2 a.
* A nondeterministic hierarchy-hard source can retain the outer guess under NP=coNP, costing gamma a, but the previous hierarchy argument requires coverage on all sufficiently large accepted inputs and does not give a missed positive-density cylinder.

One can obtain the single slowdown **and** the density conclusion by selecting a co-nondeterministic source. It is important that this is a different decision problem, with universal acceptance (no accepting computation branch of the simulated machine). It is directly a bounded UNSAT/refutation problem, not the existence of one accepting history.

All time bounds are in an ordinary fixed finite-alphabet multitape model. Let p range over a prefix-free effective coding of ordinary nondeterministic machines in a common tape model. General fixed machines can first be simulated in this model with at most quasilinear overhead, or one can use the equivalent common-tape definition throughout. N is the full input bit length. Fix integer d>=3. Define U_d as the following nondeterministic clocked simulator:

1. Parse p from the complete input x, requiring |p|<=floor(log_2 N). On a malformed input accept, by convention.
2. On a valid input, simulate one nondeterministically selected branch of the encoded M_p on the **entire** x for at most N^(d-1) simulated steps. Accept iff that branch reaches an accepting halt within the clock. Reject on branch timeout.
3. All branches halt. Parsing, clocks and interpreting a code of at most logarithmic length cost at most polylogarithmic overhead per simulated step in the chosen common-tape encoding.

Thus U_d runs in O(N^d) on every branch. Write C_d = complement of L(U_d). On a valid input C_d(x)=1 exactly when no branch of M_p accepts within the clock. Hence C_d belongs to coNTIME(O(N^d)) and to coNP, without any collapse assumption. No oracle is involved. There is no restriction on source working space other than what follows from the actual branch clock.

**Theorem PACD-1A (unconditional co-source density obstruction).** Fix any uniform nondeterministic machine A, sound for C_d in the sense L(A) subset C_d. Suppose every branch of A halts within O(N^(u+o(1))) with u<d-1. Then there is a fixed prefix p* and N0 such that for every N>=N0 and all x in X_N={p*y: |x|=N},

    C_d(x)=1 and A(x)=0 (no accepting A branch).

In particular the fraction of all inputs missed is at least 2^(-|p*|)>0 at every sufficiently large length, as is the fraction of accepted inputs missed.

Proof: take p* to be the code of A in the common-tape representation. The fixed strict exponent gap absorbs conversion overhead and machine-dependent constants, uniformly over all x of length N and every branch. For sufficiently large N the permitted code length includes p*, and the simulator sees every accepting branch of A if one exists. Therefore C_d(x)=1-A(x) as language-membership bits throughout this cylinder. Soundness implies A(x)=1 -> C_d(x)=1, so A(x)=1 is impossible; hence A=0 and C_d=1. The fraction follows by counting the suffixes. QED.

A finite coalition of sound nondeterministic admissions with strict gap is handled by an initial nondeterministic choice of member, with the maximum exponent. This is a one-way sound partial classification result. The hard cylinder itself is a simple language; it is not a lower bound for recognizing a fixed prefix, and the theorem is not a claim that coNP is outside NP. It refines the familiar complementary time-hierarchy proof [1] into a certificate-coverage obstruction. It does not prove an unconditional same-polarity nondeterministic hierarchy statement.

## 3. A single-slowdown positive-density theorem under NP=coNP

Suppose there is a fixed uniform sound two-block semantic admission for C_d of the form

    A_d(x) = exists w (|w|<=B(N)) forall j (|j|<=J(N)): V_d(x,w,j)=1.

Here V_d is deterministic and clocked for all candidates. Its semantics may be relational, e.g. authenticated refutation identities, not exact value recovery. Soundness means A_d(x)=1 -> no accepting branch of U_d(x), not merely existence of a rejecting branch. Let B=N^(b+o(1)), J=N^(h+o(1)), and V_d have charged branch time N^(q+o(1)); source and witness setup are charged. Define a=max(1,b,h,q). No index acquisition algorithm is required: the witness is existentially guessed. No syntactically supplied arbitrary replacement source is trusted.

Assume NP=coNP. There is a fixed gamma>=1, independent of d, a and V_d, with co-nondeterministic time t simulated nondeterministically in t^(gamma+o(1)) when the input and clock size are charged. This follows using the coNP language of *no accepting branch* of an ordinary machine with an explicitly unary clock, whose fixed NP decider exists under the assumption. Strict polynomial slack and constructible rounded clocks can replace all subpolynomial envelopes.

For fixed x,w, a co-nondeterministic machine chooses j universally and checks V_d. Its time including input/witness lengths is N^(a+o(1)). The fixed unary-clock language then has a nondeterministic simulation in N^(gamma a+o(1)). Guess w and retain the outer existential guess. Thus A_d has an ordinary nondeterministic decider with exponent at most gamma a.

**Theorem PACD-1B.** Under NP=coNP, if gamma a<d-1, every such fixed sound two-block admission misses one fixed positive-density cylinder of accepted inputs of C_d at all sufficiently large lengths.

Proof: apply PACD-1A to the above nondeterministic admission decider, with fixed exponent slack if needed. QED.

The contrast with the current manuscript is exact:

| Source / proof goal | Admission cost under collapse | Guaranteed missed coverage |
|---|---|---|
| Deterministic diagonal D_d | gamma^2 a under P=NP | Fixed positive-density cylinder if gamma^2 a<d-1 |
| Nondeterministic hierarchy-hard source | gamma a under NP=coNP | Failure of all-length complete coverage if gamma a<d |
| Co-nondeterministic diagonal C_d (this note) | gamma a under NP=coNP | Fixed positive-density cylinder if gamma a<d-1 |

The source polarity changes. In particular it would be false to certify C_d by one rejecting branch: a nondeterministic machine that chooses between an accepting halt and a rejecting halt is a counterexample. The two-block verifier must prove universal rejection soundly. This cannot be derived for free from IHD's accepting-history certificates. The result is useful because a sound UNSAT/refutation certificate may avoid reconstructing arbitrary hard intermediate truth tables, not because a general compact refutation format has been found.

## 4. Sequential lookup and source-width refinement

Apply SAC-1 to the *witness input tape of the entire deterministic branch verifier* V_d. Suppose each independent invocation starts its index head at the left endmarker, with separate source and challenge tapes, and no free length register, prepositioned heads, random access or persistent state. Require that the set of universal challenges depends only on the source parameters, not on an inaccessible witness suffix. Permit any finite witness string, with its validity/format tested by V_d itself.

In q-time (Q actual transitions), the verifier cannot read more than Q+1 witness bits. Truncating after Q+1 preserves all branch outcomes simultaneously by induction on the transitions, even for the same large set of challenges. Hence existence of an arbitrarily long witness giving a valid certificate is equivalent to existence of a witness of length at most Q+1, up to fixed alphabet/tape constants. If a certificate format requires a particular length, the truncated string must still be eligible or the truncation is not justified. For the arbitrary finite-string input convention just specified it is eligible. Header bits are charged and no hidden length is supplied.

For that convention, PACD-1B has a lookup-only version with a=max(1,h,q). If challenge length is also bounded by Q (or addresses have O(log N) bits), the exponent is max(1,q). This is an existential equivalence, not an efficient constructor. On a random-access machine the cutoff fails; a table with direct addressing is the hostile control. This extension is for two-block semantic verifiers, not a claim that their certificates are equivalent to exact history-address circuits.

## 5. Compact finite co-cylinder proofs: a necessary correction to FCPC

Let Phi_co(d,p,N) be the canonical finite arithmetic statement that every N-bit x beginning with p belongs to C_d. It names the real clocked U_d and its complete bounded branch semantics. With binary numerals the formula is O_d(log N+|p|) symbols. Its truth entails a finite exhaustive verification of all suffixes and all nondeterministic branches. Thus every true such sentence has some PA proof (enumerate finite branches and their computations); no efficient proof is asserted.

Take any fixed sound theory T extending PA, with deterministic explicit proof checker time O((|proof|+|sentence|)^k), k fixed. Define A^fin on x by reading p,N, constructing Phi_co, guessing a proof of length <=floor(N^b), and accepting iff the proof checks. This is nondeterministic, with exponent max(1,kb) including the input scan, guessing, and checking. Soundness for these sentences gives L(A^fin) subset C_d. PACD-1A therefore proves, **without assuming P=NP or NP=coNP**, that when max(1,kb)<d-1 there is a fixed eventual accepting cylinder whose finite sentences all have T proofs but none of length <=floor(N^b) at sufficiently large N.

This yields an unconditional obstruction to transplanting CRF's FCPC-1 conjecture from D_d to C_d with an ordinary deterministic proof checker. The naive one-block version on the co-source is already false: for any fixed T,k, choose d large enough relative to an asserted g(d)=o(d), then the theorem contradicts infinitely-often small explicit proofs on every eventual cylinder. This is not a separation result. It is a design constraint. The viable new target must have genuinely two-block admission or a different source; merely changing the source polarity and retaining one-block proof checks cannot close P vs NP.

A two-block certificate for the compact sentence can use the same source binding, and apply the single slowdown only after the O~(N) prefix/length extraction. If witness length, challenge length, and verification time on the compact instance are N^(b+o(1)), N^(h+o(1)), N^(q+o(1)), respectively, the admitted NTM has exponent

    u = max(1, gamma max(b,h,q)),

with small fixed slack and a polylogarithmic compact-input floor (if all exponents vanish, take arbitrarily small fixed slack). The unary clock writes and complete compact input are paid. This is strictly an optimization for whole-cylinder sentences, not arbitrary per-input certificates.

No ordinary Cook-Reckhow theorem says these compact arithmetic formulas have short proofs. The explicit propositional encoding of a bounded counterexample computation can instead be generated on the N^(d-1) or larger scale after charging the model conversion [2,3]. Polynomially bounded propositional proofs under NP=coNP then have lengths polynomial in that expanded formula, with no sublinear-in-d exponent guarantee. A single accepting or rejecting path cannot certify the absence of all accepting branches. No same-system soundness axiom is inserted.

## 6. The revised retained-epsilon contract (CO-SACL)

For an unbounded set of fixed integer d, suppose sound uniform two-block admissions for the actual C_d exist with final charged exponent a_J satisfying

    a_J <= kappa*d*prod_{i=1}^J(1-epsilon_i) + K_J,
    0<=epsilon_i<1, sum_i epsilon_i=infinity,

where kappa is fixed, the compression schedule is independent of d, and every finite K_J is independent of d. For each chosen finite J,d require a single fixed verifier across lengths and a common infinite sequence of lengths on which its missed accepting-input density tends to zero. All dependencies, including source-binding and the lengths of universal challenges, must be within a_J. This is a guarantee on the final global admission, not separate good local witnesses for each challenge. Equivalently one may seek a single sound two-block verifier with sublinear charged exponent g(d)=o(d) and the same coverage for unbounded d. The two formulations are sufficient alternatives, not asserted equivalent as recursive constructions.

**Corollary. CO-SACL implies NP!=coNP, hence P!=NP.** Assume NP=coNP and fix its unary-clock slowdown gamma. Choose finite J so gamma*kappa*prod(1-epsilon_i)<1/2. Then choose sufficiently large fixed d from the unbounded set with gamma K_J+1<d/2. With strict slack, gamma a_J<d-1. PACD-1B provides a missed cylinder of fixed positive density at every sufficiently large length. This contradicts the required coverage on the same verifier and infinite sequence. QED.

For example at a hypothetical common gamma=5 and kappa=1, ignoring additive overhead, the needed retained proportional coefficient is <1/5, not <1/25 as on the deterministic two-block route. Constant 10% contraction needs 16 iterations for the former strict crossing, 31 for the latter. With additive overhead choose d with margin after the iteration count is fixed. The comparison is not a claimed numerical improvement for the identical source or same slowdown solver.

DSA-1 warns that local nested split discounts do not establish the displayed recurrence. SAC-1 says a huge sequential index does not buy free lookup. CRF-1 warns that adding a same-system reflection axiom changes the verifier. PSE-1 provides a separate exact streaming lower bound but not the needed superpolylogarithmic computational cost. In particular none of these imply CO-SACL.

## 7. Resource and barrier ledger

* Source generation and simulation are real ordinary computations with branch clock O(N^d); universal simulation overhead is paid by the strict exponent margin. A_d is an NP admission *language*, not an actual deterministic fast algorithm unless P=NP is additionally assumed. Witness guessing and the unary-clock construction/verification are charged. The final source is fixed before the admission code is selected; the missed prefix depends on the verifier, not conversely.
* Peak space on a local-write branch is at most O(T) work bits (O(T+N) if the retained input is charged). A materialized B-bit witness uses its occupied bit capacity and keeping it resident for R steps costs at least BR in the full-footprint CM convention. CM on a fixed branch is bounded above by O(T*(T+N)) with this convention. No multiplication of unrelated maxima is used. Read-only input work-space conventions must be kept distinct. Communication counts actual copied bits, including unary clock and witness; no independent information lower bound follows from the branch count. An existentially supplied witness is not a precomputed free uniform algorithm.
* The admission bound is nondeterministic time. Do not turn it into a deterministic circuit of that size; a deterministic time-to-circuit simulation applies only to a specified actual deterministic realization. All semantic index circuit descriptions and auxiliary proof rules must be charged.
* This complementary-polarity diagonal is a classical argument, and by itself relativizes under suitable oracle machine/certificate conventions. It does not overcome relativization or algebrization. A future proof of CO-SACL would need a genuinely ordinary-machine nonrelativizing ingredient. No ETH/SETH or assumed circuit lower bound is used.

## 8. Next constructive experiment

Use the compact co-cylinder counterexample verifier (guess suffix and accepting branch) as a source-bound circuit, and test a refutation representation with global existential relational summaries and a single universal local identity check. The aim is **not** to certify a rejecting branch. It is to prove no accepting branch exists without materializing all configurations or hard intermediate outputs. A viable compression must reduce the final two-block verifier's charged exponent below (d-1)/gamma on the self-selected prefix, with missed density tending to zero or the stronger all-eventual-cylinder condition. Test on the simple mixed accept/reject branch example first, then on actual universal simulator code. Check whether algebraic certificates require an explicit exponentially expanded input, uncharged PIT, or a new unproved proof-system size bound. If so retain the counterexample, rather than calling it contraction. The independent MCSP CM target remains useful if a genuinely computational update lower bound can be established.

P versus NP remains open. CO-SACL is unproved. The co-source change obtains a stronger conditional coverage theorem but is not an unconditional semantic compression construction.

## References

1. R. Williams, *Alternation-Trading Proofs, Linear Programming, and Lower Bounds*, ACM Transactions on Computation Theory (2013), [author manuscript](https://people.csail.mit.edu/rrw/automated-lbs.pdf); see also his [thesis](https://people.csail.mit.edu/rrw/thesis.pdf), §5.1.1, on no complementary speedup. The cylinder strengthening above is an elementary specialization of that diagonal approach, not a new hierarchy principle.
2. S. A. Cook and R. A. Reckhow, *The Relative Efficiency of Propositional Proof Systems*, JSL 44 (1979), 36–50, [author copy](https://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf). Distinguish polynomially bounded explicit propositional systems from succinct arithmetic certificates.
3. C.-P. Schnorr, *Satisfiability is quasilinear complete in NQL*, JACM 25 (1978), 136–145, https://doi.org/10.1145/322047.322060. No numerical identification of the collapse exponent with RAM SAT time is required here.
4. J. Krajicek and P. Pudlak, *Propositional proof systems, the consistency of first order theories and the complexity of computations*, JSL 54 (1989), 1063–1079, https://doi.org/10.2307/2274765. Finite reflection/proof-length context, not a theorem of CO-SACL.
5. N. Pippenger and M. J. Fischer, *Relations Among Complexity Measures*, JACM 26 (1979), 361–381, https://doi.org/10.1145/322123.322138. See SAC-1 for the scoped time-to-circuit transfer.
6. D. M. McKay, C. D. Murray and R. R. Williams, *Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes*, STOC 2019, https://doi.org/10.1145/3313276.3316396. See PSE-1 for the independently scoped CM target.
