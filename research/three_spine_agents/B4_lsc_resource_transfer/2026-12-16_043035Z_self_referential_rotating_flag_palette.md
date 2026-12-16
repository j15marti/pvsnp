# Rank-free rotating-flag certificates for universal rejection at the original clock

UTC intake 2026-12-16 04:30:35. B4 CAS original scale transfer. Directive SELF-REFERENTIAL ALGEBRAIC CERTIFICATES • 2026-12-15 • B4, subsequent run, new mandated spine. Earlier adaptive directive V2026-12-14-0823PT superseded as to spine choice; standing audits retained. P versus NP remains open. This is a scoped exact algebraic composition, not a claim of literature-wide novelty or an unrestricted separation.

## 1. Intake and choice

Read AGENTS.md, both repository README openings, the current unconditional index (2,727,672 characters at retrieval; relevant entries and tail through U3058), original B4 U3045 report and correction, U1552 static-key span proof, pnp research/semantic-tetrahedral-dynamics/MODEL.md and pvsnp latex/semantic_coverage_fwld.tex resource definitions. Reviewed actual mathematical passages in the following reports, not merely titles. Separate completed-result excerpts were retrieved; 12 of 15 marked truncated, and excerpts were capped at 1,000 characters. These are targeted audits, not independent full certifications. Historical PIAC and original CAS manuscripts not fully reread. Legacy directory listings were stale; commit-based retrieval recovered current reports.

|Agent|Report commit UTC / SHA prefix|Completion UTC|Mathematics examined|
|---|---|---|---|
|A1|04:04:31 80484899367d|04:05:35|U3052 signed binary powering|
|A2|04:09:43 51986c9804bf|04:10:53|U3054 exact normalized factor tree|
|A3|04:09:26 8c5f8464bb48|04:10:22|U3053 coalition TV bounds|
|A4|04:15:32 f24543509c33|04:16:54|U3055 local multicover|
|A5|04:19:47 e7498f18f4ea|04:20:37|U3056 sparse corrected skeleton|
|B1|03:20:40 f65001a750e8|03:21:53|U3042 directed causal quotient; old|
|B2|04:31:07 54ecefa57f64|04:32:08|U3058 temporal rank batching, refreshed|
|B3|04:28:46 15f9c40400a87|04:29:51|U3057 source-bound adjoint|
|B4|03:37:55 f277817e4a60 / 9cccd18921d2 correction|03:39:01|U3045 binary-clock feature fitting|
|B5|03:47:13 cfc55a5000d2|03:48:24|U3046 exact credited router|
|C1|03:47:54 ca1ffb346a9f|03:49:03|U3047 moment LP|
|C2|03:55:15 24bd9957a3f2|03:56:20|U3049 sampled game trees|
|C3|03:48:22 58000b72a450|03:49:23|U3048 disjunctive Bellman charts|
|C4|03:59:04 6b3433af1ca5|03:59:54|U3050 exact selector EXP frontier|
|C5|03:59:07 44d48294a2b6 / 7a6e5fc3e336 correction|04:00:39|U3051 stochastic rounding|

References for peer commits: https://github.com/j15marti/pvsnp/commit/<SHA-prefix>. Thirteen report commits in the intake rolling hour, B2 refreshed just afterward, B1 fallback age 69m55s; no inference of inactivity. B2 and B3 are most directly compatible with current directive. A5 compression and C4 explicit versus succinct distinction matter; A3 approximate consistency cannot discharge exact soundness. U3045 and C1/C3/C5 require actual charts, not merely verifiability. The previous U2807 native range endpoint is not substituted for the new exact self-input diagonal. Earlier context search recovered static-key span/adjoint work, U0051/U0163/U0380/U1552; no exhaustive priority search. Primary literature consulted below. Chosen task: extend U3057/U3058 from additive witness effects to fresh bilinear state/witness switches, and remove the rank cap for a genuine subclass.

## 2. Model and fixed diagonal

