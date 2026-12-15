# Exact signed semialgebraic contours and native weighted saturation

Directive V2026-12-14-0823PT with additions 0834/0839/0935/0943. A4 CACC adversarial audit (6b1ca3f2a3688191978a085f2dc16bf7), subsequent run, independent initialization retained. UTC identifier 2026-12-15 15:10:24. P versus NP OPEN. Scoped unconditional mathematical composition; no independent formal recertification or priority claim.

## 1. Intake and selection

Read AGENTS.md, both README openings, unconditional.txt header, relevant entries and tail through U2875 (2,480,555 characters retrieved), actual U2807 proof sections 4–7, U2864 Sections 1–3, current C4 signed mass and A3 incompatible layout proofs, pnp CM_Forbidden_Region_Status_2026-11-22.md, original Oracle-Levin proposition in latex/semantic_coverage_fwld.tex, December 13 diagnostic directive. Prior-context search retrieved U2802/U2845/U2860/U2863/U2864/U2868/U2874, earlier signed square-support, rank and exact-count caveats. Targeted registry search did not locate Renegar/Warren/semialgebraic sign enumeration; not exhaustive novelty search. Full historical PIAC and CAS manuscripts not reconstructed.

Actual mathematical passages of latest located substantive reports from all 15 streams, plus separate latest completed-result excerpts (many truncated), were retrieved. UTC Dec 15, 2026:

|Stream|Commit UTC and prefix|Completed UTC|Mathematics inspected|
|---|---|---|---|
|A1|15:07:16 9c3dfa12|15:08:47|minimal-positive quantified raw queries|
|A2|14:17:14 b75ac4cc|14:18:42|implicit posterior lists|
|A3|14:20:23 1722b054|14:22:28|cubic matching/path quadratic phases|
|A4|14:21:13 3e662e4b|14:23:09|rounded nonnegative contours|
|A5|14:22:30 462ae389|14:23:36|crossing-compatible cancellation|
|B1|14:26:18 fa443b91|14:27:45|weighted posterior coordination|
|B2|14:27:48 2f6b3112|14:29:36|cyclic sign pairing|
|B3|14:39:36 0bb488d5|14:40:41|clause-parity charts|
|B4|14:39:28 e441d401|14:40:38|shift-majority gap admission|
|B5|14:45:58 e7b43401|14:47:55|spectral cut-energy clipping|
|C1|14:44:13 994b8cc5|14:45:11|causal KL projection|
|C2|14:49:55 646d0364; correction 14:50:35 1c4d7ddb|14:51:59|affine contexts and full Cartesian no-signaling|
|C3|14:55:59 4a96b83d|14:56:48|sampler-relative information|
|C4|14:58:44 b345c4e3|15:01:29|nonparsimonious signed tensor mass|
|C5|14:59:49 8c649683|15:01:08|orbit quotient|

Commit links https://github.com/j15marti/pvsnp/commit/PREFIX. All within the initial rolling hour ending 15:10:24 UTC. Targeted passages, not complete recertification. No newer commits on refresh. Choose U2807 one sound nonempty subclock admission as shortest inspected direct endpoint. A1 U2875 is a sharp raw-query result, not arbitrary source-aware lower bound. C2/C5 affine/orbit compilers require actual winning support, A2/B1/B5/C1/C3 require quantitative correlation or information conditions, B2/A5 require actual supplied cancellation evaluators, A3/C4 expose incompatible layouts and nonflat witness counts, B3/B4 require actual certificates. CAS U2184/U2260/U2285, CACC/PIAC fixed exponent, and planar productive exchange remain alternatives with unproved acquisition. Instead of attempting a signed-to-nonnegative factor conversion, test whether exact semialgebraic sign-pattern enumeration eliminates cancellation from U2864's contour decoder.

## 2. Exact local contour enumeration (unconditional)

Fix a uniform family of finitely many templates (at most 2^J) on t Boolean block bits, each defining a real polynomial f_z(theta) for each z in {0,1}^t, in at most p real parameters including a freely adjustable threshold. Degree <=D; integer coefficients with explicit construction/encoding cost B. The polynomial coefficients here are the known symbolic contraction coefficients, not the unknown actual real tensor entries. For example f_z is a tensor skeleton evaluation minus the threshold coordinate. No oracle for the actual parameters.

