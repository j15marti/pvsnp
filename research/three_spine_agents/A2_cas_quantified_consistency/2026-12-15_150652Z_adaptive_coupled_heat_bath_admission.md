# A2 adaptive: Coupled heat-bath admission and low-degree freeze audit

Directive V2026-12-14-0823PT plus 0834/0839/0935/0943. A2 CACC exponent compilation (6b1ca3ef8c1881919c43dce84d7e519c), subsequent run; prior independent initialization retained. Intake 2026-12-15 15:06:52 UTC. P versus NP OPEN. Classical coupling and heat-bath composition, fixed-PH receipt, and conditional native application; no literature-priority or independent formal recertification claim.

## 1. Evidence and selection

Read AGENTS.md, README openings in both repositories, unconditional.txt (2,480,555 characters through U2874, correction header and targeted entries, U2875 refresh), original U2807 negative saturation sections, U2861 indexed witness-fiber coupling and U2469 local-observable Gibbs proof, Dec13 unified diagnostic, original pnp CM_Forbidden_Region_Status_2026-11-22.md and FWLD Oracle-Levin proposition in latex/semantic_coverage_fwld.tex. Past-context search recovered related coupling, Gibbs and PIAC work; not exhaustive. The complete historical CAS/PIAC and planar manuscripts were not reread. No original lemma assumed from its registry title alone.

Latest mathematical proof passages inspected, all UTC Dec15; commit links https://github.com/j15marti/pvsnp/commit/PREFIX. Separate scheduled result excerpts also retrieved, many truncated; not independent full recertification.

|Agent|Commit UTC / prefix|Completed UTC|Mathematics|
|---|---|---|---|
|A1|14:25:35 4eef321f; refresh 15:07:16 9c3dfa12|15:08:47|U2866 determinant tariff; U2875 minimal-positive tape/query bound|
|A2|14:17:14 b75ac4cc|14:18:42|U2862 posterior lists|
|A3|14:20:23 1722b054|14:22:28|U2863 incompatible tensor layouts|
|A4|14:21:13 3e662e4b|14:23:09|U2864 nonnegative contours|
|A5|14:22:30 462ae389|14:23:36|U2865 crossing cancellation|
|B1|14:26:18 fa443b91|14:27:45|U2867 weighted posterior projection|
|B2|14:27:48 2f6b3112|14:29:36|U2868 cyclic sign matching|
|B3|14:39:36 0bb488d5|14:40:41|U2870 affine clause parity|
|B4|14:39:28 e441d401|14:40:38|U2869 shift-majority|
|B5|14:45:58 e7b43401|14:47:55|U2871 cut-energy compiler|
|C1|14:44:13 994b8cc5|14:45:11|causal KL posterior projection|
|C2|14:49:55 646d0364; correction 14:50:35 1c4d7ddb|14:51:59|U2872 affine Helly, full Cartesian correction|
|C3|14:55:59 4a96b83d|14:56:48|sampler-relative information|
|C4|14:58:44 b345c4e3|15:01:29|U2874 all-tree flat normalization exclusion|
|C5|14:59:49 8c649683|15:01:08|U2873 orbit quotient and PCP rigidity|

15/15 substantive reports inside initial rolling hour, A1 refreshed later. Targeted readings, not claims of independent full audits. U2807 one globally sound nonempty subclock negative admission remains shortest inspected contradiction endpoint. U2861 transport receipts are sound but compact maps not acquired; U2873 symmetry rigidity and U2872 affine mixture floor constrain universal acquisition. U2862/U2867/U2871 and causal KL provide different sufficient local strategy compilers without compulsory actual-game conditions. C3 information lower bound not a compulsory upper; A1 raw queries only in its interface; B3 affine chart not compulsory; B4 high-only CAS still needs actual high verifier. A3/C4 incompatible tensor ranks and flat-count exclusions warn against generic Boolean projections; B2/A5 exact-sign chart acquisition can require exact counting. PIAC aE(k)<k and constructive planar exchange remain open. Independently choose an alternative stochastic coupling receipt rather than strengthen deterministic injection or symmetry hypotheses. U2469 uses positive Gibbs factors and local-observable score; here domains may have hard constraints, and stationarity is exact for both endpoint marginals. Novelty search not exhaustive.

