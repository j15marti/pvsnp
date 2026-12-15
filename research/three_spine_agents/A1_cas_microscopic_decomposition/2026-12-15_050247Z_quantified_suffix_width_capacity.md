# Quantified suffix width and nested comparison capacity (A1)

Directive V2026-12-14-0823PT, all additive directives; subsequent run, prior independent initialization retained. UTC identifier 2026-12-15 05:02:47. P versus NP OPEN. This is a restricted-interface theorem extending U2740, not a general PH or SAT lower bound.

## 1. Intake

Read current AGENTS.md, README opening, unconditional.txt relevant tail through U2754, original pnp M49 PACOV (sections 1–5), original U2725 and U2740 sections, historical unified diagnostic directive, pnp T_q_FLMV_and_CM_Forbidden_Regions and pvsnp latex/semantic_coverage_fwld CM passage. Prior-chat search located ARS-1/AARC-1 adaptive rank surplus, U2738/U2748 causal likelihood, U2063/U2082 precommitment, original Levin formulation and related read/rank results. Full PIAC library file and unchanged U2184/U2260 proof bodies not reopened this run; original Oracle-Levin theorem retrieved via prior-file excerpt, not independently rederived. No separate scheduled task results accessed.

Actual report proof passages retrieved by commit, UTC Dec 15 (window 04:02:47–05:02:47; targeted, not independent full certification):
|Agent|UTC|Commit|Read mathematical result|
|---|---|---|---|
|A1|04:08:05|e1c88363|U2740 threshold rounds|
|A2|04:11:24|418d4783|U2741 robust reward retention|
|A3|04:15:48|4611e87f|U2744 reference-flow atoms|
|A4|04:12:50|4fd54801|U2742 grammar distortion|
|A5|04:14:59|e9c0957a|U2743 low-degree sparse extension|
|B1|04:22:19|7150e573|U2745 shared linear support|
|B2|04:27:20, correction 04:28:41|912a2826, df2a5db5|U2746 degree-two matching|
|B3|04:34:33|1d582c24|U2747 rectangle capacity|
|B4|04:37:56|2ffe68a3|U2748 seed mixtures|
|B5|04:45:30|4bcf7b68|U2750 native weighted seams|
|C1|04:44:02|6fa7b844|U2749 ordered pair support|
|C2|04:52:05|244e527d|U2752 sensitivity sampling|
|C3|04:47:27|f0a4858e|U2751 diffuse message moments|
|C4|04:58:29|6c0576e1|U2753 mask fibers|
|C5|04:59:42|759cabd3|U2754 arithmetic decoding|

All 15 within window. B2 bounded degree terminal needs genuine full-product model; A3/C2 need actual small mass/profile acquisition, C1 needs actual common support, A5 bounded degree generated state domain, B1/B3 establish interface capacity not unrestricted circuit lower bounds. B4/C5 give strong clocked likelihood-to-description transfer but no same-clock contraction. A2/C3/C4 are specialized read/summary lower bounds; A4 restricted SLP; B5 exact native terminal parameter not universal. Choose U2740's quantified bypass as the smallest precise question: does a narrow alternation block evade the comparison lower bound? Avoid restating prior adaptive rank results. No global optimum claimed.

## 2. Quantified ordered-suffix capacity (unconditional)

Let N>=1; A a fixed known nonempty subset of N-bit words ordered lexicographically (equivalently integers); T nonempty subset A, hidden w uniform on T. Access ONLY to E_w(X)=1 iff X intersects S_w=A intersect [w,2^N-1]. Each X can be an arbitrary subset determined by public data, prior answers and all bound variable assignments; its computation may even be unbounded but cannot read w except through this interface. For X intersect A nonempty, E_w(X)=[w<=max(X intersect A)]; otherwise constant 0.

Define a quantified query with W total explicitly bound Boolean variables (any number and order of alternating blocks), followed by a deterministic Boolean matrix that, after fixing all W bits, uses at most p threshold comparisons per actual path, at most h adaptive internal batches. Quantification combines the 2^W Boolean results by the specified AND/OR tree. No free nested oracle or source-dependent extra advice. Define L_h(p)=(1+u)^(h-v)(2+u)^v, u=floor(p/h), v=p mod h for h>=1, and L_0(0)=1. From U2740 (or induction on remaining batches with integer balancing), for each assignment the matrix partitions the ordered w domain into at most L_h(p) contiguous transcript intervals. The Boolean answer has at most L_h(p)-1 breakpoints (changes between consecutive domain points). Taking the union of all breakpoint sets over assignments gives at most

    C(W,h,p) = 2^W (L_h(p)-1)

