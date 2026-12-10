# Cylinder reflection and the one-slowdown finite-proof obstruction (CRF-1)

**2026-12-10 — diagonal reflection track, iteration 1.**  
**Status:** scoped unconditional diagonal/incompleteness theorem, conditional finite-proof lower bound and sufficient separation contract. No resolution of P versus NP. These are derivations for the repository's specific source family, not claims of priority over feasible-incompleteness literature.

## 1. Source and scope

Reviewed the current [README](../../../README.md) (reviewed blob SHA 6a2190638200afc0974b97ae194804ec5384ef6a), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), and [time-indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex). The track directory did not yet exist on the initial read. The active frontier already proves the two-block density diagonal and finite-coalition theorem. The new object here is an entire *finite cylinder sentence*, not a computation history or a certificate for each individual x. Its arithmetic encoding has only O(log N) symbols, and the expensive proof-existence test need not be applied to the N-bit original input.

Use ordinary deterministic multitape machines and the frontier's fixed prefix-free effective machine code p. Let D_d, d >= 3, parse a valid prefix p of length <= floor(log_2 N), simulate its machine on the complete N-bit x for N^(d-1) simulated steps, negate a halted decision, and accept on timeout; malformed inputs reject. With the fixed common-tape model, O(N^d) time suffices, absorbing polylogarithmic universal simulation overhead. All fixed valid codes are permitted eventually. Fix an integer constant C_d giving a genuine global clock C_d(N+1)^d for D_d, including parsing.

For each valid p and N, define the canonical arithmetic sentence

    Phi(d,p,N): every N-bit x beginning with p is accepted by D_d
                 within C_d(N+1)^d actual steps.

Use sentinel-prefixed binary integer encodings of strings (so leading zeros survive), binary numerals and a fixed arithmetization of the ordinary-machine bounded computation predicate. The statement quantifies over a finite interval of integers representing strings of length N, with an existential finite accepting-computation encoding for each string. It must name the actual D_d and clock, not an arbitrary semantically equivalent formula. Exponentiation and finite computation can be represented by fixed arithmetical definitions; no N-bit unary numeral is needed. For fixed d and |p| <= log N, its syntax and construction cost are respectively O(log N) and polylog N (allow constants depending on d). Let

    Psi(d,p,N0) := forall n >= N0, Phi(d,p,n)

denote its uniform eventual version, using the same arithmetization.

Let T be a fixed computably axiomatized theory extending PA and sound for these sentences in the standard model. For the finite quantitative theorem only, use a proof encoding over a fixed binary alphabet with a deterministic multitape proof checker running in O((|proof|+|sentence|)^k) time for a fixed k >= 1. This holds for ordinary explicit calculi for PA; for other theories it is an explicit condition. No internal theorem asserting T's own soundness is assumed. The finite truth of Phi implies its provability in PA: enumerate the finitely many encoded strings, exhibit their genuine finite accepting computations and prove the finite exhaustive case split. This existence proof makes no size or efficient acquisition claim.

## 2. Theorem CRF-1A: uniform theorem coverage fails without assuming collapse

For every fixed d >= 3 and such T there is a fixed valid prefix p* and N0 such that Phi(d,p*,N) holds for all N >= N0, yet no sentence Psi(d,p*,L), for any integer L, is provable in T.

**Proof.** Construct a deterministic partial admission decider A^glob_T,d:

1. Read x, count N and parse its valid prefix p. Reject malformed inputs.
2. Run a fixed effective enumeration of T theorems with an explicit N-step budget for enumeration, parsing and comparisons combined. If an enumerated theorem is exactly Psi(d,p,L) with L <= N, accept. Otherwise reject upon timeout.

Soundness follows externally from T's soundness for Psi. The algorithm takes N^(1+o(1)) time including the initial scan, a binary counter and universal clock overhead. If T has a proof of a particular Psi(d,p,L), that fixed proof is eventually enumerated within the budget at every sufficiently large N, and every x in the corresponding cylinder is admitted. This remains true if checking the finitely many earlier theorem candidates takes O(polylog N) additional time for comparisons; cap all such costs within the budget.