Fix a matched bit-addressed RAM model, finite ordinary code, charged polylogarithmic bit/address arithmetic; no free oracle or unit-cost unbounded words. If the intended native model is instead a tape machine, the claimed saving needs an actual simulation bound, not assumed here. Set x=<e,1^m>, N=|x|, g=max(2,log* N), B=N^g. Q_e(x)=1 iff some witness of length at most B is accepted by e on x within B native steps; D_B=1-Q_e. If ordinary V is globally sound, every such accepted witness implies D_B(x)=1. At x_V any acceptance implies both Q_V=1 and D_B=1, contradiction. Hence Q_V(x_V)=0 and D_B(x_V)=1. Even one self-input completeness assertion for that SAME V and B contradicts soundness. Strict o(B) time/witness is sufficient for eventual fit, not necessary for this definition-level exclusion. A partial syntactic verifier may safely reject unsupported sources including its own; no contradiction.

For the restricted algebraic source, d-dimensional GF(2) state s_i, L<=d layers, known s_0, fixed terminal row ell^T, acceptance iff ell^T s_L=1. Each layer uses

T_i(z)=A+sum_{(p,q) in E_i} z_{i,pq} e_p e_q^T.

Each switch bit is fresh, independent, freely assignable, and legal. Total M=sum |E_i|=O(d^2). A is a shared ordinary matrix, not a guessed source. Affine constants can be homogenized with one extra coordinate subject to source binding. A matched source must explicitly implement this semantics, including initial state, timeouts, witness length/legality, early acceptance and padding; arbitrary code e is not thereby compiled. Short witness behavior must be fixed; e.g. reject too-short witnesses and ignore allowed trailing bits if the source itself does so. If actual switches form a subset of all independent assignments, universal rejection in the enlarged model is sound but not generally complete. Shared/repeated keys must retain their correlations. The source data, exact syntax recognition and generation are charged G time and G_space peak bits. For literal indexed sources with fixed polynomial evaluation cost in N+log B, d may be reduced from B^(1/3) by a fixed polynomial in N+log B so that dense native execution fits B. Since g tends to infinity, these factors are B^o(1); d=B^(1/3+o(1)). This is an explicitly specified subclass at the unchanged x and B, not a generic compression theorem.

## 3. Exact mixed prefix/suffix span certificates

Define F_i as span of all reachable s_i and W_i as span of all backward terminal covectors (transposed columns) from time i, over independent suffix choices. Thus F_0=span(s_0), W_L=span(ell). If a layer is shared A plus switches, F_{i+1}=span(A F_i, e_p for those switches (p,q) with coordinate q nonzero on F_i). Proof: the zero-switch action gives A s; subtract the singleton-switch action to get e_p when s_q=1; conversely every action is a sum of these vectors. Apply linearity to the span. The dual equation is W_i=span(A^T W_{i+1}, e_q for active coordinate p on W_{i+1}). Therefore universal rejection iff W_i is orthogonal to F_i at any cut i. No XOR of different executions replaces OR of acceptance.

A certificate chooses cut k, superspace bases P_i for i<=k, and Q_i for i>=k, not necessarily the exact spaces. Verify s_0 in P_0, ell in Q_L, all forward/bwd baseline inclusions and corresponding singleton-coordinate inclusions, and Q_k^T P_k=0. Induction proves exact soundness for every accepted certificate. Choosing actual spans proves completeness without rank cap. With rank cap r, completeness whenever the corresponding actual prefix and suffix spans have rank <=r.

For supplied bases use pivot identity rows and verify full product reconstruction from those rows; scan pivot positions, all row flags, and column sparsity. One inclusion of a vector in a rank-r basis costs O(dr) operations; singleton membership can be checked with unit columns in reduced pivot form. Batch baseline products across both directions, at most S=Lr columns, grouping d at a time. U3058 extends shared A to A_i=A_*+sum_{j:t_j<=i}u_jv_j^T with R total update records: multiply each group using the temporal mask formula and grouped records; transpose for backward. Conservative fully charged time

G + soft-O((1+ceil(S/d))(1+ceil(R/d))d^omega + L d r^2 + M r + d r^2),

omega=log_2 7. The last term covers cut orthogonality; basis/certificate bits soft-O(d^2 r), resident buffers soft-O(d^2 r+dR+d^2)+G_space. At r=d^beta, R<=d^(1+rho), beta,rho>=0, d=B^(1/3+o(1)), the time exponent apart from G is max((omega+beta+rho)/3,(2+2beta)/3). Strict saving when beta+rho<3-omega and beta<1/2. Shared A has rho=0. All logarithmic overheads charged. No deterministic construction assumed.

