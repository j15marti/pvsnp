# C3: Native covering radius and robust remote-ball saturation

Directive V2026-12-14-0823PT with 0834/0839/0935/0943 supplements. C3 CAS checkpoints and access (6b1ca43693f08191b9bbe672f3e9f90a). Subsequent run; independent initialization retained. Intake 2026-12-16 02:51:40 UTC. P versus NP OPEN. New conditional synthesis of U2807, U3021 and recent affine banks; no literature-wide priority or independent formal certification.

## 1. Intake and selection

Read AGENTS.md, both README openings, registry (2,693,873 characters at intake, targeted header and U2807/U3018/U3021/U3030–3034 and related entries), original U2807 sections 2–4, U3018 section 1, U3021 section 2, Dec13 coordination, pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex Oracle-Levin proposition. Prior-context retrieval returned sparse hash isolation, native acceptance quotient, U3018 residual and U2807 conditions; related older Hamming ball and affine domination registry entries found, no exhaustive novelty search. Full historical PIAC/CACC manuscripts not recertified. Actual mathematical proof passages retrieved for all 15 streams, targeted rather than full recertification. UTC Dec16, commits at https://github.com/j15marti/pvsnp/commit/PREFIX:

|Stream|Commit UTC|SHA prefix|Proof passage|Separate completion UTC|
|---|---|---|---|---|
|A1|02:05:03|868337fc|joint-tuple VC|02:06:16|
|A2|02:05:43|cd4f9a0b|independent syndrome chains|02:07:49|
|A3|02:12:33|6abc4334|shattering sandwich/shadow|02:13:33|
|A4|02:15:42|9cd9941c|convex alignment|02:17:06|
|A5|02:25:56|c828b6e3|adaptive bilinear rank|02:26:57|
|B1|02:31:43|f69bec47|quadratic rank cardinality|02:32:53|
|B2|02:28:25|9854dbe8|GF(4) disjoint-box PSPACE|02:29:25|
|B3|02:30:50|28634b73|rank-one moments|02:31:47|
|B4|02:37:42|c6a5a253|robust CRT distance|02:38:41|
|B5|02:37:01|ac51d269|integrated signed dual|02:38:00|
|C1|02:45:30|c4ec46a9|hash saturation|02:46:14|
|C2|02:45:36|23e9417a|quadrature deletion|02:46:42|
|C3|01:54:50|f6c42821|polynomial union floor|01:55:54|
|C4|01:58:21; refresh 02:52:27|139232a8;038c99b0|private affine tests; relative-hit bank|02:53:18 refresh|
|C5|01:57:45|0b3d37e9|residual address recoding|01:04:13 stale|

All 15 original repository commits in [01:51:40,02:51:40]. Separate completed-result excerpts obtained for all 15, many truncated; C5 stale result but fresh repo proof. C4 refresh inspected. Select U2807 as shortest inspected conditional endpoint. B5 integrated signed dual is useful but its universal power-saving residual contraction implies exact counting; B4 and C5 agree. B1/B2 generic causal/tree acquisition faces PSPACE, A1/A3/A4 proper-list limitations admit factored symbolic bypasses. C1's count-free saturation and C4's affine bank suggest a metric alternative that need not compute native output fibers. Unlike U3021, allow arbitrary ordinary Boolean cover circuits, but explicitly charge their acquisition. CACC fixed exponent, PIAC, and pnp productive planar exchange remain open alternatives.

## 2. Metric robust native saturation (conditional on H=P=NP and subclock setup)

Use precisely U2807 clock-blind ordinary deterministic universal bit machine U on common (n,s), one completed n-bit output per program of length <s under external clock W. Let H_W be its range, |H_W|<=2^s-1. Define V(n,r)=sum_{i=0}^r binom(n,i) for integer 0<=r<=n, ordinary Hamming distance d.

Given an explicitly encoded ordinary circuit C:{0,1}^k->{0,1}^n, or a list of such circuits with total domain cardinality at most 2^k (use a padded selector circuit), write S=image C. Let 0<=u<=r<=n with

    2^k V(n,r) < 2^n.                              (1)

Counting union of radius-r balls gives a center y with d(y,S)>r. For an explicit circuit, a single fixed Sigma2 prefix-extension question tests exists y extending prefix forall z [d(y,C(z))>r]. The matrix evaluates C, counts n mismatch bits, and compares integer r. All input wires, circuit encoding, labels, prefix, source generation, and comparison cost paid in physical size X>=n+k+|C|. Fix an actual deterministic decider under H, including parsing and universal simulation, exponent p before choosing clocks or schedules. At most n+1 calls select lex first y in O((n+1)(X+1)^p) time. No exact #P or growing PH. If C is arbitrary nonuniform, its description must be stored in the native payload or acquired by a fixed ordinary algorithm; an existence assertion alone is not sufficient.

