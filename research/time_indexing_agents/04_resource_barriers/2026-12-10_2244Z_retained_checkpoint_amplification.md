# Retained checkpoint amplification (RCA-1): a cumulative-memory forbidden region

**2026-12-10, resource-barriers iteration 4.** Status: new derivation of a joint polynomial resource exclusion on the specified ordinary machine model, subject to independent review. No assertion of literature priority or P versus NP resolution.

## 1. Intake and model

Reviewed the [current README](../../../README.md) (blob f36674171ac4d56255e1c17740b445e83eef5cbf), [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f), [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), and [SCM-1](2026-12-10_2144Z_cumulative_memory_shifted_checkpoint.md). The latest integrated RMA/TCR/IPR findings preserve the need for a genuinely subcritical semantic verifier. The present construction is independent of PCPs, algebraic assumptions, restricted proof systems and hard-circuit conjectures.

Use SCM-1's bounded-word random-access model: read-only input, finite instruction set, O(log n)-bit words at each fixed polynomial scale, polynomially addressed work memory, initially blank/default zero, explicit accounting of all mutable state (including addresses and allocation metadata), and no free mutable external storage. Footprint counts charged occupied work words, with at least one unit each step; the bit version differs by polylog factors. A full snapshot can be encoded as a sparse dictionary plus registers and control in soft-O(1+s_t) bits. Let CM(A,x)=sum_t max(1,s_t), so T<=CM. The SAT input length n is encoded bits, not the number of variables. Work memory excludes the actual read-only input, not the cost of reading it. This distinction is crucial at recursive stages: earlier witnesses are genuinely guessed and held as part of the next stage's input, not supplied as uncharged advice.

Hypotheses for the joint exclusion:

* An exact deterministic SAT algorithm has uniform worst-case work CM <= n^(mu+o(1)).
* A possibly different exact co-nondeterministic SAT algorithm runs in time <= n^(alpha+o(1)) on every branch, with alpha,mu>=1.
* Both use compatible ordinary bounded-word random-access models, admitting nondeterministic quasilinear simulation on multitape Turing machines. Deterministic RAM-to-multitape time preservation is NOT assumed.

All inequalities used for refutation are strict and can absorb fixed rational slack; fix depth, machine, and clock exponents before the input-length limit.

## 2. Uniform CM slowdown for a fixed co-nondeterministic predicate

**Lemma RCA-1A.** Let P(x,w) have a co-nondeterministic multitape test of time N^(a+o(1)) on complete inputs (x,w) of total length <= N^(a+o(1)), where N=|x| is marked in the encoding. If the deterministic SAT CM hypothesis holds, then there is a deterministic RAM decider of P on this original scale with work CM <= N^(mu*a+o(1)).

Proof. Negate P, which has an ordinary nondeterministic time-N^a test. Pad its input virtually to a constructible ceiling of the full running time and input length. Include delimiters and a length field to identify actual data; the rest is zero padding. Apply the local quasilinear Cook--Levin construction used in FLMV [1, Theorems 3.1, 3.3, 3.4]. The virtual formula has encoded length N^(a+o(1)). Its bit accessor uses polylogarithmic time and workspace, including random access to the actual input and virtual padding. The formula is not materialized. Run the deterministic SAT algorithm and complement the result. Each step of the solver is simulated by polylogarithmically many steps, with the original solver's live work state plus polylogarithmic extra address/generator state. Thus the sum of work footprints increases by at most a polylog factor; time is already bounded by CM. Initial setup uses at most polylog work space plus the same allowable bound, not a full copied formula. Earlier witness segments are read-only data on this *subroutine's input*; their creation and handling are charged at the outer quantified stage. This is the same local reduction as SCM-1, now applied repeatedly to fixed predicates rather than just the initial source. For RAM violation predicates first use the nondeterministic trace/sorting simulation (FLMV Theorem 3.3) and apply the ordinary multitape reduction. QED.

**Important:** a deterministic explicit reduction materializing N^a bits could cost N^(2a) work CM and would invalidate the iteration. The on-demand accessor, and the distinction between input storage and work storage, are necessary.

## 3. Fixed witness-budget induction

**Theorem RCA-1B (finite-depth two-block contraction).** For any fixed co-nondeterministic source K of time N^(d+o(1)), choose b>=1 and define

    a_0 = d,
    a_(j+1) = max(b, 1, mu*a_j - b).

For a fixed finite number J of stages, the CM hypothesis gives an exact representation

    x in K iff exists w_1,...,w_J : P_J(x,w_1,...,w_J),

