# RRQ-1: Reverse-rank quotient of chronological relational proof games

December 11, 2026 UTC (December 10 Pacific). Algebraic certificates track.

**Status:** exact game quotient and a conditional proof-extraction bound, not an unconditional SAT lower bound or a P versus NP proof. The quotient uses the semantic periods of a payoff, rather than reconstructing each interface wire from the original witnesses. Classical linear algebra and quantifier distribution are not claimed as new; the proof-game integration and charged comparison are the contribution.

## 1. Intake

Read the [current README](../../../README.md) (blob a28239c867d432a8e974206fc2e2c8dd3e55bdff), [time-indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [BII-1](2026-12-11_0029Z_bidirectional_interface_batched_interpolation.md) (dc377e53525f36403063098fa72c34fa9fb56593), and [SASI-1](../06_proof_integration/2026-12-11_0058Z_simultaneous_affine_signature_interpolation.md) (59689d319cb0326d0df7f72a86bff0ecdfcc120f). The README additionally records PACD, RWB, ITRA, ASL, ADRA and STMA. BII uses a chronological game over promoted crossing wires, with batched path checking. SASI removes ownership-run caps when the actual promoted and one player's private pivot values factor through two independent witness summaries. This note takes a different route: factor only the *separator payoff* through an additive quotient. Raw wire values may have arbitrarily high separate communication complexity.

## 2. Exact reverse-rank elimination (RRQ-1A)

Fix public input u. Let v=(v_1,...,v_h) be promoted Boolean interface choices in a fixed chronological order. Each coordinate is quantified existentially or universally, according to its owner. The final payoff S(u,v) can be arbitrary nonlinear, subject to a common linear quotient:

    S(u,v)=F(u,Lv),       L:F_2^h -> F_2^a, rank rho.

L, the ordering and ownership are independent of u. This assumption is about the evaluated payoff, not affine extension gates, linearity of F, or the existence of small circuits for F. Denote the columns of L by l_j. For any Boolean function g on the image of L, define E_l g(s)=g(s) OR g(s+l), A_l g(s)=g(s) AND g(s+l). These implement one chronological existential or universal choice on the residual payoff, respectively, evaluated from the last choice backwards. Each operator creates invariance under translation by l, and preserves every existing translation invariance: both claims follow by substituting s+w in the two operands. Thus the function after eliminating a suffix is invariant under the span of its columns, irrespective of owners.

Select a basis by scanning the columns backwards. Retain l_j if and only if it is outside the span of later retained columns. If l_j is in that span, its operator acts as the identity on the suffix residual, so dropping that quantifier leaves the game value unchanged. Induct backwards through all h positions. Exactly rho columns survive. Set all deleted coordinates to zero and keep the retained coordinates in their original chronological order, with their original owners.

**Theorem:** the original quantified game and this rho-choice subgame have exactly the same value for every u, including arbitrary alternating ownership. No grouping of opposing choices is permitted. The proof holds for *all* starting syndromes, not only the zero initial syndrome.

This is a semantic contraction in the number of interface choice bits: h becomes rho. The retained positions can be represented by rho original variable IDs, each of J bits, and their owners, with no dense recovery map needed in extraction. If the full L is explicitly supplied, backward Gaussian elimination computes the list in polynomial time in its full encoding (a straightforward repeated-scan ordinary tape implementation suffices); this discovery cost is not claimed subcritical or free. In the nonuniform extraction below the list is selected from an honest proof and charged in the resulting circuit. It is not a uniform admission hint.

Why reverse order matters: for S(v)=v_1 XOR v_2, with exists v_1 forall v_2, the game is false. Keeping the later column and deleting the earlier gives forall v_2 v_2, also false. Keeping the earlier instead gives exists v_1 v_1, true. In particular arbitrary rank-basis selection or elimination in forward order is unsound for this application.

## 3. Minimal translation-complete summary (RRQ-1B)

Define the common period subspace P={w : for every u,v, S(u,v+w)=S(u,v)}. It is a subspace: zero is a period and the sum of two periods is a period. Let rho*=h-dim(P). A linear quotient of rank rho* exists by taking any basis of the quotient F_2^h/P; any valid L must have ker L subset P and rank at least rho*. Moreover an arbitrary deterministic summary M(v), even nonlinear, from which one can recover S(u,v+w) for *all* u and additive continuations w, must distinguish different cosets of P. If M(v)=M(v'), then S(u,v+w)=S(u,v'+w) for every u,w, making v+v' a common period. Thus a fixed-width summary needs at least rho* bits. The quotient achieves that exact bound. This lower bound concerns translation-complete information transfer, not evaluating the final quantified answer. It assumes no independent access to the original v.

Parity of h bits has rho*=1 and can eliminate h-1 choices even if all original interface wire values are independent. In contrast S(u,v)=v_{index(u)} with enough public address bits has P={0}: rho*=h. For that family universal payoff quotient compression is impossible, although this says nothing about the difficulty of computing its quantified answer. Both examples are abstract payoff families, not claims about coverage of actual PACD refutations.

## 4. Charged extraction from BII (RRQ-1C)

Let A(u,y) and B(u,z) be the complementary split CNFs of BII, exactly one satisfiable for every u. Fix an honest indexed ER refutation, with topologically ordered conservative extension definitions, promoted variables with chronological owners, and BII separator S(u,v). BII's game equals f(u)=1 iff A is satisfiable. Suppose its *evaluated* S has an exact common quotient of rank rho. Apply RRQ-1A, keeping only the reverse-basis list. The separator at each chosen v is evaluated by the existing private-pivot resolution game; all deleted promoted variables are set to zero. No claim that the resulting sparse v is a genuine extension trace is necessary: BII's separator is defined on all shared assignments and its game equivalence applies before quotienting.

Use N=original input length, m=|u|=O_d(log N), fixed clock exponent d, B0=charged index bits, Q=worst-case clocked ordinary multitape metadata lookup time, D=proof path length bound, J=O_d(log N) full ID length. Require the honest accessor to distinguish original shared, promoted and private pivot IDs, with correct ownership and actual source/extension metadata, including all source access and index scanning. The fixed private-pivot ownership-run cap k is independent of N and of the later choice of d. The selected list of rho IDs and owners is part of the hardwired charged description. For a fixed assignment to these rho bits, use BII's final existential path transcript and sorted join. Include all original shared u bits in the assignment table, only retained promoted IDs and their chosen bits, and allow a missing promoted request to mean zero (never for an original shared ID). Verify distinct retained IDs, transcript and choice consistency. The absent-ID rule uses honest classification; it does not infer proof validity from a claimed classification.

The matrix has at most k+2 quantified blocks (pad to one common alternating prefix with dummy choices) and ordinary multitape time

    V = soft-O(N+B0+(rho+m)(J+1)+(D+1)(Q+J+1)).

BII's previous h term is replaced by rho. Sorting the table and all requests is charged, as are path bits, input and index scans, and all local metadata. Fixed tape count suffices. Pippenger-Fischer [2] gives bounded-fan-in circuit size O(V log(V+2)) from this fixed-machine deterministic matrix; all quantified bits and list constants are counted. If retained interface ownership runs are bounded independently of d and N, append those blocks to the front. With rho=N^(eta+o(1)), the total exponent is max(1,b,eta,q+delta), where B0=N^(b+o(1)), Q=N^(q+o(1)), D+1=N^(delta+o(1)).

There is a second alternative that removes the interface-run cap completely when rho is logarithmic. Expand only the rho retained choices as a Boolean tree, using OR for an existential owner and AND for a universal owner. At each of 2^rho leaves put a fresh copy of the above fixed-block quantified matrix evaluated at its retained assignment. These copies have disjoint quantified bits. For independent bound variables x,y, any Q in {exists,forall}, and either connective op in {AND,OR},

    (Qx P(x)) op (Qy R(y)) = Q(x,y) (P(x) op R(y)).

This is true even for forall with OR (if both universal statements are false, choose both counterexamples independently), and exists with AND (choose both witnesses independently). Free public bits may be shared. Move each common quantifier block across the entire tree, one block at a time, keeping disjoint copies and preserving order. The final circuit has the same at-most-k+2 blocks as a leaf, regardless of the interface ownership switches. It has size and total quantified width

    C_ext = soft-O(2^rho V),

with all leaf copies, list constants and internal tree gates charged. No claim of cost-free duplication. This is a nonuniform circuit extraction; the explicit expanded encoding can be emitted by enumerating all retained assignments and copying the uniform matrix circuit, if the full honest index and selected list are available. A conservative polynomial in its output size suffices on a multitape machine, not a promised subcritical uniform constructor. The size bound, rather than that constructor, is used below.

## 5. Conditional forbidden region for proof extraction

Assume NP=coNP. For any fixed block cap K there is a single f in NE intersect coNE with quantified-circuit size Omega(2^m/m) for every sufficiently large m, where size includes all quantified input bits. As in SASI/BII, count encodings shorter than 2^m bits with fixed slack, then select the lexicographically first missing truth table. On unary padded length 2^m, the prefix-extension predicate belongs to fixed PH: existential table, universal small circuit descriptions, and a fixed-level test comparing quantified circuit semantics across the explicit truth table. NP=coNP collapses both polarities to NP, so one can guess and verify each adaptive prefix answer in polynomial time in 2^m for either bit value. The counting conversion uses O(s log(s+2)) encoding bits for s gates and charged quantified bits. Thus no independent circuit hardness assumption is used. Choose K=k+2 for the expansion.

Use the same split complementary Cook-Levin hard family as BII with m=r floor(log_2 N), r a fixed positive integer, and d>K0*r+2 with fixed K0 absorbing both hard-function verifiers and normalization. The co-source accepts its fixed cylinder because no common u has both independent accepting witnesses. This is a split encoding; no cheap translation from arbitrary raw universal-tableau refutations is presumed. Suppose honest indexed proofs with the charged bounds above exist infinitely often, with rho<=lambda log_2 N+o(log N) for fixed lambda>=0, and the same fixed private-pivot run cap k. Then C_ext<=N^(lambda+max(1,b,q+delta)+o(1)). Comparison to the hard-table lower bound implies

    lambda + max(1,b,q+delta) >= r.                (RRQ-1D)

A strict violation excludes such indexed proofs at all sufficiently large N. This holds even for nonuniform selection of the honest proof and basis; it does not require proof discovery to be efficient. In the alternative fixed-interface-run regime use max(1,b,eta,q+delta)>=r against the appropriate fixed larger block cap. The two inequalities can concern different hard functions. The logarithmic-rank inequality removes the interface-run cap, but does not remove the private-pivot cap. SASI achieves a different two-block result with no cap on either when actual witness-summary recovery exists. Neither condition implies the other in general.

**Factor pushing an algorithm into a forbidden region:** RRQ-1D is a conditional necessary joint index/lookup/depth/semantic-rank bound for this exact split proof-extraction model. An extractor simultaneously claiming smaller exponents than the strict threshold would compute a hard quantified-circuit function too cheaply. It does not put an unrestricted SAT algorithm into a forbidden region, and local proof admission does not need to evaluate the game.

## 6. Authentication and closing attempt

For an explicit Boolean payoff circuit C of size Lc, testing the asserted common linear quotient is equivalent to absence of a collision witness u,v,v' with Lv=Lv' and C(u,v) != C(u,v'). A circuit for this witness predicate uses O(Lc+h*a) gates for a dense a-row matrix and ordinary explicit inputs; all construction and encoding costs are charged. Already the rank-zero test is coNP-hard: for arbitrary C0(z), let C(v)=t AND C0(z) with v=(t,z). C is constant iff C0 is UNSAT. Thus a rank hint is not a free authentication mechanism. For an indexed separator with fixed private-block cap, compare its exact quantified semantics; doing so can require additional quantifier blocks and the original h-bit domain. No subcritical authentication bound follows. Algebraic cancellations or a syntactically verified factorization might establish this identity without traversing the full history, but are not supplied by the rank theorem.

PACD's local two-block refutation admission on an actual co-source has charged exponent a_adm=max(1,b,q,g), with g for any separately charged source access, and NP=coNP converts the inner universal test with one fixed unary-clock slowdown gamma. The strict crossing is gamma*a_adm<d-1. For the deterministic D_d with P=NP, two slowdowns give gamma^2*a_adm<d-1. The retained-epsilon coverage premise a_J<=kappa*d*prod(1-eps_j)+K_J, K_J independent of d for fixed J, divergent sum eps_j and vanishing missed accepting density would suffice by choosing finite J first and large fixed d second. RRQ shrinks *interface choice length*, not the local admission exponent. Claiming an iterative contraction of a_adm from this result would be invalid. In particular the quotient need not provide a proof of absence of an accepting branch. AXIOM-LOCAL still needs an independently sound compact acceptance/refutation certificate; self-admission cannot serve as its own axiom.

This iteration uses exact ordinary Boolean semantics and F_2 linear algebra, no general deterministic PIT, no ETH/SETH or unproved circuit lower bounds. The reverse-rank argument works for arbitrary payoff functions and hence does not itself establish nonrelativization or nonalgebrization. IPS identities must be authenticated (Grochow-Pitassi [3]); an identity on the Boolean cube is not automatically a formal polynomial identity. Barrington [4] converts depth-O(log n) bounded-fan-in circuits into polynomial-length width-five programs (uniformity as in the theorem); arbitrary quantified indexed proofs have no such depth bound and a word of polynomial length in the wrong scale is not a free decoder.

## 7. Mandatory Williams audit

* **Alternation trading.** For every fixed c<2 cos(pi/7) the joint deterministic random-access SAT regime n^(c+o(1)) time and n^o(1) space on explicit encoded SAT length n is excluded (strict slack). Buss-Williams [5] identifies the ceiling of their proof rules, not an upper bound on SAT. For fixed 1<c, 0<s<1, c+s<2, their exact positive-space test uses an ABE-achievable triple (mu,nu,l), seed (1,c+s-1,1), with R=c(c+l*s)nu/(c+s). In R coordinates composition (Lemma 7.23) is mu'=max(mu1,R1*mu2), l'=l2+1, R'=c(c+(l2+1)s)*mu1*R1*R2/(c(c+l2*s)*mu1+R1*R2). The ABE rules include weakening/subsumption. Theorem 9.18 gives a refutation iff some achievable ABE triple satisfies c*mu*s<1 and R<1. No new c,s pair has been obtained by RRQ: it is a nonuniform quantified-circuit extraction on a split source, not one uniform SAT solver attaining joint time and space bounds. The explicit SAT length n cannot be replaced by N or m=r log N without an actual reduction. In particular a fixed-exponent forbidden region cannot be extrapolated to arbitrary polynomial c.
* **Algorithms to circuit lower bounds.** Williams [6], author manuscript Thm. 1.1, assumes for all fixed k an ordinary uniform deterministic or co-nondeterministic algorithm for general Circuit-SAT on n Boolean inputs and n^k gates with 2^n poly(n^k)/s(n) time, for a superpolynomial common savings s(n). Conclusion NEXP not contained in P/poly. Thm. 1.2 uses a fixed exponential saving 2^((1-delta)n) poly(M) for arbitrary gate count M to get exponential circuit hardness for a language in E^NP. P=NP supplies the polynomial-time SAT algorithm but these conclusions do not contradict it. RRQ's fixed honest indices are nonuniform and concern a separator game, not a general SAT solver; cannot instantiate this implication independently. Williams's ACC result [7] rules out polynomial-size nonuniform ACC for NEXP, with fixed depth and fixed MOD modulus (stronger bounds in paper); the index accessor and extracted matrices are not restricted to ACC. The corrected self-improvement paper [8] gives size-regime-specific Circuit-SAT/#SAT/QSAT improvements, not rank coverage for arbitrary proofs. No transfer from these restricted results to arbitrary circuits is asserted.
* **Square-root space.** Williams [9] gives for every t(n)>=n, ordinary multitape TIME[t] subset SPACE[O(sqrt(t log t))]. Applied to the deterministic matrix time V on its explicit encoded input and charged tapes, this gives a separate low-space evaluation of order soft-O(sqrt(V)); it does not preserve V time or provide the same branch and advice budget. Applied to a deterministic evaluation of a full expanded quantified expression it would use that evaluation's actual time, not merely its matrix size. Shalunov [10] gives O(sqrt(C log C)) work space for explicit bounded-fan-in C-gate circuit evaluation (not quantified-circuit truth for free). Sibgatullin-Williams [11] October 2026 extend space simulations to broader models, including unbounded-fan-in AND/OR/XOR circuits on n gates in O(sqrt(n log n)) space; [12] Dec 9 2026 gives fine-grained RAM P-completeness and quasilinear multitape reductions. Neither supplies a generic fast low-space multitape proof-query evaluator or arbitrary deterministic RAM simulation with quasilinear overhead. No verified newer result here supplies simultaneous time/space crossing.
* **CM, time, circuit size, information.** On the actual sequential leaf implementation peak visited work space <=O(V), and resident-bit CM <=O(V^2), with a B0-bit resident index held R0 steps contributing B0*R0. For a complete explicit expansion, count all copies and their actual construction costs; do not multiply old time by separately optimized square-root space. The period theorem gives exact rho* information bits only for all-translation summary semantics, not a lower bound on Shannon bits transferred by every solver. We have no joint work/CM or circuit-to-admission mandatory transfer that forces a PACD algorithm across a forbidden region.

## 8. Reproducible finite control

Exhaustively evaluated all Boolean payoffs on F_2^2, all ordered column lists of lengths 1 through 4, and all existential/universal owner assignments. Compared the original game function at every syndrome with the reverse-basis-restricted game function. 74,880 cases, zero mismatches. The following checker is included for reproducibility (not an asymptotic proof):

```python
from itertools import product
n=bad=0
for h in range(1,5):
    for cols in product(range(4),repeat=h):
        span={0}; keep=[]
        for j in range(h-1,-1,-1):
            if cols[j] not in span:
                keep.append(j)
                span|={a^cols[j] for a in span}
        for owners in product((0,1),repeat=h):
            for mask in range(16):
                def run(ids):
                    f=[(mask>>s)&1 for s in range(4)]
                    for j in ids:
                        f=[(f[s]|f[s^cols[j]]) if owners[j]
                           else (f[s]&f[s^cols[j]]) for s in range(4)]
                    return f
                n+=1
                bad+=run(range(h-1,-1,-1))!=run(keep)
print(n,bad)
```

**Challenge to completing the proof:** prove that the actual co-diagonal sources have compact sound proof admission coverage, or independently authenticate a low-rank payoff quotient and establish a mandatory transfer from its extraction cost to admission cost. The rank of the abstract payoff can be full, and checking the factorization is itself computationally substantial. No proof of general coverage, retained-epsilon contraction of admission, or separation.

**Next experiment:** find a source-bound algebraic certificate of common period generators using paired-monomial cancellation (RWB/PMR), with bounded branch time on the original input scale; test whether the same proof index can certify those identities without scanning all promoted variables. Independent mathematical review and a full ER decoder implementation remain pending.

## References

1. P. Pudlak, [Lower bounds for resolution and cutting plane proofs and monotone computations](https://doi.org/10.2307/2275549), JSL 62 (1997), interpolation context. BII's specific game proof is given in the linked track note.
2. N. Pippenger and M. J. Fischer, [Relations among complexity measures](https://doi.org/10.1145/322123.322138), JACM 26 (1979).
3. J. Grochow and T. Pitassi, [Circuit complexity, proof complexity, and polynomial identity testing](https://arxiv.org/abs/1404.3820), JACM 2018.
4. D. Barrington, [Bounded-width polynomial-size branching programs recognize exactly those languages in NC1](https://people.cs.umass.edu/~barring/publications/bwbp.pdf), JCSS 38 (1989).
5. S. Buss and R. Williams, [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), Computational Complexity 24 (2015), Def. 7.11, Lemma 7.23, Thm. 9.18.
6. R. Williams, [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf), SIAM J. Comput. 42 (2013), author manuscript Thms. 1.1-1.2.
7. R. Williams, [Nonuniform ACC Circuit Lower Bounds](https://doi.org/10.1145/2559903), JACM 61 (2014).
8. R. Williams, [Self-Improvement for Circuit-Analysis Problems](https://eccc.weizmann.ac.il/report/2023/082/), corrected ECCC revision, STOC 2024.
9. R. Williams, [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025.
10. Y. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html), CCC 2026.
11. D. Sibgatullin and R. Williams, [Space-Efficient Simulations Beyond Multitape Turing Machines](https://eccc.weizmann.ac.il/report/2026/223/), ECCC 2026.
12. D. Sibgatullin and R. Williams, [Fine-Grained P-Completeness](https://eccc.weizmann.ac.il/report/2026/366/), ECCC Dec 9, 2026.