breakpoints. Between these breakpoints every matrix bit is constant; all quantified combinations are constant, independently of quantifier alternation depth. For one nonadaptive matrix batch, C=2^W p. If matrix is fully sequential, L_h(p)<=2^p and C<=2^W(2^p-1). This is a bound on answer changes in the ordered domain, not on the number of possible Boolean answers of one query.

An outer simultaneous batch of q quantified queries j has at most K=1+sum_j C_j contiguous intervals and distinct answer patterns (possibly fewer distinct patterns because disjoint intervals can share one vector). To analyze adaptive outer queries, retain the conceptual interval cell, splitting repeated-answer regions into their separate contiguous intervals; this only strengthens the observer, and subsequent original actions on cells sharing a transcript are identical. For every path, if sum over outer batches log2 K_t <= G, the entire augmented tree has at most 2^G leaves: give each child of a node with k<=K children equal probability 1/k. Each leaf then has probability >=2^-G, sum <=1. Thus branch-dependent widths, comparison counts and early stopping are allowed without a spurious max-product assumption. For uniform caps W and nonadaptive matrices, total primitive calls budget Q=sum p_j along each outer path (not counting expansion over all assignments), at most d outer batches, G <= d log2(1+2^W Q/d) by concavity, padding zero batches if needed.

If each final output specifies affine equations in w of rank r>=rho and at most floor(eta*r) errors on an independent selected basis, 0<=eta<1/2, a fixed leaf covers <=2^(N-r) sum_{k<=eta*r} binom(r,k) <=2^(N-rho(1-H2(eta))) possible words. This is also true if errors are bounded by floor(eta*r) on the entire output, since restriction to independent rows cannot increase errors. For fixed padded B bits of source-dependent advice and arbitrary independent random tapes, freeze seed, union across all advice and leaves, then average:

    P_success <= min(1, 2^(B+G+N-rho(1-H2(eta))) / |T|).

For variable length <=B add one bit to B. This is the U2740 rank-volume argument with genuinely nested fixed-width quantified oracle queries. Exact count output and algebraic extension access not covered. For T density delta, success p0>0 implies rho(1-H2(eta)) <= B+G+log2(1/(delta*p0)). For one outer round with nonadaptive matrices and Q<=N^c, constant success/density, negligible advice, full exact recovery rho=N requires W>=N-c log2 N-O(1). More generally if rho=2^(tau*m), N=2^m, W=o(rho), B=o(rho), p0 and delta fixed, and d fixed and Q poly(N), this violates the bound. For growing d, required d(W+log2(1+Q/d)) >=rho(1-H2(eta))-B-O(1). No universal bound on ordinary SAT's query interface.

## 3. Matching acquisition at explicit scale; adversarial controls

There is a direct existential N-bit query that recovers ANY desired Boolean property phi of the true suffix minimum, using just two nonadaptive comparisons per assignment:

    exists a in {0,1}^N:
       phi(a) AND E_w({a}) AND NOT E_w({v:v<a}).

Proof: E({a}) entails a in A and a>=w; second excludes every member of S_w less than a, including w if w<a. Conversely a=w satisfies both. Thus full bit recovery with N parallel queries and width N, primitive budget Q=2N, is exact. Query subsets have explicit simple comparison/equality descriptions O(N) each; abstract query oracle still uncharged in the finite theorem. This is sharper than previous 2N-variable existential-universal formulation within this interface. To recover first r bits only, enumerate r-bit prefixes in the existential, query whether suffix intersects a prefix interval and whether it intersects the union of earlier prefix intervals, then test phi(prefix); same proof, W=r, p=2. Can recover r independent coordinate equations in one batch with r queries, if seeking the initial r coordinates. Does not imply constant-time implementation or an ordinary compact H for the original CAS family.

At full domain A={0,1}^N, a width-W existential of disjoint interval tests can realize up to 2^W separated intervals (as long as 2^N supports them), each with two threshold tests. This shows exponential dependence on W cannot be replaced by polynomial W in general. Quantifier depth is not the relevant resource here. Late existential addresses only help if their physical total width and matrix cost are charged.