where every w_i has length at most N^(b+o(1)), and P_J is a co-nondeterministic predicate of time N^(a_J+o(1)), including the entire accumulated input. This has the same effective two quantifier blocks as SCM-1. Equivalently use a universal choice of the bits of a clocked nondeterministic violation computation and deterministic simulation of that computation, with ordinary near-linear-in-clock bookkeeping on tapes (nondeterministic choices supplied sequentially). The universal block need not remain logarithmic in length. No choice depends on a preceding universal challenge.

Proof. P_0=K. Suppose the claim holds at stage j. Lemma RCA-1A yields a deterministic CM-N^(mu*a_j+o(1)) decider for P_j on all complete candidate inputs (including malformed certificates). Apply SCM-1B to this deterministic decider, with replay length L=N^(max(0,mu*a_j-b)+o(1)). The shifted-residue averaging produces a certificate of length soft-O(1+CM/L)<=N^(b+o(1)). If mu*a_j<b use replay length 1 and allow the budget b. Each local violation can be checked nondeterministically in soft-O(N+total earlier witness length+new witness length+L), via the RAM snapshot checker and sorted trace validation. Hence the new no-violation predicate P_(j+1) is co-nondeterministic with exponent max(1,b,mu*a_j-b). Source binding, legality of headers, all snapshots and the final accept decision are enforced exactly as in SCM-1B. For each fixed earlier tuple, P_j is true iff there exists a new certificate for the correct accepting deterministic run. Therefore the new existential guess is appended to the *existing existential block*. No existential choice following a universal challenge is moved in front of it: the previous entire universal predicate has been decided by the fixed deterministic solver and replaced by an exact existential/universal description. The total length of all J certificates is J*N^(b+o(1)), still exponent b for fixed J. Pad every segment to a declared ceiling to make random access to concatenated inputs well defined and charge length fields. The source and all old certificates are copied/scanned by the local violation verifier as needed, so no reading floor is discarded. QED.

Only the final co-nondeterministic predicate is eliminated using the second hypothesis. Guess the full tuple, reduce its violation predicate to explicit SAT at size N^(a_J+o(1)), and run the complement of the co-nondeterministic SAT solver, yielding an ordinary nondeterministic time N^(alpha*a_J+o(1)) decider of K. The explicit formula is now permissible because the target bound is time, not preservation of work CM. Use the nondeterministic quasilinear RAM-to-tape simulation where needed; all branches are clocked. All steps are exact, even on nonmembers.

## 4. Amplified exclusion

**Theorem RCA-1C.** Under the two model-matched SAT resource hypotheses in Section 1,

    alpha*(mu-1) >= 1.

This rules out the simultaneous resource bounds unconditionally (not conditional on P=NP). It does not rule out all polynomial exponents.

Proof. Suppose alpha*(mu-1)<1. Choose rational beta strictly between mu-1 and 1/alpha, with beta>0. For sufficiently large fixed integer d let b=beta*d>=1. The normalized recurrence h_j=a_j/d becomes

    h_0=1,
    h_(j+1)=max(beta, mu*h_j-beta).

For mu>1, the untruncated recurrence has the closed form

    h_j = mu^j*(1-beta/(mu-1)) + beta/(mu-1).

Since beta>mu-1 its leading coefficient is negative. It reaches the floor beta after finitely many stages, and the floor is stable because the assumed inequality implies mu<2. For mu=1 subtract beta each step until reaching beta. Thus some fixed J, depending on the exponents but not N, satisfies h_J=beta. Use strict slack in mu, alpha and the clocks: choose slightly larger rational exponents with alpha*beta<1 and beta>mu-1 still true. Increase d if necessary to make the final simulation exponent alpha*beta*d<d-1. Apply RCA-1B to the PACD co-source C_d. Its exact nondeterministic admission has time exponent strictly below d-1, contradicting PACD-1A on the self-encoded cylinder. Equivalently the inclusion for every fixed co-nondeterministic time class contradicts complementary time diagonalization [1, Theorem 2.1]. QED.

**Corollary.** Any uniform deterministic SAT work-CM exponent mu must be at least the golden ratio phi=(1+sqrt(5))/2=1.6180339887..., because its own deterministic time is at most CM and determinism is a special case of co-nondeterminism. Set alpha=mu in RCA-1C. The earlier SCM-1C yielded only mu>=sqrt(2). More generally for a separate deterministic time exponent c the necessary inequality is c*(mu-1)>=1. The gain over alpha*mu>=2 is strict for alpha>1; equality of the new bound is not ruled out.