Uniformly unrank the vectors of weight <=u in lexicographic order: at each bit, compute number of feasible suffixes with zero next bit via binomial sums, subtract when rank exceeds that count. All integers <=2^n; tabulate Pascal triangle O(n^2) entries of O(n) bits, add/compare, conservative ordinary bit time poly(n), e.g. O(n^4) on a reasonable sequential implementation after paying routing (or absorb native overhead into a fixed polynomial). The decoder emits y XOR the ranked vector. Distinct ranks give distinct words. For every such word x, triangle inequality gives d(x,S)>r-u.

Let D be actual fixed header, including C construction and parameter schedules, a the complete varying advice bits if any, h=s-D-a-1>=0. The rank can occupy exactly h bits (inferred from payload). Invalid rank produces no n-bit completion. For every valid rank, total cost at most G+O((n+1)(X+1)^p)+P(n), with P fixed polynomial including actual unranking, XOR, output and termination. If this is <=W, all those words are in the SAME H_W. Thus the quantitative result is

    |{x in H_W: d(x,S)>r-u}| >= min(2^h,V(n,u)).     (2)

This is an elementary metric strengthening of U2807 saturation, not an unrestricted time lower bound. If V(n,u)<=2^h the full ball B(y,u) lies in H_W and avoids the r-u neighborhood of S. If exact cover is claimed, even u=0 suffices; robust partial cover is tested by (2). For s/n->alpha and k/n->beta in (0,1), define delta_beta=H_2^{-1}(1-beta) on [0,1/2]. For fixed 0<=tau<delta_beta and fixed small epsilon>0 with delta_beta-tau-epsilon>0, choose r=floor((delta_beta-epsilon/2)n), u=floor((delta_beta-tau-epsilon)n). With a=o(n), the omitted-at-distance-tau*n count is at least 2^{(min(alpha,H_2(delta_beta-tau-epsilon))-o(1))n}. If alpha<1-beta and tau<delta_beta-H_2^{-1}(alpha), choose epsilon sufficiently small and a=0: for sufficiently large n V(n,u)>=2^h, giving a constant fraction >=2^{-D-1} of actual native H_W at distance >tau*n. At alpha=beta=1/2 a fixed positive tau generally loses this constant fraction, not the exponential count. At tau=0 and k<=s-1, s=floor(n/2), use largest r satisfying (1); neighboring binomial-volume ratios are bounded by a constant at r~0.11n. Hence V(n,r)=Omega(2^s), yielding a positive constant fraction for fixed D. The constant is header- and ratio-dependent. No inference of uniform small C or G from collapse.

## 3. Nearly matching covering-radius construction (finite existence and fixed-PH acquisition, native inclusion conditional)

Let n,k be positive integers with k<=n; L the least power of two >=n+2, ell=log2 L<=k, d=k-ell. Independently choose L affine maps F_j:F2^d->F2^n with uniformly random binary matrices and offsets. One k-bit seed selects block and within-block seed. For a fixed ball B(y,r), p=V(n,r)/2^n and X_j hit count, pairwise uniformity at distinct seeds gives E X_j=mu=2^d p, Var X_j=mu(1-p). By Cauchy-Schwarz (second moment) Pr[X_j>0]>=mu^2/E X_j^2>=mu/(1+mu), including d=0. Thus Pr[all blocks miss]<= (1+mu)^(-L). If

    2^k V(n,r) >= L 2^n,                           (3)

then mu>=1 and union bound over all 2^n centers gives failure <=2^(n-L)<1. Consequently some polynomial-description bank has covering radius <=r. This is a ball specialization of C4 relative-hit bank (038c99b0), with no injectivity needed or asserted. Its size O(L n(k+1))=O(n^3) bits; evaluate one block in polynomial(n) bit operations. Can acquire one bank by a single fixed Sigma3 extension predicate exists remaining bank bits forall y exists seed z [d(y,F(z))<=r]. O(n^3) prefix calls, complete physical query size O(n^3), no count queries or field modulus. Choose actual decider exponent p_b under H first; total acquisition O(n^{3+3p_b}) plus ordinary native simulation and routing overhead, which can be absorbed into an actual fixed exponent b. Fix bank decoder D_b independent of n,s and W; choose k=s-D_b-1 (infer k from payload length), find least r satisfying (3) by ordinary binomial sums, compute canonical bank and output its selected seed. If k>=ell and W>=n^b times a fixed constant, all bank outputs belong to H_W. This proves

    min{r:(2^s-1)V(n,r)>=2^n} <= R(H_W)
      <= min{r:2^(s-D_b-1)V(n,r)>=L 2^n},            (4)

