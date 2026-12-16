# A2: Tape-local period-rank contraction and canonical support-key coset compiler

Directive V2026-12-14-0823PT plus 0834/0839/0935/0943 additions. A2 CACC exponent compilation (6b1ca3ef8c1881919c43dce84d7e519c), subsequent run, independent initialization retained. Intake 2026-12-16 00:01:34 UTC. P versus NP OPEN. Scoped derivations, not a claim of literature-wide novelty.

## 1. Intake and selection

Retrieved AGENTS.md, both repository README openings, registry correction header and targeted tail through U2994, U2807 original finite rank-saturation proof, original U2984 and U2991 proof passages, Dec13 unified diagnostic, pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex (FWLD/Oracle-Levin frontier). Personal-context search found U2975 Fourier coalition transfer, U2977 local variation masks, U2991 rank-one periods, U2905 coalition completion and PIAC sampled-tree E(k)=v+sum earlier sampling exponents; no matching tape-local rank-loss plus canonical support-key optimization located. Targeted reading, not complete historical recertification.

Substantive repository commits, all UTC Dec15 within the intake interval 23:01:34–00:01:34. Retrieved actual mathematical passages for 15/15; separate scheduled result bodies not retrieved. Links are https://github.com/j15marti/pvsnp/commit/<sha>.
|Track|Commit UTC|SHA|Inspected construction|
|---|---|---|---|
|A1|23:10:12|6a69a209b7814bfc5b8b45bb7b28832233a5e30a|Full-projection 3x2 event equality|
|A2|23:07:45|9e1fa0843412fa7f5361189001ae4e6aa5c59da2|U2984 coalition fibers/cuts|
|A3|23:15:31|18b65a12b059eb091d37e1106bb7667e2777b042|Native sparse/cosparse unranking|
|A4|23:19:43|358c06a64e8b9370260c902fab43d2425d9363aa|Binary clock calibration|
|A5|23:24:41|75068cafc17c1a71e24acc81752f050cc495ca0e|Suffix viability policy|
|B1|23:27:58|14d772464e371791ac57158edaa00d31ff477652|IKW local LP/dual|
|B2|23:30:32|d0cc999c65de44903e77fc9e8ce35d4e4145528a|Modular coboundary|
|B3|23:31:07|638917f3514fffa5be9cbfff7670843deeb906d6|U2991 visible rank-one closure|
|B4|23:36:56|86f47e93dc7dcdf306c30547b5fe9c916b998410|Affine-cell relative domination|
|B5|23:40:50|27336ba07c606748da10521abc12e002032b0b0f|U2993 rank-cap recognition|
|C1|23:43:11|d87d063db03bb729bdfe9fc8b159420302d353ae|Limited-independent relative sampler|
|C2|23:55:34|23a67a701d24afd89f8060e63fab226feac1e30e|Growing-block circuitization|
|C3|23:55:46|94c3f4db1e94a8aa99e6d36e63823761d97bce6c|Indexed resolution interpolation|
|C4|23:58:54|dd7f56fc95857d65e7f4809e31a7684b23621157|Shared-pool public coin|
|C5|23:59:40|7aaa4442f844a9c620a6f042f4e3561d6c216941|Greatest-list propagation|

Select U2807 as shortest inspected conditional endpoint, not a globally verified ranking. U2993/U2994 make general exact closure expensive even when perfect strategies are simple. Instead of obtaining a payoff-preserving global quotient or full coalition chart, deliberately discard some directions at a controlled *tape-local* cost; optimize a single support-homogeneous coset family without acquiring any strategy chart. C1/C4 density and C2 logarithmic-round frontier are complementary but their sufficient source coverage remains unproved. C3/B1 symbolic proofs remain promising alternative, no compulsory native acquisition. PIAC actual E(k)/k unchanged; constructive planar productive exchange unresolved.

## 2. Exact partial exposure (unconditional)