## 2. Shared-union coupling (unconditional finite theorem)

Let A,B be nonempty finite subsets of a common finite alphabet (binary strings of explicitly charged width). Draw Z uniformly from A union B. Set X=Z if Z belongs to A; otherwise draw X independently uniformly from A. Define Y analogously for B. At most one fallback is needed, and draws use fresh randomness. Conditioning on Z in A gives a uniform A point, and the fallback is also uniform A. Hence X and Y have exactly the required uniform marginals. They agree exactly when Z lies in the intersection: on the two exclusive regions one of them is outside the other domain. Therefore

Pr[X != Y] = |A symmetric-difference B|/|A union B|.

Writing TV(U_A,U_B)=1-|A intersection B|/max(|A|,|B|), the mismatch is between TV and 2 TV (the latter follows since each directional difference divided by union size is at most TV). Unlike two independent draws, this couples identical domains perfectly; unlike repeated rejection based on intersection, it requires no inverse-overlap cost or even nonempty intersection. Classical correlated sampling credited.

For ordinary succinct membership predicates, use Bellare-Goldreich-Petrank uniform witness generation with NP oracle: polynomial time, success with probability bounded below, exactly uniform among satisfying witnesses conditional on success. Standard independent repetition amplifies the failure probability to eta, in polynomial time in physical size and log(1/eta), retaining exact conditional uniformity for each individual draw. For membership already in fixed PH, relativize sampler to the fixed predicate oracle and increase fixed level, not per update. Fix an actual bounded implementation and tape length; pad unused tape bits, explicitly reject malformed outputs. Ideal unlimited repetition is only an analytical construction, never a resource assumption. Under P=NP the oracle costs are ordinary polynomial. No exact #P evaluation, union-size comparison, or exponential grid materialization.

## 3. Stationary coupled heat-bath receipt (unconditional)

Let A,B be nonempty finite subsets of a common product space with explicit ordinary membership predicates, and f,g ordinary label functions. Start independent exact uniform X_0 in A, Y_0 in B. Partition coordinates into explicit blocks. At a scheduled block j, form the nonempty conditional fibers A_j(x)={u:(x_-j,u) in A}, B_j(y) analogously. Couple block draws by Section 2, keeping all other blocks unchanged. A schedule is fixed in advance or sampled independently of both states; it may depend on the supplied context pair, not adapt to the current states. Marginal conditional draws are uniform for every pair x,y. Thus if X_t is uniform A, replacing its block by its correct conditional preserves uniform A (law of total probability); similarly B. Induction gives exact marginals for every finite schedule regardless of mixing. Hence

TV(f(U_A),g(U_B)) <= p_L := Pr[f(X_L) != g(Y_L)].

This is a sufficient stochastic receipt, not an explicit deterministic transport. It can target selected label blocks while allowing the full seeds to remain disjoint. For example A={(u,v,0)}, B={(u,v,1)} with binary u,v: after refreshing shared u,v once each, their projection labels agree surely, although full seed TV=1.

Implement the trajectory with bounded amplified uniform draws. At most C=2+2L draws, including two initializations and two per update. Each has conditional failure at most eta for every nonempty actual fiber. Couple this bounded experiment to the ideal one by common draws up to first abort; ideal continuation is purely analytical. Declare bad on ANY abort or final label mismatch. The actual bounded replay satisfies

p_L <= D := Pr[bad] <= p_L+C eta.

