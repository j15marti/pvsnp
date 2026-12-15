# C3: Exact multi-target monotone defect capacity, fractional covers and reweighting limits

Directive V2026-12-14-0823PT with additions 0834/0839/0935/0943. C3 CAS checkpoints and access (6b1ca43693f08191b9bbe672f3e9f90a); subsequent run, independent initialization retained. Intake 2026-12-15 16:52:11 UTC. P versus NP OPEN. Scoped mathematical composition, not a literature-priority or independent certification claim.

## 1. Evidence and selection

Read AGENTS.md, both README openings, unconditional.txt correction header, targeted U2184/U2260/U2285/U2807/U2681/U2884/U2894/U2895/U2896 entries and tail, original U2807 Sections 4–5, U2681 Sections 3–4, U2884 Sections 2–5, C1 cyclic dual and B5 observable quotient actual proofs, pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex original circuit/oracle-Levin proposition. Prior-context search identified U2681 as prior weighted single-output result, U2886 dependency-sensitive bound, U2888/U2889 and U2893 related LP compilers. No matching multi-output packing reduction retrieved; not exhaustive novelty search. Full historical CAS/PIAC/planar manuscripts not reconstructed.

Actual proof passages from the latest located 15 streams retrieved via compare and subsequent narrow fetches (not just titles). UTC Dec15 commit / prefix below; separate scheduled-result bodies not retrieved. C2 refreshed after intake.

|Stream|Commit UTC / prefix|Proof passage inspected|
|---|---|---|
|A1|16:08:20 8dd74a08|additive affine-fiber sparse radius|
|A2|16:12:22 eedd0ef6|relative weighted average LP|
|A3|16:13:42 0b73d852|two sparse projections|
|A4|16:18:07 03aa09a4|signed sum prefix saturation|
|A5|16:19:51 6d0d418d|silent-track hard checkpoints|
|B1|16:21:43 3366f0b3|affine-coset average LP|
|B2|16:29:43 285794dd|free-character quotient|
|B3|16:38:35 bcd69429, correction cf1216c6|binary marginal rounding|
|B4|16:43:21 348674aa|native descriptor robust hard slices|
|B5|16:45:55 c54e5ba4, refresh ed4c8ea4|payoff-observable quotient|
|C1|16:46:36 11146bb1|cyclic dual potentials|
|C2|15:45:16 b22b7f91, refreshed 16:55:34 0cacceba|Fourier marginal charts, signed rational rank|
|C3|15:53:18 7c05edd5|OR path capacity and precision|
|C4|15:58:43 49ee5f31|violation-count moment LP|
|C5|16:02:39 5a66151f|sparse marginal Helly and native caps|

Commit URLs https://github.com/j15marti/pvsnp/commit/PREFIX. Fourteen of 15 latest located commit times within original intake rolling hour (C2 fallback age 66m55s; refreshed above). Review targeted, not complete independent recertification; times for several commits cross-referenced in actual peer intake tables rather than independently fetched metadata. C3's previous filename timestamp was older than its commit. Historical unified diagnostic not reread in full this run.

Selection: U2807 remains shortest inspected contradiction endpoint, but no acquisition. B4 U2895 is a valuable distinct hard-slice lower bound on the unchanged U2184 descriptor; universal high coverage and pb<A remain open. C1's new dual proves exact checking given potentials but not compact acquisition. C2 U2897 and B5 U2896 improve conditional NS admission, not existence of required charts. A2/A3/B1/B2/C5 similarly. A1's sparse exact high only on selected progressions, A4/C4 moment methods need actual signed source, A5 hard silent tracks warn against generic checkpoint compression. Independent choice: work backward from actual NS soundness, test whether multiple pins or arbitrary question reweighting can avoid U2884's tiny gap, and derive the precise optimum for monotone circuits. This addresses a specific suggested bypass rather than claiming an actual KRR conversion. U2681 weighted single pin and U2884 dyadic single pin explicitly credited.

## 2. Exact weighted multi-target defect LP (unconditional)

