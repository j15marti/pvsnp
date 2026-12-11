# PIT, exact hash reuse, and the remaining source-coverage requirement

December 11, 2026, 22:48 UTC / 14:48 Pacific. Diagonal-reflection track. Follow-up to the independent-bitstream iteration. **P versus NP remains open.**

This note tests whether polynomial identity testing (PIT), the exact hash ledger, or their combination repairs the missing canonical source-coverage step. It reuses established results, supplies reproducible finite controls, and rejects a specific attempted repair. It does not claim a new general PIT algorithm or a new unrestricted lower bound. No new U-number is assigned to these applications and checks.

## 1. Selected proof spine and the precise task for PIT

The current main was cb4521bf90293cdc9d7bf030db12321800126d0d. AGENTS.md, unconditional.txt, the corrections audit, README, the two requested manuscripts, BSC/HTC, and the preceding complete audit were consulted. Original proofs relevant here were opened: U0655-U0656 (BIL), U0709 and the accompanying WCL-2/WCL-3 statements, U1455-U1457, U1483-U1485 in the original saved manuscript, U0162-U0164, and U1577-U1578. Searches of pnp and pvsnp returned additional signed-PIT and source-coverage reports. This was targeted source review, not independent certification of the entire registry.

The strongest retained route is PACD/CO-SACL plus adaptive batched residual admission, U0465 and U0341-U0342, with an exact cold source-scoped proof DAG. For original encoded input length N, choose a fixed d and native clock H=N^(d-1). Under NP=coNP, fix the explicit Circuit-UNSAT slowdown gamma before selecting d. If full acquisition/authentication work Q and explicit residual lengths L_i satisfy

\[
 Q\le N^{\alpha(d)+o(1)},\qquad
 \sum_i L_i\le Q,\qquad \max_i L_i\le N^{\lambda(d)+o(1)},
\]

the existing bound is

\[
T=\widetilde O\!\left(Q+\sum_i L_i^\gamma\right)
 \le N^{\alpha(d)+(\gamma-1)\lambda(d)+o(1)}.
\]

The required crossing is alpha(d)+(gamma-1)lambda(d)<d-1, together with independent projected coverage of the actual canonical co-source, including the final admission's own fixed prefix. EPD can use a sound effective portfolio, but does not remove that requirement or permit exchanging the fixed-verifier and unbounded-length quantifiers. Witness-pair mass is not projected external-input density.

PIT can reduce particular residual-check costs. Hash reuse can reduce repeated certification work for identical scoped statements. Neither fact alone proves that the needed residuals and their source contracts exist within Q. The stronger sufficient target a_D(d)+a_U(d)=o(d), hence max(a_D,gamma*a_U)<d-1 eventually, remains unproved.

## 2. What the hybrid verifier can prove

For an authentic SRGD transition T_e, a supplied formal certificate can establish

\[
\phi_{\mathrm{next},j}(T_e(X))
-\sum_i c_{eji}(X)\phi_{\mathrm{prev},i}(X)
-\sum_r b_{ejr}(X)(X_r^2-X_r)
-\sum_q a_{ejq}(X)G_{eq}(X)\equiv0.
\]

Here G_eq=0 are the actual local guard and legality equations. The representation must authenticate the source transition, input and state names, shared labels, complement masks, actual aliases, field, initial conditions and terminal acceptance predicate. State-dependent multipliers are allowed exactly as in U0164. Initial vanishing and a terminal feature equal to acceptance imply rejection on every actual continuation by induction. The argument does not take the parity of accepting branches.

PIT checks formal identities. The ledger binds those identities and their checked parents to the exact source and scope. Hashes select candidate buckets; exact bytes and checked identities authorize reuse. A changed source, terminal polarity, field, scope or parent role needs a new justified inference. A hash of a previous hash adds no theorem.

For distinct verified templates, a legitimate sharing bound has the form

\[
T\le\widetilde O(Q_{\mathrm{binding}}+\sum_{j\ \mathrm{distinct}}V_j).
\]