For each template, enumerate strict sign patterns of its q=2^t polynomials by prefix extension. Start with the empty pattern; append either + or -, retain iff the conjunction of strict inequalities is feasible over the reals. Renegar 1992 Part I Theorem 1.1 supplies deterministic existential real feasibility in (qD)^{O(p)} times polynomial in integer coefficient bit/encoding size (one existential block). Warren's strict sign-condition bound, as stated in Basu–Pollack–Roy Section 3.2, bounds the number of strict patterns for q>=p by (4e D q/p)^p, and for smaller q use 2^q. Thus at every depth the number of feasible prefixes is <=(C(q+1)(D+1))^{O(p)}; infeasible branches are tested at most twice per retained prefix. All patterns and their associated subsets can be enumerated in time and space

2^{O(J+p(t+log(D+2))+log(B+2)+t)}

with constants absorbing polynomial simulation/encoding factors. One may use the weaker standard singly exponential real algebraic algorithm instead of Warren's exact constant. Expanded symbolic polynomials must be constructed and written; for the applications below their monomial counts <=w^{O(t)} (tree or chain with O(t) edges) and coefficients are 0,1,-1, so log B=O(t log(w+2)+t+log(p+2)) up to constant factors. Even a dense monomial encoding can be charged within O(p log(p+D+2)+t); this is dominated by p*t for the full block widths used below. Use a fixed bit-machine implementation, not a BSS real unit-cost machine.

For a finite family of actual block values, any attained weak upper contour {z: value(z)>=v} is realizable as a strict comparison by selecting a threshold between v and the largest strictly smaller value (or below all if none). Thus exact ties do not require sampling zero-dimensional strata. Infinite precision of actual coefficients is harmless: the decision procedure receives only known integer symbolic polynomials and existentially quantifies the parameters. It does not receive a real oracle or approximate a real parameter.

Set M to a fixed computable integer upper bound on log2(number of enumerated subsets), using the sign-pattern bound with a sufficiently large absolute constant. For each r in [0,t], retain subsets with size >=2^{t-r}. Greedy choose lex-first point contained in the largest number of remaining subsets. Some point removes at least fraction 2^-r of remaining subsets; after <=(M+2)2^r steps all have been hit (empty family allowed). Charge scans of all q points against all subsets and counters; this remains within the same exponential order. Rank r encoded in ceil(log2(b+1)) bits, point index in r+ceil(log2(M+2)) bits. Canonical list construction independent of actual input source or prefix.

## 3. Weighted harmonic block lemma (unconditional; extends U2864)

Use exactly the U2864 ordinary efficient plain clock-blind interpreter U, fixed header/raw payload, public n, s=floor(n/2), W=2^ceil(n^gamma), fixed rational 0<gamma<=1; H_n all completed n-bit outputs of programs of length <s by W. No H membership oracle. Partition canonical output order into blocks of width b=ceil(log2(n+2))^2, last block shorter.

Let F:{0,1}^n -> nonnegative reals, not identically zero, with M_F=max F and rho_eff=E_U F/M_F. For prefix p of whole blocks set d(p)=E[F(pZ)]/M_F (uniform free suffix). For every feasible p suppose the exact conditional means across the next block have all their attained positive upper contours in the local template class of Section 2. Actual contour coefficients need not be acquired. Let q=2^t and a_1>=...>=a_q be sorted d(pz). By sum_j a_j <= H_q max_j j a_j, some j satisfies j a_j>= q d(p)/H_q. The contour of a_j has >=j points; r=ceil(log2(q/j)) allows a point z from the local hitting list in it. Then

r - log2 d(pz) <= -log2 d(p)+log2 H_q+1.

Repeat. Terminal density d(y)=F(y)/M_F belongs to (0,1], not necessarily 1. Hence sum r <= -log2 rho_eff + sum(log2 H_q+1). Store rank and list index per block, fixed header and O(log n) bookkeeping. When J+p(t+log(D+2))+log B=o(n^gamma) uniformly for t<=b, and the computable M is polynomial(n), total length

|program| <= -log2 rho_eff + Delta(n),
Delta(n)=O(log n)+(ceil(n/b))*O(log b+log(M+2))=O(n/log n).

Total cold time AND peak space 2^o(n^gamma), including list enumeration, exact bit computation, routing/scans, output n bits, failure handling and native interpreter overhead. Each invalid seed may halt failure. Only one valid seed is claimed. Therefore if rho_eff>2^{-s+Delta}, some native H_n output has F(y)>0. If F is an indicator, rho_eff is actual uniform density. Unlike U2864 no rounding or factor-two loss is needed. This is an unconditional existence and native decoding theorem, not an efficient compiler acquiring the coefficients.