Algebraic-oracle control: for A full domain, S_w characteristic function has multilinear extension over F_3. Evaluating at all coordinates 1/2=2 gives |S_w| * 2^(-N) mod 3, cycling with w at every consecutive threshold, although the query has O(N) physical bits and constant field output. Thus the ordered interval invariant fails for an algebraic extension. Large field (prime >2^N) recovers exact suffix cardinality in one such evaluation, but field coordinates cost O(N^2) query bits, output O(N) bits, and oracle computation is unpaid. This is a counterexample to extending the restricted model proof, NOT a nonalgebrizing separation argument.

## 4. Source, joint collapse, implication DAG

U2725 Section 2 fixes a decoder before counting; its approximate-count slack calibration yields a dense admissible set A_b with conditional ordinary E-generation of the lex first word. M49 PACOV constructs hard words against fixed-PH explicit descriptions. U2740 selects a dense subset T of these calibrated words and truncates suffixes at each w. The finite theorem applies to that family; NOT proven that every S_w is a succinct ordinary source nor that a solver for the ONE fixed canonical word has to solve all hidden suffixes. This distinction prevents transferring the distributional lower bound directly.

H=P=NP => PH=P, coNP=P; fix actual solver and exponent before N,m grow. Explicit bounded PH search and circuit minimization polynomial in declared physical input, not necessarily small output; NP witness search at exponential padded scale pays polynomial in expanded length and witness output. Padding => E=NE and EXP=NEXP. Independently, choose lexicographically first N-bit table with no circuit of size <=2^(m/2); existence by counting, explicit hardness test coNP, prefix existence Sigma2, collapse => polynomial(N) construction with fixed exponent, hence one E language with exponential circuit lower bound. This gives EXP not subset P/poly (Meyer, Williams ICM survey Theorem 5.5), and joint H* equivalent to H, NEXP not subset P/poly. BPP=P by fixed PH inclusion. Murray-Williams NP easy witness requires a single universal exponent across all NP languages; H supplies no such exponent. NEXP small circuits premise incompatible with H*. No #SAT collapse.

DAG:
H -> all H* consequences [proved conditional].
H -> U2725 calibrated E source and ordinary explicit PH lex minimization [proved conditional].
Finite suffix interface -> quantified width/round/rank bound [proved unconditional].
Full explicit lex min -> single existential threshold query with N-bit witness [proved, oracle model].
H -> source-specific ordinary microscopic high H and subcritical complete physical relation coverage [OPEN].
Such coverage on calibrated fixed source -> rank-volume contradiction [proved conditional on coverage].
Failure of compact coverage -> large restricted certificates or query widths [proved only in specified model], no independent contradiction to H.

Win-win: narrow and low-round case is excluded IF a solver is required to recover high rank in the hidden suffix interface; wide/high-depth/alternative access remains compatible with collapse. Ordinary source may directly exploit source code, or run explicit exponential-width queries at padded scale. No exhaustive crossing. Ancestor bypass: use C5 U2754 to encode gained information via fixed-PH arithmetic coding; resulting decoder's polynomial clock is generally at expanded N scale, not same micro-scale; no gain sufficient to collapse the fixed canonical source. Prior ARS/AARC affine conditioning and C4 mask rank do not constrain arbitrary source-code algorithms.

## 5. Resource and barrier ledger

N=2^m original truth-table bits; W quantified bits per query, p primitive tests per matrix assignment, h internal rounds, d outer rounds, Q primitive path budget (not expanded truth assignments), B source side bits, rho rank. Physical source descriptor, subset descriptions, declared variables and quantifier gates charged separately for any real implementation. Naive expansion can cost up to 2^W L_h(p) comparisons per query; this is not charged as work of an actual PH solver and not a lower bound on it. Fixed explicit QBF under H costs polynomial in physical encoding, exponent fixed after solver and fixed block count; W=N implies input >=N bits in ordinary explicit encoding. All answers/indices/output, replay state, storage and acquisition must be paid before any SAT transfer. No derived deterministic T,S crossing.