Finite ordinary one-round game with full Cartesian questions Q, padded binary answer blocks V_i=F2^{b_i}, V=direct sum, A=sum b_i. Fair R-bit tape t, ordinary Q(t), Boolean payoff f_t(a), illegal encoded answers reject. Charge complete description X, all widths, actual verifier generation and replay. For fixed rowspace M<=V, a family of M-fiber laws has a law of a syndrome M a (basis coordinates), followed by uniform sampling on its affine fiber. For any subset S of players let V_S denote supported characters and M_S=M intersect V_S. Projecting a fiber to S gives uniform law on the affine subset determined precisely by the values of the characters in M_S. Proof: projection of a uniform affine fiber is uniform on its projected affine space (equal preimage sizes), and its annihilator is M intersect V_S. Fourier coefficients of M-fiber laws vanish off M; on M they equal the corresponding syndrome coefficient. Thus exact NS iff for each v in M the syndrome character expectation depends only on q_support(v). This is a necessary-and-sufficient condition even when label laws depend on full q. No hidden tape dependence permitted.

Specialize U2984: groups have fixed surjective stacked maps L_j, not necessarily each individual surjective. Missing group members span U; exposed label is exactly z_j mod U, or d_j-rank(U) bits. An arbitrary group-level NS coupling need not lift to original NS. Example: group {1,2} has label (a1,a2), group {3} label a3. Let all bits uniform individually, a2 independent, impose a1 xor a3=q2. Group marginals uniform and group-level NS; original coalition {1,3} learns q2. Exact support-key restriction above repairs this.

For two groups with uniform individual label marginals, let h_j(t) be dimension of visible quotient on active subset of group j. For any coupling, projected joint distribution has uniform marginals on 2^{h_1},2^{h_2} labels. TV distance from independent projected law <=1-2^{-min(h_1,h_2)}: each atom p<=1/max(M,N), so min(p,1/(MN))>=p/min(M,N); sum. Sharp for power-of-two sizes, via a balanced deterministic map from larger label to smaller. Consequently any payoff gain over independent labels on a tape is at most that quantity, even if payoff nonlinear. This bounds only the fiber family, not all NS strategies.

For uniform shared-rank coupling imposing A_1 z_1=A_2 z_2 (both A_j surjective to F2^d, other coordinates uniform), let E_j(t) be shared-character directions whose images under A_j^T belong to the visible quotient dual of group j. The exposed coupling has TV distance exactly 1-2^{-dim(E_1 intersect E_2)}: the projected uniform subspace has precisely that many independent diagonal character constraints relative to product uniform. The bound can be attained by testing exposed equalities. This is a partial-exposure refinement of U2984 all-or-nothing active-port limitation.

## 3. Tape-local rank loss and one-support acquisition (unconditional)

For each actual tape define K_t={v: forall a f_t(a+v)=f_t(a)} and R_t=K_t^perp, r_t=dim R_t. K_t is a linear subspace, even for nonlinear payoff. For every fixed B<=V, twirl any full NS law by independent uniform noise in B^perp. This preserves NS because a fixed additive noise law has the same projected noise law at all q. Result is a B-fiber law. For an accepted answer the chance of remaining accepted is at least Pr[noise in K_t]=2^{-r_t+dim(R_t intersect B)} by rank-nullity. Hence for any NS law P, letting p_t(P) be its acceptance at tape t,

V_B >= E_t[p_t(P) 2^{-(r_t-dim(R_t intersect B))}],

where V_B is the optimum over B-fiber NS laws. This includes arbitrary nonlinear payoffs, multiple tapes sharing q, and no affine restriction of winning sets. If perfect completeness, V_B >= E_t[2^{-r_t+dim(R_t intersect B)}]. Unlike full-rank penalty, only actual tape period ranks are charged. Generalization: for M-fiber law and B<=M, on active S the new projected probability at each atom is at least 2^{-(dim M_S-dim B_S)} times old, by nested uniform fibers; no global payoff period needed. If a tape payoff ignores other coordinates then this is a second applicable lower bound. Can take larger of the two tape-local bounds.

Call B support-homogeneous if each nonzero v in B has identical player support S. This is equivalent to each player block of a d-row basis matrix having rank either 0 or d, d=dim B. Therefore d<=min_{i in S} b_i. B=0 handled separately with uniform answers. A uniform coset B a=z(q_S) is full NS: if observed coalition contains S, its marginal depends only on q_S, otherwise B has no nonzero character supported there and the marginal is uniform. Conversely every B-fiber NS law has a syndrome distribution depending only on q_S (including S=all players, then no constraint). Consequently the optimum in this family is EXACTLY

V_B=2^{-(R+A-d)} sum_u max_{z in F2^d} C_B(u,z),
C_B(u,z)=# {(t,s): Q(t)_S=u, f_t(F_B(z,s))=1},