Example: alpha=mu=1.6 is allowed by the one-stage SCM bound (product 2.56), but excluded here. Set beta=0.61. The h sequence is 1, .99, .974, .9484, .90744, .841904, .7370464, .61, with floor reached at J=7. Final normalized exponent=1.6*.61=.976. A sufficiently large d absorbs the clock loss and fixed slack. This is an exponent calculation, not empirical evidence about real SAT implementations.

## 5. Exact frontier of this accounting rule, and hostile controls

For 1<=mu<2, optimizing the fixed total witness cap beta after J rounds gives the normalized bound

    f_J(mu) = mu^J / (1 + sum_(i=0)^(J-1) mu^i).

Indeed before truncation h_J=mu^J-beta*sum_(i=0)^(J-1)mu^i; balance it against beta. At this optimum the sequence decreases to the floor exactly at step J, so earlier truncation cannot improve it. For beta smaller, the affine expression at J is larger than the balanced value; for beta larger, the retained witness floor itself is larger. If individual stages use different caps beta_i<=beta, their recurrence upper envelopes cannot improve over assigning beta at every step under this same accounting rule. For mu=1, f_J=1/(J+1); for 1<mu<2, f_J decreases to mu-1. At J=1 f_1=mu/2, recovering SCM-1. This is an optimization of the stipulated proof rule, not a lower bound on all possible certificates.

When mu>=2, max(b_j,mu*a_j-b_j)>=mu*a_j/2>=a_j for each stage, even if b_j varies. No repeated improvement can be inferred. When 1<mu<2, the limiting normalized cost mu-1 remains positive: the finite-round gain is not the unrestricted retained epsilon conjecture CO-SACL. In particular beta cannot be sent to zero for a fixed mu>1 merely by increasing J. This is an exact obstruction for this recurrence; it does not exclude stronger semantic rules.

A tempting but invalid stronger calculation is to repeatedly take square roots of CM while discarding old checkpoints. For a materialized outer witness of B bits, any final simulation pays for generating those B bits; on a sequential machine it also pays to read the bits it needs. Iterating balanced one-shot certificates cannot simply replace their accumulated length with the latest, smaller bound. RCA-1B retains the full fixed witness cap, and therefore exposes the plateau rather than hiding it.

Further hostile control: a deterministic machine with large output can deliberately run constant-width counting steps, or materialize a hard truth table and discard it before returning a constant. Its actual history may be expensive while the decision has a trivial certificate. No exact-history circuit lower bound is transferred to arbitrary semantic certificates here.

## 6. Mandatory Williams audit

* **Alternation trading / positive space.** For a common deterministic SAT solver in time n^c and peak work space n^s, CM<=n^(c+s+o(1)); our theorem gives c*(c+s-1)>=1. In the subpolynomial-space limit it gives only c>=phi, weaker than Williams's 2cos(pi/7) bound [2]. Use the exact Buss--Williams master criterion in its stated domain (1<c<2, 0<s<1, useful seed regime c+s<2): their Definition 7.11 and Theorem 9.18 use an ABE-achievable triple (m,v,l) with c*m*s<1 and rho=c*(c+l*s)*v/(c+s)<1. Such a triple is equivalent to a refutation in that formal system; it is not an equivalence for existence of a SAT algorithm. The seed is (1,c+s-1,1). The classical subpolynomial-space ceiling is 2cos(pi/7). These peak-space inequalities and the new CM inequality are jointly applicable only when the corresponding algorithm hypotheses hold in the same model. The new theorem is about cumulative memory, not a claimed improvement of the Williams peak-space constant. For positive s the exact master criterion should be used rather than a fitted endpoint curve. The CM variable is not the peak-space exponent or the triple parameter m.
* **Algorithms to circuit lower bounds.** Williams [3, Theorem 1.1 of the author manuscript] shows that a superpolynomial saving over 2^k, up to polynomial size factors, for general Circuit-SAT on k inputs and k^r gates for every fixed r implies NEXP not contained in P/poly. Its co-nondeterministic variant is also included. A polynomial-time general Circuit-SAT algorithm would meet this hypothesis; the conclusion is compatible with P=NP. The stronger savings hypothesis of Theorem 1.2 gives exponential-size bounds for a language in E^NP, not a lower bound for every P language. Williams's ACC result [4] is unconditional for that restricted class, with fixed depth and modulus and corresponding size/savings parameters, not for arbitrary Boolean circuits. None supplies mandatory recovery of intermediate circuit values in an arbitrary acceptance certificate. No free time-to-circuit conversion of deterministic RAM computations is used in RCA-1; only the model-matched nondeterministic trace reduction.
* **Square-root space.** For time t>=n on ordinary multitape machines Williams [5] gives DSPACE(O(sqrt(t log t))). Shalunov [6] gives O(sqrt(C log C)) workspace for evaluating bounded-fan-in C-gate circuits. These are space-only statements: the same simulation is not guaranteed to run in t^(1+o(1)) or C^(1+o(1)) time. Multiplying the old time by the new space to manufacture a small CM bound is invalid. RCA-1 needs an actual deterministic algorithm with the charged CM bound, and the local FLMV reduction. Even if a time-T simulation simultaneously had space T^0.5, its crude CM envelope would be T^1.5, which for T=n^c gives exponent 1.5c, not necessarily below 2. In particular the Williams space theorem cannot itself imply the hypothesis of the new contraction for arbitrary polynomial SAT algorithms. No recursive space halving is inferred.
* **Nonrelativization:** the local reduction uses ordinary explicit finite machine semantics. Neither the new recurrence nor complementary diagonalization has been shown to break the relativization/algebrization barriers. Its finite excluded region does not establish unrestricted separation.