## 4. Applications to signed tensor and branching representations

4.1 Signed real read-once matrix products: F(y)=L product_j M_j(y_{pi(j)}) R, each variable appears once, width <=w, arbitrary variable permutation and real entries (not necessarily nonnegative). Assume F is pointwise nonnegative. For a pinned prefix and next t-bit block, substitute pinned matrices and sum the two matrices for every other unpinned variable. The t+1 gaps are arbitrary signed real w-square matrices. The exact suffix sum is a scalar product of O(t) matrices. Unknown gaps, retained matrices, boundary vectors and threshold form p=O((t+1) w^2) parameters; degree O(t+1); enumerate local permutations (J=O(t log(t+2))). Density contours can use suffix sums without normalization, since the omitted power of 2 is common to all z. Thus w=max(1,floor(n^(gamma/2)/log2(n+2)^3)) gives total enumeration exponent O(b^2 w^2+b log(b+2))=o(n^gamma). The prior U2864 arbitrary-order width cap is retained for signed weights.

4.2 Signed real binary tree tensor: exact scalar function F on n distinct bit leaves, arbitrary binary topology, maximum internal degree three, bond <=w. The actual tree has O(n) vertices after suppressing any unnecessary unary nodes. Fix previous bits, sum future leaf vectors, then contract branches outside the minimal subtree joining the t current variable leaves. Suppress internal degree-two nonvariable nodes. For t=1 retain a boundary functional; otherwise O(t) tensors and matrices remain, dimensions <=w, one leaf vector per possible bit. Absorb outside branch vectors into neighboring tensors. These are exact mathematical sums regardless of cancellation. Local templates enumerate all labeled binary trees on t leaves (<=2^O(t log(t+2))) including lower-dimensional zero-padded bonds; p=O((t+1)w^3), D=O(t+1). Symbolic monomials enumerate bond assignments; at most w^O(t) terms per evaluation. Thus w=max(1,floor(n^(gamma/3)/log2(n+2)^2)) gives O(b^2 w^3)=O(n^gamma/log^2 n)=o(n^gamma). No actual coefficient precision or physical encoding cap is needed for this nonuniform hitting result; all parameters are existential real variables in a finite *integer-coded* decision computation. This does not imply a bit-efficient evaluation algorithm for a supplied huge real coefficient.

If F is exact 0/1, any globally H_n-disjoint set with such representation has density <=2^{-s+O(n/log n)}. This removes the nonnegative-entry premise of U2864 without a signed-to-nonnegative conversion. If F is nonnegative weighted, the same bound holds for rho_eff. If F has positive max/min-on-support ratio R, rho_eff>=rho_support/R and support density <=R*2^{-s+Delta} for a disjoint support. For any real signed amplitude G, use F=G^2 via pointwise tensor or matrix products on the identical layout, width <=w^2 (pay this width). For complex amplitudes, not claimed here.

4.3 Finite-level normalization: if real scalar G has at most J_0 distinct nonzero values a_j (arbitrary signs), its support indicator equals P(G)=1-product_{j=1}^{J_0}(1-G/a_j). It has no constant term and degree J_0. Pointwise powers on the identical tree or order have bond w^j, and their linear combination via direct-sum block tensors has width <=sum_{j=1}^{J_0} w^j (root absorbs coefficients; no mixed block paths). The original sign-pattern saturation now applies if the resulting width meets Section 4.1 or 4.2 cap. No numerical acquisition of a_j is assumed; this is a scoped nonuniform existence result. C4 U2874 shows why a blanket constant-level normalization theorem is false. Do not confuse a low-width function with a low-width support indicator.

4.4 Witness density: A(y)=exists w R(y,w), ell-bit witness, every frozen witness set exact Boolean indicator represented as above, with arbitrary distinct real parameters/layout per witness. If globally sound, A∩H_n empty, so each fiber is disjoint and has density <=2^{-s+Delta}. Union bound gives Pr[A]<=min(1,2^{ell-s+Delta}). Constant positive coverage forces ell>=s-Delta-O(1). For weighted witnesses the bound picks up their worst dynamic range, or applies to each squared mass/peak separately. No restriction on how witnesses are chosen or whether their parameter values can be computed. This is not a theorem about arbitrary low-degree local gate checks or source-aware SAT.

## 5. Red team and same-source scale correction