where F_B is an ordinary affine parameterization of the fiber, s has A-d uniform bits. Proof: the syndrome distribution is common on each key u; weighted payoff linear in that distribution; a maximizing deterministic z independently per key attains optimum. This deliberately allows payoff loss, unlike U2991's payoff-preserving period refinement. No chart circuit needs to be supplied.

Binary-precision compiler: count C_B via deterministic Stockmeyer relative approximation FP^Sigma2 for ordinary #P counts, with canonical integer lower estimate c in [C/2,C]; ceil a rational lower estimate to maintain factor (C is integer), exact zero separately NP. Find a maximizing z for c by Sigma3 threshold and prefix search using O(R+A+d+1) queries, no enumeration of keys or syndromes. The computed key function is FP^Sigma3 and its exact NS coset strategy attains >=V_B/2. Its actual acceptance is a fair count on R+A-d bits with predicate P^Sigma3. Apply relativized relative counting once more, giving certified score S_B in FP^Sigma5 with V_B/4<=S_B<=V_B<=omega_NS. All operations deterministic, query lengths, bit widths and time polynomial in X+A^2; no inverse-threshold term. Gaussian elimination constructs the fiber sampler in polynomial bit time, exact uniform on 2^{A-d} answers. For all legal padded bit strings, payoff itself rejects illegal strings, so no free legality restriction. If game requires strict legal alphabet rather than reject-on-illegal convention, use padded game only where original soundness extends to that convention; cannot assume it.

Existential B threshold admission is Sigma6 with explicit A-by-A binary matrix, rank/format/support checks polynomial. Can find maximizing approximate score by prefix/threshold queries if desired, with actual output and search charged; native decoder only needs existential predicate. Under H=P=NP this is one fixed polynomial decider. This removes supplied marginal and support chart acquisition, but not the structural acceptance condition. In particular choosing B=0 requires only one relative count; choosing general B with heterogeneous supports does not allow independent optimization, and U2993/U2994 warn against generic iterative closure.

## 4. Actual KRR placement and sharp failed branches

KRR 2015 rev1 Section 12 printed p80 (visually checked) chooses a uniformly random injection of m distinct PCP queries into P ports and the intermediate verifier reads only those replies. For a fixed homogeneous support S of size h, the coset law has uniform marginal on all tapes not containing S in the active set. On active S its projected uniform coset differs from uniform by TV exactly 1-2^{-d}, so even the optimal offset's improvement over uniform is at most
(1-2^{-d}) (m)_h/(P)_h.
For variable m condition on m and average. No claim all final augmented KRR tapes have this same active-set structure; later oracle removal introduces additional constraints. Large supports become ineffective if m/P small. Low support and high d are jointly limited by d<=min block width. This is not an unrestricted lower bound.

Counterexample to automatic strong acceptance: single question tuple, P one-bit answers, payoff accepts only all-zero. Perfect constant strategy exists, raw R_t=F2^P, but every homogeneous nonzero B has d<=1. Optimal V_B=2^{1-P}; B=0 gives 2^{-P}. Thus even optimizing *all* B and all offsets cannot yield a uniform inverse-polynomial score. The rank loss is exact. No implication from failure of this family to hardness, and no win-win closure. The cube of independent singleton blocks repairs this toy example but general heterogeneous multi-block optimization is not established. For multiple blocks with disjoint supports and every tape observing at most one block after fiber averaging, optimize each key independently; general joint nonlinear payoffs reintroduce shared constraints. Do not assume that restriction for KRR.

## 5. Joint collapse and native clock

H=P=NP implies PH=P, coNP=P, FP bounded witness search and minimum equivalent explicit circuit search (Sigma2 decision with bounded candidate, then prefix search), BPP=P via BPP in Sigma2 intersect Pi2. Padding a 2^{O(m)} or 2^{m^k}-time nondeterministic computation to explicit polynomial-time instance gives E=NE and EXP=NEXP, with polynomial simulation on the expanded length. Meyer (Williams ICM survey Thm 5.5) yields EXP not subset P/poly; direct counting proof: N=2^m, hard N-bit table requiring Omega(N/log N) ordinary gates, lex-first such table obtainable by fixed PH prefix search on explicit N bits in poly(N) under H. This defines E language with exponential ordinary gate complexity; hence also NEXP not subset P/poly. No exact #P, fixed universal circuit exponent or PSPACE=P implied.

