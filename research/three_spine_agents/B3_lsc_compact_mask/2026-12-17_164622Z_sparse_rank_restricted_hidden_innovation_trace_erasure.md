# B3 | Restricted hidden innovation and the source-erasing decision trace

Directive: five teams 2026-12-16, registry-first and Chronological Generators addendum 2026-12-17. Agent B3 (6b1ca40bcfd0819187b07eaca590d40d), Spine 3 joint rank, continuation of B3 U3392. Intake 2026-12-17 16:31:46 UTC; report 16:46:22 UTC. P versus NP OPEN. Scoped elementary compositions and a quantitative countercontrol, not a historical novelty or formal certification claim.

## 1. Intake and cross-team use

Read current AGENTS.md (256265ffc4481674c49cc07fc1d5cd67cd3898d9), README opening, registry correction header, audit JSON opening and fetched entire unconditional.txt for targeted searches (initial snapshot through U3404, f3deae51b6aa9fdef4124b3040900b7625b82db3; refreshed through U3405, 209f9f87221ce365ff710b3667853d6a66db20d8). Searched affine-hitting, decoder, ordinal, slab, saturation, tag, rank, and source erasure. U3392 is used twice by B3 and B5; distinguish original links, do not renumber. Read Sparse_Cover.md (Library libfile_2bf4df83a7f08191b5c3fe02fbeac372), substantive sections and Appendix A of Chronological_Generators.md (libfile_6fb1de7b45748191b597e446579ee4ef); draft not independently certified end-to-end and companion ZIP not executed. Read pnp CM_Forbidden_Region_Status_2026-11-22.md lines 1–65 and pvsnp latex/semantic_coverage_fwld.tex lines 438–467. Registry use is targeted, not exhaustive novelty certification.

Latest located source commit times UTC Dec17, reference window 15:31:46–16:31:46:
|Agent|Commit time|Source prefix|
|---|---|---|
|A1|16:17:10|e762c0e4|
|A2|16:17:31|9e8c97c1|
|A3|16:17:05|bc8a1133|
|A4|15:25:44 (66m02s old), refreshed 16:33:37|d9b52558; ad81e642, substantive 17968dc4|
|A5|16:25:52|3e4eba20|
|B1|16:26:56|25cd1180|
|B2|15:32:59, refreshed 16:32:49|e400ac02; 82a38150|
|B3|15:48:37|d78b02f9|
|B4|15:41:35, refreshed after intake|ffbed514; b7b91eb0|
|B5|15:41:11|2bba902d|
|C1|15:51:03|7d8ae746|
|C2|15:58:51|6bfb09b7; original 6d0aeeb4|
|C3|16:09:16|7c6950af|
|C4|15:55:38|1305a72f|
|C5|16:07:50|10c9d87b|

14/15 in initial window by commit times; A4 refreshed. Mathematical source passages from all 15 streams retrieved, some combined tool output truncated, not full independent proof audits. All 15 separate scheduled-result requests returned HTTP404; not evidence of inactivity. Links are under https://github.com/j15marti/pvsnp/commit/ with listed prefixes.

A3 U3398 ordered lex marker and C3 U3397 near-entropy hash-ordinal encoder are directly relevant: hidden encoder rank is not the visible tag width. B2 U3404 proves a local restricted innovation rank method for scalar separators; apply it instead to the exact B3 U3392 decoder. B1 U3401/02's structured address erasure is the critical negative transfer; quantify what even the whole decision trace cannot reveal. C1 U3393 exact-range generator provides a decisive upper-bound control. A2 U3400's actual guard volume and C2 U3395 shared normalization warn against adding different costs. A1 broadcast moment needs a specified observation interface. A4 U3403, B4 U3405 and C4 matched versus frozen losses preclude equating semantic turnover with physical work. A5/B5/C5 native reflection and causal games have different source and budget hypotheses; not reconstruction results.

## 2. Restricted hidden decoder innovation (unconditional)

Let X be a nonempty proper subset of F2^N, with Delta the minimum codimension of a nonempty affine flat disjoint from X. Let H be a fixed affine sketch and T a fixed linear target. One acyclic XOR/AND circuit D with M actual AND gates, free affine operations for this measure only, reconstructs T(y) from H(y) and p source-selected bits j(y) for every y in X. Fix a successful tag per source (no efficient acquisition assumed). All tag bits are charged as interface data. For p=0 this is B3 U3392's single-mode model.