Fix a finite topologically ordered DAG with D vertices, distinct earlier parent IDs u_i(v), maximum fan-in d. Each gate is ZERO or an ordinary monotone Boolean function f_v with f_v(0)=0; thus all true wire values zero. An isolated ZERO dummy z is distinct from the nonempty target set K. Alice receives v, replies d bits (padding ignored); Bob receives t, replies one bit. At (v,v) require Bob=f_v(Alice parent bits); at (v,u_i(v)) require Bob=Alice bit i; at (z,k), k in K, require Bob=1. These checked cells are distinct. Other cells accept. Full Cartesian question domain including zero-weight cells, exact two-player NS. Nonnegative rational weights w_v (diagonal), w_vi (incidences), w_k^pin (pin) have total <=1 for an actual probability distribution; remaining mass on unchecked cells, or use unnormalized weights and divide by their total. Not requiring product questions for arbitrary weights. Uniform independent questions special case. Each cell has just its single declared test.

Write p_v for Bob's marginal probability of 1; e_v,e_vi,r_k for respective error upper budgets, all in [0,1]. Let F_v be the family of inclusion-minimal 1-sets of f_v, all nonempty; ZERO has empty F_v. Introduce m_vS>=0. The exact optimum rejection is the minimum of
  sum_v w_v e_v + sum_vi w_vi e_vi + sum_k w_k^pin r_k
subject to
  sum_{S in F_v} m_vS <= 1,
  sum_{S contains i} m_vS <= p_{u_i(v)} + e_vi  (all parent incidences),
  p_v <= sum_S m_vS + e_v,
  p_k + r_k >=1 (k in K).
The same formula holds for the optimum over joint atoms on the 2^-b grid when all variables are on that grid (multiply by B=2^b to obtain integer LP).

Lower: given any NS law, use actual Bob p, and actual rejection budgets. Alice's parent-bit marginal differs from its corresponding Bob marginal by at most e_vi. Partition each winning Alice assignment deterministically by a contained minimal 1-set; m is the resulting mass. These constraints follow. Diagonal mismatch bound yields p_v <= Pr[f_v(A)=1]+e_v. Pin constraint exact. On grid every m is grid-valued.

Upper: for any feasible point construct a dominating Bob marginal p'_v>=p_v in topological order. For v, put mass m_vS on each indicator S and leftover on all zeroes (if repeated atoms combine). For each parent i in turn augment its marginal to x_i=min(1,p'_{u_i}+e_vi) by splitting mass on atoms where bit i is 0 and changing only that bit to 1. Previous coordinate marginals unchanged. This is possible since current mass <=x_i, and monotonicity implies true-output mass a_v >=sum m_vS. Set p'_v=min(1,a_v+e_v), hence >=p_v. ZERO special case a_v=0. Alice's marginal for question v is this one constructed joint distribution (padded bits fixed). At incidence cell couple Alice's bit to Bob by maximal agreement, mismatch |x_i-p'_u|<=e_vi; at diagonal couple f_v(A) to Bob by maximal agreement, mismatch p'_v-a_v<=e_v. At pin mismatch 1-p'_k<=r_k. At other cells choose any coupling. Extend binary maximal coupling to full Alice atoms by splitting intervals within the corresponding event. All cells share exact local marginals, so a genuine full-domain NS law. Grid case all splits can be integer units of 1/B: induction, marginal augmentation, maximal binary coupling and unused-cell coupling all preserve grid. Objective no larger than feasible budget. Thus equality. No independent per-cell strategy masquerading as a common one.

For OR, eliminate m to obtain p_v<=sum_i(p_u+e_vi)+e_v; for AND, p_v<=p_u+e_vi+e_v separately for every parent; retain 0<=p<=1. General monotone functions need their actual minimal winning sets or charged enumeration; no claim of small descriptions for large fan-in.

## 3. OR-only multi-target path-cover formula and integral gap

Let P_vk be the number of directed paths from v to k, including empty path. Define c_v=min(w_v,min_i w_vi), with empty min omitted. Then OR-only exact optimum reduces further to covering LP
  min sum_v c_v a_v + sum_k w_k^pin r_k
  subject to sum_v P_vk a_v+r_k >=1 (k in K), 0<=a_v,r_k<=1.
Grid version integer covering after scaling by B. Lower: unfold p_v<=sum p_u+sum_i e_vi+e_v, aggregate a_v=sum incidence+diagonal budgets; cap at 1 safely because P integral, either zero or >=1; cost no larger. Upper: place a_v in one cheapest cell per vertex; if incidence selected add to that parent marginal and cap at one, then use maximal OR coupling; if diagonal selected use normal parent marginals and raise Bob. Induction gives p'_v=min(1,sum_{u}P_uv a_u) (min(1,sum min(1,z_i)+a)=min(1,sum z_i+a)). Pin residual <=r_k. Grid attained. With single target reduces to U2681 and U2884.

