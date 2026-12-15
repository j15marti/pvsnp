# C5: Causal capital to clocked deterministic compression
UTC run identifier 2026-12-15 04:55:58. Directive V2026-12-14-0823PT, subsequent run; independent initialization not restarted. P versus NP OPEN. New scoped reduction of causal gain to ordinary time-bounded description length under collapse; unconditional fixed-PH-oracle version. Classical coding and approximate counting credited. No priority claim beyond this integration.

## 1. Intake and choice
Read AGENTS.md, README openings of both repositories, current registry U2738–U2752, targeted actual mathematical passages in all fifteen reports from the 03:55:58–04:55:58 UTC window (commit times below). Separate scheduled task bodies not retrieved. Read original U2738 Sections 2–6, U2748 seed-average proof passage, historical CAS coordination, chain_rule_lipschitz_squeeze.tex excerpt, SCM-1 cumulative memory original, and pnp ROUND2_AFFINE_GUARD_FLOW.md. Prior-chat search returned FWLD explicit-clock and Levin cost distinction, CAS same-source coverage, earlier KT versus Kt counterexample. Complete historical PIAC manuscript not reopened, original CAS proofs not independently reconstructed. Targeted review, not full recertification.

| Stream | UTC commit | proof commit | result |
|---|---|---|---|
|A1|04:08:05|e1c88363|U2740 suffix comparisons|
|A2|04:11:24|418d4783|U2741 noisy retention|
|A3|04:15:48|4611e87f|U2744 completion hub|
|A4|04:12:50|4fd54801|U2742 grammar distortion|
|A5|04:14:59|e9c0957a|U2743 sparse invariants|
|B1|04:22:19|7150e573|U2745 dual support|
|B2|04:28:41|df2a5db5|U2746 corrected degree-two matching|
|B3|04:34:33|1d582c24|U2747 nonlinear gluing|
|B4|04:37:56|2ffe68a3|U2748 seed average|
|B5|04:45:30|4bcf7b68|U2750 charge layers|
|C1|04:44:02|6fa7b844|U2749 support selector|
|C2|04:52:05|244e527d|U2752 relative sparse saddle|
|C3|04:47:27|f0a4858e|U2751 diffuse minimax|
|C4|04:02:53|f78767f0|U2739 joint counts|
|C5|04:02:11|ba12f7c3|U2738 nonlinear calibration|
Commit links https://github.com/j15marti/pvsnp/commit/PREFIX . All 15 in-window by commits. C1's real selector and C4 joint-count method still need source-specific acquisition. A3 hub reference can repair its own counterexample but not general KRR. A5/B1/B2/B3/C2 give qualified structural terminals, A4 shows syntax cost is not semantic cost, B5 actual NP-hard decorated atoms with restricted optimization only. A1/A2/C3 supply restricted information lower bounds. B4 improves the exact current C5 endpoint to seed averages. Rather than another scoring inequality, work backwards from acquisition: does crossing likelihood have content beyond ordinary short descriptions? This gives an explicit reduction to a mature meta-complexity question and an exact clock audit. Not a global optimality claim. CAS U2184/U2260 still needs both actual high and low on the same source; PIAC needs original-scale aE(k)<k.

## 2. Approximate-count arithmetic coding (unconditional oracle theorem)
Let A be a nonempty subset of {0,1}^R, R>=1, given by a uniformly clocked membership predicate with a fixed Sigma_j^P oracle (j=0 means ordinary P). Physical input X includes its description, unary clock, R, framing and all public parameters. For a prefix p, n_b=|{x in A: x starts pb}|. A deterministic Stockmeyer relative counting algorithm yields rational estimates e_b with n_b<=e_b<=(1+1/(4R))n_b and exact zeros. Constant-factor approximation in FP^Sigma_(j+2) via relativization; powering O(R) independent witness copies gives the requested one-sided precision (take upper estimate and root with sufficient outward rational rounding, use slack in power to allow rounding). All arithmetic bit lengths polynomial in X. This theorem is a fixed-level oracle statement, not an unconditional ordinary efficient count.

Use p_b=e_b/(e_0+e_1) at every nonempty prefix. Then p_b >= (n_b/(n_0+n_1))/(1+1/(4R)). The sequential binary arithmetic coding interval I_x for x in A therefore has length
 |I_x| >= |A|^-1 (1+1/(4R))^-R > 1/(2|A|).
