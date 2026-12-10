# SSC-1 / SRC-1: shared seed certificates and sparse refutation covers

**December 10, 2026, 20:21 UTC. Epsilon contraction track, iteration 2.** New scoped constructions, a conditional separation criterion, and an unconditional robust-core counterexample. No P versus NP separation, no priority claim. This note replaces neither the earlier manuscript nor DSA-1.

## 1. Intake and problem

Reviewed the current [README](../../../README.md), blob 9700c7e96aed4e1ff681c33860e03ba47382be32; [time-indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f; [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f; [DSA-1](2026-12-10_discounted_separator_amplification.md); [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md); and [EPD-1](../../indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md). PACD changes the diagonal source to co-nondeterministic C_d, accepting exactly when the clocked source U_d has no accepting branch. Its obstruction applies to every sound ordinary nondeterministic admission of exponent strictly below d-1. EPD-1 excludes even effective portfolios of such sound fast admissions. DSA-1 explains why local separator savings do not compose as globally retained savings.

The immediate obstacle is eliminating dependent local witnesses without requiring a small circuit for an entire hard truth table. The two constructions below exploit a genuinely shared object, a witness *pool* for positive reachability and a refutation *cover* for negative reachability. Both retain at most two quantifier blocks. They are different polarity contracts. Neither assumes a fast witness or cover constructor.

Conventions: N is explicit encoded source length; H=N^d is a fixed polynomial horizon; all exponents are fixed before N tends to infinity. Ordinary fixed finite-tape, finite-alphabet multitape bit time. All clocked local computations, extraction, source scans, and certificate lengths are charged. Let gamma>=1 be a common co-nondeterminism-to-nondeterminism slowdown exponent under NP=coNP obtained via the fixed unary-clock bounded rejection language; enlarge it if necessary to cover quasilinear-time CNF checking on this model. Strict exponent slack absorbs polylogarithms. No ETH/SETH or free advice.

## 2. SSC-1: shared-seed compression for dense local witnesses

Assume the exact gluing setup in the semantic frontier:

    Accept(x) iff exists A forall j in [J] exists w in {0,1}^W: R(x,A,j,w)=1.

Here J<=N^j0, A has at most B=N^(b+o(1)) bits, W=N^(w0+o(1))>=1 is a known length (shorter witnesses can be encoded with padding if semantically valid), extraction for a given j costs P=N^(p+o(1)), and R after extraction is deterministic with charged time V=N^(v+o(1)), including reading/resetting the local instance and witness. Take v>=w0. The source and address list are bound to a fixed trusted ordinary generator, not existentially supplied topology. For a source x with an accepting A, suppose *every* local region's valid witness set S_j has density >=delta in the same W-bit witness universe; delta=N^(-h+o(1)), h>=0, with an explicit constructible lower bound (fixed slack permitted). No density condition is used for soundness.

**Theorem SSC-1A.** There exists a shared seed of length O(W log(2/delta) log(2J)) encoding a pool of O(delta^(-1) log(2J)) candidate witnesses such that every S_j meets the pool. A deterministic verifier of a selected j can generate this pool and check whether at least one candidate passes R in time

    O~(N+B+P + W + delta^(-1) V).

Consequently, the dense accepting instances have a source-bound sound two-block admission with branch/setup exponent

    a_pool = max(1,b,p,w0,h+v).

The pool is guessed once with A; no query-dependent existential quantifier remains. Its description exponent is w0 (not h+w0), while enumeration time still incurs h. This is a real retained compression under the stated density premise.

Proof: set r=ceil(log_2(2/delta)) and K=2^r. Pick a random W-by-r binary matrix M and independent uniform W-bit shift z. For each s in {0,1}^r output Ms+z over F_2. For distinct s,s', the difference is M(s+s'), uniform and independent of Ms+z; hence each output is uniform and any pair independent. For fixed S_j of measure mu>=delta, the number X of outputs (counting repetitions) falling in S_j has expectation K mu>=2 and variance <=K mu. Chebyshev gives Pr[X=0]<=1/(K mu)<=1/2. Choose t=ceil(log_2 J)+1 independent affine batches. The probability all batches miss one fixed S_j is at most 2^(-t), and union bound over J is <1. Thus some collection of t seeds hits all local witness sets. Each matrix and shift uses W(r+1) bits, and Kt=O(delta^(-1)log(2J)). All seed bits are existentially guessed, not supplied as independent advice. On a fixed number of ordinary tapes generate each output by scans/xors of the matrix columns in O~(W) bit operations, then check R, resetting tapes as necessary in O~(V). Extract the local instance once. This proves the charged time bound. A verifier accepting exactly when its pool contains a valid witness for the chosen region is sound regardless of density, since the existential A is common and every region still has a genuine witness. QED.

An explicit uncompressed list of independent random witnesses also works by the elementary union bound, but its length exponent is h+w0. Pairwise-independent batches reduce this to w0 while preserving the number of checks; they do NOT grant constant-time access to a long table on a sequential tape. The bound holds even if there are no small circuits selecting a specific witness for each j.

Under NP=coNP, SSC-1A gives a nondeterministic partial admission in time N^(gamma a_pool+o(1)), by eliminating only the universal challenge block. The ordinary shared-boundary construction without the density premise has upper ceiling gamma max(1,b,p,gamma ell) when local formula length is N^ell. If v=w0=ell at the exponent level, h< (gamma-1)ell improves the local term (unless another floor dominates). In the optimistic raw path split b+ell=d, with h=0 and no extraction/width floor, the ceiling becomes gamma d/2, rather than gamma^2 d/(gamma+1). The ideal crossing threshold increases from phi to 2, but still plateaus; this is not a general speedup for nondeterministic time or a proof for unbounded gamma.

**Hostile controls.** Padding a witness with unconstrained bits multiplies its valid count and universe by the same factor, preserving density. If all S_j are unique singleton witnesses, h can be W/log N and not a fixed exponent. More generally take 2^k regions indexed by k-bit strings, with R accepting iff the first k witness bits equal the region's index. Each S_j has density 2^(-k) and the sets partition the universe; any common pool must contain at least 2^k witnesses. Thus the delta^(-1) enumeration cost cannot generally be removed from this list-based construction. A simple circuit choosing the region's own prefix avoids the list, so this is not a general circuit lower bound. DSA-1 still applies to naive recursive schemes: the witness-density guarantee must persist across contraction stages, not merely hold for the first split.

## 3. SRC-1: sparse refutation cover for the co-source

For PACD-1 the source is the complement of bounded nondeterministic acceptance. An exact gluing representation gives an ordinary symbolic formula

    F_x(A,w_1,...,w_J) = AND_{j=1}^J F_j(x;A,w_j).

Acceptance of U_d is equivalent to satisfiability of F_x. A is a common boundary of width B; local variables w_j are disjoint outside A. Both equivalences must be source-bound and justified on all x, including malformed sources. The source C_d accepts iff F_x is UNSAT. Merely certifying one rejecting computational branch is not sound.

For each boundary assignment A define the bad-region set

    R_A = {j : F_j(x;A,.) is UNSAT}.

Exact gluing implies F_x is UNSAT iff every R_A is nonempty. A subset S of region labels hits all R_A iff the conjunction of the symbolic local formulas for labels in S (with the SAME boundary variables and properly renamed local variables) is UNSAT.

**Proof:** if some A avoids S, every selected local formula has a satisfying assignment. These assignments are disjoint except for fixed A, so they glue. Conversely any satisfying assignment of the selected conjunction gives such an A. QED. This is a necessary and sufficient condition for *deletion-only* refutation certificates. It does not require producing a strategy circuit A -> bad region or reconstructing a computation history.

Assume each F_j can be generated **symbolically in the boundary variables**, from x and j, in P=N^(p+o(1)) ordinary bit time and encoded length L=N^(ell+o(1)), with labels of O(log H) bits. This is stronger than merely extracting a local formula after being given all of A. A standard global Cook–Levin reduction does not by itself establish the needed on-demand generator. One must prove it separately for the specified computation decomposition. Shared labels must agree, and private variable namespaces must be disjoint. The compact-source clock and region count must be computable and labels verified.

**Theorem SRC-1A (asymmetric sparse-core admission).** If a source has such a cover of size K<=N^(k+o(1)), its UNSAT admission has a sound ordinary nondeterministic algorithm under NP=coNP of time exponent at most

    u_core = max(1, k+p, gamma(k+ell)).        (1)

The algorithm guesses K (or fewer) legal region labels, builds their actual symbolic conjunction, renames variables by sorting labels if required, and invokes the fixed NP algorithm for UNSAT on that conjunction alone. The generation/extraction cost O~(N+KP+KL) is outside the collapse slowdown. Its resulting formula length is O~(KL), not O(B+KL) if unmentioned boundary variables do not appear: those variables can be discarded, and the labels that do occur can be densely renumbered by ordinary multitape merge-sorting. The explicit K labels are charged. CNF formula generation is assumed in the stated L; if local circuits rather than CNFs are used, charge their Tseitin encoding in L. A deterministic branch verifying candidate assignments to the selected conjunction requires only O~(KL) time by sorting and joining literal labels and assignment values, so co-nondeterministic UNSAT has that branch bound. A fixed unary-clock collapse simulation has time O~((KL)^gamma) on the isolated explicit formula, without including the original source x in that clock. Equivalently one can take gamma to dominate the exponent of a fixed ordinary nondeterministic UNSAT algorithm. The outer list guess is retained. Thus (1) follows. QED.

There is also an explicit two-block semantic certificate: exists S forall assignment-to-selected-formula, check that it is not a satisfying assignment. The whole verifier has exponent max(1,k+p,k+ell); the separate generation in (1) is sharper when p dominates. Neither soundness nor the verifier assumes the density hypothesis below.

**Corollary SRC-1B (conditional CO-SACL crossing).** For C_d, suppose an ordinary uniform symbolic generator as above and a fixed exponent cover budget achieve missed accepted-input density tending to zero at infinitely many lengths. If

    max(1,k+p,gamma(k+ell)) < d-1,

PACD-1 gives a contradiction under NP=coNP, by the sound admission just constructed. Therefore such a family, for arbitrary finite gamma and appropriately chosen d with uniform exponent guarantees, implies NP != coNP and hence P != NP. This is a narrowed conditional route, not an established property of the diagonal computation. The cover can be chosen separately per x by the existential guess, but the generator, admission, budget and decomposition must be uniform for the selected d. No selection of an arbitrary hardwired sound recognizer per prefix is used.

## 4. Fractional and density parameters: what suffices for a small cover

For an accepted source let tau be the minimum size of a hitting set of the bad-region family R={R_A}. Let tau* be its fractional hitting number: minimize sum_j z_j over nonnegative z_j with sum_{j in R} z_j>=1 for every R in the family. Because R is finite and nonempty, an optimum exists (weights can be capped at 1). Then

    tau* <= tau <= min(J, ceil(tau*(ln |R|+1))).

For the upper bound sample labels independently with probabilities z_j/tau*. Every R has probability at least 1/tau* per draw; the probability that K draws miss it is <=exp(-K/tau*), and a union bound is <1. Remove duplicates if present. This is the standard fractional-to-integral covering argument, used here to account for the source-specific number of distinct bad sets. Compare Lovasz [3].

If each boundary assignment has >=delta J bad regions, uniform weights give tau*<=1/delta. If the bad sets have VC dimension v_c, the Sauer counting lemma gives |R|<=sum_{i=0}^{v_c} binom(J,i), so ln |R|=O((v_c+1)ln(2J)); alternatively ln|R|<=B ln 2. Thus

    K=O(min(J,delta^(-1) min(B+1,(v_c+1)log(2J)))).

For B=N^(b+o(1)), delta=N^(-h+o(1)), v_c+1=N^(z+o(1)), J=N^(j0+o(1)), this gives k<=min(j0,h+min(b,z)). Haussler-Welzl [2] provides the classical epsilon-net strengthening of this approach (not needed for the elementary finite-family union bound).

The crucial distinction from SSC-1: the existential boundary A in positive reachability is chosen once, but the negative polarity requires a cover of **every** A. The number of boundary assignments can be exponential in B, so log|R| can be B, not log N. A constant bad-region density alone does not yield a subpower core. A low range-family complexity, small actual hitting number or independent semantic inference is needed. When k+ell and k+p are o(d) uniformly, (1) gives a crossing for every finite gamma on a suitable co-source. This is an exact new sufficient target.

## 5. Unconditional obstructions to deletion-only compression

**SRC-1C (compact equality-chain control).** On variables a_0,...,a_J impose endpoints a_0=0,a_J=1 and J equalities a_{i-1}=a_i. Retain endpoints as fixed constants, so each region is one equality in boundary variables. Every boundary assignment violates at least one equality. For each equality i, choose the assignment with its unique change between a_{i-1} and a_i, and all other equalities hold. Hence all J equalities must be included in a refutation cover. This is a compact uniform example even if J=N^d: the generator needs only the index and endpoint convention. The density floor is exactly 1/J and tau*=tau=J. The system is semantically trivial to refute by transitivity; this is solely a deletion-core obstruction.

**SRC-1D (constant-gap, linear-minimum-core control).** For all sufficiently large n there exist ordinary 3-CNF formulas on n variables with M=64n clauses, such that every assignment violates at least M/16 clauses (rounding immaterial), yet every subformula of at most alpha n clauses is satisfiable, for an absolute alpha>0. This also holds for their 3-XOR antecedents with 16n equations, each assignment violating at least one quarter. Thus even constant bad-region density does not imply a sublinear deletion-only refutation cover, on explicit bounded-width formulas. The construction has no cryptographic or complexity hypothesis. It uses elementary random hypergraph expansion, related to [4,5]; no claim of a new random-CSP lower-bound method.

Proof: choose m=16n independent random three-element variable sets (uniform triples of distinct variables), and independent uniform right-hand-side bits. For a fixed x, the number of violated equations is Bin(m,1/2) conditional on the variable sets. Hoeffding's inequality gives Pr[violations < m/4]<=exp(-m/8). A union bound over 2^n assignments gives probability <=exp((ln 2-2)n)=o(1).

For the coefficient matrix over F_2, any linearly dependent subset of rows contains a nonempty subset of t rows summing to zero. Such a subset must have even t (the total number of ones is 3t), and every appearing variable occurs at least twice, so its union contains at most r=3t/2 variables. For t even with 2<=t<=alpha n and alpha<=2/3, the probability such a subset exists is bounded, by choosing t rows and a containing r-set, by

    binom(m,t) binom(n,r) (r/n)^(3t)
      <= [C sqrt(t/n)]^t,

where C=16 e^(5/2)(3/2)^(3/2) is absolute. Choose alpha so C sqrt(alpha)<=1/2. For 2<=t<=sqrt(n) the terms are at most (C n^(-1/4))^t, whose sum tends to zero. For sqrt(n)<t<=alpha n their sum is at most the tail of sum_t 2^(-t), also tending to zero. Thus with probability 1-o(1) every <=alpha n rows are independent. Independent rows define a surjective linear map to F_2^t, so any chosen right-hand sides on those rows are jointly satisfiable. Both properties occur together for sufficiently large n.

Encode each 3-XOR equation as four 3-clauses forbidding its four wrong-parity assignments. A wrong-parity assignment violates exactly one such clause. Therefore every full assignment violates at least m/4=M/16 clauses. Any subset of <=alpha n clauses touches at most alpha n equations, which have a satisfying assignment, so the selected clauses are satisfiable. QED.

This refutes a generic inference from constant-gap local failure (e.g. just a PCP-type gap) to a small deletion core. It does not refute semantic compression: the entire XOR system can be decided by Gaussian elimination in polynomial time, and its contradiction can be expressed by an algebraic combination. Nor is this a compact-source counterexample at horizon H=N^d with explicit source length much smaller than n: the existence argument supplies arbitrary explicit formulas of length Theta(n log n). A succinct uniform constant-gap construction at a larger clock scale would need additional work. The equality chain already provides the compact control for small density.

Grouping regions does not fix deletion-only cost: if a certificate selects K groups of at most g original regions and certifies their conjunction unsatisfiable, their union hits every bad set, so Kg>=tau. Duplicating existing constraints similarly cannot lower the number of distinct original constraints needed. A group-level semantic consequence may be cheaper than explicitly materializing the union, but that is a different proof system and needs its own soundness and charged source-generation theorem.

## 6. Resource ledger and next experiment

* SSC: existential storage O~(B+W); no fast deterministic seed acquisition proved. Branch time O~(N+B+P+W+delta^-1 V). With resettable fixed tapes, peak space is bounded by O~(N+B+W+P+V), including the local instance and seed; time/space of a specific collapse implementation must be charged separately. A resident seed/boundary contributes at least its actual bit footprint times the number of steps it remains resident in the repository CM convention. General upper CM<=T max(1,S); ordinary local writes also give S<=O(T+N+certificate length) if those are charged. No simultaneous stronger time-space bound is asserted.
* SRC: list O~(K) bits; source generation O~(N+KP+KL) with materialized selected formula O~(KL) bits, possibly less than B. Collapse call has isolated input O~(KL); its actual time/space and all copying count. Fixed ordinary implementation gives conservative space <=O(T+input) and CM<=O(T(T+input)); no lower bound on arbitrary computations follows. All selected label and formula information crosses explicitly; no free access to the rest of the horizon or full configuration. A clocked branch has an ordinary Boolean circuit of size O(T log T) via the standard multitape time-to-circuit simulation [6], with branch bits/input charged. The existence of a small cover is not an algorithm for obtaining it.
* Both positive and negative constructions are one-sided sound even on instances lacking the structural promise. Completeness is promised only on the indicated dense/coverable accepting instances, and no claim is made that this covers the diagonal cylinder or the whole language.

**Next experiment:** derive a source-bound symbolic summary for a recursively generated computation block whose bad-boundary range family has small VC dimension or a provably low fractional hitting number, and test against the equality-chain and robust XOR controls. For negative polarity seek genuinely semantic summaries (e.g. verified linear consequences) rather than deleting local constraints. For positive polarity investigate a common witness sampler under which valid local witness density is high, charging evaluation of the sampler and without assuming a Skolem circuit. A repeatable improvement must preserve its premise at the next level. The unresolved CO-SACL/SICL/SRDL coverage and arbitrary-gamma crossing remain substantial. This work has not been independently reviewed; the probabilistic construction is an analytic existence proof, not a numerical experiment or a claim of an explicit compact generator.

## References

1. C. D. Murray, R. R. Williams, *Easiness Amplification and Uniform Circuit Lower Bounds*, CCC 2017, Lemma 4. https://doi.org/10.4230/LIPIcs.CCC.2017.8 . Composition amplification requires a strong circuit-size premise; shared seed existence is a different scoped mechanism.
2. D. Haussler, E. Welzl, *Epsilon-Nets and Simplex Range Queries*, Discrete Comput. Geom. 2 (1987), 127–151. https://doi.org/10.1007/BF02187876 .
3. L. Lovasz, *On the ratio of optimal integral and fractional covers*, Discrete Math. 13 (1975), 383–390. https://doi.org/10.1016/0012-365X(75)90058-8 .
4. G. Schoenebeck, *Linear Level Lasserre Lower Bounds for Certain k-CSPs*, FOCS 2008, 593–602. https://doi.org/10.1109/FOCS.2008.74 . The random-XOR small-subsystem consistency theme is established; the short proof above only needs independence of small row sets.
5. E. Ben-Sasson, A. Wigderson, *Short Proofs Are Narrow: Resolution Made Simple*, JACM 48 (2001), 149–169. https://doi.org/10.1145/375827.375835 . Their minimum supporting axiom count and expansion arguments are related; SRC is not a resolution lower bound.
6. N. Pippenger, M. J. Fischer, *Relations among complexity measures*, JACM 26 (1979), 361–381. https://doi.org/10.1145/322123.322138 .
7. O. Beyersdorff, L. Chew, M. Janota, *Proof Complexity of Resolution-based QBF Calculi*, ECCC TR14-120, 2014. https://eccc.weizmann.ac.il/report/2014/120/ . Strategy extraction is the neighboring approach; SRC does not require a circuit selecting a bad region for each boundary.
