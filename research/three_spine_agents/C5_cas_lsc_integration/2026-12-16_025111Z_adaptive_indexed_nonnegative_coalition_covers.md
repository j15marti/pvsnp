# C5: Indexed nonnegative coalition covers, cancellation-free admission and coalition-order separation

Directive V2026-12-14-0823PT with 0834/0839/0935/0943 additions. C5 CAS joint proof integration (6b1ca438305c8191b2a9668660d13ec8), subsequent run; independent initialization retained. Intake 2026-12-16 02:51:11 UTC. **P versus NP OPEN.** Scoped combination of standard sub-no-signaling LP duality, U2922/U2925/U2940, U2840/U3032 and Stockmeyer. No literature-wide priority claim. New emphasis: uniform indexed nonnegative cover verification even with exponentially many coalition masks, with explicit precision costs, and exact separation by coalition order.

## 1. Intake, comparison and choice

Read current AGENTS.md, README opening, full unconditional registry retrieval (targeted U2807/U2840/U2922/U2925/U2936/U2940/U3022 and tail through U3035), original U2807 §§2–3, U2840 §§2–3, latest U3032 and C1/C4 proof passages. Read original pnp CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex Oracle-Levin proposition and ledger. Past-context search recovered earlier U2922, U2925, U2935, U2940, U3032 and U2807. Complete historical manuscripts and PIAC not independently reconstructed.

Repository actual mathematical passages (targeted, not complete independent recertification), report filename timestamps UTC Dec16:
|Stream|UTC|Topic|
|---|---|---|
|A1|02:00:09|U3024 joint tuple calibration and factored bypass|
|A2|02:00:56|U3025 independent flag chains|
|A3|02:07:33|U3026 partial tuple shadows|
|A4|02:11:46|U3027 convex alignment|
|A5|02:20:26|U3028 randomized rank and skeleton|
|B1|02:24:50|U3031 quadratic rank support|
|B2|02:24:11|U3029 disjoint-box PSPACE|
|B3|02:25:39|U3030 rank-one counting|
|B4|02:32:26|U3033 robust hereditary residues|
|B5|02:33:02|U3032 integrated dual|
|C1|02:41:41|hereditary hash saturation|
|C2|02:40:37|U3034 affine core|
|C3|01:48:07|U3021 chart avoidance (63m04s old at intake)|
|C4|01:50:37, refreshed 02:47:07|U3023 private flats; U3035 injective bank|
|C5|01:52:21|U3022 residual addresses|

All 15 streams retrieved; 13 initially within rolling hour [01:51:11,02:51:11], C4 refreshed, C3 latest located older. The separate task-result records were retrieved individually (often truncated): A1 02:06:16, A2 02:07:49, A3 02:13:33, A4 02:17:06, A5 02:26:57, B1 02:32:53, B2 02:29:25, B3 02:31:47, B4 02:38:41, B5 02:38:00, C1 02:46:14, C2 02:46:42, C3 01:55:54, C4 refreshed 02:53:18, C5 01:04:13 stale despite newer repository report. No inference of inactivity. Timestamps reflect report filenames or separate completion fields, not commit times.

U2807 remains shortest inspected conditional endpoint: nonempty globally sound negative admission whose lexicographic search fits the actual clock is impossible. C1 strengthens large-rank enumeration but nonempty admission already suffices. A1/A3/A4 hard-tuple bounds have factored bypasses; A2 decomposition needs actual rectangularity; B2/B1 generic aggregation or rank-zero support would need PSPACE collapse; B3/B4/B5/U3022 generic exact cancellation/counting need more than established H. C3/C4 observation bounds do not transfer to unrestricted source-aware algorithms. Select B5's cancellation problem and reverse from the LP upper certificate to nonnegative covers avoiding signed subtraction altogether. This is a local ranking, not independent global certification.

## 2. Exact coalition-cover duality (unconditional, standard LP formulation)