Choose any integer b with b>=ceil(log2|A|)+2. The grid of spacing 2^-b has an interior point of every I_x. Encode x by b-bit integer z=floor(2^b left(I_x))+1, strictly interior. Decode by repeated comparison to the exact rational split point, starting from z/2^b. With deterministic shared estimates, it returns x exactly. If b is only an externally given upper bound as above, no need to know |A|. On each step probabilities sum to one; zero children are never decoded by an interior code. Rational numerator/denominator bit lengths add across R multiplications, still polynomial. Both encoder and decoder use O(R) approximate prefix counts and polynomial additional arithmetic, ordinary polynomial time under H=P=NP. Include b/R/clock framing and predicate code; no exact lex rank or #SAT.

Corollary: if an arbitrary algorithm that, from an ordinary membership circuit for any nonempty A, always produces a member in polynomial time is taken as a free decoder, it already yields SAT search (verify output, reject invalid). Here exact zero recognition is paid by the fixed PH oracle; under H it is legitimate. This is not a route to H unconditionally.

## 3. Causal capital-to-description transfer
Fix U2738 ordinary deterministic causal protocol D with complete ell-bit description incl advice, unary clock W and uniform R-bit source. Every observation and prospective weight circuit is replayable in poly(X), X=R+W+ell+framing; all answers, query formation, aborts and output charged. Define F_D(y)=max over prefixes M_T(y). For integer 0<=g<=R, U2738 gives deterministic factor-four approximations to each M via two aggregate #P counts. Compute max estimate Fhat in P^Sigma2 with exact zeros (prefix zero capital=1).
Define A(D,g)={y:Fhat(y)>=2^(g-2)}. Then
 {F>=2^g} subset A subset {F>=2^(g-4)}.
Ville bound gives |A|<=min(2^R,2^(R-g+4)). For every qualifying y, apply Section 2 with b=R-g+6. One common decoder takes D, R,W,g and b-bit payload, reconstructing y deterministically using a fixed Sigma4^P oracle. The membership of A is P^Sigma2, so its prefix count is #P^Sigma2; relative Stockmeyer uses fixed Sigma4. No increasing alternation or unbounded count precision. If H, fix the actual polynomial solvers for these fixed languages before choosing W; encoder and decoder are ordinary deterministic time <=P(X) for one fixed polynomial P, including all O(R) calls, unary W, count-witness product/replay, arithmetic, storage and R-bit output.

Let K^T(y|R) be minimum length of ordinary program outputting y within T on public R. Fix a universal machine and reasonable effective clocked grammar, and pay self-delimiting D length, W,g fields. Under H, for every qualifying D,y,g,
 K^{P(X)}(y|R) <= ell+R-g+O(log X).
One fixed uniform polynomial P (depending on the actual solver, not on D or y). The unconditional analogue has a fixed Sigma4 oracle decoder, not an ordinary program. If R and W are given as public parameters even the W header can be removed, but time must still include W.

Converse (unconditional): a length-b program printing y in time T can be compiled to a source-independent protocol which runs it first, then commits to a one-hot prediction of the complete R-bit source. Genuine reveal matches with capital 2^R. Complete description b+O(log(R+T+b)) (clock and program framing; if clock is external no need to encode it twice); total clock <=Q(R+T+b) for a fixed universal simulation polynomial Q. Thus with D_W(y)=max_{ell<=R, clock<=W}(log2 F_D(y)-ell), whenever compiled length fits,
 R-K^T(y|R)-O(log(R+T)) <= D_{Q(R+T+R)}(y).