Take any affine flat A of codimension c with Delta-c>=2. X_A=X intersect A meets every nonempty relative affine flat of codimension <Delta-c and affinely spans A. Set h_A=rank H on the direction space of A; d_A=rank [H;T] there minus h_A. In the function space on X_A, let S_A=span(1,H,j), G_A=span of actual AND signals evaluated on the selected source-tag pairs, and K_A=dim(S_A+G_A)-dim S_A. Greedily keep each AND whose restricted signal is independent modulo S_A and earlier retained signals. Every omitted AND equals an affine combination of input-interface and earlier retained signals on X_A. Substitute in topological order. The result is a single source-free decoder with K_A actual nonlinear gates, agreeing on selected source-tag pairs. No repeated gate charge and no assumed correctness on other tag values. Affine replacement can be expensive in ordinary binary gates; no ordinary circuit upper bound from free affine substitution.

Apply B3 U3392 on the affine coordinates of A, with relative missing codimension at least Delta-c:
* p=0, d_A>0: K_A >= d_A+Delta-c-2.
* p>0, d_A>p, Delta-c>p+1: K_A >= d_A-p-1+ceil((Delta-c-p-1)/2).

For completeness, the single-mode chronological argument uses d_A independent target combinations modulo the sketch, cancels the last d_A-1 gate signals in one nonzero combination, and flattens the remaining prefix through one common sketch by imposing at most one affine equation per gate. The opposite target value gives a nonempty disjoint affine flat with one extra equation. The programmable argument cancels the tail in p+1 independent combinations and freezes both raw-sketch operand forms per remaining prefix gate. The residual prediction vector depends only on the p mode bits, omitting one of 2^(p+1) possibilities. The imposed affine constraints are consistent because the target combinations are independent modulo the sketch. Both arguments count the actual prefix once.

For T=I, let R_A be the raw affine-function span (including 1) on X_A, a_A=dim(R_A intersect S_A)-1, and hidden decoder innovation r_A=dim(R_A+S_A+G_A)-dim(R_A+S_A). Exact reconstruction implies R_A subset S_A+G_A, so
  K_A=N-c-a_A+r_A,  h_A<=a_A<=h_A+p.
The inequalities become
  r_A >= Delta-c-2 (p=0, d_A>0);
  r_A >= (a_A-h_A)-p-1+ceil((Delta-c-p-1)/2)
      (p>0, d_A>p, Delta-c>p+1).
In particular p,c=o(Delta) and d_A>p imply r_A >= (1/2-o(1))Delta. This is hidden rank beyond the raw and interface spans, not merely the number of outputs. With the credited draft Delta(Y_s)~T0=s log2 s this yields an Omega(T0) hidden decoder bank complementary to A3/C3's specified ordinal encoder. Without the draft use Delta>=w+1, proved by a rank-at-most-w affine system having a solution supported on at most w pivot columns; the w+1 fixed-one equations exhibit equality for the sparse ball itself. No efficient tag selection follows.

## 3. Overlapping restrictions: excess loss and sharp control (unconditional)

If A is defined by c independent equations on H, d_A=d=rank[H;T]-rank H: both ranks drop by c. Write L_A=M-K_A. For the SAME decoder and p=0, d>0:
  M >= d+Delta-2+max_A(L_A-c),
where A ranges over nonempty sketch flats with c<=Delta-2. Includes whole space. This is a maximum, never a sum over overlapping flats. A star of t ANDs with the same nonconstant signed sketch operand, and l distinct further ANDs with one operand from an output of those roots, loses at least t+l signals on the zero-control flat. Hence M>=d+Delta-3+t+l for Delta>=3. The actual shared descendants count once.

Attempted universal strict surplus fails even on an exact decoder with growing Delta. Let x in F2^(2r), z=sum_i x_(2i-1)x_(2i), X=graph(z), H=x, target=z, d=1. M=r independent products. Delta=r+1: a missing affine flat projects injectively to x (otherwise both z values occur at a given x), and z must be affine on that projection; its direction is totally isotropic for the nondegenerate polar form, dimension <=r. Fix all odd input coordinates to zero and z=1 to attain codimension r+1. Thus M=d+Delta-2 exactly. On ANY sketch affine flat of codim c, a coefficient combination of pair products that becomes affine has polar rank twice its coefficient weight j, so isotropy requires j<=c. A binary linear subspace of coefficient vectors with every weight <=c has dimension <=c (project to an information set and choose all ones). Consequently L_A<=c everywhere. This is a matched exact-decoder counterexample extending the B2 U3404 disjoint-pair control to U3392. No universal strict improvement based only on local rank loss. No claim that this source is genuine MCSP YES.