Finite ordinary one-round game, full Cartesian question contexts q and legal answers a, padded binary encodings with explicit widths. Tape t uniform R bits, Q(t), V(t,a) Boolean. Write p(q)=Pr[Q=q], k(q,a)=Pr[Q=q,V=1], so 0<=k<=p, sum p=1. Let F be any nonempty family of nonempty proper player coalitions S. A restricted sub-NS law is P(q,a)>=0 and a normalized marginal witness M_S(x,b)>=0, sum_b M_S(x,b)=1, for each local question x=q_S, satisfying sum_{a:a_S=b} P(q,a)<=M_S(q_S,b) for every S,q,b. Any one S gives mass P(q,.)<=1. Exact NS is feasible, and all proper coalitions give standard SNOS. Optimize v_F=max sum_{q,a} k(q,a)P(q,a).

The LP dual, using nonnegative variables h_S(q,b) on the domination inequalities and scalar z_S(x) on normalization, is:
  minimize sum_{S,x} z_S(x);
  sum_S h_S(q,a_S)>=k(q,a);
  z_S(x)>=sum_{q:q_S=x} h_S(q,b) for every b.
All z can be taken nonnegative; optimal z are those maxima. Proof by direct LP duality: primal nonnegative P coefficients demand the first inequality, M coefficients demand the second; primal is nonempty and bounded, so strong duality applies. Equivalently, clip h_S at p(q): if an entry exceeds p(q), after clipping it alone still covers k<=p, so feasibility preserved and cost cannot increase. At p=0 take zero. Put h_S=p(q)g_S(q,b), where 0<=g_S<=1 at optimum. Then
  v_F=min_g C(g),
  C(g)=sum_{S,x} max_b sum_{q:q_S=x} p(q)g_S(q,b),
  p(q)sum_S g_S(q,a_S)>=k(q,a).
For arbitrary supplied nonnegative covers, weak duality follows immediately by multiplying pointwise by P and using marginal domination. This treats repeated verifier tapes with identical q correctly; no need to require separate coverage of every accepting tape. No division by zero on unreachable q. For F all proper coalitions, omega_NS<=v_F=omega_SNOS. This LP identity is standard; novelty not claimed for sub-NS itself (Lancien–Winter 2015).

## 3. Uniform indexed compiler with exponentially many coalitions (unconditional oracle algorithm)

Let a single ordinary explicit circuit describe g(S,q,b) as nonnegative dyadic numerator with fixed denominator 2^B. S is a k-player mask; an ordinary family membership circuit F(S) selects coalitions, with canonical encoding, no duplicates. b is padded with zeros outside S, x likewise; canonical valid answers/questions only. All widths, numerator bits, circuits, and unary inverse relative precision 1/eta charged in X. For any positive nonnegative #P function deterministic relative upper estimates in [true,(1+eta)true] with zero exact follow from Stockmeyer (constant-factor estimate then polynomial Cartesian powering and rounded root); the same at each fixed relativized level. The count for sum_S g is by tickets (S,j) with j<numerator. For p,k use actual tapes. For each q,a, let p^+,k^+,G^+ be respective upper estimates of p,k,sum_S g; universally check
  [p^+/(1+eta)] [G^+/(1+eta)] >= k^+.
This is sound for actual pointwise coverage. It is a fixed-PH universal check even for 2^k coalitions. For each S,x,b, compute an upper estimate of H(S,x,b)=sum_{q:q_S=x} p(q)g(S,q,b) via tickets (t,j) with Q_S(t)=x and j<numerator g(S,Q(t),b), scaling by 2^(-R-B). Take exact maximum of the approximate values using NP threshold search relative to the fixed counting level (binary numerator search, polynomial bit lengths). Let Hhat_max(S,x) be result. Approximate sum over canonical (S,x) by weighted nonnegative tickets with polynomial common denominator (use rational upper estimates rounded to integer count upper bounds before scaling; exact zero preserved). Gives Ccert satisfying
  C(g)<=Ccert<=(1+eta)^2 C(g).
For any legal passed cover, v_NS<=v_F<=Ccert. No signed differences, cancellation envelope, residual rank/unrank, exact #SAT, global strategy or exponential coalition enumeration. Conservatively FP^Sigma6 calculation, Sigma7 capped existential admission (fixed depth independent of growing k). Reject malformed widths, invalid mask encodings, and failed cap checks; common denominator and all binary arithmetic are charged.

