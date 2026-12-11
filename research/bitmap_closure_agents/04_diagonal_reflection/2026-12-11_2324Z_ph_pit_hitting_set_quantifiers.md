# PH collapse, PIT witnesses, and exact hitting-set construction

December 11, 2026, 23:24 UTC / 15:24 Pacific. Focused answer to whether a nonzero polynomial with a passing seed can yield a contradiction under PH collapse. **No P versus NP separation.**

This note records a standard conditional construction and finite controls, not a new unconditional registry theorem. The intake main was eb44d3628d623f8d91111d5260fcf52685b76149. Latest AGENTS.md, unconditional.txt through U1579, README and corrections audit were retrieved. The original PACD and U1578 proofs and the previous PIT/hash audit were reread where relevant. The selected route remains PACD/CO-SACL plus ABRM; its weakest premise remains independently proved canonical projected source coverage within the strict original-scale budget.

## 1. Collapse does not exchange quantifiers

Fix an explicit field and an authenticated degree bound such that evaluating on the entire field cube detects formal polynomial nonidentity. For a polynomial circuit P define

\[
E(P)\equiv\exists r\ P(r)=0,\qquad
Z(P)\equiv\forall r\ P(r)=0.
\]

The first predicate is root existence; the second is identity in this stated degree/field model. P(T)=T over GF(7) satisfies E but not Z. Assuming P=NP changes the computational classes containing these predicates, not their truth values.

The useful NP predicate is instead

\[
B(P)\equiv\exists r\ P(r)\ne0.
\]

Under P=NP, B is decidable in deterministic polynomial time in the full encoded input. Complementing that answer gives exact identity testing. Prefix search finds a failing point when one exists. The point's bits, finite-field representation, degree/field authentication and evaluation costs are included. Under NP=coNP alone, Z has a different ordinary NP verifier V(P,w); there is no reason for w to be a passing evaluation point, and no deterministic polynomial algorithm follows from that weaker equality alone.

For a polynomial-size proof cap B, a source-bound statement

\[
\exists\pi,\ |\pi|\le B\quad\forall r\ \operatorname{Check}(x,\pi,r)=1
\]

is a fixed second-level PH problem only when both quantifier lengths and the deterministic matrix are polynomial in the full explicit encoding. Under P=NP it can be decided and a bounded proof found by prefix search. A negative answer remains possible: collapse does not prove that the chosen proof format has a certificate inside B. Encode a large size cap in unary or account for its numerical size; a binary exponential cap does not supply an ordinary polynomial-length witness.

The distinction between existence before and after the challenge is also unchanged:

\[
\exists\pi\forall r\ R(\pi,r)
\quad\hbox{need not equal}\quad
\forall r\exists\pi\ R(\pi,r).
\]

The polynomials P_a(T)=T-a give an exact example: for each r there is a nonzero P_r passing at r, but no single P_a passes at every field point.

## 2. A valid stronger construction under P=NP

Let a finite arithmetic-circuit class have fixed padded L-bit descriptions, hence at most 2^L members. Fix n explicitly encoded variables, a polynomial-time syntactic degree check giving total degree at most D, and an explicitly represented and checked field GF(q) with q>2D. The parameters L and n are unary or otherwise polynomially bounded in the full input. Field arithmetic, description validation and all bounds are charged.

For any nonzero member P, a uniformly random point r in GF(q)^n satisfies

\[
\Pr[P(r)=0]\le D/q<1/2.
\]

For h=L+1 independent points, the probability that this P vanishes at all of them is less than 2^(-h). A union bound over at most 2^L descriptions gives failure probability below 1/2. Therefore some list H of h points detects every nonzero member. The proof uses the standard polynomial root bound; it makes no unrestricted PIT derandomization claim.

Exact validity of a proposed H is expressible as

\[
\forall C\in\{0,1\}^L\ \forall z\in\mathrm{GF}(q)^n:
\bigl(\operatorname{Valid}(C)\land C(z)\ne0\bigr)
\Longrightarrow
\bigvee_{a\in H}C(a)\ne0.
\]

Because q>D, every formally nonzero valid circuit has some field point z witnessing nonidentity. Thus the displayed predicate is equivalent to the required hitting property, rather than merely a sampling heuristic.