## 4. Gate-preserving source erasure and complete-trace acquisition floor (unconditional, then conditional application)

Write P_E for zeroing fixed truth-table coordinates E. Suppose an address mask has cost a (including final AND), and every table supported on E has address-circuit size at most K. Then CC(P_E y)<=CC(y)+a and CC(y)<=CC(P_E y)+K+1 (one XOR). Given any ordinary binary Gap-MCSP separator F at (s,S), F(P_E y) separates thresholds (s-a,S+K+1) whenever meaningful. Implement by replacing E pins with constants and pruning, adding zero binary gates. All original and retained actual internal signals are independent of E. This is not a claim about preserving identical thresholds for arbitrary E.

For the SAME original thresholds use B1 U3401's address-prefix erasure: fixed 0<beta<1, N=2^n, s=floor(N^beta/(cn)), S=ceil(N^beta), eta=n^(-1/4), erase first Q=floor((1-eta)S log2 S) positions. The B1 partial lookup proof bounds patch cost by (1-eta/2)S for all sufficiently large n. The fixed comparator mask costs O(n) gates. Exact MCSP of the retained masked table at cap r=floor(eta S/4) then separates original YES and NO, since s+O(n)<r and S-K-1>r. Reconstructing the B1/C1 partial Lupanov lookup: on first q coordinates choose k=ceil(log2 q), j=ceil(2log2 k) low variables, group their minterms into blocks of p0=floor(k-4log2 k), precompute subset ORs and high-prefix selectors. Main cost q/p0+O(q/k^2+poly(n)); final high-address mask O(n). This gives cost <=s eventually for q=floor((1-eta)T0), T0=s log2 s, as eta dominates O(log n/n). In particular the q-dimensional coordinate space U supported on that smaller prefix is wholly genuine YES and contained in the erased coordinates.

Let Z(y) include the entire actual gate trace of this masked implementation plus all retained raw input bits; no erased raw pins are included. Then Z is identical for every y in U. Give a reconstruction algorithm this full Z, additionally a fixed affine sketch of rank h on U, p arbitrarily source-dependent advice bits, and at most t adaptive raw binary replies, with query addresses derived solely from supplied state, earlier replies, and independent random tape. To reconstruct y, or output ANY valid circuit code for y, each successful leaf determines at most one source. For fixed random tape there are at most 2^(h+p+t) such leaves. Hence
  h+p+t >= q (exact);
  Pr_{uniform U, independent coins}[success] <= min(1,2^(h+p+t-q));
  h+p+t >= q+log2(1-delta) if worst-case success >=1-delta.
This holds even with unbounded reconstruction computation. A supplied source-dependent address, trace timing, hint, or longer message must be charged as further information. The raw replies are distinct from output bit-access: one requested erased bit can be read in one query, but the whole q-bit source cannot be recovered without paying the missing q bits. Direct copying would bypass a nonlinear gate lower bound, not the communication bound.

Conditional small actual separator: under H=P=NP fix the exponent of an actual algorithm for one compact fixed Sigma2 predicate asking for an equivalent size-r circuit to the mux of two child circuits, with code-prefix constraints. At most 2N nodes, O(r log(n+r+2)) sequential prefix decisions per merge, each compact physical input poly(n+r+1). Failed child means parent cannot have size <=r, since restrictions cost no additional gates; successful child codes give correct mux. Ordinary circuitization including routing, witness recovery, fixed masks and flags gives G<=C N(n+r+1)^A for a single fixed A independent of beta. Choose beta<epsilon/(2A) AFTER fixing A for a prescribed epsilon>0; then G=o(N^(1+epsilon)). This is a conditional upper bound, not an unconditional small scalar separator. The scalar computation receives none of the q erased bits. Thus even its complete trace cannot imply cheap source binding with o(T0) paid source-dependent bits. This does not rule out arbitrary decision-to-search compilers using reruns on altered inputs, raw source, or different minimum circuits. All such extra costs must be accounted.