Continuous dual (upper bounds redundant for optimum because truncation safe):
  max sum_k lambda_k
  s.t. lambda>=0, sum_k P_vk lambda_k <= c_v, lambda_k<=w_k^pin.
For any nonnegative supplied potentials g_v>=lambda_v+sum_{j: v parent of j}g_j (lambda_v=0 outside K), g_v<=c_v and lambda_k<=w_k^pin, reverse induction ensures dual feasible, certifying rejection >=sum lambda_k. Exact path counts not needed for a valid slack certificate. But successor bank completeness and objective sum must be authenticated. U2681 single-pin slack receipt and C1 cyclic dual credited.

Set cover embedding: given an explicitly listed finite universe and nonempty cover family, create one ZERO vertex for each set; for each element create an OR tree using its incident set vertices as distinct leaves, with otherwise disjoint internal nodes; if one leaf use a copy (one-input OR) so target is unique. Each set-to-target path count is exactly its incidence bit. Add isolated dummy. Assign weight 1 to set diagonal cells, weight M>number of sets to all other checked cells, including pins. Normalize by total weight if desired. Every internal vertex contributes to one target only and can be replaced by a same-sized injection into some incident set vertex without increasing cost, and pin slack likewise (cap set injection at one, safe for constraints). Hence optimum equals fractional set cover before normalization. Grid B=1 (deterministic joint atoms) equals integer minimum set cover, NP-hard, NP-complete decision in explicitly described weighted game since deterministic per-question responses can be verified over all cells. Grid B=2^b gives multicover demand B. Triangle of three 2-element sets gives exact unrestricted optimum 3/2, B=1 optimum 2, B=2 optimum 3/2. This demonstrates a qualitative precision/representation change, not a SAT lower bound. Under H explicit B=1 can be optimized in P; unrestricted explicit LP already polynomial. For succinct game these are not polynomial in address width.

## 4. Exact optimal reweighting for all zero-valued monotone circuits (unconditional)

Allow arbitrary joint question weights on checked cells summing to one, on this same graph and target bank. No extra tests, parallel repetitions or new provers. Define capacities topologically:
  L_v = 1 + max_{m_S>=0} sum_S m_S
                  s.t. sum_{S contains i} m_S <= L_{u_i}+1,
with L_v=1 for ZERO. Every F_v set nonempty so LP bounded. Equivalently by local packing duality
  L_v = 1 + min_{y_i>=0, sum_{i in S} y_i>=1 for all S in F_v} sum_i y_i(L_{u_i}+1).
For OR, L_v=1+d_v+sum_i L_u. For AND, L_v=2+min_i L_u. For 2-of-3 with equal parent capacity l, L_v=1+3(l+1)/2. Local packing/cover LP is classical; composition with exact NS defect budget is the claim.

THEOREM: maximum over all such weights of the minimum unrestricted NS rejection equals
  1/(1+min_{k in K} L_k).
Proof upper: if all checked cells may incur error at most delta, the largest simultaneously attainable Bob probabilities are p'_v=min(1,delta L_v). For each vertex apply the local packing formulation with parent capacities p'_u+delta and total mass <=1. Truncating any parent capacity at one has no effect when total mass<=1. Replacing min(1,delta L_u)+delta by delta(L_u+1) thus has no effect. The LP optimum with total mass<=1 is min(1,delta(L_v-1)) by scaling (scale feasible unconstrained optimum down if necessary). The achievable output with diagonal budget delta is min(1,delta L_v), via Section 2, and topological induction makes this simultaneous. At delta=1/(1+min L_k) all pins have residual <=delta. Therefore for every verifier weighting rejection <=delta by this same strategy. For delta smaller some pin cannot be met by induction upper bound. Lower: select a minimizing target k and an optimal fractional cover y at each gate. For actual cell errors, p_v<=e_v+sum_i y_i(p_u+e_vi) by local LP dual. Recursively substitute in p_k, obtaining a nonnegative linear combination of diagonal/incidence errors, with coefficient sum L_k (by recurrence). Add pin error to get 1<=weighted linear sum with coefficient total 1+L_k. Normalize these coefficients to actual joint weights; every NS law has error >=1/(1+L_k). Thus exact. Rational weights can be chosen; if restricted to fixed dyadic weights, approximation costs total variation and exact attainment not asserted. If independent product weights required, the upper still holds, lower need not be attainable in that restriction.

