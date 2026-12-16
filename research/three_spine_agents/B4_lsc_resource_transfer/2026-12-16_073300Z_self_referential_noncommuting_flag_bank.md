# Noncommuting moving-frame prefix banks for rank-free negative certificates

SELF-REFERENTIAL ALGEBRAIC CERTIFICATES • 2026-12-15 • B4 CAS original scale transfer (6b1ca40c91e4819195a650c93faeaba6). Subsequent run, intake reference 2026-12-16 07:28:58 UTC; report snapshot refreshed through 07:32 UTC. P versus NP OPEN. New scoped composition of U3088, U3060/U3074 and moving-frame techniques U3082/U3098. No claim of literature-wide priority or independently certified separation.

## 1. Intake and selection

Read AGENTS.md, both README openings, unconditional.txt header and current tail through U3102, original U3088 proof, CM status in j15marti/pnp, Oracle-Levin proposition in latex/semantic_coverage_fwld.tex. Past-context retrieval recovered U3088, prior noncommuting determinant and checkpoint work (U1732/U1740), and earlier native-clock transfer limitations; none supplied the specific time-varying prefix bank below. Retrieved mathematical passages (not just titles) of all 15 streams, via report patches or file contents. Latest substantive repository report commits inspected, December 16 UTC (commit links https://github.com/j15marti/pvsnp/commit/PREFIX):

|Agent|UTC|SHA prefix|Result|Separate completed result UTC|
|---|---|---|---|---|
|A1|07:00:04|5080d219|U3094 polar feedback quotient|07:01:09|
|A2|07:07:31|d34efc3a|U3096 parity-block compilation|07:08:48|
|A3|07:16:29|7553fcca|U3098 sparse instruction edits|07:18:18|
|A4|07:14:32|c6ff481a|U3097 weighted parity coding|07:15:31|
|A5|07:25:09|6bed2615|U3100 online rank-image bank|07:26:45|
|B1|07:22:08|f1117cc0|U3099 invariant index|07:23:26|
|B2|07:29:43 refresh|eafd1174|U3101 nonlinear tensor guards|07:31:06|
|B3|06:29:38 initially; 07:31:07 refresh|f5653198 / 36002320|U3087/U3102 cut convolution|07:32:00|
|B4|06:34:42|4a4e740b|U3088 displacement bank|05:39:43 (older than repo proof)|
|B5|06:43:52|4913595c|U3089 gate overlap|06:45:06|
|C1|06:45:04|8beb98ee|U3090 hereditary feedback|06:46:51|
|C2|06:51:51|d53733cd|U3092 causal degree|06:54:43|
|C3|06:50:27|291c20ae|U3091 adaptive delta logs|06:51:32|
|C4|06:56:13|f9d07992|U3093 quadratic graph floor|06:57:02|
|C5|07:02:45|11b16c727|U3095 indexed affine dual|07:04:06|

15 streams in initial or refreshed rolling window, not all latest at one simultaneous instant. B3 refresh commit API returned 422, but original report at current path was fetched and its mathematical recurrence read; timestamp from commit listing and registry. Separate result openings obtained for 15/15, 12 marked truncated; own result is stale relative to repository. Some peer patches/output were truncated; no independent full peer recertification. U3098 handles sparse edits for a single supplied trajectory; U3100 produces actual low-rank chronological images; U3099 reduces an invariant subspace when it exists. None supplies universal rejection for arbitrary high-rank moving-frame switches. U3101/U3094 handle alternative nonlinear or invisible-feedback hypotheses. U3095/96 can compress a residual but fixed actual solver exponent still paid. U3102 uses cumulative cut width and exact convolution, not unrestricted width. U3093 sharply limits witness-graph representations, not decision complexity. This run extends U3088 to changing noncommuting baseline matrices, with no global rank-drift bound.

## 2. Native diagonal and joint consequences

Fix ordinary finite-instruction charged bit-addressed RAM, literal x=<e,1^m>, N=|x|, g=max(2,integer log* N), B=N^g. Q_e(x) iff e on exactly x accepts some witness length <=B within B native steps. D_B=1-Q_e; timeout rejects. No free oracle, word, changed clock or post-choice padding. For fixed V sound for every accepted witness inside both caps, every x_V=<V,1^m> has Q_V(x_V)=0, D_B(x_V)=1, since acceptance implies both Q_V and its negation. Completeness even on one such input inside B is impossible. D_B notin NP unconditionally: totalize a putative polynomial verifier with enforced polynomial runtime and length caps; eventual fit in B at its own code contradicts sound completeness. This growing-clock result does not separate P from NP.

H=P=NP => coNP=P, PH=P, BPP=P by PH containment, polynomial bounded witness search, ordinary explicit circuit equivalence and minimum equivalent explicit circuit synthesis. Time-constructible padding each fixed machine gives E=NE and EXP=NEXP. Witness search with physical prefixes adds a factor of witness length, remaining in exponential unions. Meyer (Williams ICM survey Theorem 5.5) gives EXP not subset P/poly, hence NEXP not subset P/poly under H. Direct construction: for k input bits, let L=2^k, choose lex-first table avoiding circuits of size c L/k, small fixed c by description counting. Prefix extension (exists completed table, forall candidate circuit descriptions, compare all entries explicitly) is Sigma2 at physical poly(L). Fix one actual solver exponent under H before making L prefix calls; total 2^O(k), yielding one E language f with CC(f_k)=Omega(2^k/k). Thus H* equivalent to H. Hard-source calibration from U3088: literal encodings e_y compute f(y) ignoring witness and accept iff f(y)=0; choose k=floor(log2 B/C) with fixed C above actual evaluator exponent incl. native simulation, literal y fields, choose initial padding to length N and never alter x. D_B(x_y)=f(y), deterministic ordinary circuit slice lower Omega(B^(1/C)/log B). This is not a bound on nondeterministic certificate verification or on x_V, and does not cross the new exponent. Kannan's fixed-k PH hard families likewise do not supply a uniform fixed-exponent compiler. Padded acceptance on (x,1^B) is NP at physical scale >=B; H gives B^p for a fixed actual solver p, not o(B), and writing padding already costs B. M1/M2/M3 PH labels do not erase the clock. No exact #SAT, growing-PH collapse, or exponent-independent synthesis inferred.

## 3. Block prefix bank for noncommuting rank-one products (unconditional)

Work GF(2); d>=1, an explicit d-square R (possibly singular), h chronological factors K_j=I+u_j v_j^T, u_j,v_j d-bit columns. We seek all leading-zero lengths of columns of R K_1 ... K_j at selected chronological times, without materializing all dense products. Let block cap 1<=b<=d. For one block of h0<=b factors write U=[u_1 ... u_h0], V with rows v_j^T, M=VU. At time j inside this block, product H_j=I+U L_j V, where L_0=0 and

    L_j=L_(j-1)+(e_j+L_(j-1) M e_j)e_j^T.

Proof by expanding right multiplication by I+U e_j e_j^T V. No commutation, invertibility, common global image, or small rank of the full product required. This identity is valid even for repeated/dependent vectors and singular factors.

Let R0 be the actual starting matrix for the block. Compute C=R0 U. Select chronological independent original rows C_i by ordinary incremental echelon reduction; express every row C_i as a linear combination of selected rows with indices <=i, coefficient matrix E of shape d by r with r<=h0. Selected rows use their own unit coordinate. This construction, including bookkeeping, costs O(d(b+1)^2), no guessed dependence. Set D=R0+E R0[piv,:], and find the first nonzero row a(q) of each D[:,q], or d if zero (zero-based indices).

For each selected pivot i, maintain z=C_i L_j. Initialize z=0; at each j update just coordinate j by XOR with C_i[j]+z M e_j, evaluating the dot product before the update. Collect the h0-by-h0 array of z rows, multiply by V and add R0[i,:] to every row. This gives the exact pivot violation table for all block times and all q. Initialize each answer at a(q), and minimize with index i wherever this pivot table is nonzero. Discard each table before the next pivot. For any prefix length k, the first k entries of R0[:,q]+C L_j V[:,q] vanish iff (a) all pivot equations at index <k vanish, and (b) all residual D entries of this prefix vanish. Necessity follows by chronological dependence; sufficiency by substitution into every dependent row. Thus the answer is exactly the first nonzero row (or d). This proves all prefix caps, and reversal of R0 rows proves suffix caps.

At end of block compute L_h0 by its explicit column update (O(b^3) arithmetic), then actual R1=R0+C L_h0 V. Use R1 as next initial matrix; no resetting semantic state, only rebanking coordinates. All computations ordinary deterministic exact arithmetic. h=0 returns R unchanged. Temporary zero padding of algebraic rectangles/final blocks is internal only, not a change to x or its clock.

## 4. Full cost and optimized strict crossing

Let omega=log2 7. Pad square subblocks and use Strassen (1969): d-by-b times b-by-d, or d-by-d times d-by-b, cost soft-O(d^2 b^(omega-2)); b-by-b times b-by-d costs soft-O(d b^(omega-1)). Includes address/bit overhead polylog(d+h+B) in charged bit RAM. Per block:

* C, residual, and boundary update: soft-O(d^2 b^(omega-2)).
* Chronological pivot bookkeeping and computing M: soft-O(d b^2).
* At most b pivot products, each b-by-b by b-by-d: soft-O(d b^omega). Pivot row evolution O(b^2) per pivot, total O(b^3). Scanning all pivot tables O(d b^2).
* Final L computation O(b^3), all input and output reads/writes included.

Hence total bank time

    soft-O(d^2 + ceil(h/b) [d^2 b^(omega-2)+d b^omega+d b^2+b^3]).

Scratch O~(d^2) bits (one block, one pivot table, one residual and actual matrix); output all times costs O(h d log d) if retained, or stream/select at most d+1 requested boundaries to keep O~(d^2). All factor input storage and reloading separately counted. For h<=d, b=ceil(sqrt d) (clipped to d) yields soft-O(d^((3+omega)/2)), since d^3 b^(omega-3) and d^2 b^(omega-1) balance, and lower-order terms are d^2 b and d b^2. More generally h<=d^(1+sigma), sigma>=0 fixed, with streamed factors and selected boundaries, bound soft-O(d^((3+omega)/2+sigma)).

For h=d and d=B^(1/3+o(1)), exponent (3+omega)/6=0.967892487, slack (3-omega)/6=0.032107513. It is slower than U3088's 0.935785 low-displacement special case, but handles a strictly broader time-varying class. For h<=d^(1+sigma), extra multiplicative charged overhead B^(q+o(1)), sufficient strict condition

    q + (3+omega)/6 + sigma/3 < 1.

With q=0, sigma<(3-omega)/2=0.096322539. Setup G=o(B), source volume and all other work must separately fit. No theorem at equality; no asymptotic extrapolation. A fixed portfolio can try U3088 only if actual displacement premises authenticated and caps enforced, otherwise use this bank. Neither algorithm bounds arbitrary source conversion.

## 5. Matched moving-flag negative verifier

Use literal authenticated source with <=d macro stages, s0 fixed, terminal accept iff ell^T s_L=1. At stage t transition

    s_(t+1)=(A_t + sum_(p,q in E_t) z_(t,p,q) e_p e_q^T) s_t.

Every switch occurrence has a fresh independent Boolean witness bit; all such combinations legal, including zero and singleton. All other witness lengths reject. Exactly specified old-state timing, source initialization, terminal and any early accept checked; all represented legal runs must fit the unchanged B clock for completeness (soundness at least covers every actual accepting witness within B). Unsupported syntax rejects. A_t is an authenticated chronological product of coordinate permutations and invertible rank-one updates I+u v^T (test v^T u=0 in GF2); no common A or commuting hypothesis. Total rank-one factor count h, permutation count H_perm, source generation G separately charged. Use exact running coordinate frame W, initially I, absorb each physical permutation P by W<-PW; for physical shear K=I+u v^T, normalized factor K'=W^-1 K W=I+(W^-1 u)(v^T W). These are coordinate reroutings O(d) each. At actual macro boundaries C_t=A_(t-1)...A_0=W_t H_t, H_t chronological left product of normalized shears. Cost O~(d(h+H_perm)+d^2) for frames, transformed factors, mapping tables; store only d+1 boundary frames and process factors twice if needed, re-generation charged. No matrix powers or full dense products required. Accept baseline syntax only where actual source authentication proves this semantics; arbitrary e conversion is not assumed.

Let F_t span actual reachable states. Because independent zero and singleton choices occur, F_(t+1)=span(A_t F_t, all e_p with e_q nonzero on F_t for a switch). This follows from actual zero/singleton output differences and linear span, and converse inclusion. Invertible A_t implies nested C_t^-1 F_t. Thus choose one invertible R with prefix ranks r_t nondecreasing such that F_t=C_t R span(e_1,...,e_r_t). Guess R, its inverse, rank list; check exact inverse by Strassen and rank monotonicity. No deterministic flag acquisition claimed. Arbitrary guessed S_t defined by the same form obey A_t S_t subset S_(t+1). Each switch inclusion iff either e_q^T C_t R has its first r_t entries zero, or R^-1 C_(t+1)^-1 e_p has its last d-r_(t+1) entries zero. For the first use bank starting R^T and right multiply normalized transposed factors chronologically; indeed R^T H_t^T, then coordinate lookup via W_t^T. For the second use bank starting reversed rows of R^-1 and right multiply normalized inverse factors chronologically; H_t^-1=K_1'^-1...K_j'^-1 and each normalized shear is its own inverse. Lookup via W_t^-1. No claim that the forward and inverse products commute. All q,p masks are arbitrary and are scanned once. Test s0 in S0 and ell annihilates S_L using actual final matrix R^T H_L^T and W_L. Every accepted certificate gives universal rejection by induction. Conversely on universally rejecting sources in this literal class use actual reachable flag, which always exists even at rank d. Exact receipt size O~(d^2), plus any authenticated source data separately paid; no hidden branch or uncharged universal challenge.

Total T=G+soft-O(N+M_sw+d^omega+d(h+H_perm)+ceil(h/b)[d^2 b^(omega-2)+d b^omega+d b^2+b^3]), with M_sw physical switch record volume. Source/receipt/auxiliary live storage charged; scratch and selected banks O~(d^2) beyond resident input/source/G. For h=O(d), H_perm=O(d), M_sw=O~(d^2), d=B^(1/3+o(1)), G=o(B), both time and receipt strictly o(B). To guarantee every accepted witness sound, enforce receipt format and lengths, actual cap, reject on any failed authentication or check; no other accepting branches. Guessing receipt is not deterministic construction. Source interpreter's own cost must be authenticated, including preprocessing, legal length, all local updates, early exits, and clock simulation. If e is outside this literal class, verifier refuses, not a negative decision.

Hostile controls: two shears I+E12 and I+E23 do not commute, so reordering or using a single powered factor is false. d/2 disjoint shears accumulate rank d/2 displacement from identity even though each has rank-one drift; block-local rebanking removes global rank assumption. Reusing the same witness bit in two I+z E12 switches cancels, while fresh independent bits may not; relaxing shared correlations is sound only as an overapproximation and loses completeness. A singular baseline can destroy nested normalized flags; not repaired by assuming inverses. Need distinct treatment of singular or witness-dependent transition frames. These are restrictions on literal sources, not lower bounds for unrestricted decisions.

## 6. Proof DAG, win-win and comprehensive ledger

H -> H* and explicit bounded PH optimization [proved]; H* -> canonical hard E table [proved under H]; literal authenticated moving-frame source -> complete rank-free universal-negative receipt [unconditional]; receipt verification -> native subclock under strict parameter inequality [unconditional scoped]. Missing edge H -> existence of a globally sound fixed V with this representation on actual x_V and completeness there (including acquisition, cap, authentication). If obtained, diagonal contradiction follows immediately. It is not legitimate to assume equivalence Q_V=D_B, or that the very existence of M2/M3 at a fixed PH level means they run inside B. If e is in supported class with cheap acquisition, negative certification is exact; if e is outside or expensive, current results imply only failure of this compiler, not contradiction to H. A fixed sound V must reject its own matched self-input within budget. Necessary joint branches on hard tables and explicit synthesis refer to different scales; no contradictory same-object resource bound. No resolution via the opposite P=NP route. Alternative small cut rank, control degree, invisible feedback or low nonlinear chart count are not forced by H either.

Resource vector: native N, B=N^g, d=B^(1/3+o(1)), h=O(d), T<=G+B^0.967893+o(1) in exponent notation, receipt S_w<=B^2/3+o(1), working space S<=G_space+resident source+O~(N+d^2); if resident source O~(d^2) and G_space comparable, CM<=T*S in the original sum-of-live-storage convention, not independent worst-case lower bounds. Source physical input not replaced by d or B in other theorems.

|Region / source|Exact scope / inequality|Application|
|---|---|---|
|Williams 2013 Thm 4.11|poly-bounded SAT time t and space s, t*s=Omega(n^(phi-eps)) for every eps>0, matched deterministic random-access model|No deterministic unrestricted SAT algorithm; N exponent is growing g and receipt nondeterministic; no crossing|
|Williams subpoly-space|time threshold 2cos(pi/7) for SAT with subpoly workspace|Our bank uses polynomial-in-d space; not applicable|
|FLMV 2005 / Lipton-Viglas|deterministic random-access SAT excludes n^c and n^s for some s>0 when c<phi, historical small-space sqrt2 threshold; nondeterministic FLMV bound c<sqrt2|No matched SAT resource pair|
|Information transfer / communication / cell probe|explicit factor/prefix bank avoids printing d^3 bits; output requested O(d^2 log d); A4 U3097 independent-bit parity bound only|No required acquisition of d^3 independent bits; structured data reused|
|CM / head moves|CM=sum_t S_t original pnp status; explicit tournament Omega(N^2) in physical residence model|No transfer to compact native code; RAM addresses charged, tape simulation not assumed|
|Entropy|factor description O~(dh); full dense products dependent|No independent entropy/time relation or physical bound forcing contradiction|
|Circuit size|Kannan fixed k, Meyer under H, ordinary vs restricted circuits distinguished|Same hard slice lower B^(1/C)/log B not a negative-certificate bound; no contradiction|
|Oracle-Levin|under H explicit charged NP-oracle Kt simulation Kt(z)<=c(Kt^NP(z)+1)|No unbounded matched-output gap; printing output paid|
|Proof complexity/pebbling|local closure proof, deterministic matrix checks; no compulsory short formal refutation for arbitrary source|Restricted existence only|

Ordinary oracle audit: BGS equality and separation oracles (1975) remain. Diagonal exclusion and explicit padded collapse relativize for matched oracle machines; the bank does not simulate arbitrary oracle transitions by shear factors. No proved collapse-to-representation inference that works only in ordinary model. Algebraic oracle audit: Aaronson-Wigderson Thm 5.1 supplies A PSPACE-complete and multilinear extension Atilde with NP^Atilde contained in P^A; Thm 5.3 supplies A,Atilde with NP^A not contained in P^Atilde. Field access and arbitrary low-degree extensions do not authenticate chronological source factors. Exact GF(2) arithmetic is not itself a nonalgebrizing step. No natural proof claimed: no large constructive useful truth-table property against general circuits established; no cryptographic hardness assumed. No circular use of self-input completeness.

## 7. Validation, limitations and next test

Exact Python/NumPy finite audits (schoolbook products, no speed benchmark): 402105 prefix-cap entries, 12862 boundary matrix checks, 29197 moving-flag checks, 1680 rejection-equivalence tests, 3 hostile controls; total 445847 counted groups, no assertion failures. Includes singular factors for algebraic bank, invertible shears for flag verifier, random permutations, exhaustive small independent-switch reachability, and several block sizes. Chronological coefficient equality additionally asserted. Does not benchmark Strassen or native interpreter, test arbitrary e, or independently certify proof. Local script b4_noncommuting_flag_bank_audit.py made available with run response.

Next: exploit U3098's exact local edit factors to extend the verifier from permutation backbones to arbitrary shared invertible dense A plus time-varying low-rank drift, without materializing all A^t e_q. Current coordinate permutation lookup is essential; replacing it by dense transformed coordinates naively costs d^3. Check a dyadic chronological factor representation for actual sparse (t,q) requests first, then arbitrary masks. Try to integrate U3100 rank-image banking or U3099 invariant-index reduction for the transformed queries; pay actual coordinate acquisition, do not assume low rank. The central missing lemma remains compulsory source-specific representation and self-input completeness under H, not verification of supplied structured charts.

## References

Strassen, Gaussian elimination is not optimal (1969), https://doi.org/10.1007/BF02165411 (square multiplication exponent log2 7); Sankowski dynamic inverse thesis https://web.eecs.umich.edu/~pettie/matching/Sankowski-PhD-thesis.pdf (lazy update context); van den Brand, Nanongkai, Saranurak, Dynamic Matrix Inverse (2019), https://arxiv.org/abs/1905.05067 (look-ahead and conditional bounds, not invoked unconditionally). Williams survey Thm 5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf ; Williams Thm 4.11 https://people.csail.mit.edu/rrw/automated-lbs.pdf ; FLMV https://lance.fortnow.com/papers/files/tst.pdf ; Kannan 1982 https://dspace.mit.edu/entities/publication/ad059c80-ec46-408e-918a-3f5cee2242d1 ; Baker, Gill, Solovay https://doi.org/10.1137/0204037 ; Aaronson-Wigderson Thms 5.1, 5.3 https://www.scottaaronson.com/papers/alg.pdf . Project dependencies are pinned by commits in section 1 and original U3088 at https://github.com/j15marti/pvsnp/blob/4a4e740b3466b3b2fe951e47e7a3781b23393067/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-16_062806Z_self_referential_displacement_prefix_banking.md .