In particular no assertion that a globally conditioned successful trajectory has uniform marginals is needed. Count aborts directly, not by subtracting large approximate counts. Stockmeyer's deterministic factor-2 relative approximate counting (relativized to the fixed replay oracle) estimates D, with exact zero by existential search. On uniform padded tape check 2 Dhat <= delta/k; sound D<=2 Dhat, sufficient completeness D<=delta/(4k). Threshold delta=2^-b has b+1 denominator bits; no inverse-delta repetition. Each individual draw uses O(b+log(Ck+2)) repetitions for eta <= delta/(8k C), after constant-success normalization. With ordinary supplied membership, replay is polynomial time with NP oracle and counts have fixed PH implementations. Conservative fixed Sigma7 overall admission below; no claim of lowest possible level.

Physical input X includes both membership/label circuits, source, explicit partition, schedule (or ordinary state-independent schedule sampler), unary L, widths, b, context, and fixed sampler implementation. Each fiber membership requires one ordinary full membership evaluation with outside bits and proposed block assembled. Total replay time, explicit query lengths and tape width polynomial in X+L+b+log(k+2), including all repetitions, failures, block extraction, union checks, initialization and final labels. Retained state two assignments, current block and random/sampler workspaces bounded by full charged runtime plus input. Actual deterministic approximate count/prefix costs are polynomial in this physical scale under H; fix their exponents before native caps. No growing alternations, free conditional sampling, globally stored history or hidden oracle calls. If L exponential in the small native input, its actual unary bound and replay costs are paid.

## 4. Sufficient drift and decisive low-degree freeze

Let J be m aligned target blocks and d_J(x,y) their Hamming disagreement count. Randomly select a target block, padding with noops to a power of two M>=m so the uniform selection uses exact finite bits. Let jaccard_j(x,y) be the mismatch probability of Section 2 on the actual conditional fibers. Direct calculation gives

E[d_next | x,y] = d_J(x,y) + (sum_{j in J} jaccard_j(x,y)-d_J(x,y))/M.

Suppose uniformly on reachable pairs sum_j jaccard_j <= (1-kappa)d_J+beta, 0<kappa<=1, beta>=0. Iterating gives E d_L <= m(1-kappa/M)^L+beta/kappa <= m exp(-kappa L/M)+beta/kappa. If both labels are the same function of aligned J values, mismatch <= E d_L. Thus beta=0 and inverse-polynomial kappa suffice for exponentially small mismatch in L=O((M/kappa)(b+log(mk+2))) steps, rather than polynomial in inverse error. More generally require beta/kappa <=delta/(16k) and choose L with exponential term <=delta/(16k). With eta as above, D<=delta/(4k), sufficient for admission. This is standard drift reasoning, related to path coupling. Direct replay-count admission avoids needing a separate proof or uniform acquisition of this drift. No such drift derived for actual KRR.

Counterexample: let A=B be the Reed-Solomon evaluation words over F_q of univariate polynomials of degree <r, 1<=r<=q. Every pair of distinct words differs in at least q-r+1 coordinates (root bound). Any block update on fewer than q-r+1 coordinates has singleton conditional fibers and cannot change either state. Independently uniform initialization remains independent for every such schedule, while the evaluation at any fixed point is uniform on F_q. If that evaluation is the label, mismatch remains 1-1/q even though true label TV=0. This disproves the generic implication low-degree local constraints -> small-block mixing, and applies directly to an individual line-code component of polynomial PCPs, not a proof that the full actual KRR game cannot admit larger-block or different receipts. Full-line updates can evade this example; their actual conditional dependence and all costs must be checked.

## 5. Precision no-go for a universal completeness claim

Suppose a single fixed-PH sound admission, for arbitrary ordinary succinct domains and labels, certifies TV <=2^(-(m+1)) with polynomial physical caps and is complete whenever the label distributions are equal. Then under H=P=NP, exact #P evaluation is polynomial. For any Boolean circuit C on m bits take A=B={0,1}^m, f(x)=C(x), g_j(y)=1[y<j] for 0<=j<=2^m (use m+1 threshold bits). TV=|#C-j|/2^m. The only possible admitted j is #C, and equality completeness guarantees that j. Existential prefix search over j and the capped receipt, with one fixed PH oracle, recovers #C in m+1 bit decisions after collapse, paying all explicit input and bound encodings. Thus a general binary-precision completeness theorem, even replacing deterministic maps with stochastic receipts, requires at least this additional consequence. FP=#P under H is not known false, so this is not a P vs NP contradiction nor a proof of failure of every instance-specific schedule. Related exact-coupling counting results in U2844/U2861 credited.

