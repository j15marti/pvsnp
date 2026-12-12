# Bidirectional time-space squeeze with retained semantic rank (BTSR-1)

**Research note | December 11, 2026 (Pacific Time)**

**Status:** proved scoped simulation and resource restrictions, and a conditional separation criterion. Neither a source-specific contracting compiler nor a separation of P and NP is established. No priority claim is made.

## Abstract

We investigate alternating transformations that exchange time for space and space for time, with the objective of decreasing the complete resource budget over a full cycle. For a fixed padded deterministic checkpoint auditor, simultaneous time and space exponents induce a rank-one squeeze matrix with spectral radius (c+e)/2. A reusable universal auditor with radius less than one would violate the deterministic time hierarchy, independently of any P versus NP assumption. Thus a successful contraction must exploit a property of the particular source rather than an arbitrary deterministic machine. To make source preservation quantitative, we develop a canonical relationally hard truth table and measure the effective GF(2) rank remaining after auxiliary variables are eliminated. A fixed-PH oracle compiler retaining high semantic rank while repeatedly shrinking its fully charged representation would contradict P=NP (indeed NP subset P/poly). Known space simulations and checkpoint methods do not establish this compiler.

## 1. Model and existing dependencies

Use ordinary finite-alphabet multitape Turing machines with read-only input, unit head movement, and charged visited work-tape space. Every algorithm has fixed finite code. Time, peak work space, certificate length, oracle-query lengths, and generation and access costs are separate resources. For an oracle circuit, charged size counts inputs, gates and wires, including every ordered query wire. No cryptographic hardness, ETH, SETH, or free advice is assumed for uniform simulations. Nonuniform circuit statements explicitly permit hardwired constants.

This note complements, rather than replaces, the repository's canonical complementary-source diagonal U0028/U0465 and the ABRM batch bound. The latter requires source-authentic coverage as well as a subcritical native accepting cost. See [canonical source clocks](2026-12-11_affine_order_and_exact_source_clocks.md). The existing [U1407 one-sided virtual checkpoint theorem](../../bitmap_closure_agents/06_williams_transfers/2026-12-11_1825Z_one_sided_virtual_checkpoint_CM.md) concerns a different, cumulative-visited-memory model and one-sided UNSAT acceptance. Its bound alpha*(mu-1)>=1 is not replaced by the peak-space analysis below. U1354 already records the explicit one-layer checkpoint cost floor. U1429 addresses loss of projected source coverage. These distinctions are essential; see [unconditional index](../../../unconditional.txt).

## 2. Canonical relational hard source

Set

$$
g(m)=\log_2^*m,\qquad s=s_m=m^{g(m)},\qquad
r=2\lceil\log_2(s+2)\rceil,\qquad N=2^r=\Theta(s^2).
$$

Eventually r<=m and r=O(log s)=m^{o(1)}. Use bounded fan-in AND/OR/NOT circuits with free constants; CC counts internal gates. Let F be a length-N Boolean truth table. An indexed relationship generator G, given row/column indices and a constant-size selector, describes matrices U,V in GF(2)^(N x N) and a vector b in GF(2)^N. Extra auxiliary variables w are existential; the semantic constraint is UF+Vw=b.

**Lemma 1 (effective rank).** If the system is consistent, its compatible set of F has cardinality

$$
2^{N-\rho(G)},\quad \rho(G)=\operatorname{rank}[U\ V]-\operatorname{rank}V.
$$

Proof. Quotient GF(2)^N by im(V) with projection pi. Compatibility is precisely pi U F=pi b. The rank of pi U is dim(im U+im V)-dim(im V)=rho; the nonempty solution set is a coset of its kernel of dimension N-rho. An inconsistent system has no compatible F.

**Lemma 2 (relational counting).** There is an absolute K such that for every sufficiently large m a truth table exists satisfying, for every ordinary generator of t<=2s gates,

$$
(\exists w: U_GF+V_Gw=b_G)\ \Longrightarrow\
\rho(G)\le K(t+1)\log_2(t+r+2).
\tag{1}
$$

Proof. There are at most 2^{K0(t+1)log_2(t+r+2)} circuits with t gates, O(r) input bits and a constant number of outputs, for an absolute K0 (count gate types, incoming wire indices and output selectors). For a uniform F, a fixed compatible system of rank rho has probability 2^{-rho} by Lemma 1. The probability of violating (1) is bounded by the sum over t>=0 of 2^{-(K-K0)(t+1)log_2(t+r+2)}. Choosing K-K0>=3 makes this sum less than one. This proves simultaneous avoidance.

