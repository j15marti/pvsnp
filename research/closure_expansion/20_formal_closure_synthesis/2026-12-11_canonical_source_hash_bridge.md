# Canonical source guarantees for affine and nonlinear hash summaries

December 11, 2026, Pacific Time.

[Complete Python audit](../../../verification/canonical_source_hash_bridge_2026-12-11.py) | [Exact audit results](../../../verification/canonical_source_hash_bridge_2026-12-11_results.json).

**Status:** an integration of the strongest applicable conditional spine, an exact source-summary construction, and a new scoped one-bit-control reduction. The canonical coverage and charged-cost theorem needed to separate complexity classes is not proved. No P versus NP separation is claimed.

## 1. Result of the search

The strongest directly relevant spine is the polarity-aligned canonical co-source diagonal, PACD/CO-SACL, with adaptive batched residual admission, ABRM, and the cold source-scoped proof ledger. This selection is based on the current repository README, unconditional index, correction audit, and the original proofs, rather than on earlier chat descriptions.

Its useful feature is that only the residual verification cost receives the collapse exponent. Exact affine and nonlinear summaries can be used as unconditional local verification modes. They cannot supply canonical coverage merely by being correct on their declared source classes.

| Component | Existing source | Role in the attempted composition |
|---|---|---|
| Shared-boundary matrix transfer grammar | U0051 | Exact chronological composition after retaining the actual shared dependencies |
| Adaptive residual admission | U0341, U0342 | One ordinary nondeterministic machine checks source-bound obligations |
| Canonical co-source diagonal | U0465 | A sound subcritical admission misses its own fixed positive-density source cylinder |
| Cold source-scoped ledger | U1471, U1472 | Counts source authentication and all required proof ancestors |
| Relational affine hash summaries | U1499, U1500 | Exact universal affine endpoint checks for the independent-cell source model |
| Nonlinear conjugate hash summaries | U1518, U1519 | Exact shortcuts and support statements for the specified nonlinear coordinate change |
| Polynomial endpoint lift | U1525, U1526 | Exact bounded-degree terminal tests on the authenticated independent-cell class |

The matrix composition below is a specialization and integration of U0051, not a newly discovered general matrix-composition principle. Its affine form is useful for combining the two supplied scripts.

A final repository refresh also checked the new polynomial endpoint lift, U1525-U1526. It extends the terminal observations beyond affine equalities, with an explicit feature cost sum_{i<=q} binom(k,i), while retaining the independent-cell and source-authentication hypotheses. Its original proof likewise leaves canonical self-prefix coverage open.

## 2. What the canonical guarantee must say

Fix an integer d >= 3 and let N be the full external input length. The actual source parses a valid prefix-free code p of length at most floor(log_2 N) for a nondeterministic machine M_p, then considers M_p running on the entire input x for

\[
H=N^{d-1}
\]

native steps. The canonical co-source is

\[
C_d(x)=1
\quad\Longleftrightarrow\quad
\text{no branch of }M_p(x)\text{ accepts within }H.
\]

Malformed or ineligible inputs have C_d(x)=0. The prefix coding, the complete external x, the initial tapes, the clock, branch choices, and the terminal acceptance convention belong to the source. A certificate for an unrelated replacement program does not certify C_d.

There are two different guarantees.

**Source binding and soundness.** If a certificate passes, the actual source has no accepting branch. A sound containing simulation is sufficient: every real source execution must be represented, and any accepting source execution must make the checked terminal condition fail. Exact equality of all reachable sets is stronger than required.

**Canonical coverage at the required cost.** Enough actual accepted external inputs must possess passing certificates whose complete source binding and verification costs fit the prescribed bound. Having a compact checker, a compact source description, or a correct summary on a selected family does not establish this existence statement.

Exact identifiers can protect source, input, clock, chart, scope, and parent identities. They do not prove transition equivalence. If ordinary finite hashes are used as cache keys, exact comparison or an independently justified collision-free domain is needed for unconditional identity. Mathematical source obligations remain present.

Under NP=coNP, first fix the actual ordinary nondeterministic Circuit-UNSAT verifier exponent gamma >= 1. Only after that choose d. Let Q include input access, the full cold certificate slice, preprocessing, all source checks, routing and extraction, the chosen deterministic summary computations, and the sum of explicit residual lengths. Let L_i be the lengths of residual circuits that still require the collapse-based verifier.