## 7. Full resource ledger and next target

The deterministic CM bounds in RCA-1A are work-CM of actual subroutine deciders on their full read-only inputs; older guessed checkpoints are not counted as new workspace for those subroutines. Globally all older segments must first be generated and retained as charged witness data; the bound N^b is included in every subsequent local time, and there are only a fixed J of them. If the full tuple is resident during R steps, its actual resident CM is at least its length times R. The final nondeterministic simulation may use up to its full time in workspace and a quadratic CM envelope; no simultaneous low-CM claim is made for that simulation. The trace verifier restores actual snapshots, records reads/writes and verifies full endpoint equality; a cut transfers the copied boundary records and all required source reads, not arbitrarily independent bits of Shannon entropy. Certificate construction by deterministic replay is not claimed cheap, and its discovery cost is not waived except by the explicitly quantified guesses. Circuit encodings for violation tests use quasilinear nondeterministic completeness, with the whole witness/input length charged; no general small deterministic history circuit is obtained. The ordinary machine, padded clocks, number of stages and all fixed constants are selected before N tends to infinity. No infinite or input-dependent iteration count, probabilistic soundness, advice, ETH or SETH enters the proof.

**Next target:** derive a stronger rule using both actual cumulative occupancy and a time-bounded mandatory interface or local verification algorithm, retaining the old witness budget and avoiding the positive mu-1 floor. In particular investigate whether a Cook--Mertz semantic evaluator can replace the deterministic CM slowdown with a smaller *jointly charged* time/CM transformation. It would need to be proved, not imported from the space-only theorem. As it stands, e.g. alpha=5, mu=8 is fully consistent with this exclusion. A proof of CO-SACL or another genuinely unrestricted closing mechanism is still missing.

## References

1. L. Fortnow, R. Lipton, D. van Melkebeek, A. Viglas, [Time-Space Lower Bounds for Satisfiability](https://lance.fortnow.com/papers/files/tst.pdf), JACM 52(6), 835–865 (2005), Theorems 2.1, 3.1, 3.3, 3.4 (local construction and nondeterministic RAM simulation).
2. S. Buss and R. Williams, [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), Computational Complexity 24, 533–600 (2015), Definition 7.11, Lemmas 7.12–7.13 and Theorem 9.18.
3. R. Williams, [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf), SIAM J. Comput. 42(3), 1218–1244 (2013); numbering from author manuscript.
4. R. Williams, [Non-uniform ACC Circuit Lower Bounds](https://www.cs.cmu.edu/~ryanw/acc-lbs-ccc.pdf), JACM 61(1), 2014, DOI 10.1145/2559903.
5. R. R. Williams, [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025, DOI 10.1145/3717823.3718225.
6. Y. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://doi.org/10.4230/LIPIcs.CCC.2026.3), CCC 2026.
7. P. Beame and N. Kornerup, [Cumulative Memory Lower Bounds for Randomized and Quantum Computation](https://doi.org/10.4230/LIPIcs.ICALP.2023.17), ICALP 2023. Background on cumulative memory, not a transfer of their function-specific lower bounds.

**Status:** RCA-1 is a derived intermediate resource exclusion with a finite-depth retained contraction under explicit hypotheses. It does not establish P != NP. Independent mathematical review remains pending.