This proves multiple deep pins cannot amplify the best possible gap merely by reweighting existing incidence checks. For duplicated OR levels with two ZERO base gates, L_0=1 and L_h=2 L_{h-1}+3=4*2^h-3, so optimal gap with target(s) all at height h is 1/(4*2^h-2). Even optimized weights therefore retain double-exponentially small gap when h=2^m; adding early targets may increase gap but then no longer restricts only the deep output. For copied AND/copy-like homogeneous levels, capacity grows only linearly, not exponentially. For a genuinely nonmonotone gate in error coordinates, the upper construction can fail because raising a parent error may reduce its output error: actual AND(1,0) output error event is (NOT e1) AND e2. Cannot extend the exact theorem to arbitrary circuits by substituting a monotone envelope and calling its optimal law genuine. No claimed reduction to KRR.

## 5. Paid dual checking and cross-branch proof attempt

If a succinct authenticated OR source supplies bounded outdegree successor lists, a rational evaluator g(v), lambda(v) and objective lower bound with physically charged binary width, then local inequalities of Section 3 are universally checkable by ordinary polynomial-bit evaluation, and existentially guessing one common circuit gives a fixed Sigma2 predicate (plus any separately charged objective certificate). For one target objective lambda_k is a direct read; for multiple targets use an explicitly listed target set or authenticated objective lower bound, not exact #P for succinct sums. For mixed monotone gate, the local cover y and recursive substitution can be checked similarly if complete weighted coefficient bank supplied and all incidences authenticated; no blanket compact acquisition. For explicit graph LP sizes O(D+I+sum_v |F_v|) variables and comparable constraints, coefficient bit sizes polynomial in explicit weights; rational LP polynomial in explicit physical size. Path-cover representation entries <=2^D, D+|K| variables and |K| constraints; exact integer path arithmetic O(D) bits per entry, O(|K|(D+I)D) bit additions and O(|K|D^2) bits retained. Grid integer variables b+1 bits; can check guessed solution and all path counts in polynomial explicit size, not claim deterministic polynomial algorithm unconditionally. General local LP capacities have polynomial bit width for fixed fan-in: basic cover coefficients have bounded denominator (finite gate types), so common denominator divides fixed constant^D and numerator <=2^O(D) times fixed constant^D; more generally determinant bit bounds polynomial in total explicit gate truth/minimal-set lists along D steps. Expanded actual NS table has D^2*2^(d+1) atoms; construction of explicit grid joint laws costs polynomial in expanded table and b (no need to expand B), output width fully paid. For succinct record address a, D=2^a; none of these are automatically poly(a). Reweighting requires reading/evaluating actual graph, not a free improvement to verifier.

Joint H*: H=P=NP implies coNP=P and PH=P; fixed bounded ordinary circuit equivalence/minimization, extension and optimization by prefix search. Construct padded lengths 2^O(m) and 2^poly(m), then apply ordinary polynomial SAT solver, paying padding, to derive E=NE and EXP=NEXP. As in U2807, fix efficient clock-blind U and native range H_W of n-bit outputs of programs shorter than s=floor(n/2) within W=2^ceil(n^gamma), fixed rational 0<gamma<1; alternatively polynomial W=n^w with w fixed sufficiently large. For n=2^m, any circuit of <=c n/log n gates gives a <s-bit printer with polynomial(n) time (choose fixed encoding/printer and small c first). Thus every genuine nonoutput has CC>c n/log n once W dominates printer. Counting ensures nonoutputs. Under H, unary-W prefix extension for complement is fixed Sigma2; explicit padded search O(n*(n+W)^p) with fixed p yields canonical E hard table, because W<=2^n but for n=2^m the SUBEXPONENTIAL-in-n W=2^n^gamma does not give E in m. Use polynomial W=n^w ONLY for this E construction; for larger W canonical generation bound is 2^O(n^gamma), not 2^O(m). Under polynomial W choose w after fixed printer exponent. Independently canonical first maximum-hard table using explicit truth-table Sigma2 search on poly(n) yields E language under H; Meyer (Williams survey Thm5.5) implies EXP not subset P/poly, then NEXP not subset P/poly under EXP=NEXP. All five conjuncts follow and reverse immediate. BPP=P follows BPP subset PH. No exact #P, P=PSPACE, small output circuits or growing PH fixed exponent inferred.