All concrete bindings, stored parent ancestry, lookups, emitted descriptions and required reuse-event records remain in Q_binding. Avoiding an expanded H factor additionally requires authenticated universal contracts for a finite acyclic grammar, as in U1485. A bare address circuit has no such contract.

The existing integer proof grammar already captures general division-free integer IPS, U1483, and its formal checking problem is PIT-equivalent, U1484. For explicit source equations F(X)=0, an IPS candidate C(X,Y) must satisfy

\[
C(X,0)\equiv0,\qquad C(X,F(X))-1\equiv0.
\]

These checks establish validity of a supplied proof. They do not bound its minimum size, acquisition or canonical coverage. Integer arithmetic and GF(2) constructions must retain their separate field and encoding assumptions.

## 3. Attempted repair of the local-law coverage step

The Boolean/formal distinction is already explicit in U0655-U0656. Over GF(2), x^2+x vanishes on the Boolean cube but is not the zero formal polynomial. A formal Boolean-ideal lift explains the Boolean vanishing; it is not supplied by running formal PIT on x^2+x. U0656 identifies universal polynomial-size zero-lift coverage with the stated polynomial-size IPS coverage.

BIL-4 narrows the target to one fixed hypothetical solver A. Its polynomial circuits a_j(C,X) answer satisfiability after the first j assignment bits are fixed. Their one-sided consistency laws are (1+a_j)a_(j+1)=0, and their endpoint law is a_N+P_C=0 on Boolean inputs. The source encoding and all solver/restriction construction costs are charged.

We tested the proposed normalization

\[
b_j=\prod_{i=0}^j a_i.
\]

It makes consistency formally easy to lift:

\[
(1+b_j)b_{j+1}=(b_j^2+b_j)a_{j+1}.
\]

U0655 supplies a shared Booleanity lift of b_j^2+b_j, so each displayed local consistency law has an efficient lift in the size of the explicitly built circuits. This is a real local repair.

The endpoint is not repaired. Fix an UNSAT source C and specialize its code. The initial verdict a_0 has no remaining assignment variables and evaluates to constant zero. After this charged evaluation and constant folding, every b_j is formally zero. Consequently the proposed endpoint residual is exactly

\[
b_N+P_C=P_C.
\]

A small Boolean-ideal lift of the new endpoint is precisely a small lift of the original zero circuit. The missing claim has moved to the endpoint. This argument concerns this normalization, not all possible solver transformations. Its solver application is conditional on a correct A; the displayed algebraic identities are unconditional.

The stronger single-law formulation already exists in the original source for U0709. If U(c,X) is the explicit universal evaluator and W(c) a correct witness selector, define

\[
R(c,X)=U(c,X)\bigl(1+U(c,W(c))\bigr).
\]

WCL-2, conditional on that correct selector, identifies polynomial-size formal lifts of this one completeness law with the relevant zero-lift coverage. Specializing to an UNSAT C again leaves P_C. WCL-3 shows that correctness certification of arbitrary implementations can retain this difficulty even for a simple underlying relation. None of these equivalences establishes either side. For the present diagonal route, even qualitative polynomial lift coverage would still need the strict original-scale exponent and actual final-source binding.

## 4. Exact tests against the previous bitstream example

U1577 uses the source-authenticated GF(2) stream relation

\[
z_i=x_i+x_{i-1}x_{i-2},\qquad
\widehat x_i=z_i+\widehat x_{i-1}\widehat x_{i-2}.
\]

Its error features obey the formal identities

\[
e_i=\ell_i+e_{i-1}\widehat x_{i-2}+x_{i-1}e_{i-2},
\qquad d_{i+1}=d_i+y_i e_i.
\]

Both residuals are zero formal polynomials, not just zero Boolean functions. Moreover, the first identity already holds in the free noncommutative characteristic-two algebra with the displayed product order. Write ell=z+x+ab and e=x+z+ahat*bhat. Expanding ell+(a+ahat)*bhat+a*(b+bhat) cancels ab and a*bhat without commuting any factors and leaves e.

Therefore even an exact deterministic identity checker accepts this invariant. It does not repair the failed inference from universal relational rejection to recovery of the individual stream or response. The source still asks whether the two authentic accumulators differ. U0473's response-recovery bound applies only to its different observation interface.