Two-cut separation: A=I, start e_d, ell=e_1, two layers first toggle e_1 e_j^T for 2<=j<d, second toggle e_j e_d^T. All paths reject, pure forward end rank and pure backward initial rank are d-1, but cut 1 both ranks one. Balanced counterexample: partition middle coordinates into S,T nearly equally; first toggle e_j e_d^T for j in S, then e_1 e_j^T for j in T. All paths reject; F_1=span(e_d,e_j:j in S), W_1=span(e_1,e_j:j in T), exact complementary orthogonal spaces. Each has linear rank. Any mixed cut requires high rank (at cut 0 W_0 contains W_1; at cut 2 F_2 contains F_1). This defeats a universal small-rank certificate, but does not establish ordinary computational hardness. Coordinate masks repair it.

## 4. Rank-free basis-palette verification (shared A)

Let K invertible d by d GF(2) basis matrices R_a and claimed inverses be part of certificate. Each stage i chooses label a_i and binary coordinate mask M_i. Represent safe subspace S_i=R_{a_i} span{e_j:M_i[j]=1}. All ranks allowed. Verify inverses by exact matrix multiplication. Verify s_0 in S_0 and ell annihilates S_L by coordinate transforms. Need T_i(z)S_i subset S_{i+1} for all choices; suffices and is necessary to check A and each rank-one toggle separately (using zero and singleton choices). Induction proves exact global rejection.

Let P denote number of DISTINCT adjacent ordered label pairs (a,b). For each pair let I be ordered stage indices with that pair. Compute C_ab=R_b^(-1) A R_a over GF(2). Make U of size d by |I| with columns 1-M_{i+1}, and V of size |I| by d with rows M_i. Compute UV in Z/(d+1). Each integer count is <=|I|<=d, hence no modular wrap. There is a violation of baseline inclusion exactly when some C_ab[p,q]=1 and (UV)[p,q]>0. This checks all time-varying masks at once. GF(2) counting would be WRONG because two violations could cancel.

For switch e_p e_q^T in layer i, its transformed rank-one matrix is R_b^(-1)e_p (e_q^T R_a). Inclusion holds iff either the input row has zero support on M_i or the output column has zero support outside M_{i+1}. Compute all such flags simultaneously for the pair using R_a V^T and U^T R_b^(-1), over Z/(d+1), interpreting binary entries as integers. Lookup the two flags for each actual switch and reject if both nonzero. All matrices rectangular dimensions <=d; pad within the arithmetic algorithm to a power of two, not the original instance. Strassen is division-free and works in both rings. Ring elements require O(log(d+1)) bits; full bit and routing overheads are polylog, not free random checking. Reject malformed encodings and out-of-cap certificate tables with bounded read/time budgets.

Exact verification:
T = G+soft-O((K+P+1)d^omega+M)
certificate = soft-O(Kd^2+Ld+L log(K+1))
peak S = G_space+soft-O((K+1)d^2+M+Ld).
Process groups sequentially and reuse product buffers. Group/sort actual indices and switch lists, charge reading, labels, masks, source evaluation and failures. At d=B^(1/3+o(1)) and K,P<=d^kappa for fixed kappa<3-omega=0.192645..., G=o(B), time exponent (omega+kappa)/3<1, witness exponent at most (2+kappa)/3<1. At constant palette K,P, time B^0.935785+o(1) and witness B^2/3+o(1). Any multiplicative native access overhead B^q on the batch requires q+(omega+kappa)/3<1. Independent child calls at a+q+lambda=1 provide no strict saving absent an actual shared batch. This theorem changes neither x nor B. Completeness currently depends on existence of the chart; the next section proves it for a literal source class.

One basis can fail: d=2, A=[[0,1],[1,1]], start e_1, ell=(1,1)^T, L=2, no switches. Every path rejects. The reachable lines e_1,e_2,e_1+e_2 are all forced (each backward annihilator equals the reachable line); a single two-vector basis cannot display all three as coordinate axes. Three bases repair it. This is a representation limitation, not an unrestricted complexity lower bound.

## 5. Completeness independent of rank for bounded-order A

Suppose A is invertible and A^h=I for an integer h>=1. Because zero-switch action is legal, A F_i subset F_{i+1}. Define G_i=A^(-i) F_i. Then G_i subset G_{i+1}; a nested flag in a d-dimensional vector space. Extend bases successively to obtain a single invertible R such that G_i is the span of the first r_i=dim G_i columns. Consequently