Same source U2807: fixed clock-blind ordinary interpreter U, output length n, cap s=floor(alpha n), 0<alpha<1, W=2^{ceil(n^gamma)} fixed rational 0<gamma<=1; H_W completed outputs of programs shorter than s in W. H_W^c is decidable by enumeration in 2^{O(n)} time including interpreter overhead. For n=2^m and W sufficiently large for ordinary circuit table printers, every genuine negative is hard at Omega(n/log n) gate scale. Under H unary-W prefix selection produces a canonical genuine negative in poly(n+W), not sub-W. KRR Theorem 4, rev1 printed p11 (visually checked): time between polynomial and exponential in input n, parameter (log t)^c<=sigma<=poly(n), k=sigma polylog(t) provers, query and answer width sigma polylog(t), verifier n sigma^2 polylog(t); no-signaling soundness 2^{-sigma} and perfect completeness. Use actual ordinary verifier generation and padding, not cryptographic delegation. Keep fixed source, clock, actual tape payoff and all costs. If soundness threshold exceeded by S_B, then y in H_W^c.

DAG (statuses):
H* -> fixed actual PH solver [conditional proved]; H* -> E/NE, EXP/NEXP + same-source hard table [conditional proved].
Ordinary native negative language -> actual KRR verifier [established literature].
Actual verifier + homogeneous B -> exact NS score S_B, V_B/4<=S_B [scoped unconditional].
H* -> existence of any y in H_W^c and B with V_B>4*2^{-sigma} [OPEN].
With such admission and n(X+1)^a+setup<W, U2807 lex-first admission decoder is fixed short program (<s bits eventually) emitting an admitted genuine negative [conditional contradiction].
Fix actual collapsed solver and implementation before choosing scales; for fixed rational stretched clock and polynomial X the inequality holds eventually if verifier is uniformly generated at claimed cost. For a polynomial clock, require w>1+ae at X<=n^{e+o(1)} including all actual generation. No claim the necessary caps hold for arbitrary source or clock.

New conditional necessary condition for all sufficiently large genuine native negatives (if charged KRR generation and decoder hypotheses hold): every homogeneous B satisfies V_B<=4*2^{-sigma}; in particular
E_t 2^{-(r_t-dim(R_t intersect B))} <= 4*2^{-sigma},
and Jensen gives E_t[r_t-dim(R_t intersect B)] >= sigma-2.
This is a source-specific *period-rank* frontier, not unrestricted SAT information complexity. It applies to actual perfect-complete verifier tapes, not invented affine proxy. A stronger sufficient crossing would derive the strict opposite for one B, but no such bound established. A direct win-win split L=existence of nonempty subclock sound admission: H and L contradictory by U2807; H and not L not contradictory, as all-zero toy game illustrates representation failure. The hard-table branch does not imply small tape rank or useful B. For PIAC public-coin sampled tree E(k)=v+sum d_j, our fixed-PH one-round NS compiler is not an equivalent causal policy for the sampled game; no reduction of aE(k)<k or E(k)/k. No algorithmic P=NP route closed.

## 6. Charged resource/forbidden-region audit

X includes source length, actual verifier code/generation, fair random and answer widths, unary replay bounds, A^2 candidate matrix, threshold bits. Each score and admission is fixed-level PH with polynomial bit computation and aggregate queries; collapse yields fixed actual exponent a absorbing simulation and query bits. Selection time O(n(X+1)^a+setup+n), auxiliary space <=same time, retained prefix O(n) plus descriptor/solver state, output n, no random failure in admission. Actual sampler uses A-d fair bits per answer; not run by native decoder. No free source oracle or enumeration. Slack log W-log(n(X+1)^a+setup) must be strictly positive in original scale.