The matrix is deterministic polynomial time in the full explicit parameter and list lengths. For any proposed prefix of H, asking whether some completion satisfies this universal predicate is in Sigma_2^P. Under P=NP, polynomially many prefix queries construct H uniformly in polynomial time. The output uses O((L+1)n log q) bits, and its construction, storage and later evaluation are charged. It is not free advice.

A conservative degree envelope for an L-gate division-free arithmetic DAG is exponential in L, so the field can have O(L) bits per element even though its cardinality is exponential. This does not require expanded coefficients. A semantic low-degree promise alone is not a free polynomial-time validity check; use the conservative syntactic bound or a separately authenticated contract. Field construction or acquisition and irreducibility checking remain part of the full costs.

This is a legitimate use of PH collapse to replace existentially selected lucky seeds with exact class-wide checking. It supplies no favorable source-scale exponent and no compact IPS or SRGD certificate for an arbitrary Boolean-zero source.

## 3. Why the natural diagonal does not close the argument

For an explicit univariate list H, the polynomial product over a in H of (T-a) vanishes on every listed point. This does not contradict the hitting-set theorem unless that nonzero polynomial belongs to the original L-bit, degree-bounded circuit class. Its factors, constants, wires, degree and emitted description must be charged. A short ordinary program for generating H is not automatically an L-bit arithmetic circuit for the product. Enlarging the class changes the hitting-set instance. If the product did have an admissible original-class representation, that would prove the claimed H invalid.

Likewise, replacing sampled local checks by exact PIT does not identify semantic Boolean vanishing with formal identity. The U0656 Boolean-ideal lift requirement and U1483-U1484 IPS/grammar checking distinction remain. U1456's residual P_j(X)=C(j)X still has trivial local fingerprints and a coNP-complete universal address condition. U1577's source-bound relational invariants pass exact PIT without recovering historical response values.

On original source length N with native horizon N^(d-1), suppose the whole residual/certificate description remains of length N^a(d). A collapse-supplied checker with exponent c costs N^(c*a(d)), before any additional construction. Polynomiality alone does not imply c*a(d)<d-1. An explicit H-step tableau already has a scale comparable to H; linear checking on that expanded scale does not give a strict sub-H algorithm.

The strongest retained ABRM target is

\[
\alpha(d)+(\gamma-1)\lambda(d)<d-1
\]

plus independent projected source coverage, with gamma fixed before d. The complete Q=N^(alpha+o(1)) includes source acquisition, certificate generation, cold exact ancestry, hitting-set construction and output, lookup, residual emission and the sum of residual lengths; their maximum length is N^(lambda+o(1)). U0465/PACD and U1578 give the stated self-prefix exclusion once the paid admission is strictly faster than the native clock. No such coverage-and-cost transfer follows from the hitting-set construction.

## 4. Fresh bits at many designated steps

For a fixed polynomially bounded relation forall r exists w R(x,r,w), P=NP supplies a uniform response selector by ordinary NP prefix search. This fact preserves the order: the response may depend on the revealed r.

A polynomial number of alternating online challenges and responses is different. General alternating polynomial-time computation equals PSPACE (Chandra, Kozen and Stockmeyer). P=NP collapses every fixed PH level but is not known to collapse PSPACE to P. It cannot be iterated through a growing number of alternations with a constant, uncharged exponent.

A precommitted strategy circuit S with a polynomial explicit size cap permits an exists S forall challenge-string check, with causal evaluation and all emitted replies charged. The premise that a small winning S exists is separate. U1579's exact sum-check example additionally shows that variable order can move the strategy's output into exact counting; the same signed zero endpoint has cheap strategies in one order and a counting reduction in another. There is no unrestricted strategy-size lower bound in that result.

The exact hash ledger can bind S, P, source, field, degree, causal scope and checked parents before fresh challenges. It does not merge the two quantifier orders, certify its own source, or waive the cost of generated replies and stored records.

## 5. Retained SRGD and resource audit

Use the ordinary uniform finite-alphabet multitape model, one-bit cells, sequential input access, explicitly encoded field elements and complete serialized configurations. Charge R=(T,W,S,M,Q,I,A,Rrand,O), with M=sum_t max(1,s_t)=sum_u H(u). Field construction, preprocessing, all descriptions, access, exact comparisons, monitor, reuse events and output are included once per actual event. No free advice, oracle or randomness is supplied. The finite Python controls do not measure asymptotic machine CM.