A second control flips only the terminal rule from accepting on inequality to accepting on equality. Both transition identities remain true, but the altered zero-accumulator source accepts. Exact source and terminal authentication reject reuse of the old rejection theorem. This isolates what hashes contribute: preserving the claim's exact applicability.

The source/scope script uses a precise small serialized audit schema, not the canonical PACD bytecode interpreter or the full production ledger. The deliberately colliding bucket does not authorize anything without exact equality.

## 5. Independent challenge bits: valid and invalid quantifier orders

A statistical PIT protocol may fix the exact source and residual P, then draw fresh independent coordinates r from a finite field subset S. For nonzero P of authenticated total degree D,

\[
\Pr[P(r)=0]\le D/|S|.
\]

This follows by the usual induction on variables and the univariate root bound. Independent repetitions for the same fixed P give the corresponding power of the error bound. Source-dependent choice of P before the fresh challenge is allowed. A later polynomial may depend on earlier challenges if each new test uses genuinely fresh bits after that polynomial is fixed.

Choosing P after the current challenge invalidates this reasoning: P_r(T)=T-r is nonzero and passes at r for every r. Even with correct commitment order, the statement "there exists a passing seed" is unsound for exact admission: P(T)=T passes at zero. The exact ledger fixes the polynomial; it does not make statistical evidence an exact identity theorem.

An exact alternative needs a proved hitting set for the authenticated class, an exact structured checker, or a separately checked identity proof. Field and degree assumptions matter. T^7-T is formally nonzero over GF(7) but vanishes at every field element. The experiment verifies all 2,400 nonzero polynomials of degree at most three over GF(7), as well as this out-of-range degree control. No cryptographic sequentiality assumption is used.

U1456 gives an even smaller source-coverage control: residuals P_j(X)=C(j)X each have one monomial, degree one and a perfect one-coordinate fingerprint, yet all residuals vanish exactly when the arbitrary Boolean address circuit C is UNSAT. This is a coNP-completeness reduction, not an unrestricted time lower bound. PIT or hashing one local record does not prove the universal address statement.

## 6. Current literature and an ordered-PIT target

Grochow and Pitassi's IPS framework supplies the two formal checks. Their EF simulation additionally assumes short EF proofs of the relevant PIT axioms; efficient PIT alone is not that premise. Grochow's 2023 theorem characterizes deterministic Cook-Reckhow simulation of IPS through PIT in NP under its field/encoding conventions. These results support the hybrid verifier, but do not establish our source coverage.

The October 30, 2026 revision of Chatterjee, Chatterjee, Ghosal and Mukhopadhyay, ECCC TR26-166, gives deterministic white-box PIT for explicit two-bucket partially commutative ABPs over GF(2), in poly(s,d,n) time. Variables commute across buckets and remain noncommuting within one bucket. The formula-IPS Frege simulation is quasipolynomial, s^(log s)^O(1), and its placeholders receive no additional commutation relations. The revised theorem, rather than the superseded original statement, was consulted.

This is a concrete class in which to try source-bound ordered SRGD residuals. It cannot be used as a free replacement for general arithmetic DAGs:

1. xy+yx is zero in the commutative GF(2) ring but nonzero when x and y share a noncommuting bucket. All eight two-bucket partitions of three variables leave at least one pairwise commutator nonzero. Charged commutator certificates can repair semantics, but their existence and size cannot be assumed.
2. The t-gate repeated-squaring DAG computes x^(2^t). An ABP with affine-linear edge labels needs depth at least 2^t to compute that polynomial, since path degree is at most path length. This is a conversion requirement for that representation, not a PIT lower bound for the easy polynomial.

The November 2026 ECCC TR26-313 preprint gives additional low-degree PIT/circuit-lower-bound disjunctions. Its Boolean and arithmetic alternatives, degree restrictions and integer versus finite-field conventions remain distinct. In particular, a statement that for every fixed k, NP is not contained in SIZE[n^k] does not by itself contradict P=NP: one class-wide fixed circuit exponent is different from allowing a different polynomial bound for each language. No closing consequence of that paper was established here.