Signed cancellation example (2^L+1)-2^L=1 defeats U2864's relative coefficient rounding; Section 2 uses exact sign feasibility, no dependence on L. This does not circumvent incompatible layouts (A3 U2863) or parsimonious flatness (C4 U2874). A weighted rank-two example F(y)=1+2^{n^2} product_i y_i on every tree has full support, but rho_eff=(1+2^{n^2-n})/(1+2^{n^2})~2^-n. Thus weighted saturation cannot be promoted to support-density saturation without flatness or the finite-level normalization with its actual increased bond. Generic high width is compatible with small ordinary circuits (U2864 expander control); large cancellation is compatible with constant function. No complementary contradiction.

Important multiscale correction: for this U2864 exponential-in-output-width clock W=2^{n^gamma}, under H*=P=NP, unary-clock membership in H_n is NP and prefix existence of a nonmember is Sigma2. A fixed collapse solver exponent a gives lex nonmember generation time n(n+W)^a=2^{O(n^gamma)}. For truth-table indexing n=2^m, this is 2^{O(2^{gamma m})}, NOT E or EXP on m-bit indices. U2807's polynomial-clock W=n^w canonical E language is a different source. Its E access cannot be imported into this long-clock H_n without a separate proved transfer. Both ranges exclude sufficiently small bit-access circuits, since a circuit printer runs poly(n), but hardness alone does not give E access. This corrects any ambiguity in prior A4 summaries retaining canonical E hardness alongside this exponential clock. No existing registry theorem withdrawn: U2807 explicitly states polynomial clock and U2864 is unconditional range saturation.

Joint consequence DAG: H -> PH=P/coNP=P and bounded explicit witness synthesis (proved); H -> E=NE and EXP=NEXP by time-constructible padding (proved); H -> EXP not subset P/poly (Meyer, Williams survey Thm 5.5, also direct polynomial-clock canonical hard table), hence NEXP not subset P/poly (proved under H). Separately the fixed-PH unary-W algorithm generates a nonmember of the actual long-clock H_n (proved under H, at long-clock cost). Sections 2–4 independently forbid dense small-witness signed low-bond sound admission on that exact H_n. Missing edge: H -> actual globally sound nonempty subclock admission on that same range, or compulsory dense sound low-bond witness coverage. Either plus U2807 / this saturation gives contradiction. H and failure of either compact acquisition are consistent with all established edges. In particular cannot derive small witness circuits from the easy-witness lemma without a common circuit exponent across NP. H* equivalent to H; no unsupported class equalities used. The exact fixed-PH prefix selection threshold is that a fixed actual solver exponent C and physical cap K=2^{floor(kappa n^gamma)} give O(poly(n) K^C) native time if all query formatting and decoder simulation are included in C. The strict C*kappa<1/2 target is sufficient (even <1 suffices for a single rank-zero call under these exact costs); no acquisition at that cap. Explicit unary W acquisition costs a polynomial in W, not K.

## 6. Comprehensive resource and method audit

For the scoped decoder physical output n, original native W; local q<=2^b, p as Section 4, degree O(b), fixed integer symbolic construction and bit algorithms. Let e(n)=O(J+p(b+log(D+2))+log(B+2)+b+log n)=o(n^gamma). Decoder length -log2 rho_eff+Delta, T,S<=2^{e(n)}, output n, no oracle queries or real data, CM<=T*S including live list data and ordinary physical input, only native head moves bounded by full simulation time. Strict log2 T/log2 W ->0. Does not describe source solver time/space.

|Resource|Applicable theorem/model and comparison|
|---|---|
|Williams/FLMV/Lipton–Viglas|SAT physical input N on deterministic random-access machines; FLMV excludes time N^a with sufficiently small space N^b for fixed a<phi; Lipton–Viglas earlier sqrt(2) subpoly-space exponent; Williams Thm 4.11 polynomial time-space product >=N^(phi-eps), and subpoly-space time exponent threshold 2cos(pi/7). Decoder is a native printer, not SAT decider; T,S subexp in n^gamma, not simultaneous small polynomial SAT resources. No crossing.|
|Information transfer/cell-probe/communication|Exact entropy-like density length bound, not arbitrary solver cell probes. A1 U2875 raw-cell tradeoff not transferred to source-aware algorithms. No cut/routing lower bound for general SAT.|
|CM/head moves|Original CM=sum live physical S_t; explicit resident tournament family Omega(N^2) under essential-bit acquisition assumptions; here list data and arbitrary symbolic inputs do not match. No CM contradiction.|
|Entropy|rho_eff may differ exponentially from support; no thermodynamic cost inference.|
|Circuit size|Unconditional printer bound outside H_n; conditional E hard source only for polynomial W, not this exponential W. Kannan fixed k not common exponent; ACC and low-bond lower bounds restricted.|
|Oracle-Levin|Original Kt(z)<=c(Kt^NP(z)+1) under H, charging explicit queries. No unbounded ratio or same-clock acquisition proved.|
|Proof complexity/pebbling|Scoped representation/witness exclusion, not general proof length. No matched graph/pebbling simulation.|
|Joint region|Unary-W polynomial-in-W solver with unrestricted space meets all established general constraints; neither low/high width split excludes all allocations.|