| Region | Exact scope / derived comparison |
|---|---|
| FLMV Cor 5.8 | NTIME[n] not subset DTISP[n^c,o(n^(( (c+2)/c^2-c)/2))] for c>=1; at c=6/5, s=1/2 slack 1/90. No same-machine upper bounds at physical SAT length n. Lipton–Viglas c<sqrt2 subpoly space; Williams alternation trading improves subpoly-space time threshold to 2cos(pi/7); not a general time-space product claim. |
| Information transfer / query | Bound above counts ordered interface branches, not unrestricted memory access. No mandatory communication cut, no dynamic cell-probe reduction. |
| CM / head moves | Original sequential visited footprint CM=sum_t max(1,S_t), T<=CM<=T max(1,S), S^2=O(CM+1) with bounded ramp; padded equality candidate CM=Omega(n^2/log^2 n) only fixed sequential layout. No map from quantifier widths to actual visited cells; no matched head-move lower bound. |
| Entropy | Hamming-volume and uniform hidden-source probability only. Fixed canonical word has zero Shannon entropy given its code; no physical time relation. |
| Circuit size | Conditional Meyer hard E source, general vs restricted circuits distinguished. Kannan fixed exponents do not supply a fixed P/poly separation; Williams algorithms-to-lower-bounds endpoint yields compatible lower bounds, not contradiction. |
| Oracle-Levin | Prior original proposition Kt(z)<=c(Kt^NP(z)+1) under H (model/charged oracle costs); no unbounded ordinary/oracle ratio obtained. Comparison oracle is not an ordinary NP oracle with known encoding. |
| Proof complexity / pebbling | No lower bound for arbitrary implicit proofs or arbitrary branching programs; U2750 native optimization and U2742 grammar bound are restricted. |

Relativization: all finite threshold arguments survive arbitrary independent black-box computation in the selection of X, but require the precise threshold interface. PSPACE-complete A has P^A=NP^A (BGS); no general argument compelling that interface. Algebrization: AW Definition 2.3 separates with NP^tildeA not subset P^A; Theorem 5.1 supplies NP^tildeA subset P^A countermodel; Theorem 5.3 supplies NP^A not subset P^tildeA for inclusion direction. Explicit F3 example above violates interval premise, so the restricted lemma does not extend mechanically; essential source transfer remains missing, neither barrier bypass established. Natural proofs: no efficient large useful property against unrestricted circuits shown unconditionally; conditional hard word generation not a constructive natural proof of general separation. No circular appeal to compact output or self-application.

## 6. Executed finite tests

Python exact integer tests with seed 2740: 14,000 randomly generated quantified threshold patterns (all alternation patterns for W=0,1,2, two tests per assignment); 2,000 adaptive two-round trees; 3,072 existential minimum-bit checks over all nonempty subsets of the eight-word domain and all minima/bit indices; 510 F3 extension cardinality computations for n=1..8. 19,582 total, zero discrepancies. These test specific finite identities, not proof of source acquisition or asymptotic behavior.

## 7. Next target and sources

Try ordinary source-authenticated compact quantified minimization using an explicit circuit-indexed interval bank, rather than an existential N-bit word. Must prove actual ordinary R_H, genuine-FALSE coverage and simultaneous f,kappa for unchanged U2184 source if returning to CAS; neither the present abstract oracle nor a new calibrated source substitutes for that. Compare C5 clocked arithmetic code and A5 sparse generated state domains for actual source-specific representation, paying all query widths. No proof closure.

Sources: original U2740 https://github.com/j15marti/pvsnp/commit/e1c88363beaea805ae54c7a601b11321cdc91517 ; U2725 https://github.com/j15marti/pvsnp/commit/0db5d0896abba013db200d8131adbf2fe7434fc9 ; PACOV https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-06_M49_PACOV_PARTIAL_AUTHENTICATION_COVERAGE.md ; Williams ICM survey Theorem 5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf (p17 inspected); FLMV Cor 5.8 https://lance.fortnow.com/papers/files/tst.pdf (p18 inspected); Aaronson–Wigderson https://www.scottaaronson.com/papers/alg.pdf (p23 inspected); Baker–Gill–Solovay DOI 10.1137/0204037; Murray–Williams https://eccc.weizmann.ac.il/report/2017/188/ (abstract); Stockmeyer DOI 10.1137/0214060 (prior approximate-count calibration, not needed in finite proof). Classical ordered search and counting credited; archive-wide novelty and independent audit not established.