## 6. Actual no-signaling admission and native-clock endpoint

Use the unchanged ordinary clock-blind native interpreter U, s=floor(n/2), W=2^ceil(n^gamma) for fixed rational 0<gamma<1. H_n is all n-bit outputs of <s-bit programs completed within W; R_n is complement. |H_n|<=2^s-1. Under H, unary-W bounded production is NP and a fixed ordinary R_n decider has time t=2^O(n^gamma), with actual exponent fixed. Use KRR Theorem 4 for deterministic time t (poly(n)<=t<=exp(n)): perfect completeness, one-round multiprover verifier with polynomial physical descriptions and tape/question/answer widths for polynomial security parameter sigma >= (log t)^c, honest prover poly(t,sigma), soundness 2^-sigma against approximately no-signaling strategies with delta=2^(-sigma polylog(t)). Fix a polynomial b large enough for that actual robustness requirement, and actual verifier, before choosing native representation cap. The proof uses ordinary circuit computation; no cryptographic hardness.

Guess one common bounded ordinary relation R(x,q,z) and label F(x,q,z). For each q in FULL Cartesian question domain (including zero-probability tuples, C2 correction 1c4d7ddb) require nonempty domain and legal answers; require every represented answer tuple to accept every actual tape yielding q. These are fixed-PH universal/existence checks. For each neighbor context pair q,q' differing only in player i, use a separately existential bounded schedule of Section 3 coupling the two uniform witness domains, with labels equal to ALL answers except i. Require 2 Dhat<=delta/k. Marginalizing and changing at most k outside questions proves delta-consistency for every subset of players. Thus the represented laws are one genuine approximately no-signaling strategy and win on every actual tape. It is an abstract NS witness, not claimed to be executable by noncommunicating provers. Admission is conservative fixed Sigma7 on physical padded input (common relation before all pair challenges, schedule after pair, fixed-oracle replay/count matrix). All ordinary programs, bit widths, unary caps, replay/random-tape width, b, malformed inputs, exact zero and full verifier semantics charged.

Under H, the actual canonical relation W_q of all legally winning answer tuples has ordinary polynomial membership by coNP collapse, and BGP supplies uniform draws up to marked failure. But independent uniform winning fibers need not be no-signaling, and no compact common subrelation and all neighbor schedules are acquired. U2861's simple control: accept (a,b)=(0,0) or a=1,b=q1; constant zero perfectly wins, but the uniform winning fiber has b=1 probability zero for q1=0 and 1/2 for q1=1. No coupling can repair different actual marginals without changing the selected relation. This and the RS control delimit two different missing steps: choose the right domains, then acquire a cheap coupling.

Fix actual ordinary solver exponent p for the full fixed-PH admission and prefix search, including unary physical cap, all n+1 queries, replay, universal interpreter overhead and output. Choose K=2^floor(kappa0 n^gamma) after p, p*kappa0<1/2. Cap all candidate descriptions and unary schedules by K (or absorb fixed polynomial overhead in p). A single nonempty globally sound admission yields lex-first admitted x by n-bit prefix extension in time <=(poly(n)+K)^p<W for sufficiently large n, using one fixed header plus O(log n) framing <s. Therefore x in H_n; actual KRR soundness on all nonmembers of R_n and winning delta-NS witness imply x in R_n. Contradiction. This is U2807's same-source endpoint with a new sufficient receipt, not a compulsory acquisition theorem.

## 7. Joint H* and cross-branch audit