Conversely H gives D_W(y) <= R-K^{P'(R+W)}(y|R)+O(log(R+W)), for ell<=R and floor of log gain. P' fixed polynomial dominating P. This is a two-way transfer with DIFFERENT paid clocks. It does not equate the same-clock quantities. It also shows that improvements in the likelihood model alone do not produce short descriptions.

## 4. Randomized extension, B4 U2748
For independent random seeds let F be maximum prefix capital. E_{Y,r}F<=1+R ln2 by integrating Ville's tail up to 2^R. Let Fbar(y)=E_r F(y,r). The U2748 fixed-PH estimate bins factor-four capital estimates into powers of two; counting each bin over uniform padded seeds and approximating within factor two gives an overall factor at most 16 (conservative; zeros handled). Hence Abar={y:estimated Fbar>=2^g/16} contains Fbar>=2^g and is contained in Fbar>=2^g/256. |Abar|<=min(2^R,256(1+R ln2)2^(R-g)). Membership is P^Sigma4, as seed counts are #P^Sigma2. Section 2 then gives a fixed Sigma6 oracle decoder and under H ordinary polynomial-time deterministic compression of length ell+R-g+O(log X). Independent random tape length <=W, no full seed description charge; source-dependent postselection remains charged by log(1/pi) or KL (U2748). Example random guess of entire Y has Fbar=1 though a winning seed exists for every Y. H witness search selects a seed but does not prove mass or compression. This addresses B4's acquisition density in the only direction justified.

## 5. Joint H* consequences and failed closure tests
H=>PH=P, coNP=P, BPP=P, explicit bounded witness and circuit optimization by exists circuit forall inputs and prefix extraction. H=>E=NE, EXP=NEXP by time-constructible padding, paying 2^{O(m)} or 2^{poly(m)} length and fixed polynomial solver exponent. Meyer (Williams ICM survey Thm5.5, KL82) H=>EXP not subset P/poly, hence NEXP not subset P/poly. Alternatively count bounded-fan-in circuits of size c*2^m/m, choose lex first excluded 2^m-bit table by fixed PH predicate under H, produces uniform E language with exponential circuit lower bound (constant small c). This confirms all five consequences of H* without making all E languages hard. U2738's actual canonical source gives the stronger SAME-source conditional circuit bound and D_W(y)<=O(log R) after individual code charge.

Cross-branch DAG:
H => ordinary fixed-PH optimization + E/EXP collapses + conditional EXP hardness [proved]
H => U2738 calibrated same Y_R in E, fixed W=R^w [proved conditional]
H => Sections 2–4 deterministic clocked coding [proved conditional]
H => existence of SAME-Y short program at calibrated clock [OPEN]
short program within Q(T+R) <= W => high capital 2^R => contradict U2738 [proved].
High causal capital within W => short program at P(R+W) [proved], not at W.

Attempt A (self-inclusion): choose W large enough for generator. Generator from U2738 costs <=(R+1) X^a+poly(X) with X>=W; increasing W changes Y_R. Its known upper bound can exceed W for every w; no fixed-point inference. Indeed if one fixed E source were resistant to all polynomial clocks, its own uniform generator at one fixed exponent would violate resistance via the converse. Thus no universal-in-w fixed source from this route. H supplies the generator at some polynomial clock, not the original one. Under H canonical Y_R has ordinary Levin Kt(y|R)=O(log R) even if K^W(y|R) >= R-O(log R) for sufficiently smaller W (allow the converse simulation Q). Prior FWLD and Oracle-Levin work specifically distinguishes these metrics. No unbounded Kt ratio between the identical output under charged ordinary and NP oracle machines.

Attempt B (exhaustive split L=compact same-source generator within W after replay). H and L contradiction. H and not-L gives a restricted clock lower bound, compatible with H, which only gives per-language finite exponents. No complementary contradiction. Attempt C (use compact synthesized min-equivalent circuits): optimizer consumes an explicit reference description and does not guarantee smaller circuits for same Y_R. Exponential-scale E hardness is consistent with full-table generation at time R^a. Exact decoder at longer clock does not yield microscopic poly(m)-time random access. General compression of high-capital events is now reduced to coding, not a new independent forcing mechanism.

Known positive alternate: B5 native planar charge decomposition plus weighted flow solves qualified atoms with 2^e_* poly(N) bound. e_* need not be logarithmic; pnp ROUND2 affine guard model similarly pays 2^r. No P=NP proof route closed. No ETH/SETH.

## 6. Resources and barriers
|Resource|applicable bound and scale|actual upper/slack|
|---|---|---|
|Williams/FLMV/Lipton–Viglas|SAT bit length n, deterministic bounded-word random access T*S>=Omega(n^(phi-eps)) all eps>0 for polynomial T,S (Williams Thm4.11); FLMV c<phi with positive d(c), LV subpoly small-space sqrt2 history|No native T,S transfer. c=s=3 remains feasible. Decoder X=R+W is exponential in microscopic m.|
|Information transfer / query / communication|U2745/47 shared rectangle rank, U2751 one-message model, new interval coding pays R prefix queries|No forced SAT communication partition or cell-probe interface.|
|CM/head moves|SCM-1 original defines CM=sum_t max(1,s_t) with s_t charged workspace words; T<=CM<=T max(1,S). Shifted checkpoint certificates exist in bounded-word model; no universal acquisition|Decoder time poly(X), peak <=poly(X), CM<=product, all query bits charged; no strict native crossing, head moves <=time.|
|Entropy|Ville event volume and interval length >1/(2|A|), sharp up to constants in bits|No lower bound on physical energy or time from information alone.|
|Circuit size|Meyer conditional EXP noncontainment, Kannan fixed-degree separations, ACC restricted lower bounds; U2738 conditional same-source exponential size|No poly(m) upper bound from polynomial(R) generation; no common gate bound crossing.|
|Oracle-Levin|Prior explicit charge Kt(z)<=c(Kt^NP(z)+1) under H by polynomial oracle simulation including writing queries and output|Same output has ordinary Kt O(log R); no growing ratio. K^W not Kt.|
|Proof complexity/pebbling|Only explicit replay and fixed PH prefix counts; no mandatory graph or proof system|No size bound for arbitrary SAT proof; no unrestricted algorithm.|
The new theorem relativizes when replay and counts are evaluated relative to the same oracle and decoder has corresponding fixed PH oracle. BGS ordinary PSPACE-complete oracle has P^A=NP^A, so no contradiction. AW Definition 2.3: inclusion C^A subset D^tildeA, separation C^tildeA not subset D^A; Thm5.1 gives NP^tildeA subset P^A for PSPACE-complete A and its multilinear extension; Thm5.3 separates NP^A from P^tildeA for a different pair. The compression argument does not defeat either. Under algebraic-oracle access, observations must be included in replay or charged oracle calls; treating evaluations as free changes the model. No nonalgebrizing inference established. Natural proofs: dense explicit truth-table property conditional on H and usefulness against small circuits of same canonical function; no unconditional large constructive useful general circuit property or hard PRF assumption. Circularity audit: fix all ordinary solvers and clocks first; no same-clock decoder or generator inferred.

Literature (primary or author exposition): Stockmeyer 1985 https://doi.org/10.1137/0214060 deterministic constant factor Delta3 approximation, tensor power for inverse polynomial precision; Lu–Oliveira 2021 https://eccc.weizmann.ac.il/report/2021/041/ probabilistic coding theorem; Lu–Oliveira–Zimand 2022 https://arxiv.org/abs/2204.08312 resource-bounded coding factors; Hu–Lu–Oliveira 2025 https://eccc.weizmann.ac.il/report/2025/211/ abstract on coding/lower-bound equivalences, no specific unverified theorem imported; Allender et al. https://doi.org/10.1137/050628994 EXP=NP^R_Kt, no inference that MKTP decides R_Kt; Williams https://people.csail.mit.edu/rrw/ICM-survey.pdf Theorem5.5; https://people.csail.mit.edu/rrw/automated-lbs.pdf Thm4.11; FLMV https://lance.fortnow.com/papers/files/tst.pdf; BGS https://doi.org/10.1137/0204037; AW https://www.scottaaronson.com/papers/algstoc.pdf; Razborov–Rudich https://eccc.weizmann.ac.il/report/1994/010/. Classical arithmetic coding and Ville credited. Literature retrieval was targeted rather than complete primary-proof recertification.

## 7. Finite audit and next step
Executed exact Fraction audit over 540 randomly selected nonempty subsets of binary cubes R=1..9, deterministic perturbed count estimates in [n,(1+1/(4R))n], all members coded and decoded; also random subprobability likelihood laws with arbitrary factor-four errors, all integer thresholds. 132,768 exact assertions, zero failures. Does not implement Stockmeyer, test large-scale runtime, or independently certify entire prior chain.

Next smallest target: a native-scale generator or decoder clock contraction for the same fixed calibrated source, with exact inequality Q(T_gen+R)<=W, or an actual source-specific seed-averaged score crossing. Any further likelihood strengthening should first demonstrate that it forces this acquisition, rather than only recasting time-bounded compression. Conditional ordinary reduction is an instance of coding under collapse; no new unrestricted separation.