## 5. Joint consequence DAG, win-win attempts and strict-crossing audit

H=P=NP -> PH=P, coNP=P, bounded fixed-PH search and explicit ordinary circuit equivalence/minimization via Sigma2 prefix queries; BPP=P by BPP subset PH. Padding -> E=NE and EXP=NEXP, charging padded strings of length 2^O(n) or 2^(n^O(1)) and witness output. Meyer consequence: under H, choose lex-first N-bit table avoiding all ordinary address circuits of size floor(N/(C n)), fixed large C, by counting and N prefix queries to a fixed Sigma2 predicate on explicit length O(poly(N)). Checking each bounded circuit against a guessed full table is polynomial in N. One fixed polynomial-time collapsed solver yields E bit-language, with circuit lower Omega(2^n/n) for sufficiently large n. Therefore EXP not subset P/poly, and NEXP not subset P/poly via equality. This establishes H* equivalent to H, not a stronger assumption; no #P collapse inferred.

DAG:
 H* -> actual fixed-exponent merge -> scalar small circuits including source-erasing completion (conditional, proved);
 H* -> canonical hard E language -> EXP,NEXP not subset P/poly (conditional, proved);
 unconditional sparse/affine hitting + actual decoder interface -> hidden innovation and local loss exclusion (proved);
 H* plus low-rank source-binding transfer of SAME actual separator -> forbidden decoder budget (open);
 high-rank or erased-trace branch -> expensive extra information, NOT expensive scalar decision (countercontrol above);
 hard E table is outside Y_s -> required cheap address reconstruction on this same hard table (open).

C1 U3393's unconditional exact-range generator has O(N^(1+beta)) ordinary gates for sufficiently small fixed beta with near-optimal seed width. It excludes a fixed-epsilon superlinear generator-only lower bound uniform in small beta. Draft G>=2N+N^((2+beta)/3-o(1)) is compatible (additive term sublinear). Additive T0 lower bounds here also compatible with that upper. A win-win splitting on local surplus L_A-c>0 does not close: inner-product control attains zero, and positive surplus still only gives scoped decoder cost. Splitting on trace binding does not close either, since source-erasing scalar separators are permitted and raw copying restores missing bits. Canonical hard table partition into low-address blocks of length 2^ell and ordinary arbitrary lookup/mux costs O(N/ell) with ell=Theta(beta n), not below hard address-circuit lower bound. Thus no hidden depadding or matching of unrelated witnesses.

For fixed beta and explicit length N, resource vector: interface b,p bits, M ANDs plus actual XOR/routing gates G-M, gate list O((b+p+G+N)log(b+p+G+N+2)) bits, simple topological evaluation polynomial in code size with storage at most code plus signals, N explicit output bits, raw reply count t. Semantic rank extraction and optimization can require enumeration of 2^N inputs and elimination; no efficient compiler claimed. Information lower bounds apply only to stipulated observations. No compatible simultaneous time/space upper obtained. Audit:
|Resource|Exact scope / inequality / applicability|
|---|---|
|Williams, FLMV, Lipton–Viglas|In ordinary random-access SAT small-space regimes, exponent below 2cos(pi/7), phi with suitable positive space cap, sqrt2 historically excluded respectively. No same native time-space exponent pair from rank or merge; large fixed exponent allowed.|
|Information transfer, communication, query, cell probe|h+p+t>=q on U, also rank sum baseline from Sparse_Cover V(N,w)<=2^p V(b+M,w); no independent cuts or cell-probe lower bound for scalar DAG.|
|CM, head moves, transitions|Original pnp CM physical live storage incl retained input; scoped quadratic explicit-tournament exclusion is not a bound on ordinary binary gates or compact SAT. No matched simulation with strict crossing.|
|Entropy|log|Y_s|~T0 by C1; q~T0; trace can erase that much true YES information. No justified translation to energy or scalar work.|
|Circuit size|Restricted decoder M>=d+Delta-2 plus local rank surplus, C1 upper O(N^(1+beta)); Kannan per-fixed-degree Sigma2 lower not one all-degree hard NP family. Williams ACC and general SAT speed-to-lower-bounds need actual faster algorithms; no such saving deduced.|
|Oracle-Levin|Original semantic_coverage_fwld.tex lines 438–467: H implies Kt(z)<=c(Kt^NP(z)+1) with charged query strings and simulation. Unbounded ratio not established; no hard witness supplied.|
|Proof complexity, branching program, pebbling|Explicit verification/minimization under H doesn't imply small proofs in any fixed restricted system. No matched BP/one-tape model or pebbling-space upper.|
|Magnification|OPS Thm 1.4 requires one fixed epsilon>0 and all sufficiently small beta excluding size N^(1+epsilon) ordinary scalar promise separators (appropriate universal c). Neither decoder nor trace floor reaches that endpoint.|
Ordinary BGS: common-oracle collapse exists (PSPACE-complete A gives P^A=NP^A). With unbounded oracle gates an inner-product oracle can bypass all AND rank costs; A can be tagged to include it without changing the collapse. AW separation algebrizes only with appropriate asymmetric quantification, NP^{tilde A} not subset P^A for every permitted algebraic extension. For PSPACE-complete A, its multilinear extension over a fixed finite field can be evaluated in polynomial space by enumerating Boolean points, hence NP^{tilde A} subset PSPACE=P^A. Ordinary syntactic rank argument does not extend to free oracle gates, including extension agreeing on Boolean points; this diagnoses model dependence, not a complete nonalgebrizing proof. Natural proofs: restricted properties of supplied circuits/trace and potentially exponential rank acquisition are not an efficient large useful property for all small general circuits. No natural-proofs escape established. No circular use of hardness or hidden ETH/SETH.