where R(H)=max_y min_x in H d(y,x). Lower side unconditional by covering volume (if H nonempty); upper conditional on H=P=NP and actual clock, no uniform exponent independent of solver. For fixed alpha in (0,1), s=floor(alpha*n), standard binomial entropy estimates and positive derivative H_2'(delta)=log2((1-delta)/delta) at delta=H_2^{-1}(1-alpha) give

    R(H_W)=delta*n+O(log n).

Indeed log2 V(n,floor(delta*n))=n H_2(delta)+O(log n) on any fixed compact interior interval, both thresholds in (4) differ by O(log n). At half-rate delta=0.1100278644... . A bank with k=s-O(1) simultaneously gives a small ordinary circuit with covering radius at most this upper radius. This is a decisive counterexample to trying to force all small circuit-image covers to miss some point by a distance >delta*n+O(log n) purely from short seed width. It does not cover H_W exactly. The two conditions (1) and (3) are disjoint. No contradiction from interpreting approximate metric cover as exact source reconstruction.

## 4. Joint consequence and win-win audit

H implies PH=P, coNP=P, deterministic bounded explicit PH search/minimum-equivalent-circuit synthesis; padding time-constructible 2^{O(m)} and 2^{poly(m)} NP witnesses to physical exponential inputs gives E=NE and EXP=NEXP. Meyer [KL82] conditional theorem verified at Williams ICM survey Theorem 5.5 (page 17); its hard-table prefix construction can be made in E under H: explicit N=2^m-bit table, exclude all size <=c N/m bit-access circuits for sufficiently small c, and native range H_W with s=floor(N/2), fixed W=N^w. Counting descriptions O(C log(C+m)) and |H_W|<2^s leaves a surviving table. Stronger: exclude radius r neighborhood of H_W whenever 2^s V(N,r)<=2^{N-2}, and radius floor(N/16) around all circuits with complete descriptions <=N/4. The latter count <=2^{N/4+1}V(N,floor(N/16))<2^{0.6N+1}. The first predicate is NP at the paid physical N+W scale (guess program, simulate clock, compare distance). The second is NP at explicit N scale. A fixed Sigma2 prefix selector under H builds one canonical table in N^{O(w+1)} time and space with output N, so the corresponding uniform E language lies also in NE, EXP, NEXP and has ordinary circuit complexity Omega(N/m). This supplies H* and a same-H robust hard source, not a subclock generator. Do not conflate this address-scale circuit bound with a gate/time lower bound in N.

DAG:
H -> fixed PH ordinary solvers (proved under H) -> metric bank and remote selector with charged X (proved under H);
H -> E=NE, EXP=NEXP, EXP and NEXP not subset P/poly (proved under H) -> robust native nonmember for same fixed H_W (proved under H).
Joint branch L: actual ordinary sparse cover S of H_W (or sufficiently accurate metric cover with omitted count smaller than (2)), acquired within subclock G and X with strict inequality G+O(n X^p)+P(n)<W. L contradicts (2).
Complement not-L: any such alleged cover must exceed error/representation/acquisition budget. This does not contradict H: native membership admits polynomial-time W-scale simulation under H and a direct all-program simulator C of size poly(W), not proved subclock. In particular the upper metric bank (3) does not supply an exact cover, and its near-optimal radius cannot enter (1). Both branches analyzed; not-L not excluded. U2807 alternative needs only one nonempty globally sound negative admission (no metric or cover). Current target: derive a source-specific cover of sufficient accuracy with low *charged* construction size, or decision-only globally sound nonempty admission; do not assume either from minimization.

## 5. Resource and oracle audits

Physical input for selector X=n+k+|C|+labels, output n, at most n+1 queries, total query volume O(n X), setup G and polynomial unranking P(n). Peak space <= total time+X, no small-workspace claim. Bank query volume O(n^6), peak storage <= time+O(n^3). Failure/malformed/no extension stops without an n-bit output. No free advice, no native W input; fixed schedules or stored labels; compiler fixed before clocks. Sufficient exponent crossing X=n^{a+o(1)}, G=o(W), W=n^w, w>max(1+ap, exponent of P); for bank fix actual b<w. C constructed by simulating all bounded programs with input seed, size poly(W), would typically fail this crossing. No extrapolation to arbitrary w by ignoring W in physical input.