Select the lexicographically first table satisfying (1), and denote it F_m. Define D4(x)=F_m[x_1...x_r] for |x|=m, using zero at the finitely many exceptional lengths. This is a different canonical source from the earlier shortest-hard-circuit D2; their tables need not agree.

**Corollary 3.** CC(D4 restricted to length m)>s eventually. Otherwise fixing the unused inputs yields a size-s circuit for F_m. Generate U=I,V=0,b_i=F_m[i] with s+O(r)<=2s gates. Its effective rank is N, violating (1) since N=Theta(s^2).

The expanded construction is uniform: existentially guess F and universally check G, materializing matrices and using Gaussian elimination and a consistency test. For unary s and the above r, all descriptions and matrix computations are polynomial in s. Prefix search with a fixed Sigma_2^P oracle chooses the first F. Thus

$$
D4\in\operatorname{DTIME}^{\Sigma_2^P}(m^{O(\log^*m)}).
$$

This is not PH membership on the compact m-bit input. Under P=NP it supplies an ordinary deterministic initial decoder with T=s^{O(1)}; the same machine has S<=O(T). Its circuit lower bound is unconditional. No near-matching gate upper bound for this particular relationally hard source is asserted.

## 3. Checkpoint speedup (time traded against space)

For a fixed deterministic decider M on input x of length m, suppose simultaneous constructible bounds T,S hold. Enlarge S by O(log(T+m)+1) for head positions, clock and state, and call the serialized configuration length W. Absorbing accepting and rejecting configurations allow exact padding to the horizon.

Guess B+1 boundary configurations, universally choose one segment, and verify its replay for tau=ceil(T/B) steps, including endpoints, initial state and final acceptance. With a fixed multitape machine, storing/scanning the list costs O(BW) up to logarithmic overhead; replay starts with the selected work contents and input head, and locating its initial input head can cost O(m). This gives

$$
T_{\rm alt}=\widetilde O(m+BW+T/B).
\tag{2}
$$

Soundness is by induction from the unique actual initial configuration. Completeness uses the actual history of M. This is the standard checkpoint construction, not an uncharged deterministic speedup. Balance at B approximately sqrt(T/W) when T>=W to obtain soft-O(m+sqrt(TW)); otherwise use one segment.

For k fixed recursive rounds, subdividing only the challenged segment gives soft-O(m+kBW+T/B^k). Rounding B and the segment durations and padding to exact endpoints change constants or polylogs for fixed k. Optimization gives

$$
T_k=\widetilde O(m+(TW^k)^{1/(k+1)}).
$$

If T=s^{a+o(1)} and W=s^{b+o(1)}, the alternating exponent is (a+kb)/(k+1), with an input floor. There are O(k) quantifier blocks. A fixed number of rounds has fixed alternation, but letting k grow does not establish PH membership. Eliminating the blocks may introduce exponents depending on k.

## 4. One fixed deterministic checkpoint auditor

Define Q on an explicitly padded encoding (M,x,B,tau,W,1^H), using binary integer headers and a sequentially readable x field, then a unary padding field. Require

$$
B\ge1,\quad \tau\ge1,\quad (B+1)W\le H,\quad \tau\le H,\quad |x|\le H.
$$

Use a fixed effective encoding of machines and configurations, including complete work state and input-head positions. Malformed codes reject. Q accepts exactly when M's deterministic run from x fits the declared configuration cap W through B*tau native steps and ends accepting (absorbing halts). Equivalently, there exist B+1 admissible boundary configurations with all B bounded deterministic replay predicates true, with the initial and final conditions. Checking a replay also checks the cap throughout the segment. Include a size bound on the machine code in the actual input length; for each simulated fixed program it is constant.

Q is in Sigma_2^P by the explicit bounded quantifiers, and in P unconditionally by direct simulation for B*tau<=H^2 steps with polynomial universal-interpreter overhead. Its P membership is not itself the efficient simultaneous time-space bound below.

Assume a single deterministic implementation of Q on total input length L has simultaneous bounds

$$
T_Q(L)\le L^{c+o(1)},\qquad S_Q(L)\le L^{e+o(1)},\quad c\ge1,\ e\ge0.
\tag{3}
$$

For each fixed simulated program and polynomially constructible T,W, choose B and tau as above and

$$
H=O(\max\{|x|,(B+1)W,\tau,|\operatorname{code}(M)|+|\text{headers}|\}).
$$