One actual admission has

\[
T=\widetilde O\left(Q+\sum_i L_i^\gamma\right).
\]

If

\[
Q\le N^{\alpha(d)+o(1)},\qquad
L_{\max}\le N^{\lambda(d)+o(1)},\qquad
\sum_i L_i\le Q,
\]

then

\[
\sum_iL_i^\gamma\le
L_{\max}^{\gamma-1}\sum_iL_i,
\]

and hence

\[
\boxed{\alpha(d)+(\gamma-1)\lambda(d)<d-1}
\]

is a sufficient strict cost inequality. The sharper mixed-mode target uses the actual summed residual costs instead of this maximum-size estimate.

Separately, for the same fixed verifier and d, require the missed accepted external mass divided by 2^N to tend to zero along an infinite common sequence of lengths. Counting certificates, paths, or hashes cannot replace counting distinct x.

For a convenient sufficient parameter regime, one may seek alpha(d) <= (1-delta)d for a fixed delta>0 and lambda(d)=o(d). Choosing d large after gamma then yields the inequality. Neither parameter regime nor canonical coverage follows from the hash methods.

## 3. Employing both methods: complete-boundary matrix summaries

### 3.1 Source model

Work over a finite field F_p with its representation supplied and checked. A block boundary has a discrete state s from an explicitly represented set of size at most J, and a register y in F_p^k.

The boundary state retains every persistent memory value, immutable reused label, control dependency, or other correlation needed on both sides of the boundary. A separately authenticated factorization may eliminate a dependency. Merely omitting it cannot.

Each actual legal edge e from s to t updates

\[
y'=A_e y+b_e.
\]

Different edges may use different matrices. Singular and noncommuting matrices are permitted. For this exact matrix recurrence, legal edge choices must be independent of y once the complete boundary state is fixed. A y-dependent guard must be eliminated with a proof preserving this independence of compatible path choices, or its necessary information must be retained in the boundary. Dropping a guard gives at most a separately justified containing abstraction, not the claimed exact hull.

Write the affine update as a homogeneous matrix

\[
M_e=
\begin{pmatrix}
A_e&b_e\\
0&1
\end{pmatrix}.
\]

For a block X, let D_X(s,t) be the set of transformation matrices of its actual legal paths from s to t, and put

\[
E_X(s,t)=\operatorname{aff}D_X(s,t),
\]

with an explicit empty marker when no path exists.

### 3.2 Exact chronological composition

For X followed by Y,

\[
\boxed{
E_{XY}(s,t)=
\operatorname{aff}
\bigcup_u
\{BA:A\in E_X(s,u),\ B\in E_Y(u,t)\}.
}
\]

**Proof.** Once the complete intermediate state u is fixed, every legal left path and compatible right path can be concatenated. Its transformation is BA. For nonempty matrix sets U,V, take affine combinations A=sum_i alpha_i A_i and B=sum_j beta_j B_j, with both coefficient sums equal to one. Then

\[
BA=\sum_{i,j}\beta_j\alpha_i B_jA_i,
\qquad
\sum_{i,j}\beta_j\alpha_i=1.
\]

Thus

\[
\operatorname{aff}(VU)=
\operatorname{aff}\bigl(\operatorname{aff}(V)\operatorname{aff}(U)\bigr).
\]

Taking a hull of a union preserves the identity, proving the recurrence. Empty relations contribute no product. Induction proves correctness for an acyclic grammar, including reused productions, provided private choices are fresh and persistent shared choices remain at the interfaces. Associativity follows from actual path concatenation. The identity block has singleton identity matrices on matching endpoints and empty relations elsewhere.

A genuinely repeated, source-authenticated block can be powered by O(log(R+1)) compositions. This is an arithmetic-operation count; it does not excuse source construction or large-bit arithmetic.

For a fixed initial register y0, applying a matrix to (y0,1) is linear in its entries, so the computed endpoint affine hull is exact. An affine terminal predicate holds on all actual endpoints exactly when it holds at an anchor and its linear part annihilates every direction basis vector.

This does not compute arbitrary exact support. For example, over F_2 the actual support {(0,0),(0,1),(1,0)} has the same affine hull as all four points, although (1,1) is absent from the actual support.

### 3.3 Relation to existing U0051