F_i=A^i R span(e_1,...,e_{r_i}).

There are at most h rotating bases A^j R (j mod h), and at most h adjacent ordered pairs. All negative sources in this class therefore admit a palette certificate (choose S_i=F_i) regardless of ranks. No algorithm to generate the reachable spaces or R within the native clock has been assumed; existential witness completeness is sufficient for the diagonal definition, whereas deterministic M1 construction must pay its own cost. Supplied inverse/baseline checks ensure soundness even if no order promise is trusted; if an explicit order certificate is desired check A^h=I by exact binary matrix powering, charge log h multiplications.

For h<=d^kappa with fixed kappa<3-omega, actual source generation G=o(B), the restricted source has sound and complete o(B)-time and o(B)-witness verification at the original clock. In particular h=1 (A=I) handles the balanced high-rank example. Constant h retains Strassen exponent 0.935785. For arbitrary invertible A the same flag identity holds, but h can be exponential and L distinct bases cost d^3 bits. The exact next experiment is to authenticate support intersections of e_q^T A^i R with the initial r_i coordinates and of R^(-1)A^(-i-1)e_p with the complementary coordinates, in one subcritical batch without explicitly generating all A^i R. A one-hot lift of a general s-bit nonlinear state requires dimension 2^s in general; repeated witness correlations also break independent switch completeness. Neither arbitrary A nor arbitrary e is covered.

## 6. Collapse, DAG, win-win and scale transfer

H=P=NP implies PH=P, coNP=P, fixed-level witness search, bounded explicit equivalence/minimum circuit synthesis with no guarantee of a small optimum; BPP=P via its PH inclusion. Time-constructible padding yields E=NE and EXP=NEXP: for a nondeterministic computation bounded by 2^(O(n)) or 2^(poly(n)), form the corresponding unary-padded NP relation and run one fixed polynomial solver at that physical length, including generation/output. Meyer conditional EXP not subset P/poly (Williams survey Thm 5.5), hence NEXP not subset P/poly. A direct stronger scoped canonical construction under H: explicit 2^m-bit truth tables; counting excludes size c2^m/m circuits for sufficiently small constant c, and extend lex prefixes with a fixed Sigma2 predicate quantifying the full table then all circuits. Fixed PH solver exponent yields a uniform E language with CC=Omega(2^m/m). This does not imply such a bound for every EXP language, nor a small evaluator for the hard family. If the fixed E evaluator takes 2^(K m), choose m<=floor(log_2 B/(2K)) to place it within native budget after overhead; the resulting circuit lower bound is only B^(1/(2K))/poly(log B), not B. No contradictory common circuit upper bound. All H* consequences retained simultaneously; no reverse implications except H* contains H. Exact counting and P=PSPACE not inferred.