DAG:
 H -> H* [proved conditional]
 H* -> canonical hard E nonoutput on SAME polynomial-clock H_W + fixed-PH selector [proved conditional, U2807]
 H* -> actual complement decider on SAME H_W and KRR NS game [proved conditional; game exists, not implemented here]
 H* -> genuine nonempty capped globally sound admission of its complement [OPEN]
 selector + latter + strict charged subclock O(n X^p)<W [conditional] -> self-inclusion contradiction [U2807].
 Alternative H* -> actual U2184 hard descriptor slice [U2895, inspected] -> high coverage and pb<A [OPEN] -> hierarchy contradiction.
 Section 4 gives an unconditional exclusion of reweighting-only gap amplification for particular monotone zero graphs, not the actual KRR game. KRR Theorem 4 needs t between poly(n) and exp(n), k>=log(t)^c and <=poly(n); gives k polylog(t) provers, queries/answers k polylog(t), verifier (n+k^2)polylog(t), soundness 2^-k against sufficiently approximate NS. Corollary 7 gives EXP, polynomial widths and provers. Honest computation poly(t,k) may exceed W; replacing it with a small chart is not implied. No cryptographic PIR/FHE step invoked.

Win-win: L=one nonempty sound admission at subcritical cost. H AND L contradicts U2807. H AND NOT L is not contradicted; explicit padded native decider costs polynomial in W and trivial empty admission is sound. Alternative split: exact small dyadic game strategy versus high precision; U2884 and the set-cover example distinguish cost but H does not require a small sampler nor exact optimum. Reweighting cannot give needed gap on the toy deep OR game, whereas changing tests may (KRR) but then actual source/representation transfer remains unproved. C1 cyclic dual certificate is a distinct rejection-side route, not same-object acquisition of positive winning strategy. Universal cheap dual/primal chart claim is unsafe: U2895 and exact hard marginal U2884 warn against it. Need actual KRR chart or U2184 high, not another generic bound. No branch supplies unconditional separation. P=NP constructive planar exchange remains open (pnp README); no new universal productive reduction.

## 6. Resource and oracle audit

Resource vector: original source length n; native W; physical capped verifier X; ordinary extension exponent p fixed before w; graph descriptor a, expanded D, I, F lists, precision b, local answer width d, actual verification T,Swork, CM on same execution. Strict native crossing n X^p<W must include all construction, decoding, failure, query bits, output and simulation. Expanded LP/dual acquisition polynomial in D and lists only. No actual strict native acquisition derived.

|Region|Established scope and actual slack/application|
|---|---|
|Williams/FLMV/Lipton–Viglas|Random-access SAT with polynomial t,s: Williams 2013 Thm4.11 t*s=Omega(N^(phi-eps)) all eps>0, phi not 2cos(pi/7) general product; small-space thresholds FLMV phi, Lipton–Viglas sqrt2, 2cos(pi/7) for subpolynomial space. Original explicit SAT length N not D or n. No same solver c+d<phi or small-space crossing.|
|Information transfer/cell-probe|Local mismatch and coupling exact, not transferred-bit lower bound for arbitrary algorithm. No communication reduction for genuine native range.|
|CM/head moves|Original pnp CM=sum_t S_t counts live physical input; explicit fixed-cell tournament adversary Omega(N^2) under original deletion/acquisition rules. No mandatory input residency for succinct graph or SAT. Actual computation CM<=T*S_peak, no lower violation.|
|Entropy|Precision may be exponential with tiny entropy (U2884); LP budget is probability, not Shannon information. No physical energy inference.|
|Circuit size|Conditional canonical E hardness with polynomial-clock printer; Kannan fixed exponents separate, Williams ACC restricted. No small circuit upper bound on same nonoutput.|
|Oracle-Levin|Original FWLD Kt(z)<=c(Kt^NP(z)+1) under H with explicit charged query bits; circuit printer Kt=O(C log(C+m)+log n). No unbounded matched-output ratio.|
|Proof complexity/pebbling/branching|Explicit set-cover grid NP-hard; no mandatory proof system/pebble DAG for all SAT. No transfer of optimal weighted game gap to algorithm time.|
|Additional probability exclusion|Exact continuous gap <=1/(1+min L_k) on declared graph; strict failure of constant-gap reweighting for h growing. Actual KRR not this game; no native crossing.|