For bounded local growth on one execution, max(t,2s)<=m<=t+s and s<=t. Shared demands may be added only after compulsory loads and an overlap cap kappa are proved. ACL-1 keeps full minimum-occupancy checkpoints, soft-O(1+M/L) bits and replay gaps <=2L, with serialization/restoration and source access charged. The CMG-1 recurrence is still a candidate whose deterministic CM-preserving virtual-input slowdown is unproved; no enhanced checkpoint efficiency follows here.

SRGD universal rejection retains actual shared labels, complement masks, signed links, guards and distributed interfaces. Backward suffix predicates and state-dependent multipliers retain the exact U0164 hypotheses. Quadratic testing uses 1+k+binom(k,2) only with an authenticated degree bound; syntactically selected operand rank rho gives 2^rho affine branches with rank discovery and expansion charged, and its optimum is NP-hard as in U0163. The local emitter bound remains K=soft-O(N+A_k+(ell+1)G+(ell+1)k), including authentic access, duplicate-name checks, source/rule serialization and extra multiplier support. It is not full residual-decision cost. Nondeterministic acceptance is not replaced by parity cancellation.

The matched Williams audit from the previous iteration remains applicable. The subpolynomial-space SAT time threshold is 2cos(pi/7); the general product threshold is phi. The exact Buss-Williams achievable-triple rules were rerun at c=1.246, epsilon=.623: rho=.9899154529293223 and c*mu*epsilon=.8932246881576656, both below one. This excludes m<1.246 only for a compatible full deterministic SAT decider; none is constructed here.

The general Circuit-SAT transfer requires a common superpolynomial saving for every fixed polynomial circuit-size exponent in the stated deterministic/co-nondeterministic model. ACC restrictions retain fixed depth, fixed modulus and class assumptions. No such hypotheses are established by the conditional hitting set. STOC 2025 square-root-space multitape simulation and the later explicit-circuit, one-writable-head two-fifths-power, and specified external-memory results keep their source models and conversions. Their space optima are not combined with another algorithm's time. Full statements and primary sources are in the linked prior audit.

The attempted mandatory transfer in this follow-up replaces sampled checks by a uniformly constructed exact hitting set under collapse. It succeeds as bounded-class verification and fails to provide the necessary source coverage and strict exponent. No nonrelativizing/nonalgebrizing closure or unrestricted lower bound is claimed.

## 6. Finite checks and next experiment

The standalone companion script exhausts 65,536 Boolean four-by-four proof/challenge relations. It confirms 14,911 instances of exists proof forall challenge, 50,625 instances of forall challenge exists proof, and 35,714 strict differences. It also checks the exact root/identity distinction, all 343 triples of GF(7) points against all 343 degree-at-most-two polynomials, and all 35 distinct four-point subsets against all 2,400 nonzero degree-at-most-three polynomials. All tests pass; no collapse oracle is implemented.

The next source-scale experiment should build the actual signed-DAG residual circuit before choosing its degree and circuit cap, bind an exact hitting-set contract to that same class, and total the constructor/checker/source costs. The missing lemma is affordable coverage for the final canonical source, not the existence of a lucky passing seed.

## Sources

- Stockmeyer, [The polynomial-time hierarchy](https://research.ibm.com/publications/the-polynomial-time-hierarchy), 1976.
- Chandra, Kozen and Stockmeyer, [Alternation](https://research.ibm.com/publications/alternation), 1981.
- Grochow, [Polynomial Identity Testing and the Ideal Proof System](https://arxiv.org/abs/2306.02184), 2023.
- Kabanets and Impagliazzo, [Derandomizing Polynomial Identity Tests Means Proving Circuit Lower Bounds](https://eccc.weizmann.ac.il/report/2002/055/), integer-PIT disjunction, not a P versus NP separation.
- [Previous PIT/hash derivation and original-source links](2026-12-11_2248Z_pit_hash_source_coverage.md).
- [U1577-U1578 and complete matched resource audit](2026-12-11_2215Z_bitstream_all_cut_reflection.md).
- [Original U1579 exact sum-check proof](../09_adversarial_audit/2026-12-11_2243Z_exact_sumcheck_strategy_reflection.md).

Companion: [complete script and exact results](2026-12-11_2324Z_ph_pit_hitting_set_quantifiers/).