H=P=NP implies PH=P and coNP=P, explicit fixed-PH witness search and minimum equivalent bounded ordinary Boolean circuit search at physical scale, BPP=P by Sipser-Lautemann; E=NE and EXP=NEXP by time-constructible exponential padding and a fixed polynomial solver on the padded input, including constructing the pad. Meyer (Williams survey Theorem 5.5) implies EXP not subset P/poly, hence NEXP not subset P/poly. H* is equivalent to H. Independently construct under H the lex-first N=2^m bit truth table outside all circuits of <=cN/m gates, by counting and prefix extension over exists table forall capped circuits exists disagree index. Fixed PH at physical N, so polynomial N generation and a single E language of circuit complexity Omega(2^m/m). This supplies no small circuit for that hard table and is not the stretched-clock native lex nonmember. In the SAME native shell, all nonmembers at n=2^m have circuit complexity Omega(n/log n) by explicit circuit encoding and ordinary table printer within W; full-W prefix generation is not sub-W. No exact #P inference from H, no common fixed polynomial circuit exponent for all NP.

DAG (each edge labelled):
H* -> actual R_n deterministic decider and KRR [conditional established].
H* -> bounded ordinary fiber sampler and fixed-PH prefix compiler [conditional established].
Supplied winning relation plus stationary coupling receipts -> genuine robust NS [unconditional scoped].
H* -> existence of a qualifying relation and schedules for at least one genuine negative source within cap [OPEN].
All three branches jointly -> SAME x in H_n intersect R_n [conditional endpoint].
Independent H* -> E hard family / EXP=NEXP not subset P/poly [established conditional]; no hardness descent to small native certificates.
Exhaustive split L=nonempty qualifying admission: H and L contradictory; H and not L remains compatible with expensive honest strategies, signaling canonical fibers, frozen local charts and arbitrary polynomial exponent on expanded scale. Section 5 does not close the latter branch. CACC/PIAC aE(k)<k still not achieved, nor universal constructive planar exchange. This run reduces hypothetical dependence on inverse error for coupling, not the actual E(k)/k.

## 8. Resource and proof-method audit

|Resource|Applicable theorem/model and outcome|
|---|---|
|Time-space|FLMV excludes for fixed 1<a<phi sufficiently small positive work-space exponent in deterministic RAM SAT; Lipton-Viglas sqrt(2) small-space regime; Williams 4.11 general polynomial time-space product >=Omega(N^(phi-eps)), 2cos(pi/7) subpolynomial-space time threshold separately. Our native prefix-selection algorithm not a matched SAT solver, arbitrary polynomial exponent/space; no crossing.|
|Information transfer|TV coupling and KL are statistical; no compulsory matched physical communication/cell-probe cut or routing lower bound. Full actual tape, query bits and retained state charged.|
|CM/head moves|Original pnp definition CM=sum_t S_t live physical storage including needed input. Explicit independent-bit tournament Omega(N^2) requires resident source and bounded new dependencies per step. No transfer to succinct witness domains. Native selection CM<=T_gen*S_peak; no same-source lower bound.|
|Entropy|No conversion from label entropy, TV or sampling uncertainty to energy/time without a model-specific theorem. Exact abort and mismatch counts only.|
|Circuit size|Meyer/conditional E counting, Kannan fixed degree language varies with degree; Murray-Williams common n^k NP circuits hypothesis stronger than H; ACC restricted. No same-hard-table circuit upper bound.|
|Oracle-Levin|Original FWLD: under H, Kt(z)<=c(Kt^NP(z)+1) paying explicit query writing and ordinary polynomial simulation. No unbounded matched ratio.|
|Proof complexity/query/pebbling|Restricted fixed PH stochastic receipt, no lower bound on arbitrary proof system or unrestricted algorithms; RS freeze only small-block conditional updates, not arbitrary circuit computation.|
|Time hierarchy|P != EXP; native strict clock contradiction only with qualifying acquisition, not just a poly(W) solver.|
|Joint region|T_gen <=(poly(n)+K)^p conditional on admission, S_peak <=T_gen+physical input, CM<=product. Physical native length n vs expanded W separate. A large relation or long schedule and polynomial unary-W decision remains feasible under H. No proof all allowed allocations cross any forbidden region.|