The total padded length L is O(H). To preserve the space bound, do not write the full unary padding or copy x onto a work tape. Run the fixed Q implementation with a virtual sequential input: the small binary header is stored, unary padding and delimiters are computed from a head counter, and movement in the x field is mapped to the actual read-only input head. At a field boundary the actual head is retained at the corresponding endpoint. Counter maintenance and header access incur polylogarithmic overhead in time and O(polylog H) work space. An initial scan for m costs O(m); this is dominated since c>=1. This specific virtual input construction is not a free random-access simulation of an arbitrary virtual Cook-Levin formula.

For rigor in an iterative composition, choose rational upper exponents with strict slack, use integer constructible power caps, include clock and space rounding, and compile each fixed wrapper into a fixed machine code. Each iteration adds only a fixed number of tapes and logarithmic metadata. Bounds are for the same actual machine, not separately optimized algorithms.

## 5. Squeeze matrix and universal restriction

Normalize to s=m^{log^*m} for D4. Since m and logarithmic metadata are subpower in s, the exponent upper-envelope transformation from (3) is

$$
\begin{pmatrix}a'\\b'\end{pmatrix}
=\frac12\begin{pmatrix}c&c\\e&e\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}.
\tag{4}
$$

Here a,b are exponents of time and complete serialized workspace, with 0<=b<=a (one can use S<=O(T) if necessary); the equality describes selected resource upper bounds, not exact costs. The eigenvalues are 0 and lambda=(c+e)/2. Ignoring subpower terms for each fixed number of rounds, a_k+b_k=lambda^k(a_0+b_0). An ordinary deterministic decoder with a_k<1 contradicts Corollary 3 by the standard O(T log T) multitape-to-circuit simulation [4]; the input floor is subpower in s.

**Theorem 4 (universal auditor restriction).** In the exact virtual-input model of Section 4, no reusable universal implementation of Q can have c+e<2 in (3).

Proof. If strict inequality held, take slightly larger rational exponents c0>=1,e0>=0 with c0+e0<2 to absorb every subpower overhead. For an arbitrary polynomial-time language L0 on n-bit inputs, normalize resource exponents to n rather than s. Its fixed initial decider has some finite a0,b0. Unlike the D4 normalization, the ordinary input contributes exponent 1. Equation (4) then gives the upper-envelope recurrence

$$
a_{j+1}=c_0\max\{1,(a_j+b_j)/2\},\qquad
b_{j+1}=e_0\max\{1,(a_j+b_j)/2\}.
$$

The sum u_j satisfies u_{j+1}=(c0+e0)max(1,u_j/2). As long as u_j>2 the sum contracts geometrically, and thereafter it is bounded by c0+e0<2. A finite number of rounds, depending on the fixed initial decider but not on n, yields time O(n^{c0}) with the slack conventions above (or O(n^{c0+eta}) for any fixed eta>0). Thus every language in P would belong to a single fixed polynomial-time class, contradicting the deterministic time hierarchy for ordinary multitape computation [5]. QED.

This is an unconditional exclusion for the specified universal auditor, not a consequence of P=NP. Even without a collapse assumption, the universal loop cannot have spectral radius less than one. The conclusion does not constrain a separately defined auditor promised to receive only special source instances unless the universal proof's domain is retained.

Illustration, not measured algorithm performance:

| c | e | lambda | Formal behavior |
|---:|---:|---:|---|
| 1.2 | 0.2 | 0.70 | contraction, universally excluded |
| 1.5 | 0.3 | 0.90 | contraction, universally excluded |
| 1.8 | 0.2 | 1.00 | boundary |
| 2.0 | 0.5 | 1.25 | expansion |

## 6. Two-sided resource trade and the needed strict gain

A space-directed transformation may increase time:

$$
R_S:(T,S)\mapsto(T',S'),\quad
T'\le T^\lambda,\quad S'\le S^\mu,
\quad \lambda>1,\quad 0<\mu<1.
$$

A subsequent time-directed transformation may increase space:

$$
R_T:(T',S')\mapsto(T'',S''),\quad
T''\le (T')^\nu,\quad S''\le (S')^\xi,
\quad 0<\nu<1,\quad \xi>1.
$$

Their complete composition contracts both upper envelopes if lambda*nu<1 and mu*xi<1. In additive exponent coordinates this is the condition that each resource's saving exceeds its sacrifice. Polynomial factors in m are subpower in s for fixed rounds. These are algebraic sufficient conditions only. Actual transforms must preserve source semantics, include all representation and access costs, and be applicable again to their own outputs. If the output representation is an oracle circuit or a nondeterministic verifier, an ordinary deterministic time bound must not be inferred without its explicit simulation cost.