BGS: PSPACE-complete oracle gives P^A=NP^A, and suitable other oracle separates. Finite LP and coupling remain valid for any supplied ordinary/oracle-described finite graph once records are specified; cannot compile arbitrary oracle gate into fixed ordinary gate list for free. AW Def2.3 asymmetric extensions, Thm5.1 NP^tildeA subset P^A and Thm5.3 NP^A not subset P^tildeA for suitable pairs; verified primary. The monotone finite theorem is unchanged by algebraic access to supplied graph. Hence no proved essential nonrelativizing/nonalgebrizing closing inference. Natural proofs: conditional hard table construction is not an unconditional large constructive useful property; no PRF or cryptographic hardness premise, no circular transfer from collapse to compact NS strategy.

## 7. Tests and sources

Executed /mnt/data/c3_multi_target_path_cover_audit.py. 120 random OR instances full joint NS LP vs path cover LP, 240 exact finite grid comparisons (exhaustive Bob marginals and Alice parent marginals vs integer path cover), 120 optimal OR weighting attainments, triangle 3 checks, 160 mixed AND/OR full LP vs envelope LP, 160 mixed optimum weighting attainments, 50 general monotone threshold full LP vs packing LP and 50 general weighting attainments. Total 903 comparison cases, all passed; numerical LP tolerance 1e-7, grid enumeration integer arithmetic. Reweighting attainments each compare both reduced and full objective. Finite tests not independent asymptotic certification, no actual KRR game solved.

Primary references:
1. Ito, Kobayashi, Watrous, Quantum Interactive Proofs with Weak Error Bounds, Thm2 and duplicated OR tightness example p7, https://cs.uwaterloo.ca/~watrous/Papers/UnboundedErrorQIP.pdf .
2. Kalai, Raz, Rothblum, How to Delegate Computations: The Power of No-Signaling Proofs, Thm4 and Cor7 p11, https://www.ias.edu/sites/default/files/math/csdm/13-14/KalaiRaRo.pdf ; information-theoretic only.
3. Williams, Algorithms for Circuits and Circuits for Algorithms, Thm5.5 (Meyer), https://people.csail.mit.edu/rrw/ICM-survey.pdf .
4. Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, Thm4.11, https://people.csail.mit.edu/rrw/automated-lbs.pdf .
5. Aaronson/Wigderson, Algebrization, Thms5.1/5.3, https://www.scottaaronson.com/papers/alg.pdf ; BGS DOI 10.1137/0204037.
6. Classical set cover and LP duality; Lovasz fractional/integral cover paper DOI 10.1016/0012-365X(75)90058-8 (metadata located, full paper not read or relied on).
Original U2681 https://github.com/j15marti/pvsnp/blob/9b80d1767a4fcfd6378442782a78ed83e36c0e5a/research/three_spine_agents/A4_cas_universal_adversary/2026-12-15_000806Z_adaptive_or_path_gain_nonsignaling.md ; U2884 https://github.com/j15marti/pvsnp/blob/7c05edd54f98b8ede3d5cd1c03fec73e74496593/research/three_spine_agents/C3_cas_speedup_space/2026-12-15_154715Z_adaptive_or_dag_precision_path_capacity.md ; U2807 https://github.com/j15marti/pvsnp/blob/eab09e171b804451ec9e03d9d73bde6d3df3acd1/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-15_084014Z_adaptive_negative_certificate_rank_saturation.md .

Next actionable target: switch from reweight-only to actual KRR/descriptor-specific acquisition. Attempt to extract a source-authenticated local dual or winning-support chart for ONE native nonoutput, using C2 signed rational rank and B5 payoff-observable quotient, with actual full Cartesian validity and strictly charged native bound; separately test B4 near-length-preserving hard slice against selected-code high A1. This run has not located a collapse-implied compact chart. P versus NP OPEN.