Every homogeneous affine matrix has the same last row e_last^T. Therefore

\[
\operatorname{aff}S=
\operatorname{span}S
\cap\{M:\operatorname{lastrow}(M)=e_{\rm last}^{\mathsf T}\}.
\]

Indeed, the last row of sum_i c_i M_i is (sum_i c_i)e_last^T, so the required last row is exactly the affine-combination condition sum_i c_i=1. This also handles the empty set.

Consequently the matrix-hull rule is a direct affine specialization of the existing shared-boundary matrix-span rule. The present contribution is the explicit combination with nonlinear source charts and the audit of what that combination does and does not guarantee.

### 3.4 Nonlinear charts

Let each boundary state s have a supplied, independently authenticated bijection phi_s. A source edge may be represented by

\[
\phi_t(z')=A_e\phi_s(z)+b_e.
\]

The matrices compose exactly because the intermediate chart is the same on both sides of a matched boundary. Over the binary field and at least four register bits, this includes the supplied nonlinear involution

\[
g(z)=z\mathbin{\mathrm{XOR}}
\bigl(z_1z_2z_3\bigr)e_0.
\]

For terminal equality z=e, the transformed observation is

\[
\phi_t(z)=\phi_t(e),
\]

which is affine in the transformed coordinates. Universal endpoint equality is therefore testable by anchor and basis checks. This is not a general nonlinear terminal-predicate test.

Chart invertibility, chart evaluation, transition identities, source guards, and terminal interpretation remain charged. A hash digest alone does not authenticate a nonlinear change of coordinates.

### 3.5 Resource accounting

Let r=k+1, so the matrix space has dimension at most r^2. An affine hull has an anchor and at most r^2 direction matrices. An anchor plus anchor-shifted basis forms a finite affine generating set.

For each triple of boundary states, at most (r^2+1)^2 generator products need be formed and reduced. A conservative cost per composition is O(J^3 r^8) field operations. With G explicit grammar nodes and binary repetition R, this gives

\[
O\bigl((G+\log(R+1)+1)J^3r^8\bigr)
\]

field operations, in addition to source and chart authentication. Storing all intermediate tables uses at most

\[
O\bigl((G+\log(R+1)+1)J^2r^4\log p\bigr)
\]

bits for field data, plus source data, labels, and bookkeeping.

These are field-operation and storage envelopes, not a claimed free-RAM ordinary-tape time bound. A fixed-tape implementation can scan explicitly stored tables for every lookup and use ordinary bit arithmetic, giving polynomial time in the complete explicit parameters. The actual scan, arithmetic, copying, and authentication costs must be included in Q before assigning an original-size exponent alpha(d). No numerical exponent improvement is inferred from the arithmetic count alone.

On the same implementation, cumulative writable memory is at most T max(1,S). No separately optimized time and space bounds are multiplied.

For h hub bits and w live q-symbol memory cells, full boundary enumeration has up to

\[
J=2^h q^w
\]

states. A small h does not guarantee small w. This is the cost of this explicit representation, not a lower bound for all symbolic representations or algorithms.

The finite-field qualification is essential. Over integers or rationals, binary matrix powering can create Theta(R)-bit entries, for example 2^R. O(log R) arithmetic operations do not imply bit work polynomial in log R without a coefficient-height bound.

## 4. One persistent Boolean control bit is already enough for Circuit-UNSAT

**Theorem.** Universal zero of the final register is coNP-complete for the following explicitly scheduled source class: Boolean memory cells, one persistent Boolean control bit, constant-size local transition relations involving that bit and one selected cell, fixed addresses determined by the phase, independent input guesses made once during initialization, and one execution of the explicit schedule.

**Proof.** Take an arbitrary AND/NOT Boolean circuit C with n inputs and g gates. Allocate one cell for each input and gate output. Guess the input-cell values once and preserve them until their later uses. Process gates in topological order.

For c=a AND b, execute

\[
u\leftarrow{\rm cell}(a),\qquad
u\leftarrow u\land{\rm cell}(b),\qquad
{\rm cell}(c)\leftarrow u.
\]

For c=NOT a, execute

\[
u\leftarrow1-{\rm cell}(a),\qquad
{\rm cell}(c)\leftarrow u.
\]

Every operation involves the same one-bit hub and at most one cell. The addresses are fixed by the circuit, not by the branch. At the end copy the output cell to a one-bit rolling register. That copy is an affine update with homogeneous coefficient zero and additive value equal to the read bit.

For each input assignment there is exactly one execution after initialization, and its final register is C(x). Therefore

\[
\forall\text{ legal paths: final register }0
\quad\Longleftrightarrow\quad
\forall x:C(x)=0.
\]

The phase list has O(n+g) entries, each with an O(log(n+g))-bit address and a constant-size relation. Arbitrary address movements can be compiled into a fixed native tape-motion schedule with polynomial overhead. No unit-cost random access is needed for the reduction.

Conversely a nonzero endpoint is witnessed by the guessed input values and a polynomial-length execution. The complement is in NP, proving coNP-completeness.

The result is an expressiveness theorem, not an unconditional superpolynomial lower bound. It remains compatible with NP=coNP. It shows that eliminating a small shared controller is a substantive semantic task: the controller can transfer correlations among arbitrarily many stored values.

This is a scoped refinement of the existing shared-label hardness controls, including U0051 and U1469. It does not claim priority for the general fact that a simple controller with memory can perform universal Boolean computation.

### 4.1 Why conditioning only on hub endpoints fails

Start with u=0, guess a bit x into u, write cell a=u, flip u, write cell b=u, and reset u=0.

The actual cell support is

\[
\{(a,b)\}=\{(0,1),(1,0)\},
\]

so a+b=1 over F_2 on every branch. Each cell separately has support {0,1}, even after fixing both endpoint hub values to zero. Multiplying those marginals independently introduces the impossible pairs (0,0) and (1,1). The missing information is the internal shared choice.

An equivalent two-block control is to apply a bit flip selected by one persistent bit twice. Actual executions yield identity. Treating the two occurrences as fresh choices falsely includes a single flip. The new audit tests this case explicitly.

## 5. A global nonlinear coordinate change is not a universal source language

A small exact control rules out another tempting shortcut.

If F on F_2^b is conjugate by a bijection g to an affine map A(y)=My+c, then F and A have the same number of fixed points. The fixed points of A solve

\[
(M-I)y=c.
\]

Their number is zero or a power of two.

On three bits, let F fix the states 0,1,2 and cycle 3,4,5,6,7. This permutation has exactly three fixed points. No bijection of the same eight states can conjugate it to an affine map.

This does not exclude larger encodings, piecewise charts, complete-boundary representations, or a summary preserving only the final question. It proves that the original single-chart normal form cannot cover all finite source transitions without modification.

The audit enumerates all 4,096 affine maps on three bits and confirms that their possible fixed-point counts are 0,1,2,4,8. The short algebraic proof, rather than that finite count, establishes the general claim.

## 6. Enforcing a canonical semantic guarantee by refinement

There is a constructive route to exact source semantics, but its cost must remain visible.

For a bounded source, take its finite set S of complete configurations, including the clock. Make accepting and rejecting halts absorbing. Index the finitely many local nondeterministic alternatives by a finite alphabet A; unavailable alternatives go to an absorbing rejecting state. For each a in A this gives a deterministic transition delta_a.

Start with a partition P0 that records the terminal observation and any proposed summary distinctions. Refine it by

\[
P_{j+1}(s)=
\left(P_j(s),\ \bigl(P_j(\delta_a(s))\bigr)_{a\in A}\right).
\]

Every strict refinement increases the number of blocks. It therefore stabilizes after at most |S|-1 strict refinements. At the stable partition, two states in the same block have identical terminal observations and successors in the same corresponding blocks for every a.

Induction on a choice word proves that the quotient preserves the terminal observation of every actual execution. Hence it preserves existential acceptance and universal rejection. The quotient is the coarsest stable refinement of P0: any stable partition refining P0 refines every Pj by induction.

This is standard finite-state refinement, not a new complexity-class result. It offers an exact way to repair a hash or affine summary that forgot a relevant dependency. The general abstract-interpretation completion literature supplies broader constructions under explicit continuity hypotheses; its absolute-completeness theorem must not be confused with an unrestricted claim that all fixpoint-complete shells exist.

The limitation is quantitative. Enumerating S or representing the refined quotient can cost far more than the original compact input. The construction also need not stay inside the original affine-summary language. A large explicit quotient is not, by itself, a lower bound for every symbolic encoding.

For a practical certificate approach, use a proposed compact quotient and check its source simulation obligations, rather than enumerating every configuration. This moves the question to the size and verification cost of those obligations. The full canonical coverage theorem still has to prove that sufficiently small valid proposals exist.

The related implicit-proof literature makes the same distinction in another form: a circuit may describe a long proof or computation, and a separate correctness statement binds that circuit to the intended derivation. Neither the index nor its correctness formula automatically has the subcritical original-input-size bound required here.

## 7. Attempted closure and the exact remaining statement

The hash methods can be registered in ABRM as additional sound deterministic modes. They can replace expensive residual checks whenever their actual source hypotheses hold. Cold proof reuse must preserve the source, assumptions, field, chart, boundary labels, and parent relations; source authentication cannot be treated as a trusted prior receipt.

The following attempted shortcuts do not complete the proof.

| Attempt | Established part | Remaining issue |
|---|---|---|
| Hash the actual program and every reused receipt | Binds recorded identities when exact matching is enforced | Does not prove that a compact summary represents every required source behavior |
| Conjugate all nonlinear transitions into affine coordinates | Works on the authenticated conjugate class | Three-fixed-point example excludes a universal same-dimension single chart |
| Add only a small persistent hub | Allows a richer source model | One hub bit with persistent cells already represents Circuit-UNSAT |
| Retain all dependencies or refine until exact | Gives a sound exact semantic guarantee | No subcritical cost bound for the resulting canonical certificate |
| Repair a previously missed source prefix | May cover that earlier prefix | The final modified verifier has a new diagonal prefix |

The last item is already captured by U0305 and the effective-portfolio work. The correct prefix is the code of the final admission after every repair and summary method has been included.

Let A be that final sound ordinary nondeterministic admission, clocked at exponent u<d-1, and let p*=code(A). For every sufficiently large x=p*y, the canonical source can simulate every accepting branch of A within H. Therefore, as language-membership bits,

\[
C_d(x)=1-A(x).
\]

Soundness also gives A(x)=1 implies C_d(x)=1. Thus

\[
A(x)=0,\qquad C_d(x)=1
\]

on the entire eventual self-cylinder. Its external density is 2^(-|p*|).

Consequently a source-binding and hash-summary compiler that unconditionally covered this cylinder below the native clock would already contradict PACD without any collapse assumption. Such a compiler cannot be the missing premise.

A viable separation route must establish the required coverage with a genuinely collapse-sensitive residual-cost theorem. The weakest useful target is:

> After fixing the collapse verifier, choosing d, and defining the final source-bound hybrid admission A, prove that at arbitrarily large lengths at least one input beginning with the actual code of A has a valid certificate within the strict ABRM budget.

Near-total projected coverage is a stronger sufficient target. Covering selected easy prefixes or the code of an earlier verifier does not meet it.

A concrete next lemma would bound the charged construction, source authentication, and refinement of complete-boundary summaries on these actual self-source inputs by Q<=N^alpha(d), while leaving residuals of maximal explicit size N^lambda(d), with alpha(d)+(gamma-1)lambda(d)<d-1. The current work does not prove that lemma. The one-bit-control reduction shows why its proof must use more than small local transition tables or a small controller.

## 8. Executed checks and their limits

Both supplied scripts were read and executed. The exact supplied nonlinear script is 2,554 bytes. It contains no 500-case shared-label support loop; that later test must not be attributed to this version.

| Audit | Executed result |
|---|---|
| Supplied nonlinear recurrence | 1,114,112 exhaustive endpoint/prefix comparisons; 1,232 fixed-context bijections; 300 random expanded comparisons |
| Supplied relational affine recurrence | 350 random systems; 1,020 global hulls; 3,320 conditional endpoint hulls; 96,126 affine predicates |
| New matrix summary integration | 180 random systems; 898 endpoint matrix hulls; 26,468 terminal affine tests |
| New composition controls | 180 associativity checks; 58 binary-power comparisons |
| New nonlinear chart checks | 140 paths with the supplied fixed nonlinear chart |
| New one-bit hub reduction | 240 circuits; 4,804 pointwise assignment comparisons; 240 universal-zero equivalences |
| New missing-boundary control | Persistent-label example distinguishes actual identity from spurious mixed paths |
| New global-conjugacy control | All 4,096 affine maps on three bits have permitted fixed-point counts; the three-fixed-point permutation is excluded |
| Huge binary horizon | Exact 2^100 summaries without history expansion |

All checks passed. The new audit is self-contained and uses only the Python standard library. Results include hashes identifying the supplied script bytes and the new audit.

The tests validate finite algebra and the circuit-to-hub construction. They do not implement the native PACD interpreter, establish canonical self-source coverage, test all state-dependent chart families, or constitute proof-assistant certification. The mathematical source-soundness arguments are written proofs.

## References

1. Repository AGENTS and unconditional index, consulted December 11, 2026: https://github.com/j15marti/pvsnp/blob/main/AGENTS.md and https://github.com/j15marti/pvsnp/blob/main/unconditional.txt . Relevant original correction audit: https://github.com/j15marti/pvsnp/blob/main/research/unconditional_registry_audit_2026-12-11.json .
2. PACD/CO-SACL, U0465: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md .
3. ABRM, U0341-U0342: https://github.com/j15marti/pvsnp/blob/11dad8f080bdb8573de5a53f83233577020bfeb0/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md .
4. Scoped transfer grammars, U0051: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/bitmap_closure_agents/01_observable_quotients/2026-12-11_1601Z_scoped_signed_transfer_grammars.md .
5. Cold ledger, U1471-U1472: https://github.com/j15marti/pvsnp/blob/c9e41150c782cb450677d31fb9474f0c0499afe1/research/closure_expansion/12_source_coverage/2026-12-11_1933Z_cold_ledger_cone_coverage.md .
6. Relational affine hash monoid, U1499-U1500: https://github.com/j15marti/pvsnp/blob/c7209d9a3240dc7e1407919be7fad45334aad4b9/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1957Z_relational_affine_hash_monoid.md .
7. Nonlinear recursive hash reuse, U1518-U1519: https://github.com/j15marti/pvsnp/blob/5f567451a24843ced97ac3ea19916240437b99cd/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_2020Z_nonlinear_hash_reuse.md .
8. Finite source-prefix repair, U0305: https://github.com/j15marti/pvsnp/blob/be9f4f1176b4b019485b7f416cba0aa720db1a25/research/closure_expansion/13_clock_and_wrapper/2026-12-11_1743Z_signed_carry_frontier_experiment.md .
9. R. Giacobazzi, F. Ranzato and F. Scozzari. Making Abstract Interpretations Complete. Journal of the ACM 47(2), 361-416, 2000. Theorem 5.10 and the separate fixpoint qualifications. https://www.sci.unich.it/~scozzari/paper/JACM00.pdf .
10. M. Mueller-Olm and H. Seidl. Precise Interprocedural Analysis through Linear Algebra. POPL 2004, 330-341. doi:10.1145/982962.964029. The stated abstraction ignores branch conditions and treats non-affine assignments nondeterministically. https://portal.fis.tum.de/en/publications/precise-interprocedural-analysis-through-linear-algebra-2/ .
11. J. Krajicek. Diagonalization in Proof Complexity. Fundamenta Mathematicae 182, 181-192, 2004. Section 1, source-correct compressed computation descriptions. https://msekce.karlin.mff.cuni.cz/~krajicek/di.pdf .
12. Z. C. Wang. Implicit Resolution. Logical Methods in Computer Science 9(4:7), 2013. https://lmcs.episciences.org/1125/pdf .
13. D. A. Barrington. Bounded-Width Polynomial-Size Branching Programs Recognize Exactly Those Languages in NC1. Journal of Computer and System Sciences 38(1), 150-164, 1989. https://people.cs.umass.edu/~barring/publications/bwbp.pdf . The pertinent shared-label width-five implication is already recorded in U1469.
14. M. Mahmoody, T. Moran and S. Vadhan. Publicly Verifiable Proofs of Sequential Work. ITCS 2013. The standard-model result assumes collision resistance and inherently sequential hashes; the random-oracle result uses a different access model. https://talmoran.net/papers/mmv13proofs-of-work.pdf .
15. Polynomial relational receipt monoid, U1525-U1526: https://github.com/j15marti/pvsnp/blob/f97fb4da38cc0013ccb331c512d2516f9d0b517b/research/bitmap_closure_agents/10_synthesis/2026-12-11_2038Z_polynomial_relational_receipt_monoid.md .