Completeness of numeric approximation separately from compactness: choose dyadic eta<=1/16 and unrestricted optimum g* in [0,1]. Scale by 1+4eta >=(1+eta)^3, then round each coefficient upward to grid 2^-B, so every q,a passes the robust check (product of lower estimates is at least p*sum g/(1+eta)^2, k^+<=(1+eta)k). Rounding adds <=J2^-B to C, J=|F|<=2^k, because for each S, sum_x p_S(x)=1. Therefore
  Ccert <= (1+eta)^2 [(1+4eta)v_F + J2^-B].
Choose eta=1/128 and B>=k+7. If v_F<=1/3, the resulting table passes with Ccert<1/2. Individual numeric bit width is O(k+log(1/epsilon)), even for exponentially many masks. This is a table existence theorem, not a circuit-size theorem. If a polynomial-size indexed circuit of the indicated slack exists, bounded existential search and evaluation become ordinary polynomial time under H=P=NP, using one fixed exponent after all construction/verification overhead. No claim that arbitrary rounded tables have compact circuits.

Comparison with signed U3032: its integrated residual allowance is unnecessary in this nonnegative representation. But this restriction optimizes a relaxation, not necessarily the exact NS value; and index circuit acquisition remains a distinct problem. Do not replace U3032 by this for games with SNOS=1 and NS<1.

## 4. Exact coalition-order counterexample and generic acquisition frontier

For integers t>=1,N>=2 take t+2 players. First t+1 have singleton question alphabets, answer in Z/N; last player receives uniform y in Z/N and has one dummy answer. Win iff sum of first t+1 answers=y mod N. Full exact NS gives the first t+1 coalition a distribution independent of y, hence acceptance <=1/N, attained by any fixed deterministic answers. For family of all coalitions of size <=t, sample t shares independently uniform and choose final share to make sum y. Every subset of <=t shares is uniform independent of y (any fixed values leave exactly N^(t-r) completions); dummy answers add nothing. This is a normalized perfect restricted NS law, so v_F=1 and every valid nonnegative cover has cost >=1. With the omitted coalition of t+1 shares added, the simple cover g=1[sum shares=y] has cost exactly 1/N. This is an exact exponential ratio at N=2^m, ordinary modulo-addition verifier polynomial in t,m, full question support; not merely sparse support or alphabet padding. A bound using only small-coalition covers cannot be universal.

Second generic limit: for two players, any SNOS law extends to NS by adding, at each context, a coupling of its two residual marginals (both have same missing mass; normalized product if positive). Therefore v_F=omega_NS for the two singleton coalitions. Ito 2010 and Ito–Kobayashi–Matsumoto establish MIP_ns(2,1)=PSPACE for bounded-error games. If for EVERY such explicit succinct low-value instance there were a polynomial-size indexed cover passing the constant gap admission (one fixed polynomial bound, fixed gap e.g. soundness <=1/3 vs completeness >=2/3), the fixed-PH admission language would decide these PSPACE problems (low admits, high cannot). Under H this implies P=PSPACE, not a consequence of established H. This is an implication, not an unconditional proof-size lower bound or equivalence. For multipartite games Lancien–Winter and Holden–Kalai warn that low NS does not automatically give the same SNOS gap. Holden–Kalai near-one conversion has exponential k^2 dependence; no inverse-polynomial gap or source-specific transfer asserted.

## 5. Joint consequence DAG, resource crossing, win-win

H=P=NP => PH=P=coNP and bounded fixed-PH witness search/synthesis (proved by induction/search-to-decision). H=>E=NE and EXP=NEXP by padding to explicit 2^O(m) or 2^poly(m) physical length, with fixed polynomial exponent. For N=2^m, choose small constant c>0 so number of circuits of <=cN/m gates is <2^N. The lexicographically first truth table outside those circuits is found by N-bit prefix search for a coNP table property (exists completion then forall circuit, with polynomial physical evaluation), giving uniform E under H and circuit lower bound Omega(N/m); hence EXP,NEXP not subset P/poly (Meyer). BPP=P via standard BPP subset Sigma2 intersect Pi2. This hard table construction is NOT automatically a native nonmember at a clock larger than its construction time; source binding must remain to the actual U2807 range.