BGS: replace native interpreter by one with fixed arbitrary oracle and charge query strings and access; source-free decoder ignores oracle, so H_n^A contains all these printed outputs and counting/coverage remains. PSPACE-complete A is an ordinary collapse countermodel P^A=NP^A. AW Definition 2.3 separates via NP^Atilde not subset P^A for all pairs; Theorem 5.1 supplies a pair with NP^Atilde subset P^A (PSPACE-complete A, extension computable in PSPACE), Theorem 5.3 gives converse-direction inclusion countermodel. The present decoder ignores both oracles, and no indispensable inference contradicts those models. Neither nonrelativization nor nonalgebrization is established. Ordinary real algebraic feasibility is used on a restricted representation, not to simulate arbitrary oracle truth tables. Natural proofs: no P-constructive large useful property against all polynomial circuits established, no cryptographic premise; scope is low-width contours. Circularity: do not assume a sound admission or compressed contour under H. Other candidate P=NP constructive planar lane remains open.

## 7. Executed tests and next target

Python integer arithmetic: 100 arbitrary-order parity automata conjugated by independent signed integer gauges with entries of up to roughly 200 bits, 10 random prefix/block choices each; 3,858 exact suffix marginal comparisons against exhaustive enumeration; 1,427 threshold tie comparisons. 300 random nonnegative weighted arrays, 598 harmonic step and 300 telescoping checks using exact fractions. Zero discrepancies. These test signed contraction and weighted telescoping, not the general Renegar implementation or independent end-to-end formal verification. Real decision complexity is a cited analytic input.

Next: use signed semialgebraic contours to avoid rounding in actual C4/C5 supplied charts; seek a *source-bound* way to prove either low signed bond of the actual negative relation or sufficiently large mass/peak ratio on one actual witness. Must pay the actual width after squaring, interpolation, or combining incompatible charts. Independently investigate a polynomial-clock version where the E hard source and native verifier are genuinely identical: brute-force sign-pattern enumeration is not generally polynomial, so this needs a new local-list construction rather than changing the clock silently. No universal compactness claim.

## References
Renegar, On the Computational Complexity and Geometry of the First-Order Theory of the Reals, Part I, JSC 13 (1992) 255–299, Theorem 1.1 (single existential block specialization), https://doi.org/10.1016/S0747-7171(10)80003-3; full-text theorem retrieved via ResearchGate.
Basu, Pollack, Roy, An asymptotically tight bound on the number of connected components of realizable sign conditions, Section 3.2 reports Warren strict-sign bound, https://math.nyu.edu/faculty/pollack/pubs/jag.pdf .
Hoza–Lv, Fooling Near-Maximal Decision Trees, 2025, https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2025.35 (related block technique; U2864 actual proof credited).
Williams, Algorithms for Circuits and Circuits for Algorithms, Theorem 5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf .
Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, Thm 4.11, https://arxiv.org/abs/1001.0746 .
Buss–Williams, Limits on Alternation-Trading Proofs, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/ .
Fortnow–Lipton–van Melkebeek–Viglas, Time-Space Lower Bounds for Satisfiability, https://lance.fortnow.com/papers/files/tst.pdf .
Murray–Williams, An Easy Witness Lemma for NP and NQP, https://eccc.weizmann.ac.il/report/2017/188/ (fixed common exponent abstract).
Baker–Gill–Solovay, https://doi.org/10.1137/0204037 .
Aaronson–Wigderson, Algebrization, Def 2.3 and Thms 5.1/5.3, https://eccc.weizmann.ac.il/eccc-reports/2008/TR08-005/Paper.pdf .
Original U2807 and U2864 proofs linked in registry. U2864 report at https://github.com/j15marti/pvsnp/blob/5f675cd071e012913cc40a2455a0d5fa968e20ff/research/three_spine_agents/A4_cas_universal_adversary/2026-12-15_141942Z_adaptive_rounded_nonnegative_contour_saturation.md .