Under P=NP, formal PIT already becomes deterministic polynomial time in its full encoded input scale. Under NP=coNP, its coNP formulation gives ordinary certificates. Neither statement specifies the favorable exponent, the proof-size cap, or the final-source coverage we need.

## 7. SRGD, GCCM-1 and matched Williams audit

SRGD helps this attempt through exact relational features and state-dependent multipliers. Backward suffix-predicate spaces preserve all actual suffix observations in U0164's model; scalar-span dimension bounds do not constrain the stronger multiplier format. Shared guards, repeated variables, source-indexed masks, signed links and distributed interfaces keep their actual names and consistency equations. Universal rejection uses support/reachability and guarded provenance, never XOR cancellation among accepting paths.

The quadratic test count 1+k+binom(k,2) applies to an authenticated degree-at-most-two map on k independent chart bits, using 0, unit vectors and pairs. It is not a test of arbitrary circuits or a guarantee that successive affine hulls preserve reachable nonlinear relations. Selecting one affine operand per product gives 2^rho affine branches when the selected linear parts have rank rho. Selection, rank computation and all branches cost work; optimizing this syntactic rank is NP-hard through the original vertex-cover reduction.

For U0164's fixed-radius source, k named local bits, at most ell predecessor features, serialized circuits of length G, and authentic initialization access A_k, retain

\[
K=\widetilde O(N+A_k+(\ell+1)G+(\ell+1)k).
\]

Logarithmic index metadata, duplicate-name consistency and any extra multiplier support are charged. K is the violation-circuit emission length/cost under the stated hypotheses. It is not the full deterministic validity-check cost, and does not assert small certificates for all sources.

The implementation model is a fixed uniform finite-alphabet multitape machine, bit-width one, with read-only original input and explicitly charged sequential access, blank initial work tapes, and complete control/head/tape/clock serialization when checkpoints are used. Field elements and word addresses are binary strings with paid arithmetic and access. R=(T,W,S,M,Q,I,A,Rrand,O) includes time, work, peak work occupancy, cumulative memory, memory traffic, cut-specific communication, external descriptions, random bits and explicit output. Here the traffic coordinate Q is distinct from the admission-work Q in Section 1. Certificates and any initially provided descriptions are charged, not free advice.

For the same execution, M=sum_t max(1,s_t)=sum_u H(u), with H(u) counting steps of occupancy at least u. With bounded local growth, max(t,2s)<=m<=t+s and s<=t at exponent scale. Persistent ledger bytes contribute occupancy for their entire residency. Gate count is not CM. Random challenge generation, source/certificate construction, exact comparisons, field tests, monitoring and output all count. Shared work is counted once; summing demanded transfers requires compulsory loads on the same execution and a proved overlap cap kappa.

The preceding complete Williams audit was reused and its exact Fraction certificate rerun. The subpolynomial-space SAT time threshold is 2cos(pi/7). The general product theorem gives t+s>=phi, not 2cos(pi/7), as corrected in the registry. Buss-Williams Theorem 9.18 uses the stated achievable triples and requires both rho<1 and c*mu*epsilon<1 within its inference system. At c=1.246, epsilon=.623, the checked 28-leaf derivation gives rho=.9899154529293223 and c*mu*epsilon=.8932246881576656. Thus m<1.246 is excluded for a compatible full deterministic SAT decider by the bounded-growth relations. The present verifier does not yield such a decider.

The general Circuit-SAT transfer needs one superpolynomial saving function for every fixed polynomial gate-size regime, in the stated deterministic/co-nondeterministic model. ACC transfers retain fixed depth, fixed modulus and class closure assumptions. No such savings or unrestricted conversion was obtained. STOC 2025's O(sqrt(T log T)) multitape simulation, CCC 2026's explicit-circuit simulation, and the later one-writable-head soft-O(T^(2/5)) and specified external-memory results retain their exact input/access/output models. Their space bounds are not combined with another algorithm's time.

