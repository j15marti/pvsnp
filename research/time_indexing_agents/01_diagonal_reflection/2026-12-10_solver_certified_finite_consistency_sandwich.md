# Solver-certified cylinder reflection and the finite-consistency sandwich (CRF-2)

**2026-12-10, diagonal reflection track, iteration 2.** Status: conditional reduction of the self-selected finite cylinder to bounded Gödel sentences, with a quantitative proof-length sandwich and an explicit two-theory shortcut. This does not prove P != NP. The bounded-provability argument is classical; the contribution is its exact instantiation at the charged CRF-1 source and its consequences for attempts at retained epsilon reflection.

## 1. Reviewed frontier

Reviewed [README](../../../README.md), blob a27ca515d88a8e3689139417b05bf5067fd12350; [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842; [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f; [CRF-1](2026-12-10_cylinder_reflection_single_slowdown.md), blob 8f7f45a698cecb853e55e36853606b9a1c1197d9; [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), blob 9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1; and DSA-1 and SAC-1. PACD-1 rules out a single existential explicit proof-checking contraction for the co-nondeterministic diagonal source *unconditionally*. Here we retain the deterministic source of CRF-1 and investigate a possible shortcut through finite consistency. The new move is to make the external reduction from a compact proof to admission provable inside a fixed sound arithmetic theory, without assuming that the original PA proves P=NP.

## 2. Set-up: a fixed solver, a fixed theory, then a source

Assume P=NP only for the following construction. Let U be the fixed NP language of ordinary unary-clock bounded nondeterministic acceptance (machine code, input, 1^t). Select a deterministic solver S for U with a polynomial clock; choose an integer exponent gamma and a constant such that the clock is a genuine worst-case bound. Implement S as a clocked machine. Its correctness for U is a *single true arithmetic sentence* Ax_S, referring to the explicit ordinary transition semantics and unary clock. Choose the fixed theory

    T = PA + Ax_S

with a standard explicit finite-alphabet proof calculus, binary numerals and polynomial-time decidable axioms (the PA axiom schemata and this one fixed extra axiom). T is sound in the standard model under the hypothesis, since Ax_S is true; T is not assumed to prove its own soundness. The solver and T are selected before any choice of b,d or diagonal prefix. The existence of a true axiom is used nonuniformly in this conditional mathematical argument; there is no free advice depending on N. Its length and checker are fixed constants. The chosen S need not be provably correct in PA itself.

Use a conventional proof encoding with these elementary feasible syntax properties:

* A proof of contradiction followed by the fixed derivation of explosion with target sentence theta can be converted into a proof of theta with at most O(|theta|+log(length+2)) additional symbols. For example, use line sequences with fixed logical rules and no mandatory rewriting of old line references.
* An accepted explicit proof-check computation on (pi,theta) of total input length m can be recorded as a PA derivation of the corresponding numeral instance of the proof predicate of length <= K(m+1)^r, for fixed K,r. The syntactic construction and bound are formalizable in PA. Use a standard trace-based proof predicate for the fixed proof checker, whose deterministic running time is bounded by a fixed polynomial. One elementary implementation writes a finite trace of at most polynomially many configurations each of polynomial length, proves each local transition and assembles the existential computation statement. Binary numerals, bit-string operations and their elementary arithmetic derivations are represented with polynomial overhead. This is feasible numeralwise completeness, not reflection. Proof formats with expensive numeral or concatenation encodings must pay the actual overhead instead. The statements below are scoped to such a conventional feasible coding; we do not assert bounds for every Gödel numbering or every theory with a decidable theorem set.

Let k be a fixed integer polynomial proof-checking exponent for T. Fix integer b>=1 and choose d with enough strict slack that max(1,gamma*k*b) < d-1, allowing a fixed increase of the exponent for all explicitly implemented clock/padding work. For simplicity choose the clock bound of the compact NP proof verifier to be an explicit integer polynomial in N, and take d strictly larger than its post-solver exponent plus all model conversion overhead. This version does not rely on PA proving an external asymptotic little-o estimate.

Let D_d be the deterministic source from CRF-1. On valid prefix p it simulates the encoded machine on the entire x for N^(d-1) simulated steps, negates its decision, and accepts on timeout. Its explicit actual global clock is C_d(N+1)^d on the chosen common-tape implementation. Fix the canonical formula Phi(d,p,N) asserting acceptance of every N-bit string with prefix p within the actual source clock. Write theta_{p,N} for the *sentence* obtained by binary numeral substitution into this fixed formula. The sentence length is O_{d,p}(log N). The syntax generator is ordinary, uniform, and its correctness is formalizable in PA.

Define the deterministic admission A(x) as follows:

1. Parse p and N; reject malformed inputs.
2. Form theta_{p,N} and a unary-clock NP instance asking whether a T-proof of theta_{p,N} of length <= B(N)=N^b exists. Its nondeterministic verifier guesses a bounded proof and runs the explicit polynomial checker.
3. Run S on that complete instance and return its answer.

The compact instance omits the actual suffix, as the target sentence binds all suffixes. Charge the scan, formula and unary clock construction, witness size and checker, S and the full simulation of A by D_d. The admission exponent is max(1,gamma*k*b) with the explicit clock slack described above. As in CRF-1, let p_* encode A in the common-tape enumeration. This is a fixed machine code, not advice. Let theta_N=theta_{p_*,N}. Use the fixed formula phi(N)=Phi(d,p_*,N) with a free number variable. Its numeral substitution is precisely the actual target of A, not an arbitrary logically equivalent sentence.

## 3. Theorem CRF-2A: internal bounded-Gödel equivalence

For the above construction there is a fixed N0 such that

    T proves forall N>=N0:
      phi(N) <-> not ExistsProof_T(N^b, code(theta_N)).       (1)

Here ExistsProof_T(m,y) means that an explicit T-proof with conclusion code y and length <=m exists. The notation code(theta_N) inside arithmetic is the syntactic binary numeral substitution function, not a truth predicate.

**Proof.** The arithmetic of the fixed interpreter, prefix parser, unary-clock builder and polynomial proof checker can be proved by elementary induction on their operations. Choose the explicit clock ceilings as above so that these operations and the clocked solver finish before the simulated N^(d-1) deadline for N>=N0; the comparison is an integer polynomial inequality. The single axiom Ax_S implies that S returns one on the generated instance exactly if the bounded T-proof exists. Correctness of the unary-clock instance is a direct syntactic computation claim: guessing the proof and checking it is exactly the bounded predicate, with an explicit adequate clock. No truth or soundness claim about the proof's conclusion is used in this formalization.

On a string in the cylinder p_* the parsed prefix and length are the same for all suffixes, so the actual A output is independent of the suffix. D_d returns its complement. The cylinder is nonempty at every sufficiently large N. Thus its universal finite acceptance statement is equivalent to that complement, yielding (1). The fixed proof of (1) includes the actual code p_* and d,b, and constants for the parser/clock. This does not require either a proof of Con(T) in T or a uniform proof of phi. QED.

The uniform equivalence requires a PA-formalizable explicit implementation, including correct compilation and clock domination. An arbitrary black-box SAT solver whose runtime is only stated as O(N^gamma), or an arbitrary nonformalized decoder, is not a substitute. The correctness of the *selected solver* is a true additional axiom, not a proof of T's own soundness. There is no circular choice of S from T: U is universal bounded machine acceptance, fixed before T.

Since T is consistent, (1) already forces all large theta_N to be true and unprovable in T with length <=N^b. Indeed if a proof of that length exists, T can prove that concrete proof-check fact (by feasible syntax completeness), derive the negation of theta_N using (1), and contradict consistency. Thus none exists and (1), interpreted in the standard model using soundness of T, gives truth. Finite truth still entails PA provability by CRF-1's finite enumeration. This recovers the CRF bound, but now identifies its internal proof-theoretic form.

## 4. Theorem CRF-2B: finite self-consistency sandwich

Let Con_T(m) be the ordinary bounded-consistency sentence asserting that no explicit T-proof of contradiction has length <=m. In the chosen feasible syntax coding there are constants K_1,r_1 and N1 such that for all N>=N1, T proves the two implications (with the same fixed formulas and numeral conventions):

    Con_T(K_1 (B(N)+ceil(log_2(N+2))+1)^r_1)
          -> theta_N
          -> Con_T(floor(B(N)/2)).                           (2)

Both implications have T-proofs of length polylog N for fixed d,b,p_*, since they arise by instantiating fixed uniform derivations and proving elementary arithmetic comparisons of polynomial-size-in-N numerical cutoffs using binary numerals. Constants in these instantiation bounds may depend on the fixed source. The exponent r_1 is a feasible proof-manipulation overhead, not a SAT solver exponent.

**Right implication.** If there is a proof of contradiction of length <=floor(B/2), append the fixed proof of explosion with conclusion theta_N. The extra symbols are O(log N+log B) and fit in the remaining B/2 for all large N. PA formalizes this transformation uniformly. So absence of a theta_N proof of length <=B implies absence of a contradiction proof of length <=floor(B/2). Apply (1). This proof is syntactic and does not use reflection.

**Left implication.** Suppose pi is a proof of theta_N of length <=B. By feasible numeralwise proof-check completeness, there exists an explicit T-proof of the true syntactic fact that pi proves theta_N, of length polynomial in B+log N. Add the elementary proof of the length bound and existential introduction, obtaining a proof of ExistsProof_T(B,code(theta_N)). Instantiate (1) at N and derive not theta_N. Combine with pi to produce an explicit T-proof of contradiction. The whole syntactic transformation has length <=K_1(B+ceil(log_2(N+2))+1)^r_1 after increasing fixed constants. PA can prove the existence and this bound by the explicit trace and proof-manipulation constructions, without asserting that the conclusion of pi is true. Consequently the absence of a contradiction proof at the larger cutoff entails the absence of a theta_N proof at cutoff B, which by (1) entails theta_N. QED.

Let L_T(sigma) denote shortest explicit T-proof length (infinity if none). Write M_-(N)=floor(B/2) and M_+(N)=ceil(K_1(B+ceil(log_2(N+2))+1)^r_1). Since composition with the instantiated implications adds only polylogarithmic overhead, (2) yields

    L_T(Con_T(M_-(N))) - polylog N
        <= L_T(theta_N)
        <= L_T(Con_T(M_+(N))) + polylog N.                   (3)

Proof calculus choices must allow such ordinary concatenation; otherwise use the actual composition bound. No claim of asymptotically equal shortest lengths is made. In particular the right cutoff is generally much larger than B. This is exactly the cost a naive use of finite self-consistency hides.

## 5. Uniform reflection is precisely self-consistency for this prefix

Because B(N)/2 tends to infinity, (2), in its uniform formalization, gives

    T proves [forall N>=N1 phi(N)] <-> Con(T).               (4)

The forward direction follows by taking N sufficiently large to cover any alleged finite contradiction proof. For the reverse direction Con(T) implies all bounded consistency sentences, then (2) yields all the cylinder statements. Adjust N1 to include the source's clock threshold. This is an equivalence *within* T between the uniform source-specific cylinder statement and its ordinary syntactic consistency, not an inference from semantic truth to T-provability.

Consequences:

* By Gödel's second incompleteness theorem for this standard arithmetic theory, T cannot prove the uniform eventual assertion if consistent. CRF-1A's qualitative obstruction has a precise internal explanation in this solver-certified variant (the CRF-1A enumeration prefix need not be the same).
* T'=T+Con(T) is a sound extension in the standard model. It proves the old uniform statement, so its explicit proofs of the old theta_N can be made polylogarithmic in N by binary numeral instantiation of a fixed proof. This is a concrete independent compact acceptance certificate **in T' for the old admission based on T**. It is not a certificate in the diagonalized T. If A is rebuilt to check T'-proofs, the prefix changes, and repeating (1)-(4) gives a new obstruction equivalent to Con(T'). This is why finite reflection escalation cannot be counted as retained epsilon on the same source and admission.
* A bounded rather than unbounded consistency axiom suffices at each particular N by (2), but the certificate must then pay the proof length of that bounded axiom in the actual checker. Providing it as a trusted new axiom without charging the verifier change is not admissible.

## 6. Attempted closure using known short finite-consistency proofs

The literature gives polynomial-size proofs of own finite consistency for important classes of theories; this is not a uniform sublinear exponent, and the corresponding proof-size conjectures for substantially stronger theories are open [1-3]. In particular the polynomial upper bound for a given theory does not say its proofs at cutoff M_+(N) fit inside the original B(N) symbols.

If a chosen T has L_T(Con_T(m)) <= O(m^alpha) for a fixed alpha, (3) only yields

    L_T(theta_N) <= O(N^(b*r_1*alpha+o(1))).

If r_1*alpha>=1, this does not cross the admission budget N^b. If one could prove r_1*alpha<1 for this exact encoding and proof transformation, it would force a contradiction with (1). More directly, the required statement is

    L_T(Con_T(M_+(N))) + polylog N <= B(N) infinitely often. (5)

But the bounded Gödel argument proves the opposite for this self-selected family (taking the composition overhead in the upper bound as a concrete sufficient overhead), conditional on the clocked solver and sound T. It is not an independently justified compact proof construction. A generic polynomial-length consistency result cannot supply (5). The classical bounded provability/self-consistency relation shows why proving (5) merely by repeated reflection is not a viable epsilon gain.

There is a subtle quantifier trap: for fixed b and an arbitrarily large d, an exponent b*r_1*alpha could be much smaller than d. That is not enough, since the missed prefix here is selected by the admission at exponent b, not by one at b*r_1*alpha. Increasing the admission proof budget changes A, hence p_* and the canonical theta_N. A proof for the old p_* cannot be used to assert coverage of the new one. FCPC-1 requires coverage of the *same* prefix produced after choosing the larger admissible budget. There is no proven invariant contraction of that family.

This argument does not rule out every SACL/FCPC-1 certificate system, because its theory T was selected using the hypothetical solver and its certificate is an explicit arithmetic proof of a specific sentence. Nor does it yield a general lower bound on semantic certificates in another proof system. In particular the quantifier order of FCPC-1 fixes its theory independently of the collapse solver. We may select the solver-dependent T to understand one possible construction, not replace the theory in the conjecture at will.

## 7. Resource ledger and status

* All computation uses ordinary finite-alphabet multitape machines and a fixed proof checker. The unary clock for the compact bounded proof query costs N^(kb+o(1)) bits and transitions (or the explicitly larger selected clock); solver costs N^(gamma kb+o(1)) and the initial scan N^(1+o(1)). Fixed integer slack is used if needed. The source has an actual charged polynomial clock; no oracle, implicit SAT query or free arbitrary-length numeral is used.
* Certificate admission uses one existential proof guess followed by a deterministic checker; proof transformations in (2) are mathematical syntactic witnesses with explicit polynomial overhead, not free computations executed by the source. Construction of a shortest proof is not assumed efficient. The theorem does not require materializing the huge source history.
* For an actual deterministic realization taking T_all transitions, work space and total copied bits are O(T_all) in the specified local-write bit model, with O(N) extra if input retention is charged. Cumulative-memory upper envelope is O(T_all*(T_all+N)). If a proof is materialized and retained for R steps, its occupied footprint costs at least |pi|R cumulative bit-steps; do not multiply unrelated maxima. A standard time-to-circuit simulation costs at most a polynomial of the actual time including encodings. None of these upper envelopes produces a separate unrestricted lower bound. The explicit proof-output Levin cost remains at least log_2 L_T(theta_N), as in CRF-1; a succinct independent description is not a short explicit proof in T.
* Uniformity: S, its correct clock and axiom, proof checker, d,b and the prefix code are fixed before N varies. Arithmetic formalization is ordinary syntax, no unproved claim of nonrelativization or nonalgebrization. No ETH/SETH or circuit hardness assumption is made.
* Proven relative to stated implementation/coding and P=NP: (1)-(4), the two-theory short proof construction, and the failure of the naive same-system finite-consistency shortcut. Unconditional syntactic steps in (2) apply to any suitably formalized bounded Gödel equivalence; the fast source-specific implementation is conditional.
* Still open: a sound independently specified acceptance system with genuine retained semantic contraction and coverage on its own self-selected source. No separation. The next experiment should target a *non-self-reflective* semantic refutation system (e.g., source-bound algebraic identities or non-hit certificates) whose acceptance does not require proving bounded self-consistency in the same explicit theory. PACD-1 warns that on the co-source the certificate must not be a one-block explicit proof if it is to beat the complementary diagonal unconditionally.

## References

1. P. Pudlak, *Incompleteness in the finite domain*, Bull. Symbolic Logic 23 (2017), 405–441, https://arxiv.org/abs/1601.01487 and https://doi.org/10.1017/bsl.2017.32 (finite consistency, reflection and proof-theoretic conjectures). The scope of classical results is reviewed; no claim that Pudlak's conjectures are proved here.
2. J. Krajicek and P. Pudlak, *Propositional proof systems, the consistency of first order theories, and the complexity of computations*, JSL 54 (1989), 1063–1079, https://doi.org/10.2307/2274765 (bounded consistency and propositional proof systems).
3. A. Freund and F. Pakhomov, *Short proofs for slow consistency*, Notre Dame J. Formal Logic 61 (2020), 31–49, https://doi.org/10.1215/00294527-2019-0031, https://arxiv.org/abs/1712.03251 (distinguishes own finite consistency from finite consistency of stronger theories; the slow-consistency special case is not general self-reflection).
4. P. Pudlak, *The lengths of proofs*, Handbook of Proof Theory (1998), pp. 547–637, https://users.math.cas.cz/~pudlak/length.pdf (feasible syntax, bounded arithmetic and proof complexity).
5. [CRF-1](2026-12-10_cylinder_reflection_single_slowdown.md), [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), December 10, 2026.

No new claim of an unconditional P versus NP separation is made. Independent proof review and mechanization of the stated arithmetic implementation remain pending.