Williams [1] gives DTIME(T) subset DSPACE(O(sqrt(T log T))) for multitape machines. Shalunov [2] gives O(sqrt(L log L)) space for evaluation of explicit bounded-fan-in L-gate circuits via direct DAG-to-tree evaluation. Neither stated theorem guarantees preservation of the original time bound. Therefore assigning b=a/2 to the original time-T decoder without a simultaneous simulation is invalid. The block graph/recursive tree methods suggest source-specific implementations to investigate; no recurrence with the required two-sided saving is derived from them.

For the established SAT tradeoff literature, retain the repository's correction: the general polynomial time-space product exponent in Williams' Theorem 4.11 is phi=(1+sqrt(5))/2, whereas 2cos(pi/7) pertains to subpolynomial space. See the [correction audit](../../bitmap_closure_agents/04_diagonal_reflection/2026-12-11_2215Z_bitstream_all_cut_reflection.md#6-gccm-1-and-williams-audit). Those lower bounds must be applied at the actual explicit SAT input scale and in the matched machine model; they do not supply an upper bound from qualitative PH collapse. Buss and Williams [3] analyze limits of the specified alternation-trading rules.

## 7. Retain a third resource: semantic rank

For a source-bound indexed generator with charged size h, require actual compatibility UF_m+Vw=b for some w. The rank rho=rank[U V]-rank(V) counts independent source constraints, not internal bookkeeping.

An explicit useful structural case is triangular equations

$$
F_i+\sum_{j<i}a_{ij}F_j=b_i\qquad(i\in I).
$$

Their distinct pivots give rank |I| by taking the greatest leading index in any purported nonzero linear dependence. For ordinary compact generators, triangularity and unit diagonal can be checked by universally quantified O(log N)-bit indices. The count |I| must be established separately; universal checks of structure alone do not count an arbitrary succinct selector. Taking I to be a known interval is one simple way to certify its size. If auxiliary variables are present, eliminate or account for them before claiming source rank.

The parent-child signed-DAG case F_i+F_{p(i)}=b_i with p(i)<i gives rho=N-#roots if each nonroot contributes exactly one such equation. In a linear ledger w_{i+1}=w_i+F_i, fixing w_0 alone provides rank zero; additionally fixing w_N gives rank one. Authentication of internal transitions, or repeated hashing of their values, is not equivalent to a high independent rank about F_m. The ledger statement is only for the stated linear model, not a cryptographic claim.

**Fixed-oracle rank criterion.** Let A be one fixed PH language. If NP subset P/poly, Karp-Lipton and closure under the fixed-level simulation imply A has polynomial-size circuits, say CC(A at length l)<=K(l+1)^d with d>=1. In particular this also follows under P=NP. Substituting ordinary circuits for oracle gates in any charged generator of size h costs O(h^d): the sum of all query lengths and number of gates is O(h), hence sum_i(l_i+1)^d<=O(h^d). If the resulting size t<=2s, (1) implies

$$
\rho\le O(h^d\log(h+r+2)).
\tag{5}
$$

A high-rank source-compatible fixed-oracle generator violating (5) therefore suffices for separation. No rank or soundness premise follows solely from access to an oracle. Changing A between rounds changes its unknown exponent and invalidates the fixed-exponent argument.

## 8. Precise remaining theorem (BTSR / SPEED-RANK)

Start with the same canonical F_m and a source-compatible generator with h_0<=s^{O(1)}, rho_0>=s. Such a starting generator exists by hardwiring its full truth table as b in U=I,V=0, at charged size polynomial in s. This is not a compact initial generator and no efficient generation is required for the nonuniform criterion.

Prove that for one fixed A in PH, a source-specific pair of transformations can be applied for every fixed finite number j of rounds on arbitrarily large common eligible lengths, such that each completed round satisfies

$$
h_{j+1}\le m^{b_j}h_j^{1/2},\qquad
\rho_{j+1}\ge \rho_j/m^{c_j},\qquad
A_{j+1}=A_j=A.
\tag{6}
$$

Here b_j,c_j are fixed constants for each round. The transforms may increase one of time and space temporarily, but must pay all circuit/query wires, source conversion, and cold authentication costs in h. If transformations are uniform algorithms, their acquisition costs must also be separately reported. For the nonuniform criterion the existence of small resulting circuits is sufficient. The output need not retain every original equation, but it must remain compatible with precisely F_m and retain the stated effective rank.

For each fixed j, (6) implies h_j<=s^{C 2^{-j}+o(1)}, rho_j>=s^{1-o(1)}. Under NP subset P/poly, fix d from Section 7, then choose one constant j with d*C*2^{-j}<1. At arbitrarily large successful lengths, h_j^d log(h_j+r+2)=o(rho_j) and the substituted gate count is <=2s. This contradicts (5).

The implication is proved. The existence and repeatability of (6), and its applicability to the actual canonical F_m, are unproved. Its proof would establish NP not subset P/poly, stronger than P!=NP. A universal contraction of arbitrary inputs cannot substitute for source-specific reasoning. Neither a short name, a local hash, a small number of independent pivots in an unrelated source, nor independently optimized time and space bounds establishes (6).

## 9. Relationship to canonical self-prefix closure

The repository's separate PACD/ABRM argument (U0028, U0465, U0341/U0342) excludes an authentic accepting branch below its own source clock. Its cost bound is Q L_max^{gamma-1} times logarithmic overhead. A time-space squeeze might help construct certificates with Q<=n^{alpha+o(1)}, L_max<=n^{beta+o(1)} and alpha+(gamma-1)beta<d-1. But the rank theorem concerns F_m, not the PACD source; a transfer needs a separate source-identification and coverage theorem. No automatic transfer is claimed.

## 10. Audit and research priorities

| Statement | Status |
|---|---|
| Effective GF(2) semantic rank and canonical relational hardness | Proved in the stated indexed linear model |
| One-layer and fixed-depth checkpoint speedup | Standard simulation, scoped accounting |
| Rank-one squeeze matrix and universal c+e>=2 exclusion | Derived under the stated simultaneous virtual-input model |
| Williams/Shalunov square-root-space bounds | Established literature; no simultaneous original-time promise |
| Triangular rank verification | Proved for explicit compact ordinary generators; cardinality separately charged |
| Fixed-oracle high-rank contraction implies separation | Proved conditional implication |
| Authentic source-specific contracting transforms | Unproved |
| P vs NP separation | Not established |

Next: isolate source-specific DAG interfaces with bounded serialization and authenticated local evaluation; measure the same execution's time, peak space, cumulative memory, and query-wire cost; derive a reverse transformation that retains the first space saving; prove actual source compatibility and rank retention; then establish repeatability for every fixed round with the same oracle. Test counterexamples for auxiliary rank, repeated checkpoints, and loss of source identity. These are research tasks, not claims of successful completion. No numerical experiments or proof-assistant formalization were performed for this note.

## References

1. R. R. Williams. *Simulating Time With Square-Root Space*. STOC 2025. https://arxiv.org/abs/2502.17779
2. Y. Shalunov. *Improved Bounds on the Space Complexity of Circuit Evaluation*. CCC 2026. https://doi.org/10.4230/LIPIcs.CCC.2026.3
3. S. R. Buss and R. Williams. *Limits on Alternation-Trading Proofs for Time-Space Lower Bounds*. Computational Complexity 24 (2015), 533–600. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/ ; R. Williams, *Alternation-Trading Proofs, Linear Programming, and Lower Bounds*, https://arxiv.org/abs/1001.0746
4. N. Pippenger and M. J. Fischer. *Relations among complexity measures*. JACM 26 (1979), 361–381. https://doi.org/10.1145/322123.322138
5. J. Hartmanis and R. E. Stearns. *On the computational complexity of algorithms*. Transactions of the AMS 117 (1965), 285–306. https://doi.org/10.1090/S0002-9947-1965-0170805-7
6. R. Kannan. *Circuit-size lower bounds and non-reducibility to sparse sets*. Information and Control 55 (1982), 40–56. https://dspace.mit.edu/entities/publication/ad059c80-ec46-408e-918a-3f5cee2242d1
7. R. M. Karp and R. J. Lipton. *Turing machines that take advice*. L'Enseignement Mathématique 28 (1982), 191–209.
8. Project: [unconditional.txt](../../../unconditional.txt), [AGENTS.md](../../../AGENTS.md), [canonical source clocks](2026-12-11_affine_order_and_exact_source_clocks.md), [U1407 virtual checkpoint amplification](../../bitmap_closure_agents/06_williams_transfers/2026-12-11_1825Z_one_sided_virtual_checkpoint_CM.md).