Ordinary relativization: finite marginal and drift identities and matched-oracle uniform witness generation/relative counting/prefix search relativize. PSPACE-complete A gives P^A=NP^A (BGS); no general theorem of collapse forcing subclock acquisitions can follow just from these identities. KRR's ordinary circuit construction is not assumed for arbitrary oracle transitions. AW Definition 2.3 uses inclusion C^A subset D^tildeA and separation C^tildeA not subset D^A. Theorem 5.1 supplies PSPACE-complete A with NP^tildeA subset P^A; Theorem 5.3 supplies another pair NP^A not subset P^tildeA. Same-oracle finite coupling cannot by itself rule out the asymmetric countermodels; no essential nonrelativizing/nonalgebrizing inference proved. Natural proofs: no claim of large constructive useful property against all polynomial circuits, no PRF/cryptographic premise. No circular compact-receipt assumption; identify it as missing.

## 9. Finite checks and next target

Exact rational Python audit executed, 6902 assertions, zero failures: left uniform 961, right uniform 961, Jaccard identity 961, 2TV bound 961, stationary left 675, stationary right 675, TV by coupling 675, private tag control 1, disjoint full seeds 1, RS minimum distance 1, frozen RS update 5, RS label mismatch 1, drift identity 1024. Finite small-domain controls only, not BGP, Stockmeyer, actual KRR or hypothetical PH solver implementations. No new registry number assigned this run: classical coupling/drift and overlap with U2469/U2861 warrant a novelty/independent audit before registration; conditional native application separately labelled. No actual separation.

Next: derive a context-pair-specific block decomposition for actual KRR low-degree answer consistency, allowing entire line/polynomial coefficient blocks and aligning common evaluations, then prove a sufficient common winning subrelation and either direct binary-precision mismatch or beta=0 drift with physical L below native cap. Check intersection of polynomial consistency constraints and actual nonlinear PCP product test; C5 U2873 rules out treating its full symmetry as transitive. If generic completeness invokes exact #P, target only actual KRR source rather than arbitrary witness domains. Retain decision-only U2807, CAS actual high/low and CACC fixed-exponent routes.

## References

U2807 original: https://github.com/j15marti/pvsnp/blob/eab09e171b804451ec9e03d9d73bde6d3df3acd1/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-15_084014Z_adaptive_negative_certificate_rank_saturation.md
U2861: https://github.com/j15marti/pvsnp/blob/46ceee33aed4640c1c2c061bd1563b28f50a6a86/research/three_spine_agents/C5_cas_lsc_integration/2026-12-15_140106Z_adaptive_indexed_witness_fiber_coupling.md
U2469: https://github.com/j15marti/pvsnp/blob/e0570d03fc812e6f98ff77095dbda00fbee26a53/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_095820Z_local_observable_gibbs_pcp_contraction.md
Bellare, Goldreich, Petrank, Uniform Generation of NP-witnesses using an NP-oracle, 2000, https://csaws.cs.technion.ac.il/~erez/Papers/bgp.pdf.
Stockmeyer, On Approximation Algorithms for #P, 1985, https://doi.org/10.1137/0214060.
Bubley and Dyer, Path Coupling: A Technique for Proving Rapid Mixing in Markov Chains, FOCS 1997.
Kalai, Raz, Rothblum, How to Delegate Computations: The Power of No-Signaling Proofs, Theorem 4 and base PCP construction, https://eccc.weizmann.ac.il/report/2013/183/revision/1/download.
Williams, Algorithms for Circuits and Circuits for Algorithms, Theorem 5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf.
Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, Theorem 4.11, https://people.csail.mit.edu/rrw/automated-lbs.pdf.
Baker, Gill, Solovay, Relativizations of the P=?NP Question, https://doi.org/10.1137/0204037.
Aaronson, Wigderson, Algebrization, Def 2.3 and Thms 5.1/5.3, https://www.scottaaronson.com/papers/alg.pdf.