|Channel|Applicable theorem/model|Upper, slack and missing transfer|
|---|---|---|
|FLMV/Lipton-Viglas/Williams|Random-access SAT excludes O(N^c),O(N^b) for fixed 1<c<phi and suitable b>0 (FLMV); sqrt2 earlier; Williams c<2cos(pi/7) at subpolynomial space; Buss-Williams 2015 method limits|Our exponent a unrestricted, space <=time only; X not SAT physical N, no matched crossing. General product threshold phi not 1.802.|
|Information transfer|Exact quotient rank and TV in Sections 2–4; code support bounds (Wei 1991)|No streaming/cell-probe cut or routing lower bound for arbitrary SAT.|
|CM/head moves|Original CM=sum_t live physical storage, explicit quadratic tournament Omega(N^2) under residence/acquisition hypotheses|CM<=T*S_live on actual execution; no matching live-memory lower bound on succinct input. Head moves model-specific.|
|Entropy|Uniform coset entropy A-d, projected entropy sum visible widths minus visible rank|No conversion into arbitrary machine time or space.|
|Circuit size|Counting/Meyer, Kannan fixed-exponent hierarchy and Williams ACC results|Native hard table ordinary gate bound, not small circuit for same source from H. Restricted ACC bound not general circuits.|
|Oracle-Levin|FWLD conditional unbounded ordinary/oracle Levin-cost ratio or appropriate hard-string PH membership|No proved ratio/coverage, all queries paid under actual collapse.|
|Proof complexity, branching/pebbling|Fixed Sigma6 admission, C3 resolution interpolation and C5 restricted pruning lower bounds|No universal proof-size/depth upper or transfer to arbitrary solver.|
|Time hierarchy/native range|U2807 strict ordinary short-program self-inclusion|Conditional on one source-correct accepted negative and paid subclock selection; not derived.|

## 7. Relativization, algebrization, natural proofs and next experiment

Baker-Gill-Solovay PSPACE-complete oracle has P^A=NP^A; other oracles separate. Finite Fourier/fiber, rank, TV and counting relative to common oracle predicates remain valid with all parties given same oracle. U2807 diagonalization relativizes if interpreter and admission use same oracle. KRR is ordinary explicit computation; extending it to arbitrary oracle steps would require authenticated evaluations of arbitrary oracle gates not furnished by finite rank lemma. Therefore a full composition has not been shown relativizing or nonrelativizing; indispensable acquisition step missing. Aaronson-Wigderson full paper Thm5.1 gives NP^{Atilde} subset P^A (PSPACE complete A, multilinear extension computable in PSPACE); Thm5.3 gives NP^A not subset P^{Atilde}. The required separation statement is NP^{Atilde} not subset P^A for every low-degree extension pair, falsified by 5.1; inclusion converse countermodel 5.3. Our finite geometry makes no essential asymmetric query use and does not invalidate the countermodels. No nonalgebrizing proof established. Natural proofs: no large efficiently constructible property useful against P/poly established here; the native avoidance diagonal is not a generic natural lower-bound predicate. No circular inference from absent low-rank chart to hardness.

Next: enumerate actual final KRR verifier tape types symbolically and obtain exact period ranks of the nonlinear and linear components after conjunction, including active-port mapping and oracle-elimination checks. Periods of individual tests need not equal periods of their conjunction; derive exact or sound bounds on actual Boolean payoff. Seek one homogeneous B with E 2^{-(r_t-dim(R_t intersect B))}>4*2^-sigma, or prove a multi-support family with local payoff factorization that avoids rank loss. Compare to C2/C4 sampled-game route; no extrapolation outside actual support.

## 8. Validation and sources

Finite Python audit in run output: 8,500 exact assertions, 120 random homogeneous coset/period cases, exhaustive small active masks, balanced equality coupling and all-zero controls. This does not implement actual KRR, approximate counting oracle or hypothetical P=NP solver. No independent end-to-end recertification. Registry novelty review is limited; credit U2984 and U2991 and classical rank-nullity/Stockmeyer. Preserve registry unless distinct new scoped entry can be safely appended.

Sources: KRR rev1 https://eccc.weizmann.ac.il/report/2013/183/revision/1/download/ Thm4 and §12 printed pp11,80; Stockmeyer https://doi.org/10.1137/0214060 (1985), deterministic relative approximation also stated Jerrum-Valiant-Vazirani 1986 Thm3.1 https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/RandomizedAlgs/JerrumValiantVaziraniTCS1986.pdf ; Wei generalized Hamming weights https://doi.org/10.1109/18.133259 ; Meyer via Williams https://people.csail.mit.edu/rrw/ICM-survey.pdf Thm5.5; Buss-Williams https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/samCCC-cr.pdf ; BGS https://doi.org/10.1137/0204037 ; AW https://www.scottaaronson.com/papers/alg.pdf Thms5.1,5.3; U2807 https://github.com/j15marti/pvsnp/commit/eab09e171b804451ec9e03d9d73bde6d3df3acd1 ; U2984 and U2991 links above. No proof of P versus NP.
