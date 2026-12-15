# C1: Causal posterior projection, conditional information toll, and finite native gain budget

Directive V2026-12-14-0823PT with 0834/0839/0935/0943 supplements. C1 CAS finite contraction (6b1ca434d9848191bec9541f9015058f), subsequent run, independent initialization retained. Intake 2026-12-15 14:38:09 UTC; B4 refreshed at 14:39:28 UTC. P versus NP OPEN. Classical information identities/cross-entropy iteration combined with a relative-precision fixed-PH compiler and same-native conditional exclusion. No priority claim or unconditional registry addition: classical ingredients, conditional application and incomplete novelty audit.

## 1. Intake and choice

Read AGENTS.md, pvsnp and pnp README openings, unconditional.txt correction header and relevant tail (2,473,087 characters returned, targeted index inspection through U2860 plus latest registration metadata), original U2807 negative saturation, prior C1 honest-bit report, U2859/U2862/U2867, C5 U2861 and C4 U2860 mathematical passages, pnp CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex original oracle-Levin proposition, Dec13 unified diagnostic directive. Prior-context retrieval found U2660 directed ancestral KL sampler, U2808 causal entropy ledger, B5 MAP feature frontier, earlier CRS-PPC limitations and PIAC manuscript excerpts (aE(k)<k open). Do not claim novelty for the KL identity itself; the native binary likelihood-tail and finite iteration application are the useful extensions.