Let p* encode this admission machine in the frontier's common-tape enumeration. Since its exponent is strictly below d-1, for all sufficiently large N and every x beginning with p*, D_d(x) = 1 - A^glob_T,d(x). Soundness forces A^glob_T,d(x)=0 and D_d(x)=1. Thus Phi holds eventually for this fixed cylinder. If any Psi(d,p*,L) had a T proof, the enumeration argument would force A^glob_T,d(x)=1 eventually throughout the cylinder, contradiction. QED.

The missed cylinder has constant density 2^(-|p*|). This is stronger than the failure of one selected proof-search algorithm: no T theorem of the specified uniform eventual form exists. It is not a proof that any individual finite sentence Phi is unprovable. Indeed each sufficiently large finite instance is PA-provable.

A finite coalition of recursively enumerable sound theories can be handled by interleaving theorem enumeration; no proof from any member proves the same resulting uniform eventual cylinder sentence. More generally a uniformly c.e. union with externally established soundness for these statements can be treated as one enumeration. An arbitrary non-effective union cannot.

**Reflection escalation control.** Add the true missed eventual statement (with a valid fixed N0) as one axiom to T, obtaining a sound extension T'. Its enumeration now covers the old cylinder eventually, but CRF-1A applied to T' produces a new missed prefix. This explains precisely why upgrading to a stronger theory proves the old external argument without closing the diagonal against its own admission scheme. It does not prohibit a different finite certificate construction.

## 3. Theorem CRF-1B: conditional finite-proof length barrier, one slowdown

Assume P=NP. Let gamma >= 1 be the fixed exponent of a deterministic solver for the universal unary-clock bounded nondeterministic acceptance language, as in the frontier; existence follows from P=NP. Fix rational b > 0 and d >= 3 such that

    max(1, gamma * k * b) < d-1.                 (CRF-crossing)

Then there exists one fixed p* such that for every sufficiently large N:

    (i)   Phi(d,p*,N) is true;
    (ii)  Phi(d,p*,N) has a T proof;
    (iii) every such explicit T proof has length > floor(N^b).

**Proof.** Define sound admission A^fin_T,d,b(x)=1 iff x has a valid parsed prefix p and there is a T proof of Phi(d,p,N) of binary length <= floor(N^b). Unlike the two-block historical verifier, this is a single existential proof guess and a deterministic proof check.

The initial scan to determine p and N costs N^(1+o(1)) time. Construct the compact sentence in polylog N time. The *remaining* bounded proof predicate on that compact sentence has a nondeterministic computation of time t=N^(kb+o(1)), since the proof length is N^b, the formula is O(log N), and its explicit checking cost is polynomial with exponent k. Guessing, delimiters, target comparison, and timeout are included. Encode this computation as a unary-clock instance (fixed verifier code, compact input, 1^ceil(t)); writing that instance costs N^(kb+o(1)). Under P=NP the fixed bounded-acceptance solver decides it in N^(gamma*k*b+o(1)). Choose explicit rounded polynomial clocks with arbitrarily small fixed slack. Importantly the original x is *not* fed into this solver: only its charged prefix/length extraction is needed. Thus the full deterministic admission exponent is

    u = max(1, gamma*k*b),                       (1)

not gamma^2 max(1,b,q), and even the linear source scan need not be multiplied by gamma. Source binding is supplied by the universal finite sentence naming the actual D_d, actual clock and actual parsed prefix. Soundness is semantic soundness of the fixed T; no self-reflection axiom or proof of the checker soundness within T is used.

Encode the admission decider as p*. The strict crossing ensures the common-tape simulation terminates within N^(d-1) steps eventually on every x of length N. On the cylinder for p*, D_d(x)=1-A^fin_T,d,b(x). Soundness forces D_d(x)=1 and A=0 everywhere on the cylinder. Since admission depends only on p* and N, the absence of admission is precisely (iii). The genuine finite accepting computations imply (ii), as above. QED.