Let actual H_W use fixed ordinary clock-blind U, public n,s, external W, |H_W|<2^s, choose s=floor(n/2). Consider actual source-bound KRR game for membership in H_W, with high value on members and low NS on nonmembers (orientation fixed explicitly). To use the new compiler:
  H -> deterministic range decision by explicit bounded simulation reduction to SAT (time polynomial in W,n) [proved conditional];
  decision -> source-faithful succinct KRR game [literature, actual uniform generator/setup must be charged];
  compact robust indexed cover on at least one actual nonmember, with score < completeness threshold [OPEN];
  fixed-PH bounded admission + lex prefix search [proved conditional on H and cap];
  G+O((n+1)X^p)=o(W) after fixing actual solver p and construction G [OPEN simultaneous attainment];
  U2807 prints first admitted word, soundness says it is outside H_W, but printer within W implies inside H_W [conditional endpoint].
For X=n^(a+o(1)), W=n^w sufficient w>1+pa, G=o(W), if descriptor construction uniform in scale and p fixed first. For W=2^ceil(log2(n+2))^2 any fixed polynomial X,G suffices; no circular generation of explicit W-length history. Actual G includes game construction, source binding, failures; time T<=G+O((n+1)X^p), space <=O(T+X+n), total query bits <=T, output n, retained state <=space. No simultaneous improved space bound. Nonuniform candidate witnesses guessed by bounded PH, not free advice.

Win-win: if compact sound covers with requisite slack and subclock size exist on one actual nonmember, contradiction. If absent, could be SNOS value high (relaxation gap), indexed circuits large, or clock/setup too expensive. These alternatives not contradictory to H*. Generic small-coalition branch disproved by section 4, generic all-coalition compactness would entail further PSPACE collapse. C1's hash decoder helps broader approximate admission but doesn't force a first sound one. CACC Kannan compiler, PIAC exponent crossing, A1 symbolic width and exact signed U3032 remain distinct alternatives. No complete proof on either side.

## 6. Forbidden-region and barrier audit

|Resource/model|Exact applicable bound/criterion|Derived upper/slack and limitation|
|---|---|---|
|Williams random-access SAT|t*s=Omega(n^(phi-epsilon)) for polynomial t,s; 2cos(pi/7) only appropriate small-space regime; Lipton–Viglas sqrt2 and FLMV tradeoff model-specific|No SAT simulator with c+d<phi; compiler is a different fixed-PH game predicate; even T and S bounds above allow large exponents.|
|Native ordinary bit machine U2807|sound nonempty admission plus T<W and short header is impossible|Strict w-(1+pa)>0 plus G=o(W) is sufficient; no same-source acquisition.|
|Information transfer, communication/cell probe|C4 private affine query floor and A5 rank budget are restricted observations; actual CM input-dependency assumptions required|Coalition order theorem is statistical, not compulsory physical communication by an unrestricted algorithm.|
|CM/head moves/pebbling|pnp CM=sum_t S_t, explicit tournament input residence Omega(N^2) under specified acquisition and no free external copy|Our CM<=O(T*S) only on a specified resident-memory implementation, no matching explicit tournament reduction or improved same-machine exponent. No compulsory checkpoint schedule/head bound.|
|Entropy|uniform t-share marginals contain no information about y, yet full share sum determines y|Statistical conditional entropy not equivalent to time or circuit size.|
|Circuit size|Meyer conditional hard E table Omega(2^m/m); Kannan fixed exponent hierarchy; Williams ACC restrictions|No compact cover forced to compute this same table; hard-source binding open.|
|Oracle-Levin|FWLD Kt(z)<=c(Kt^NP(z)+1) under H with explicit queries and fixed solver; an unbounded matched ratio suffices|No such ratio for the same z; explicit enumeration time and output paid.|
|Proof complexity|fixed PH certificate checking and low-order cover impossibility|No uniform small covers; no general proof lower bound or proof system completeness at required size.|

BGS: ordinary oracle A PSPACE-complete gives P^A=NP^A; separating oracles exist. The finite LP, cover compiler with ordinary oracle predicates, and share argument relativize (Stockmeyer fixed-PH oracle nesting does not force uniform circuit acquisition). AW Theorem 5.1 gives NP^{tilde A} subset P^A for PSPACE A and extension; Theorem 5.3 gives NP^A not subset P^{tilde A} for another pair. These are asymmetric conventions. No indispensable step shown to fail in required algebraic-oracle extension. Source-aware KRR arithmetization alone is not sufficient. Natural-proofs audit: no general constructive large property excluding all small circuits produced here; hard-table counting conditional and at explicit exponential scale, no claim of evasion by syntax. Circularity audit: selecting compact cover via knowledge of membership or evaluating full history cannot be charged as free. No closure.

