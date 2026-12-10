# CRF-3: Advice-tagged density diagonalization and the proof-length selector obstruction

**December 10, 2026, 21:12 UTC.** Status: unconditional quantitative extension of the cylinder obstruction to length-advised admission, conditional weakening of SACL/CO-SACL, and an explicit hostile control for proof-length-selected advice on compact sources. No P versus NP separation. The tag construction is a specialization of classical diagonalization with advice, not a priority claim.

## 1. Audit and motivation

Reviewed the latest [README](../../../README.md) (blob 9700c7e96aed4e1ff681c33860e03ba47382be32), [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), [CRF-1](2026-12-10_cylinder_reflection_single_slowdown.md), [CRF-2](2026-12-10_solver_certified_finite_consistency_sandwich.md), [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [SAC-1](../04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md), and [EPD-1](../../indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md). EPD excludes effective sound portfolios. CRF-2 shows why changing theories to obtain shorter proofs of an old self-selected cylinder does not give same-system retained contraction. This iteration asks whether one could use length-dependent choices of theory, reflection axiom, or certificate system without having an effectively sound enumerator. The answer is nuanced: even noncomputable constant-size length advice cannot evade density diagonalization, but advice selected separately by proof length is a materially different model.

Cook and Krajicek's one-bit advised proof systems [1, Theorem 6.6] and the related generalization [2] motivate this audit. Their one bit is selected by a proof's length, which can encode several different parameters; it is not one common advice bit per original source input length. Krajicek and Oliveira [3, Lemma 1] give an ordinary time hierarchy diagonal with disjoint machine-code and advice fields in the source. Here we use the entire tagged cylinder rather than a single counterexample, distinguish the two polarities, and track admission errors.

## 2. Fixed sources, explicit advice tags, and clocks

Use the existing D_d and C_d, d>=3, on ordinary fixed finite-alphabet multitape bit-time machines. D_d parses a valid self-delimiting code p of length <= floor(log_2 N), simulates that deterministic machine on the complete N-bit input x for N^(d-1) native steps, and accepts iff there is no accepting halt in the clock (a rejecting halt or timeout is acceptance). C_d is the complementary nondeterministic version: it accepts a valid input iff the encoded nondeterministic machine has no accepting branch within that clock. Malformed inputs reject in both cases. Both sources have the O(N^d) physical clock of the earlier notes, with all code interpretation and countdown overhead charged. No change to the existing source is required.

Let A be a fixed deterministic admission machine for D_d, or a fixed nondeterministic admission machine for C_d, equipped with a separate read-only sequential advice tape. Let k(N) be a fixed computable nonnegative integer advice length, e.g. a constant, ceil(K log_2 N), or floor(N^eta) for fixed rational 0<eta<1. Require k(N)<=N/2 eventually and computation of k(N), prefix parsing, copying and initialization to cost N^(1+o(1)) on the ordinary model (or charge the actual exponent). Let h_N be an arbitrary k(N)-bit string; it need not be computable. This is a hypothetical nonuniform relaxation tested by embedding its exact bits into the source, not an uncharged primitive available to the diagonal machine.

Write A_h(x) for acceptance by A on (x,h_N). Assume on the chosen advice every accepting run has a timely witness: for any x with A_h(x)=1, the deterministic accepting run or at least one nondeterministic accepting branch takes N^(u+o(1)) steps with a uniform strict exponent u<d-1. An all-branch worst-case bound suffices. The rejecting runs need not halt; the source is clocked. Fixed slack accommodates normalization and the input copy. The behavior of other advice strings can be arbitrary, including unsound behavior.

Construct an ordinary uniform machine M as follows. Parse the initial self-delimiting code in x, compute N and k(N), copy the next k(N) bits to an ordinary tape, and simulate A on the *entire original x*, with those copied bits serving as its advice. Propagate acceptance. M does not receive h_N from any external channel. For deterministic A, a rejection or timeout by the enclosing D_d causes D_d to accept. For nondeterministic A, the enclosing C_d implements absence of a timely accepting branch. Let p* be the fixed normalized code of M. It is independent of the noncomputable advice sequence; the code of A and the algorithm for k are its fixed finite components.

For all sufficiently large N, define

    X_(N,h) = { p* h_N y : |p*|+k(N)+|y|=N }.

The total input length is always N, not N+k(N). The tagged slice has uniform-input measure

    mu_N = 2^(-|p*|-k(N)).

## 3. Theorem CRF-3A: tagged error and sound-coverage lower bound (unconditional)

For all sufficiently large N and all x in X_(N,h),

    L_d(x) = 1 - A_h(x),

where L_d denotes D_d or C_d in the respective polarity.

Proof. For x in the tagged slice, M has exactly the advice h_N available to A_h, and simulates it on the same original input. The wrapper's cost is N^(1+o(1)) plus the accepting computation cost with at most quasilinear fixed-machine simulation overhead. The strict gap implies that an accepting execution of A_h has a corresponding accepting M execution within N^(d-1), uniformly over this slice. Conversely, any timely accepting M execution is an accepting execution of A_h; M is an ordinary faithful interpreter and has no other accepting route. Thus the source definition negates exactly the existence of an A_h acceptance, even if rejecting executions do not halt. This proves the displayed identity. QED.

Define false-positive and false-negative densities with respect to *all* N-bit strings:

    FP_N = Pr_x[A_h(x)=1 and L_d(x)=0],
    FN_N = Pr_x[A_h(x)=0 and L_d(x)=1].

The sets are disjoint and every x in the tagged slice belongs to exactly one of them. Consequently

    FP_N + FN_N >= 2^(-|p*|-k(N)).                     (1)

In particular, if the chosen advice is sound at length N, FP_N=0 and every x in the slice is an accepted but missed source. The bound on FN_N then also bounds from below the fraction of accepted inputs missed, because the denominator for that conditional fraction is at most 2^N.

This proves that advice bits do not automatically defeat the diagonal merely because the selector is non-effective or because alternate advice strings are unsound. One may even choose a separate h_(p,N) for each parsed prefix p (independent of the remaining suffix), provided soundness and the time bound refer to the resulting admission function: use h_(p*,N) on the tagged slice. That variant does not claim a single global uniform advice string.

For k(N)=K fixed, (1) is a fixed positive density. For k(N)=ceil(K log_2 N) it is at least (2^(-|p*|-1)) N^(-K). For general k(N), achieving total error at most delta_N at all sufficiently large lengths implies

    k(N) >= log_2(1/delta_N)-|p*|.                     (2)

If delta_N=0 and the advice field fits in x, the claimed fast admission is impossible at that length. In using (2) to compare a changing selector, the wrapper code must remain fixed: |p*| is not a uniform constant across different A or k algorithms. This is a lower bound on the size of the supplied advice in this tagged coverage model, not on independent Shannon entropy or a general circuit lower bound.

Finite coalitions also admit a tagged version. For fixed A_1,...,A_r and k_i(N), concatenate their correct advice strings immediately after the code of a uniform wrapper that runs the machines and accepts their union (nondeterministically select a member in the co-source case; dovetail in the deterministic case). If the sum of k_i fits in the suffix, each member is sound with its own selected advice, and all timely accepting executions fit the common clock after the fixed overhead, the union is sound on the common tagged slice and misses it. Its density is 2^(-|p*|-sum_i k_i(N)). This is not EPD's countable-portfolio result: unbounded advice concatenation can exhaust the source length.

## 4. Corollary CRF-3B: weakened conditional separation targets

Let R(x,h,w,v) be a fixed two-block verifier with ordinary charged time and total explicit certificate/challenge encoding budgets N^(a+o(1)), a>=1, including access to x and h. Define A_h(x)=1 iff exists w forall v R(x,h,w,v)=1. Suppose correctness/soundness of admission is guaranteed only for a selected h_N of length k(N), not for all possible strings. Timeout and malformed challenges must have fixed, correctly specified conventions. On (x,h) as ordinary explicit input, the unary-clock collapse proof applies to *every* advice string; it does not need to certify the string as sound.

Under P=NP, two nondeterminism eliminations give a fixed deterministic machine for A(x,h) of exponent gamma^2 a, up to strict slack. Under NP=coNP, only the inner universal block needs elimination, leaving a nondeterministic machine of exponent gamma a. The solver code and R are fixed before the advice-tagged wrapper p* is determined. All inputs to the ordinary unary-clock solver, including advice, are paid. Apply CRF-3A if respectively

    gamma^2 a < d-1      (D_d);
    gamma a < d-1        (C_d).

Hence even the following weaker coverage assumptions would suffice for separation: retained contraction on the corresponding source, together with the existence of correct length advice of fixed K bits and missed density tending to zero along an infinite sequence of lengths. Exact soundness may instead be replaced by a bound on total classification error tending to zero. More generally with k(N)=ceil(K log_2 N), total error o(N^(-K)) along an infinite sequence suffices. For arbitrary k(N)<=N/2, error o(2^(-k(N))) suffices. The constants in the little-o statements are independent of N once the verifier, d and k are fixed. The contraction exponents must be chosen as in SACL before selecting sufficiently large fixed d; for each fixed d the advice length and error sequence may vary with N. No inference is made from vanishing density alone for growing k, nor from high coverage on unrelated benchmark families.

For the CRF-1 one-block arithmetic proof system with one common source-length advice string and explicit proof-checking exponent k_check, the same argument applies with the single deterministic slowdown: use max(1,gamma*k_check*b) for a compact fixed-size proof target if the instance, clock and advice scan fit that bound. In an explicit source model include the original input and advice in the checker time, then use gamma times that effective exponent. This does not assume the correctness of a proof-length advice selector.

These are conditional implications, not newly proved compact certificates. In particular, proving the advised version of CO-SACL with constant-length advice and vanishing missed density would still imply NP!=coNP, but the proof obligation is genuinely weaker than requiring an effective procedure to select the correct bounded amount of advice.

## 5. Hostile control: a single bit *per proof length* can trivialize compact source admission

Here is why the distinction from Cook-Krajicek advice matters. Let F_d(p,N) be any Boolean predicate whatsoever on pairs consisting of a valid prefix p of length <= floor(log_2 N) and length N. Examples: the finite whole-cylinder statement Phi(d,p,N), or the answer on the compact fixed-prefix input. Treat d as fixed. No computability of F_d is needed for this counterexample.

For an explicit injective proof-length map, put

    j(p) = binary_integer(1 concatenated with p),
    ell(p,N) = 4N^2 + j(p).

For |p|<=floor(log_2 N), 1<=j(p)<2N. The intervals for successive N are disjoint and j is injective including leading zeroes. Thus ell is injective on all permitted (p,N), is computable with polylogarithmic arithmetic from the compact descriptor, and is O(N^2). Define a *hypothetical trusted advice table* eta_ell=F_d(p,N) at these lengths, and arbitrary zero elsewhere. Define the length-advised checker to accept precisely when its proof string is all zeros of length ell(p,N) and its supplied length-selected advice bit is one.

The certificate checker is a fixed ordinary machine, except for the explicit one-bit advice at the proof's length. It checks length and zero padding by sequential scan, in N^(2+o(1)) time (including source scan). It admits exactly F_d(p,N), with one proof of length O(N^2) on every YES pair and none on NO pairs. This works for any compact predicate, even undecidable ones. The checker does not obtain the bit by proof or computation. The only semantic work is hidden in the unrestricted table eta. Its own code does not certify eta. In particular this is **not a valid construction under the user's no-free-advice rule**.

If k(N) in CRF-3A denotes the whole supplied advice available at source length N, giving the checker a new advice bit for each candidate proof length is not equivalent to k(N)=1. A budget of N^b for proof lengths can permit O(N^b) distinct bit selections. A global table of that many independent choices may no longer fit a short tagged field, and arbitrary per-certificate truth information need not be sound on counterfactual advice tags. With a single deterministic selector ell(p,N) per prefix, the per-prefix tagged theorem in Section 3 still applies to explicit individual-input coverage; a whole-cylinder truth predicate, however, may be false for the resulting prefix because the good tag need not occupy the entire cylinder. One must not conflate whole-cylinder admission with admission of every individual accepted input.

Even more simply, a single bit per N can encode any Boolean predicate on one fixed compact prefix. This explains why a universal claim restricted to a lone compact string per length must not silently introduce length advice, and why positive-density explicit-input coverage is more robust.

The proof-length selector mechanism in this example is the same general feature used legitimately in advised proof systems [1,2]; the example here isolates the danger for source-relative exponent accounting. It makes no claim that ordinary unadvised proof systems are trivial.

## 6. Attempted closure and the remaining authentication cost

Could we obtain eta without assuming free advice by verifying an independently supplied reflection certificate? For a fixed co-source C_d, exact global soundness of an advice string h at length N is

    forall x,w [ (forall v R(x,h,w,v)) => C_d(x)=1 ].

Unsoundness is witnessed by x,w and a rejecting-source witness (an accepting branch of the underlying U_d), together with the universal condition on v. Thus in the explicit ordinary bounded-time encoding, unsoundness has an existential-universal description; soundness has the complementary universal-existential form. Explicit branch verification may cost N^(d+o(1)) and can require a comparably long witness. This is a generic upper-bound method, not a lower bound on all soundness tests. If one guesses h and tries to require this exact soundness condition jointly with the admission certificate, the naive formula has three blocks (exists h,w; forall x',w',branch,v; exists counterchallenge), not the two retained by SACL. Even for a one-block R the explicit rejecting-source check is at the source-horizon scale. Collapse of PH does not guarantee a subcritical exponent at this scale. For a deterministic D_d the same problem occurs with explicit deterministic source evaluation.

An implicit proof system (Krajicek [4]) represents long proofs by circuits but also requires evidence that the represented proof is valid. A small circuit or an advice table supplying its claimed validity is not that evidence. CRF-2 already identifies the finite-consistency cost for one particular arithmetic realization. We could permit a sound, independently verified certificate for only the advice entries actually used, but neither the length-selector construction nor the general implicit proof theorem supplies a source-scale subcritical proof of their soundness. Thus this attempt stops at a precise requirement, not at a closure.

## 7. Resource ledger and next experiment

* Source tags are ordinary N-bit input fields, copied and read at cost O(N polylog N). No noncomputable h is provided to the actual diagonal interpreter. The conditional collapse decider treats h as additional explicit bits; the source includes the same bits already. Proof construction is existential, not assumed efficient; materialized proof/index writes cost at least their length at finite tape bandwidth.
* Actual working space is bounded by actual branch time; if advice or proof remains resident for R steps in the full occupied-footprint convention, it contributes at least its length times R to CM. This is separate from read-only input excluded from work space. No circuit gate count, CM lower bound, or cut-rank lower bound for arbitrary SAT algorithms follows from (1). Tag length counts possible distinct advice strings, not independent information generated by a computation.
* Uniformity: a fixed tag parser and fixed admission machine give one fixed p*. The particular h_N can vary arbitrarily. No bound is asserted if the admission program itself changes without its description being encoded or effectively selected. The diagonal argument relativizes under a consistently shared oracle model. The open retained-contraction/independent semantic-coverage step would have to supply a nonrelativizing mechanism; nonalgebrization is unproved.
* Next experiment: construct a two-block *partial* certificate for soundness of the selected theory/strategy on the tagged slice, rather than all advice strings or the whole source. Require the certificate to be independently checkable, not a new trusted axiom, and charge the cost of locating a counterexample. The key question is whether a small semantic separator certifies soundness on enough of the tagged slice to force (1) while remaining below d-1 after one slowdown. No such separator has yet been constructed.

**Status:** CRF-3A and the advice-selector counterexample are unconditional scoped results. CRF-3B is conditional on the stated collapse and an unproved compression/coverage guarantee. No ETH, SETH, cryptographic premise, free advice, or unrestricted proof-system transfer is used to infer separation. P versus NP remains open.

## References

1. S. Cook and J. Krajicek, *Consequences of the Provability of NP subseteq P/poly*, JSL 72 (2007), 1353–1371, Theorem 6.6. https://doi.org/10.2178/jsl/1203350791
2. O. Beyersdorff, J. Koebler, S. Mueller, *Proof Systems that Take Advice*, ECCC TR09-092 (2009). https://eccc.weizmann.ac.il/report/2009/092/
3. J. Krajicek and I. C. Oliveira, *Unprovability of circuit upper bounds in Cook's theory PV*, ECCC TR16-071 (2016), Lemma 1. https://eccc.weizmann.ac.il/report/2016/071/
4. J. Krajicek, *Implicit proofs*, JSL 69 (2004), 387–397. https://doi.org/10.2178/jsl/1082418532
5. D. van Melkebeek and K. Pervyshev, *A Generic Time Hierarchy with One Bit of Advice*, Computational Complexity 16 (2007), 139–179. https://doi.org/10.1007/s00037-007-0227-8