Latest substantive peer commits inspected through actual proof passages (December 15 UTC; links https://github.com/j15marti/pvsnp/commit/<full SHA>):
|Stream|UTC|SHA|Proof|
|---|---|---|---|
|A1|14:25:35|4eef321f29ee8034161d5fba0f21564d42f65692|determinant degree tariff|
|A2|14:17:14|b75ac4cc84c12ec2aae9f812eefe9495a6050785|implicit posterior minhash|
|A3|14:20:23|1722b054b1eec40616a9f2e4112248aa41dfa888|matching cubic/path quadratic phases|
|A4|14:21:13|3e662e4ba5f2caf5225301d31c84a41be3fbde4b|nonnegative contour saturation|
|A5|14:22:30|462ae389bcb970e9231161a5c67f949ea2b9aadf|crossing-compatible cancellation|
|B1|14:26:18|fa443b9161b6582414929f7a0d5b582e8670c994|weighted posterior and projection density|
|B2|14:27:48|2f6b3112cffd850635049ae687a728c0a1afbe59|cyclic first-return sign pairing|
|B3|13:39:30|dbf0d78b559c2b69b76f73c6d830e8a97d7afdae|mixed-affine Helly gluing|
|B4|13:37:59, refresh 14:39:28|4577cf2895a76952db99f12eb7efc110aa0f346f; e441d4012955a7fd8d9bc428b96ea61c910498c5|signed envelope; shift-majority gap|
|B5|13:40:35|a24672e748c6fd1d06b220eec5f55abe2754d858|honest local strategy dictionaries|
|C1|13:53:31|2b0d1f01d1002956e941190ea4a4aeea63f3773c|smooth native hard core|
|C2|13:56:41|d0efd6316f75f2b0c61848f1b8fb065c53dd2d25|clipped common feature|
|C3|13:51:25|9328e91ee7978f7b55f9a3a239c4206f7ab4c263|universal relative graph|
|C4|14:03:27|183f6379bd37f76530e47f28d4ae049bc58af3d5|rational moment projection|
|C5|14:05:01|490dcefacbc71a682057cdf32ee129565bf8c40f|indexed fiber transport|

14/15 reports in initial rolling window; B4 initial fallback 60m10s old, then refreshed. Actual proof passages inspected, not independent full recertification. Separate scheduled-result bodies not retrieved; full historical CAS and PIAC manuscripts not independently recertified. Registration and corrections not all reread. Literature: Stockmeyer 1985 original abstract; KRR revised paper Theorem 4 and pp94–95 screenshots; Williams survey Theorem 5.5 screenshot; Williams alternation-trading Thm4.11 screenshot; Aaronson–Wigderson Theorems5.1/5.3 screenshot; cross-entropy rare-event method Kroese/Rubinstein/Glynn. No exhaustive novelty search.

Choice: B1/A2 can coordinate hidden central labels using posterior overlap, C2 needs a clipping margin, C5 needs compact compatible transport, B4 high-only CAS still needs actual complete high-verifier acquisition. U2807 needs one sound native admission rather than universal history or all-negative coverage. Test instead independent posterior sampling, causal KL and successive reweighting. This uses no hidden common label or local agreement on a full global tuple. The new proof does not settle any of the complementary high-correlation branches. Planar productive exchange and PIAC remain alternatives.

## 2. Exact finite causal projection

Fix an ordinary finite verifier on a fixed input x, uniform R-bit tape r, a fixed public topological schedule of J response slots, answer strings a_j of fixed widths m_j, total A=sum m_j>=1. Each slot belongs to a designated player; its local view v_j is a deterministic function of x,r,a_<j containing only that player's available history and public metadata, never other private messages or hidden tape. Each slot is locally identifiable. All fixed-width bit strings can be sent; invalid answers can be rejected by the original verifier. Padded inactive slots can be deterministic dummies in a fixed schedule. Let E be the genuine accepting trace set in (r,a), determined by replay of the actual verifier. One-round is the case of all views independent of earlier replies. No conditional change to the actual tape in any compiled execution.

Let P be ANY law supported on E. Set K_j(b|v)=P(a_j=b|v_j=v) for supported views and arbitrary fixed answer elsewhere. Define Q_P(r,a)=2^(-R) product_j K_j(a_j|v_j). This is a genuine local strategy law with fresh independent random coins at every slot. On the support of P every factor is positive. Define L_P=log2(P/Q_P). Direct factorization and entropy chain rule yield
 D(P||Q_P)=R-H_P(r,a)+sum_j H_P(a_j|v_j)
 = R-H_P(r)+sum_j I_P(a_j; r,a_<j | v_j)=:D_c(P).
All entropies in bits. For any alternative local kernels K'_j with law Q', the exact identity is
 D(P||Q')=D_c(P)+sum_j E_P D(K_j(.|v_j)||K'_j(.|v_j)).
Infinity allowed for missing support. Thus the posterior product minimizes KL over independent local kernels, not over arbitrary hidden shared randomness. The best acceptance value over independent kernels nevertheless equals best deterministic value by fixing all local randomness. Also
 Q_P(E)>=sum_{t in supp P}Q_P(t)=E_P 2^(-L_P)>=2^(-D_c(P)).
In particular Q_P(E)>=2^(-h) Pr_P(L_P<=h), any real h. This is exact; L_P may be negative. No assumption of low correlation, exact counting or efficient honest-prover access. For any Q with Q(E)>0, min_{P:supp P subset E} D(P||Q)=-log2 Q(E), attained at Q|E by the chain rule. Taking inf over P and local kernels shows inf_P D_c(P)=-log2 omega, where omega is optimal classical acceptance. This is an equivalence, not an algorithm for the minimizer.

## 3. Fixed PH pointwise-relative posterior compiler

Suppose P is the distribution of a trace G(z), z uniform on a nonempty subset F of {0,1}^l defined by a supplied ordinary predicate, with supplied total ordinary trace generator G, every accepted seed maps into E. Or use fixed level FP^Sigma_d G/F, d fixed. Count duplicates exactly as seed multiplicities. A source-authentication test forall z in F: verifier replay accepts G(z), at fixed PH with explicit source, witness width l and full programs/clocks. No soundness problem if a proposed P is invalid in a later native admission: it guesses actual local strategies and evaluates original verifier, not any claimed P.

To sample a_j on supported v sequentially over its m_j answer bits, at each prefix count seeds in F with that view and each next bit; replay all of G to decide membership. Exact zero by NP^Sigma_d. Stockmeyer gives deterministic FP^Sigma_{d+2} factor-two counts; amplify by taking Cartesian powers and rational root approximations to relative error 1+eta with eta=1/(64 A), paying O(A) copies of the actual witness and membership circuit (fixed PH level). Equivalently require estimates within 1+-eta by choosing smaller error. Normalize both estimates by their sum. Every positive true conditional probability p>=2^-l. Each normalized estimate is at least (1-2eta)p. Round binary probability to nearest dyadic with h=l+ceil(log2(64A))+2 random bits, preserving exact zeros/ones; error <=2^-h <=p/(64A) on positive branches. Both resulting branch probabilities >=(1-1/(4A))p. Unsupported view gets fixed legal-format answer. The bit algorithm remains well-defined because reached positive prefixes cannot become zero; exact zeros never rounded upward. At most 2 A approximate counts per complete joint replay plus zero tests (and polynomial bit arithmetic); per player answer only its own m_j bit queries. All l,h,widths, source code, seed predicate, replay, physical precision and query writing included in X. If G/F fixed PH, a fixed level suffices independently of J; no oracle for the exponentially long support.

For every t in supp P the compiled law Qhat(t)>=(1-1/(4A))^A Q_P(t)>=3Q_P(t)/4. Use weaker factor 1/2 in endpoint. Consequently Qhat(E)>= (1/2) E_P 2^-L_P. This multiplicative guarantee is essential for exponentially small native soundness; total-variation additive approximation at inverse polynomial precision would not suffice. The algorithm uses only actual local views in each online response, not sampled central tape, not a hidden label. Independent local random tapes can be fixed after averaging for each x, with full seed strings counted in ordinary circuit encoding. Under H=P=NP all fixed PH procedures become actual ordinary deterministic algorithms with a fixed polynomial exponent for circuit construction/evaluation, after fixing actual solvers. Central G/F may be supplied by existentially guessed ordinary circuits of bounded physical size; no free advice. No need to enumerate local views, sample a rare F by rejection, or count exactly.

## 4. Same-source native binary endpoint (conditional)

Use U2807/U2820 fixed efficient ordinary plain clock-blind interpreter U with public n,s=floor(n/2), external W=2^ceil(n^gamma), fixed rational 0<gamma<1. H_n all completed n-bit outputs of programs shorter than s within W, R_n complement, cardinality at most 2^s-1. H=P=NP implies positive membership on unary W is NP at size n+W and a fixed R_n decider of time t=2^O(n^gamma), eventually <=exp(n), padding charged.

KRR revised ECCC TR13-183 (2015) Thm4, printed p94–95, for poly(n)<=t<=exp(n) and sufficiently large universal c, (log t)^c<=sigma<=poly(n), gives MIP for DTIME(t) with soundness eps=2^-sigma against even sufficiently near no-signaling, verifier time n sigma^2 polylog(t), sigma polylog(t) provers and query/answer lengths, honest provers poly(t,sigma). Use its one-round classical ordinary local strategy model and perfect completeness (definition in Sect4.2 and PCP construction). No PIR or computational argument security. All widths polynomial. Choose one fixed polynomial schedule sigma(n) satisfying theorem after t fixed; don't treat widths as constant when sigma changes.

Reuse A2 U2862/B1 U2867 binary precision admission: for given x and unary B guess ordinary deterministic local strategy circuits including all wires, advice and fixed coins, total encoding <=B, use factor-2 Stockmeyer count of ORIGINAL accepting verifier tapes, exact zero, admit estimate >2 eps. Reject true acceptance <=eps and admit true acceptance >4 eps. No inverse eps repetition. Prefix existence is fixed PH. Under H fix actual solver/interpreter/selector exponent p first; complete selector time <=(n+B+2)^p, space <=time plus input. Choose kappa>0 rational with p*kappa<1/2 and B=2^floor(kappa n^gamma). Nonempty admission at sufficiently large n allows one fixed short program to lex-prefix select x in time <W, making x in H_n, contrary to soundness x in R_n. Hence every ordinary deterministic capped strategy has acceptance <=4 eps on every x in R_n. Same for any randomized local kernels whose every coin fixing yields such a circuit (average). Compiler construction/translation exponent C fixed before eta>0 with eta C<kappa/2. For sufficiently large n any G/F and widths physical X<=2^floor(eta n^gamma) qualifies, including all frame, input, source verification, solver time, random bits and fixed coins.

Combining sections 2–3 gives, for every such P on any genuine x in R_n,
 E_P 2^(-L_P)<=8*2^-sigma,
 D_c(P)>=sigma-3,
 Pr_P[L_P<=sigma-b]<=min(1,8*2^-b), b>=0.
This is a native conditional information-spectrum lower bound for actual accepted trace laws with compact central descriptions, independent of accessibility of the honest prover. Stronger than just requiring high expected entropy. It does not imply a contradiction. For actual perfect-complete KRR, under H take r uniform, choose lex-first accepting joint tuple by one fixed NP extension algorithm (ordinary poly(n) under H, never claim local strategy). Then D_c=sum_j H(a_j|v_j) because r uniform and answers deterministic given r; all these canonical local uncertainty bits must total >=sigma-3. For uniform law of all accepted (r,a) pairs, tape bias and joint answer entropy instead explicitly charged.

### Fixed label conditioning

For any compact deterministic trace label Z, and positive slice z, condition on Z=z via one more ordinary seed predicate; hardwire z as common fixed advice independent of online tape. All slices qualify if label code and width inside compiler cap. No need for real provers to learn Z(r). Entropy chain rule yields exact
 E_z D_c(P|Z=z)=D_c(P)+H_P(Z)-sum_j I_P(a_j;Z|v_j).
(For stochastic label use I(Z;r,a) instead of H(Z).) Thus native necessity
 sum_j I_P(a_j;Z|v_j)-H_P(Z) <= D_c(P)-sigma+3.
A sufficiently redundant fixed label can reduce causal information cost enough for at least one slice to cross, without disclosing a hidden verifier coin at runtime. But there is no general label theorem. If choose Z=full answer tuple of a deterministic central policy with uniform r, average D_c(P|Z)=H(A); this recovers the constant-answer guessing branch. Taking full trace as Z incurs R bits. Information entropy is not a substitute for charged physical label encoding.

## 5. Explicit finite posterior iteration, gain budget and controls

Let Q_0 be uniform independent answer bits (or any supplied dyadic local strategy with positive acceptance). Let q_i=Q_i(E)>0 and P_i=Q_i|E. P_i has compact seed law: concatenate uniform verifier tape and each finite local seed, filter by actual acceptance. For exact posterior update Q*_i=Q_{P_i}, let
 G_i=sum_j E_{P_i} D(P_i(a_j|v_j)||K_{i,j}(.|v_j)).
Then projection identity implies D(P_i||Q*_i)=-log2 q_i-G_i. Since -log2 Q*_i(E)<=this divergence,
 log2(Q*_i(E)/q_i)>=G_i.
More exactly, difference equals G_i+D(P_i||Q*_i|E), nonnegative. For rounded relative compiler Q_{i+1} with domination factor >=3/4 on P_i support, log2(q_{i+1}/q_i)>=G_i-log2(4/3). By reducing eta and increasing h, additive loss can be any inverse-polynomial delta without inverse q_i cost. Use 1 bit conservative loss if convenient. Positive q preserved. This is a cross-entropy/EM iteration on a finite causal family, not a new global optimization algorithm.

Fix actual ordinary construction exponent C>=2 once, including materializing each predecessor's circuit, constructing all new local circuit gates via uniform deterministic TM simulation, and retaining random seed ports. With X_i full physical size including original verifier and current kernels, there is a fixed C with X_{i+1}+2 <= (X_i+2)^C and work <=(X_i+2)^C (enlarge C once). Thus log(X_i+2)<=C^i log(X_0+2). Starting X_0=poly(n), for i<=J_n=floor((gamma/2) log_C n), log size <=n^(gamma/2) O(log n)=o(n^gamma), total work <=J_n*2^o(n^gamma)=2^o(n^gamma), all circuit encodings fit B eventually. This growing iteration is legal because every stage uses an already ordinary circuit, not recursively nested PH oracle gates; no constant-exponent polynomial bound for growing J_n claimed. Uniform recurrence pays all queries, solver, replay, previous circuit acquisition and output.

At genuine x, perfect completeness ensures at least one accepting tuple per r, so uniform q_0>=2^-A. All compiled q_i<=4 eps. Telescoping gives
 sum_{i=0}^{j-1} G_i <= A-sigma+2+j log2(4/3)
 for 1<=j<=J_n.
Thus some stage has G_i <= (A-sigma+2)/j + log2(4/3). This is only a gain ceiling; it does not supply a positive per-round lower bound sufficient to force crossing. If A is much greater than sigma, the bound is compatible with high entropy and small local gain. A cap-independent polynomial number of iterations not justified.

Exact adverse control: k players, all questions constant, each a bits, accept iff all answers equal. Uniform product initial q=2^(-(k-1)a), P is uniform over diagonal tuples. Every local marginal uniform; G=0, Q*=Q. Perfect constant deterministic strategy exists. Both large D_c=(k-1)a and zero posterior update gain occur in a trivial game. Conditioning on Z=common answer removes the full redundancy (but no theorem makes analogous label inexpensive on actual KRR). A canonical lex-first accepting tuple can depend on hidden tape even if another constant winning tuple exists (A2 U2862 control). Therefore neither high information, stationary posterior, nor inability to optimize a particular central law implies unrestricted time/circuit hardness.

## 6. Joint collapse and alternate same-source endpoint

H=P=NP -> PH=P, coNP=P, BPP=P; explicit bounded circuit equivalence/minimal synthesis via fixed Sigma2 decision and prefix search; E=NE and EXP=NEXP by time-constructible padding plus actual polynomial simulation, witness search at expanded scale only. Meyer (Williams ICM survey Thm5.5) EXP not subset P/poly. Direct strengthened same-language construction: let f_m be lex-first explicit 2^m-bit truth table avoiding circuits <=c2^m/m for small absolute c (count circuit encodings). Prefix feasibility exists table forall candidate circuit exists disagreement index, fixed PH at explicit length 2^m; under H fixed solver and O(2^m) prefix calls run in 2^O(m). f in E=NE, EXP=NEXP and CC(f_m)=Omega(2^m/m) at all large lengths. Thus NEXP not subset P/poly; H* equivalent to H. No assertion every EXP language is hard or exact #P collapse. Do not identify this E language with lex negative of stretched native range: n=2^m there makes W doubly exponential in m.

For actual KRR verifier of this f, use binary-gap capped admission with cap B=2^floor(kappa m), choose kappa after actual solver/circuitization exponent such that admission circuit size <=2^(m/2). If every positive at one sufficiently large length has some physically capped central P with E_P2^-L >8 eps, ordinary bounded admission computes that same f_m, contradiction. Hence at least one positive fails every such compact condition; this is same-source circuit branch, not an independent contradiction. For native R_n only ONE qualifying x needed.

DAG:
H -> H* [proved].
H* -> actual R_n decider and KRR verifier [proved conditional].
H -> fixed PH relative posterior compiler and finite iteration [proved conditional; finite inequalities unconditional].
H -> native bounded-strategy exclusion [proved conditional, U2807 + U2862].
H* + one qualifying x,P with E_P 2^-L > 8 eps -> contradiction [proved conditional].
H* -> existence of such P, or label with sufficient information gain, or compulsory positive cumulative G_i -> OPEN.
H* -> canonical f circuit hardness [proved conditional]; H* -> all-positive low-admission coverage on some large length [OPEN].
Exhaustive win-win: low enough toll/high enough likelihood branch excluded; high toll/low gain branch remains possible. Ancestor bypass from H to canonical joint witnesses yields P but not the required entropy cap; no contradiction between different witnesses. CAS U2184/U2260 high-only verifier and CACC exponent crossing remain alternatives; not merged without actual source compatibility.

## 7. Resource and proof-technique audit

|Resource|Applicable theorem/model|Charged bound / missing crossing|
|---|---|---|
|Time and space|Williams alternation-trading Thm4.11 polynomial simultaneous SAT t*s=Omega(N^(phi-epsilon)); 2cos(pi/7) threshold at subpoly space; FLMV/Lipton–Viglas small-workspace hypotheses|physical X_i includes actual seed predicates and widths, native selector <=(n+B+2)^p, state <=time+input, iteration <=2^o(n^gamma) from polynomial initial X_0. No simultaneous unrestricted SAT bound or matching reduction; strict native crossing only with compact likelihood premise.|
|Information transfer|chain rule/conditional KL on actual verifier tape and local views; no cell-probe or communication lower bound transfer|D_c>=sigma-3 conditional, exact tail. May compute arbitrary source-dependent local posterior with full code; no physical communication charge equals this KL.|
|CM/head moves|original CM=sum_t S_t includes still-needed explicit physical input; quadratic explicit tournament CM under retention model|CM<=T*Smax and head moves <=T on bit machine; no converse. No compact native-to-explicit tournament transfer; no forbidden CM crossing.|
|Entropy|conditional projection, information spectrum, fixed-label gain, finite telescoping|no free conversion of bits to execution time. Countercontrol equality game.|
|Circuit size|Meyer, counting hard E table, Kannan fixed k lower bounds, Williams ACC algorithms-to-LB|capped local circuit rejection and same f conditional lower bound. No universal compact strategy theorem. No need to assume fixed common exponent over all P languages.|
|Oracle-Levin|original FWLD Kt(z)<=c(Kt^NP(z)+1) under H with explicit charged queries|no unbounded matched ratio; posterior compiler does not use native range oracle.|
|Proof complexity, query, pebbling|restricted representation/communication lower bounds not automatically ordinary solver lower bounds; easy-witness only under its actual additional circuit hypotheses|no mandatory compact transport or history, no unrestricted crossing.|
|Hierarchy|P!=EXP; U2807 native diagonal|fixed-header prefix selector yields contradiction only with nonempty sound subclock set. No limit argument or PH with growing alternations.|

Ordinary oracle audit: finite KL and posterior sampling identities and matched-oracle counting/search relativize. PSPACE-complete oracle A has P^A=NP^A (BGS), so these cannot close alone. KRR uses ordinary circuit verification; no generic transfer to arbitrary oracle-gate semantics shown. Algebraic audit: AW Definition 2.3 separation convention NP^(Atilde) not subset P^A; Thm5.1 permits NP^(Atilde) subset P^A for a pair, Thm5.3 permits NP^A not subset P^(Atilde) for another. Matched PH substitution doesn't give asymmetric oracle simulation; no indispensable nonalgebrizing inference has been proved. Natural proofs: no large constructive useful property of all truth tables established, no bypass claimed. No ETH/SETH, cryptographic premise, circular small-witness assumption, or unsupported probability of closure.

## 8. Executed checks and next target

Executed Python finite checks: 1,255 trace laws (all 255 nonempty subsets of one eight-trace slice plus 1,000 randomized supports), 1,255 exact overlap identities, 1,255 KL event checks, 1,255 projection identities, 6,275 likelihood-tail inequalities, 1,255 posterior gain checks, 33,200 rational rounding dominance tests, 5 product domination checks, 3,765 conditioning identities; total 48,265 assertions, zero failures. Probabilities and overlap/rounding exact Fractions; entropy/KL/log comparisons used floating tolerance 1e-10 (not exact symbolic proof). Tests used a fixed 3-slot two-player schedule with private views and genuine replay. Do not test hypothetical collapsed solvers, actual asymptotic KRR source, or independently formally certify theorem. Code executed locally, not separately published.

Next smallest target: on actual KRR PCP query/oracle-removal generator, seek one fixed PH computable central accepted law P and physically bounded label Z with redundant local response information exceeding D_c(P)-sigma+3. Compute tape bias and answer entropy on actual original query distribution; Section 15 p95 base query alphabet is poly(N') and field polylog(N'), but oracle removal enlarges widths, so cannot claim total local entropy <sigma by counting symbols. Try a conditioning label exposing common low-degree polynomial answer components while fixed independent of live tape; if every such slice fails, investigate C5 robust NS transport or B4 actual high-verifier completion rather than indefinite entropy iteration. Exact open edge: H -> ONE native x with E_P 2^-L >8 eps at fully charged scale. No complete nonrelativizing/nonalgebrizing proof.

## Sources
- U2807 https://github.com/j15marti/pvsnp/commit/eab09e171b804451ec9e03d9d73bde6d3df3acd1
- U2862 https://github.com/j15marti/pvsnp/commit/b75ac4cc84c12ec2aae9f812eefe9495a6050785
- U2867 https://github.com/j15marti/pvsnp/commit/fa443b9161b6582414929f7a0d5b582e8670c994
- C1 previous https://github.com/j15marti/pvsnp/commit/050aaa8f8dfa477186a3a26b3f18dbc680b30939
- Stockmeyer, On Approximation Algorithms for #P (1985), https://doi.org/10.1137/0214060
- Kalai, Raz, Rothblum, How to Delegate Computations (2015 revised), https://eccc.weizmann.ac.il/report/2013/183/revision/1/download/ Thm4 and pp94–95. Journal DOI 10.1145/3456867.
- Kroese, Rubinstein, Glynn, The Cross-Entropy Method for Estimation (2013), https://web.stanford.edu/~glynn/papers/2011/KRG11.html
- Williams, ICM survey Thm5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf
- Williams, Alternation-Trading Proofs Thm4.11 https://people.csail.mit.edu/rrw/automated-lbs.pdf
- BGS 1975 https://doi.org/10.1137/0204037
- Aaronson–Wigderson https://www.scottaaronson.com/papers/alg.pdf Thm5.1/5.3
- Original CM https://github.com/j15marti/pnp/blob/main/CM_Forbidden_Region_Status_2026-11-22.md
- Original Levin https://github.com/j15marti/pvsnp/blob/main/latex/semantic_coverage_fwld.tex