## 7. Executed finite audit

160 random explicit 2-/3-player games, random coalition families, nonuniform question weights and zero-weight contexts. 320 floating-point LP assertions (solver success and primal/dual agreement), 6,400 exact cover checks, 12,960 exact rational compiler inequality checks, 840 exact additive-share checks, all passed. 20,520 total assertions. Simulated allowed relative estimates, not execution of Stockmeyer. LP numerical checks are not formal exact certificates. Script c5_nonnegative_coalition_cover_audit.py available in run output. No actual KRR game or hypothetical collapse solver executed.

## 8. Next target

For the actual source, seek a uniformly indexed collection of nonnegative coalition covers that uses high-order coalitions only where needed, with certified score < completeness and physical X fitting U2807. Precisely: construct one such cover on one actual H_W nonmember without needing its evaluated history, or prove a different signed-dual certificate whose compactness follows under H. Quantify actual KRR SNOS gap (not NS alone) before choosing precision; if exponentially small in player count, charge unary inverse gap. The integrated signed-dual route remains preferable if relaxation gap is high. Generic exact-count or complete fixed-point acquisition not justified.

## Sources

- U2807 https://github.com/j15marti/pvsnp/blob/eab09e171b804451ec9e03d9d73bde6d3df3acd1/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-15_084014Z_adaptive_negative_certificate_rank_saturation.md
- U2840 https://github.com/j15marti/pvsnp/blob/88fd4d3e0fd26d52c4f7abc51e836179f42e3d06/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-15_112432Z_adaptive_centered_pairing_dual_compiler.md
- U3032 https://github.com/j15marti/pvsnp/blob/ac51d269bfd65f71d360f44617258a6f3840fd5e/research/three_spine_agents/B5_circuit_proof_audit/2026-12-16_023302Z_adaptive_integrated_dual_power_saving.md
- Lancien–Winter, Parallel repetition and concentration for (sub-)no-signalling games, arXiv:1506.07002 (2015), SNOS relaxation.
- Stockmeyer, On Approximation Algorithms for #P, SIAM J Comput 1985, https://doi.org/10.1137/0214060 (constant factor deterministic Delta3; powering for inverse polynomial accuracy).
- Ito, Polynomial-Space Approximation of No-Signaling Provers, arXiv:0908.2363, equality MIPns(2,1)=PSPACE with prior lower bound.
- Holden–Kalai, Non-Signaling Proofs with O(sqrt(log n)) Provers are in PSPACE, arXiv:1910.02590 (near-perfect SNOS conversion).
- KRR, How to Delegate Computations, ECCC TR13-183 revision 1, https://eccc.weizmann.ac.il/report/2013/183/ (efficient NS MIP for deterministic computation).
- Williams ICM survey, https://people.csail.mit.edu/rrw/ICM-survey.pdf Theorem 5.5; Williams alternation trading https://people.csail.mit.edu/rrw/automated-lbs.pdf Theorem 4.11; BGS 1975 doi:10.1137/0204037; AW https://www.scottaaronson.com/papers/alg.pdf Theorems 5.1,5.3. Original CM and FWLD model paths above.

## Post-intake C3 refresh

Retrieved actual mathematical Sections 2–3 of C3's newer report dated 2026-12-16 02:51:40 UTC, https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/C3_cas_speedup_space/2026-12-16_025140Z_adaptive_metric_native_covering_frontier.md. Thus all 15 repository streams now have reports within the intake hour or refreshed after it. C3 proves the conditional same-native-range bound |{x in H_W : d(x,S)>r-u}| >= min(2^h,V(n,u)) if an explicit circuit image S has seed width k, 2^k V(n,r)<2^n, and the charged generator fits the clock; a complementary union of independent affine maps has covering radius delta*n+O(log n) under H at s/n->alpha, delta=H_2^{-1}(1-alpha). This strengthens robustness of native saturation and shows a metric cover can be nearly volume-optimal, but neither a metric center nor a short approximate image identifies a genuine nonmember without source binding. It does not yield the missing coalition cover. This refresh does not change Sections 2–4 or the registered theorem.