ACL-1 retains full serialized minimum-occupancy checkpoints, soft-O(1+M/L) checkpoint bits and gaps at most 2L, with charged restoration and access. No eta>1 was shown. The CMG-1 recurrence interval c^2<r0<c/(c-1) for 1<c<phi is algebraically valid; the required deterministic CM-preserving virtual-input slowdown remains unproved. This PIT/hash experiment does not repair it. The algebraic and source-specific verification attempt supplies no demonstrated nonrelativizing/nonalgebrizing closure.

## 8. Executed checks and next target

The companion directory contains three complete standard-library scripts and exact JSON results. Root independently reran all three after reviewing their code.

| Test | Outcome |
| --- | --- |
| U1577 formal commutative identities | Both zero |
| Alter encoder, decoder or shared challenge | Three nonzero residuals |
| Exact source/scope/inference mutation with constant digest | Seven rejections |
| Alter terminal polarity only | PIT identities still true, source accepts |
| Forward-product local consistency / endpoint controls | 21 / 6 passed |
| Nonzero GF(7) polynomials of degree at most three | 2,400 checked |
| Ordered two-challenge tests | 117,600 checked |
| Fixed small-sample counterexamples | 400 checked |
| Two-bucket partitions of three variables | All eight tested |
| Ordered U1577 decoder identity | Zero in free GF(2) algebra |
| Repeated squaring | 100 gates, degree 2^100, no expanded ABP built |

These tests validate the displayed finite algebra and scope controls. They do not execute an unrestricted PIT algorithm, the new paper's full algorithm, a canonical PACD interpreter, or an asymptotic GCCM benchmark.

The next experiment is to compile actual source-bound SRGD residuals, retaining order, guards and labels, into explicit ordered/two-bucket ABPs, recording every Boolean or commutator correction and every conversion-size increase. The proof target is the single completeness/terminal law for the final actual source, with cold ancestry and all costs included. A successful local checker is useful only if the resulting independently proved projected coverage and original-scale exponent satisfy Section 1.

## References and exact prior sources

1. U1577-U1578 and complete Williams/GCCM audit: [previous iteration](2026-12-11_2215Z_bitstream_all_cut_reflection.md).
2. U0655-U0656, BIL-4: [original Boolean-ideal lifting proof](../../sequential_handoffs/2026-12-06_CVE_BIL_boolean_ideal_lifting.md).
3. U0709, WCL-2/WCL-3: [original witness-completeness proof](../../sequential_handoffs/2026-12-06_CVE_WCL_witness_checked_completeness_law.md).
4. U1455-U1457: [original grammar and universal-index proof](../../../latex/exact_hashes_and_indexed_proof_authentication_2026-12-11/index/index_section.tex).
5. U1483-U1485: [original Indexed Algebraic Proofs manuscript](https://chatgpt.com/library?file_id=libfile_d64ed2fb5e78819186a4316054845c7d&account_id=personal), Sections 4.3-5; original file read in full, relevant derivations checked.
6. Grochow and Pitassi, [Circuit complexity, proof complexity, and polynomial identity testing](https://arxiv.org/abs/1404.3820), IPS definition and PIT-axiom simulation hypotheses.
7. Grochow, [PIT and the Ideal Proof System](https://arxiv.org/abs/2306.02184), 2023.
8. Chatterjee, Chatterjee, Ghosal and Mukhopadhyay, [Quasi-polynomial Frege Simulation of IPS beyond Noncommutativity](https://eccc.weizmann.ac.il/report/2026/166/revision/1/download/), revised October 30, 2026, Theorems 1.2-1.3 and Definition 1.1.
9. Chukhin, Gajulapalli, Golovnev and Mihajlin, [A Little Derandomization Goes a Long Way](https://eccc.weizmann.ac.il/report/2026/313/), November 2026 preprint, scoped results only.
10. Kabanets and Impagliazzo, [Derandomizing Polynomial Identity Tests Means Proving Circuit Lower Bounds](https://eccc.weizmann.ac.il/report/2002/055/), integer-PIT disjunction.

Companion artifacts: [scripts and exact results](2026-12-11_2248Z_pit_hash_source_coverage/).