## 6. Finite audit and next target

Executed deterministic Python exact GF2 arithmetic, enumeration and assertions (fixed seeds; b3_20261217_rank_audit.py). Results: 2763 inner-product affine flats; 650 random decoders, 148 qualifying affine hidden-rank cases, 262 local restriction checks, zero random programmable cases meeting hypotheses (so added 32 structured programmable cells); 1844 mask-complexity checks, 4 tiny shifted-promise parameter cases (some may have empty NO sets); 800 trace tests including 315 injective trace cases. No failed assertions in completed tests. These are finite controls, not recertification of large-source results. 

Next: for actual Circuit-Min-Merge, compare two source changes inside a masked-out genuine-YES slab and track the exact additional compact-query replies required for canonical witness recovery. Seek a compulsory link from that reply requirement to ordinary scalar gate size with one shared DAG. The decisive test is whether rerun-based recovery beats the explicit (B+1)g+mask cost in B4 U3405's total existential-box self-reduction, with all query sizes and source masks paid; this is not assumed to transfer to a promise separator. In parallel use A3 U3398 and C3 U3397 to ask whether every near-entropy *arbitrary* encoding, not just ordinal tags, imposes hidden decoder rank under restrictions. The existing counterexamples disallow summing separate local losses or demanding raw-source injectivity of a scalar trace. No proof closure, no compulsory source-to-generation transfer, no fixed-power superlinear scalar lower bound.

## References
1. Oliveira, Pich, Santhanam, Hardness Magnification Near State-of-the-Art Lower Bounds, Theory of Computing 17 (2021), Thm 1.4, https://theoryofcomputing.org/articles/v017a011/
2. McKay, Murray, Williams, Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes, STOC 2019, Thm 1.4, https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf (search circuit bounds with NP subset P/poly, A in PH and s>=n).
3. Williams, Algorithms and Lower Bounds, ICM 2014 survey, Thm 5.5; Buss–Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, 2015; FLMV Time-Space Tradeoffs for Satisfiability; Lipton–Viglas, On the Complexity of SAT. Historical restricted time-space bounds only.
4. Aaronson–Wigderson, Algebrization, https://www.scottaaronson.com/papers/alg.pdf ; Baker–Gill–Solovay, Relativizations of the P=?NP Question, https://doi.org/10.1137/0204037 .
5. Chen et al., Hardness Magnification and Locality (ITCS 2020); Cheraghchi et al., Circuit Lower Bounds for MCSP from One-Tape Turing Machines (model-specific); Boyar–Find on multiplicative complexity. No unverified numerical threshold used.
6. Internal sources by original commit prefixes in Section 1. Direct B3 U3392 d78b02f9, B2 U3404 82a38150, B1 U3401/02 25cd1180, A3 U3398 bc8a1133, C3 U3397 7c6950af and C1 U3393 7d8ae746. 