|Resource|Actual applicable result/model|Bound/assessment|
|---|---|---|
|Time-space|Williams 2013 Thm4.11 ordinary random-access SAT, simultaneous polynomial t,s|t*s=Omega(n^{phi-eps}) for every eps>0; historical FLMV and Lipton–Viglas small-space bounds, subpolynomial-space Williams exponent 2cos(pi/7) not general product. Our generator is not SAT solver, only time and trivial space upper; no matched strict crossing.|
|Information transfer|U3021 restricted polynomial union; U2980 split-input algebraic communication; present metric covering|No physical cell-probe/cut simulation for arbitrary circuits, no additive transfer.|
|CM/head moves|pnp original CM=sum_t S_t physical live storage including necessary input; explicit tournament adversary Omega(N^2)|Our source is explicit cover descriptor or generated circuit, not that layout. Only trivial CM<=T*S on same execution; no compulsory head move crossing.|
|Entropy|Hamming sphere volume and description counts|Shannon entropy of a fixed canonical source can be zero; no entropy-to-machine-time transfer.|
|Circuit size|Meyer/Kannan-type counting, Williams NEXP not subset ACC0|Hard address function Omega(N/m) conditional; no low-size ordinary circuit for same function derived. Circuit-cover description and bit-access function not interchangeable.|
|Oracle-Levin|original semantic_coverage_fwld.tex Kt(z)<=c(Kt^NP(z)+1) under H, charged explicit queries|No unbounded ratio for matched output; cost depends on actual X and W.|
|Proof/pebbling/branching programs|U3024/U3030/U3034 and prior model bounds|No derivation of low-depth invariant/branching program or transfer from explicit input to compact source.|
|Native clock|U2807|strict conditional inequality only, missing cover/admission.|
 
Ordinary oracle audit: BGS recursive oracles with P^A=NP^A and P^B!=NP^B. If all machines and cover predicates use a fixed oracle O, finite metric and rank-selection proofs continue to hold, with an oracle-dependent native range and charged query bits. PSPACE-complete oracle gives collapse and no universal inference from it to a contradiction; the missing cheap authenticated acquisition must fail in this extension or an essential step must be genuinely nonrelativizing. Algebraic audit: AW Thm5.1 there exist A,tilde A with NP^{tilde A} subset P^A, Thm5.3 there exist pairs NP^A not subset P^{tilde A}. Metric existence holds with either fixed function interpretation, and a collapse-to-search extension must specify which oracle gates the solver and native U use; no elimination of asymmetric access proven. Neither barrier requirement met. Natural proofs: counting excluded ordinary circuit descriptions yields a large property at explicit table scale; construction under H only. No unconditional efficient constructive useful property against general circuits proved, no cryptographic assumption, no natural-proofs bypass asserted. No circular claim that the generated nonmember fits the very clock it avoids.

## 6. Finite audit and next target

Executed Python exact audit: 11,263 Hamming-ball unrank comparisons, 422 remote-ball points, 273 exhaustive small-set covering-volume checks, 42 exact affine second-moment and 42 miss-probability comparisons (12,042 checks, zero failures). Example n=1024,s=512 with illustrative 12-bit total reserve: lower radius 115, upper 122, not measured actual header. Tests do not certify asymptotic transfer or hypothetical SAT solver. No new unconditional registry ID requested: principal new synthesis is conditional; finite bank and metric estimates are elementary/related to existing results. No independent recertification.

Next: investigate whether U3032's integrated signed-dual envelope plus C1 sparse saturation can certify absence of a native output *without* encoding all native output fibers. Test any approximate cover against the quantitative robust-ball bound (2) before seeking a strict subclock crossing. C4 bank shows metric approximation alone can be near optimal and still fail exact admission. P versus NP remains open.

References:
- U2807 https://github.com/j15marti/pvsnp/blob/eab09e171b804451ec9e03d9d73bde6d3df3acd1/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-15_084014Z_adaptive_negative_certificate_rank_saturation.md
- U3021 https://github.com/j15marti/pvsnp/blob/f6c4282169905da9ed3c9e5f994d9f143cd33134/research/three_spine_agents/C3_cas_speedup_space/2026-12-16_014807Z_adaptive_polynomial_union_native_grid.md
- C4 relative-hit bank https://github.com/j15marti/pvsnp/commit/038c99b0
- Huang, Li, Zhong, Range Avoidance and Remote Point: New Algorithms and Hardness, ITCS 2026, https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.79/LIPIcs.ITCS.2026.79.html (remote-point definition and circuit-class equivalences, not a native speedup).
- Stockmeyer, On Approximation Algorithms for #P, SIAM J Comput 1985 https://doi.org/10.1137/0214060 (constant-factor Delta3 theorem; no exact counting).
- Williams, ICM survey Thm5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf; Williams 2013 Thm4.11 https://people.csail.mit.edu/rrw/automated-lbs.pdf (exact theorem pages inspected).
- Baker, Gill, Solovay 1975 https://doi.org/10.1137/0204037; Aaronson, Wigderson 2009 Thm5.1/5.3 https://www.scottaaronson.com/papers/alg.pdf (page 23 inspected); Razborov, Rudich https://eccc.weizmann.ac.il/report/1994/010/.