For fixed d,p*, the formula has length O(log N), so the conditional lower bound is exponential in this succinct arithmetic formula length (at least 2^(Omega(|Phi|))). This is a bound on explicit T proofs of **this canonical finite cylinder encoding**, not on ordinary propositional tautologies of size O(log N); expansion of the universal finite statement can be enormous. Related finite-consistency proof lower bounds are known without the collapse hypothesis [3,4]; no general novelty claim is made for exponential lower bounds on succinct arithmetic sentences. The new connection is the fixed ordinary source D_d, eventual cylinder coverage, and the single-slowdown crossing (1). No claim of a proof-size lower bound for all proof systems simultaneously is made.

### Unconditional logarithmic control

If the proof checker has the stated polynomial cost, an ordinary decider can enumerate all binary proof strings of length at most floor(r log_2 N), for fixed rational 0<r<d-1, in time N^(max(1,r)+o(1)) including prefix parsing and proof checks. Thus the same diagonal yields, without P=NP, a true eventually accepting cylinder with no T proof of Phi(d,p*,N) of length <= floor(r log_2 N) at all sufficiently large N. This is a linear-in-log-N lower bound, not the polynomial-in-N bound in CRF-1B. It illustrates exactly where collapse enters.

### Explicit-output Levin control

For the family in CRF-1B, the shortest unbounded descriptive program that prints a T proof, given N in binary, can have constant code length: enumerate T proofs until finding the canonical target (for the sufficiently large true instances). But any ordinary bit-output procedure printing an explicit such proof takes Omega(N^b) time, by the proof-length lower bound. Its conditional Levin quantity |program|+log_2(runtime) is at least b log_2 N-O(1). This is an explicit-output bound, not a lower bound for a compressed proof system or a direct decider of the cylinder's truth.

## 4. Sufficient closing contract: finite cylinder proof contraction (FCPC-1)

A narrower certificate target than recovering histories, and a different coverage notion from SACL:

There exists one fixed sound, polynomially checkable T as above and an unbounded set of integers d with a nonnegative function g(d)=o(d) along that set such that for every fixed valid prefix p with Phi(d,p,N) true at every sufficiently large N, there are T proofs of Phi(d,p,N) of length at most N^(g(d)+o(1)) at infinitely many N.

Then P != NP.

**Proof.** Under P=NP choose gamma, and use fixed k of the chosen T. Choose d in the unbounded set sufficiently large that max(1,gamma*k*g(d))<d-1. Choose rational b>g(d) with strict slack preserving CRF-crossing. CRF-1B produces a fixed eventual cylinder p* whose canonical finite sentences have no proofs of length <= floor(N^b) at any sufficiently large N. FCPC-1 gives infinitely many such proofs on that same p*, contradiction. QED.

Even the specific target of polylog(N) proof lengths on infinitely many lengths of every eventual cylinder, for fixed T and an unbounded set of d, would suffice; the polylog exponent may depend on d and p. No need to exhibit a fast proof constructor. The target allows independent finite proofs, not a single T proof of the uniform eventual claim: the latter is already impossible for any fixed T by CRF-1A. The quantifier order is essential: fix T and k, then under collapse gamma, then d, then admission and its resulting p*. Choosing T depending on p* or d without uniform verification bounds is not justified. No formal implication between SACL and FCPC-1 is asserted; the latter specifically targets explicit arithmetic proofs of a more compact acceptance statement.

## 5. Resource ledger and hostile tests