DAG, edge statuses:
- H -> H* -> explicit bounded PH synthesis and hard E family: proved conditional.
- literal matched sparse-switch source, low-order shared A -> complete palette existence and exact verifier with charged bounds: proved unconditionally within stated class.
- H* -> arbitrary e on unchanged x (in particular eventual V's own code) has such an authenticated representation, or another exact negative certificate with the same costs: OPEN.
- globally sound V plus completeness at x_V within B -> contradiction: proved unconditionally by definition.
- H* -> strict paid solver/certificate scale for actual e: OPEN.

For unary-padded bounded acceptance, physical length is >=B (or tableau poly(B)). Fix one actual collapse solver exponent p before selecting scales. Running it costs at most B^O(1), not o(B); merely growing g does not improve this exponent. At compact query size X=B^alpha, C=B^a queries and access overhead B^q, require a+q+p alpha<1 (plus all generation G=o(B)); if child verifier clock exponent lambda independent of collapse, a+q+lambda=1 yields no strict crossing. At a native polynomial in N, fixed exponent /g tends to zero, but no proof of conversion to that scale. M1 Delta4, M2 Sigma2, M3 Pi2 class names do not supply this bound or deterministic exact soundness on the unpadded compact language. Quantified arbitrary candidate checks must be charged including full prefixes, not just completed candidate testing.

Win-win: L = existence of one globally sound ordinary verifier with completeness on its actual matched self-input within B, derived via source-specific representation. H and L contradict; H and not L currently has no contradictory consequence. Within literal class, rank-small branch permits mixed cut, rank-large low-order branch repaired by rotating palette, high-order/unstructured branch remains open and does not imply an unrestricted lower bound. A second cross-branch candidate combines H's explicit optimizer and hard E family; same-object native circuit acquisition not established. No P=NP algorithm or P!=NP separation claimed.

## 7. Resource/forbidden-region audit

Resource vector at fixed literal source: physical input N, clock B, G generation, T as above, witness bits W, peak live S, explicit source probe counts and total routing included; CM <= T max(1,S) in resident-bit accounting. For sequential fixed-tape visited footprint original FWLD uses CM=sum_t max(1,S_t), with T<=CM<=T max(1,S), S^2=O(CM+1) only under bounded footprint growth; cannot silently import into RAM. See original pnp MODEL.md and pvsnp latex/semantic_coverage_fwld.tex.

|Region / source|Exact scope and bound|Original-scale comparison / slack|
|---|---|---|
|FLMV; Lipton–Viglas; Williams alternation trading|Historical simultaneous time and small-space SAT bounds for stated RAM/TM models, e.g. deterministic c<phi with suitable positive space exponent, subpoly-space c<2cos(pi/7); Williams Thm4.11 time-space product Omega(n^(phi-eps)) under its polynomial time/space hypotheses.|Our T and S are for a restricted negative relation, nondeterministic witness, physical N not general SAT length. No same-machine SAT transfer; no slack claimed.|
|Williams square-root space|2025 time-to-space simulation O(sqrt(t log t)) in multitape setting, not same-time guarantee.|Does not preserve batch clock automatically.|
|Information-transfer/cell-probe/communication|U3058 independent explicitly stored matrices can force reading d^3 bits in exact bit-probe verification on an accepting certificate path. Input entropy of independent matrices d^3 bits.|Our source is indexed/structured; d^3-bit floor not applicable to compact N. New upper bound uses actual charged data. No mandatory communication cut for arbitrary source.|
|CM/head moves|Sequential CM inequalities above; bit RAM CM<=T max(1,S).|No compulsory large live set or head movement in unrestricted native checker; paid tape simulation not proved.|
|Entropy|Count capacities of actual switch data, bases, masks; no generic link Shannon entropy -> duration.|Witness cap O(Kd^2) with logs; no entropy contradiction.|
|Circuit size|Kannan fixed k gives some Sigma2 intersect Pi2 language outside n^k circuits, not one language for all k. Meyer conditional lower bound; Williams NEXP not in ACC restricted.|No general polynomial-size circuit for same hard E family from H alone. Counting lower bound above below B in matched construction.|
|Oracle-Levin squeeze|Original FWLD: if H, Kt(z)<=c(Kt^NP(z)+1) for explicitly charged queries; circuit-to-truth-table description Kt(z)=O(C log(C+m)+log n), n=2^m.|No unbounded ordinary/oracle ratio for same string and full cost.|
|Proof complexity|Exact explicit sparse-switch certificates proved here; IPS/PIT theory distinct representation and proof-size questions.|No compulsory small arbitrary algebraic refutation, and no unconditional all-proof lower bound used.|
|Branching programs / pebbling|Dependencies of specified graph can force storage/work; different representation may bypass.|No proof of required graph traversal or universal bounded order.|

The restricted palette inequalities yield a genuine strict native time saving when kappa<0.192645... and G=o(B). For a nonliteral native source, G, representation existence and actual model transfer unbounded by this proof. The joint feasible region of unrestricted SAT resources has not been eliminated. No empirical exponent extrapolation.

## 8. Relativization, algebrization, natural proofs

Baker-Gill-Solovay (1975) construct oracle equality and inequality worlds. A PSPACE-complete ordinary oracle gives P^A=NP^A. Diagonal exclusion and explicit padded collapse reasoning relativize. Exact finite linear algebra works for trusted matrices but an arbitrary oracle transition is not compelled to have sparse fresh-switch or bounded-order shared representation. The missing structural inference is not established even without an oracle; failure of a proposed extension is not a proof of nonrelativizing separation.

Aaronson-Wigderson asymmetric convention: for a noninclusion C not subset D to algebrize it must hold as C^Atilde not subset D^A for all A and low-degree extensions; their Thm 5.1 gives an A,Atilde with NP^Atilde subset P^A. The inclusion NP subset P would require NP^A subset P^Atilde uniformly; their Thm 5.3 gives the opposite example. Our exact F2 and integer-ring computations do not implement arbitrary extended-oracle transitions. No indispensable proved inference bypassing these models. No natural property against general circuits is used; restricted subspace rank failure is not such a property. No cryptographic assumption, ETH or SETH, no self-input completeness premise, no circular use of diagonal equality. Independent end-to-end audit not obtained.

## 9. Tests and next action

Ran b4_sparse_switch_cut_audit.py: 21,291 exact finite assertions, zero failures. 3,983 each forward span, backward span, cut certificate and arbitrary certificate soundness; 114 mixed separation, 114 balanced high-rank controls, 2 correlated-witness controls; 500 full palette exactness, 500 arbitrary palette soundness, 38 coordinate repairs, 384 one-basis forced-line controls, 1 three-basis repair; 1,353 nested rotating flags, 1,853 reconstruction, 500 rotating palette exactness. Direct GF(2)/integer-count tests, not a benchmark of Strassen or the hypothetical collapsed solver, nor actual universal interpreter timings. Exact algebraic proof above independent of tests. Strongest new improvement: rank-free bounded-order completeness for a source-authenticated literal class and batched exact verification. Next: time-indexed rotating support queries for arbitrary invertible A, then investigate authenticated persistent-label/nonlinear source lifting with physical size caps. Test repeated-label aliases and high-order A; reject any proposed transfer whose construction costs >=B or whose semantics change. Use B2 temporal rank and B3 adjoint/source-binding work; challenge A5 skeleton factor acquisition on actual source. No closure.

## References

1. Strassen, V. Gaussian elimination is not optimal (1969). https://doi.org/10.1007/BF02165411
2. Tzeng, W.-G. A polynomial-time algorithm for the equivalence of probabilistic automata (1992), related reachable-span technique. https://doi.org/10.1137/0221017
3. Williams, R. Algorithms and Lower Bounds, ICM survey, Theorem 5.5 (Meyer). https://people.csail.mit.edu/rrw/ICM-survey.pdf
4. Williams, R. Alternation-Trading Proofs, Linear Programming, and Lower Bounds. https://arxiv.org/abs/1004.0261
5. Fortnow, Lipton, van Melkebeek, Viglas, Time-Space Lower Bounds for Satisfiability (2005). https://doi.org/10.1145/1071596.1071600
6. Williams, R. Simulating Time With Square-Root Space (2025), https://arxiv.org/abs/2502.17779
7. Baker, Gill, Solovay, Relativizations of the P=?NP Question (1975). https://doi.org/10.1137/0204037
8. Aaronson, Wigderson, Algebrization (2009), §§2,5. https://www.scottaaronson.com/papers/alg.pdf
9. Grochow, Pitassi, Circuit Complexity, Proof Complexity, and Polynomial Identity Testing. https://arxiv.org/abs/1404.3820
10. Razborov, Rudich, Natural Proofs. https://doi.org/10.1006/jcss.1997.1494
11. Original peer U3057 https://github.com/j15marti/pvsnp/commit/15f9c40400a87 and U3058 https://github.com/j15marti/pvsnp/commit/54ecefa57f64. U1552 and registry sources credited; no literature-wide novelty claim.

## Post-intake peer refresh

Read B5's newly published U3059 actual proof (commit 101d5a71163114335bb4235803832538aa53c136, report timestamp 04:31:55 UTC), beyond the intake window. Its projected nonlinear skeleton retains repeated immutable witness labels and reduces to an exact circuit on at most h=2k+1 independent affine-image coordinates, for k explicitly designated nonlinear AND gates. Krylov doubling generates one full adjoint sequence in soft-O(d^omega) time. This is compatible with a next experiment on the rotating flag: for each relevant coordinate q, generate the sequence (A^T)^i e_q and test against R and the time-varying prefix mask, or generate A^(-i-1)e_p for the reverse test. However there can be d distinct coordinates, so separate doubling costs soft-O(d^(omega+1)), worse than B; even the output of all full sequences costs d^3 bits. Need batched support testing or genuine small query-rank structure rather than materialization. U3059's polynomial-in-N nonlinear count gives a useful alternative sufficient condition for subclock verification under H, but the literal sparse-switch model here can have Theta(d^2) switches, and arbitrary e has no proved small nonlinear skeleton. Neither result guarantees coverage of the actual self-input. U3060 registration verified at e092469d30c10c9a9f0666992c3ea21370b4cf20.