- Initial scan: N^(1+o(1)) time, no suffix copied into bounded proof admission. Prefix and length fit O(log N) bits once parsed. The truth statement asserts the whole cylinder, not just a sampled suffix.
- Certificate: <= N^b explicit bits, guessed in the NP predicate. Proof check exponent k is fixed independent of d and b; all parsing and witness length checks charged. Unary clock construction and deterministic solver cost explicitly accounted in (1). There is no input-dependent advice.
- For the ordinary local-write implementation with total time T_all=N^(u+o(1)), peak work space and bit communication are at most O(T_all+N) if the source input is retained, and the cumulative-memory upper envelope is O(T_all*(T_all+N)). These are upper envelopes, not independent lower bounds on every solver. If a bounded proof is materialized it costs its length, and keeping it resident for R steps costs at least length*R in the charged bit-footprint model. The deterministic solver need not materialize a proof. A standard ordinary multitape time-to-circuit conversion is at most polynomial in the full time and source input length; circuit size is not used to infer the crossing.
- A proof of the external argument "the checker is sound, so the self-cylinder accepts" inside the same T would prove a uniform Psi if the time bound and simulation are also proved. CRF-1A shows that such a derivation cannot exist for its global admission prefix. For CRF-1B any proposed small finite proof runs into the explicit length obstruction under collapse. These two prefixes need not coincide.
- Adding a true global axiom to a stronger theory shifts the admission code and missed cylinder. Treating theoremhood in an unrestricted sound theory as an oracle would invalidate the time ledger.
- Cook–Reckhow polynomial boundedness under NP=coNP concerns explicit propositional formulas. It gives no polynomial-in-log-N arithmetic proof bound for these compact cylinder sentences. Translating a cylinder's universal bounded computation into explicit propositional form can require at least a large time-dependent expansion; no quasilinear-in-log-N translation is known here.
- The soundness assumption about T is external and only needed for these specified acceptance statements. This result does not assume the conjectured short proofs. It does not establish a nonrelativizing or nonalgebrizing proof of separation; canonical arithmetization uses ordinary machine transitions, and an oracle extension would need a separate soundness/encoding audit.

## 6. Literature and next attempt

[1] S. Cook and R. Reckhow, *The Relative Efficiency of Propositional Proof Systems*, JSL 44 (1979), 36–50, https://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf . Distinguish explicit propositional proof bounds from succinct arithmetic acceptance.

[2] P. Pudlak, *Reflection principles, propositional proof systems, and theories*, https://arxiv.org/abs/2007.14835 (2020). Reflection and proof-system simulation context; same-system reflection is not a free axiom.

[3] J. Krajicek and P. Pudlak, *Propositional proof systems, the consistency of first order theories, and the complexity of computations*, JSL 54 (1989), 1063–1079, https://doi.org/10.2307/2274765 . Finite consistency proof lengths and their relationship to optimal proof systems.

[4] P. Pudlak, *Incompleteness in the finite domain*, BSL 23 (2017), 405–441, https://arxiv.org/abs/1601.01487 . Context for quantitative links between truth, proof length and complexity; not an established FCPC-1 theorem.

[5] C.-P. Schnorr, *Satisfiability is quasilinear complete in NQL*, JACM 25 (1978), 136–145, https://doi.org/10.1145/322047.322060 . The universal unary-clock solver argument needs only a finite gamma, not a numerical identification with a RAM SAT exponent.

[6] PNP Research Program, [Semantic Acceptance, Shared Indexing, and Density Diagonalization](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), December 10, 2026. Source of the diagonal machine and existing density theorem.

**Next experiment:** try a *finite*, independently checkable reflection proof for the restricted prefix/length sentence with length sublinear in the source exponent. First design a canonical arithmetic or algebraic local proof format that handles the bounded universal simulation and clock comparison without expanding N^(d-1) steps. Then measure its proof length and verification exponent on explicit diagonal instances. Avoid using a uniform Psi theorem or the admission's own soundness as an axiom. If it requires the entire source tableau, it does not improve the crossing. Investigate whether a fixed stronger theory can prove the finite scheme for all relevant d and prefixes without being included in its own diagonal; CRF-1A makes the naive global-coverage approach impossible. FCPC-1 remains an unproved sufficient condition, and no general SAT lower bound or separation has been established.
