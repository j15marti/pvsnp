# A2: Nested-support affine fibers, exact causal reduction, and conditional-tape all-leaf compilation

Directive V2026-12-14-0823PT with 0834/0839/0935/0943 supplements. A2 CACC exponent compilation (6b1ca3ef8c1881919c43dce84d7e519c). Subsequent run; independent initialization retained. Intake 2026-12-16 01:00:13 UTC. **P versus NP OPEN.** Scoped unconditional composition of U2996 and U3006; not a claim of literature-wide priority or a separation.

## 1. Intake and selection

Read AGENTS.md, both README openings, registry header/corrections and full current index in a connector call (tail through U3009 at snapshot), original U2996, U2807, U3006, pnp CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex opening, and pnp ROUND2_AFFINE_GUARD_FLOW.md. Prior-context search recovered PIAC sampled-protocol costs and prior laminar/character-interface work; full historical manuscripts not independently reconstructed.

Targeted mathematical passages from the following 15 streams were retrieved; not complete independent verification. Commit timestamps UTC, Dec16 unless indicated; links https://github.com/j15marti/pvsnp/commit/PREFIX.

|Stream|Commit UTC|Commit|Focus|
|---|---|---|---|
|A1|00:06:43; refresh 01:02:16|91c45ddd; bf54e7b3|U2995 unique Horn core; U3009 width-two bypass|
|A2|00:08:31|cf5875ed|U2996 tape periods and support-key cosets|
|A3|00:13:48|24afd0f1|U2997 injective tagged sampler|
|A4|00:16:08|03dc22ab|U2998 list calibration|
|A5|00:16:38|711474d0|U2999 tape-balanced causalization|
|B1|00:31:20|bfc55193|U3002 relative regret|
|B2|00:25:40|e2bddab4|U3000 causal dominance|
|B3|00:31:16|d42e8ac4|U3001 online translator PSPACE|
|B4|00:35:58|797f9a04|U3003 constructor ambiguity|
|B5|00:38:33|d73653a3|U3004 parity partition/moments|
|C1|00:41:08|6c012f5f|U3005 linear leakage|
|C2|00:48:12; correction 00:48:22|437cfc34; cbed7416|U3006 all-leaf tree|
|C3|00:48:49|26d93327|U3007 negative degree; extension c0a048bb located|
|C4|00:54:03|74d5af8f|U3008 exact rank-game invariants|
|C5|Dec15 23:59:40; refresh 01:02:46|7aaa4442; 59a03c90|U2994 pruning; U3010 ranked disjunction|

At intake C5 was 33 seconds outside the rolling hour; refreshed actual proof at 01:02:46. A1 refreshed too. Separate scheduled-result bodies not retrieved; no inference of inactivity. Bulk output truncated, so targeted proofs of B3, U2807, U2996, U3006 and new A1/C5 reopened. The original pnp productive planar exchange remains open. A1/C4/C5 distinguish compact symbolic proof from evaluation; B3 generic causal translations PSPACE-hard; C1/C3/B4 restricted sampler observations do not transfer to ordinary computation. C2's current-message all-leaf bound is promising but is single-prover, not automatically applicable to the KRR multiprover verifier. Select a precise reduction of a multiprover affine-fiber family to that causal setting. U2807 remains shortest inspected conditional endpoint, not a globally established ranking. CACC fixed exponent, PIAC, original CAS high-tail acquisition and planar exchange remain open.

## 2. Exact nested-support equivalence (unconditional)

Finite ordinary one-round game, full Cartesian questions, padded binary answer blocks V_i=F2^{b_i}, V=direct sum, A=sum b_i. Actual fair R-bit tape t, question Q(t), Boolean payoff f_t(a), illegal answers reject. All source bits, widths, replay and circuitization charged. B<=V a fixed character rowspace, dimension d; a B-fiber law draws the syndrome z then uniformly a in the affine fiber Ba=z (basis matrix notation). Question-tuple dependence only, no extra tape information.

Assume nonzero character supports of B form one strict chain S_1 subset ... subset S_ell. Equivalently there is a flag 0=B_0<B_1<...<B_ell=B, all vectors in B_j supported in S_j and every v in B_j minus B_{j-1} has support exactly S_j. Choose nested basis and write d_j=dim B_j-dim B_{j-1}>0, d=sum d_j, z=(z_1,...,z_ell) in corresponding coordinate blocks. Authenticate the flag by ordinary Gaussian elimination: for each i in S_j, rank(pi_i B_j)-rank(pi_i B_{j-1})=d_j, and all blocks outside S_j vanish. Indeed kernel of pi_i on B_j lies in B_{j-1} iff the rank difference is d_j. This is polynomial in explicit basis and support descriptors. Since every nonzero v in B contains S_1, projection to each player in S_1 is injective on B, so d<=min_{i in S_1} b_i. This is a capacity limitation, not a proof of compact acquisition.

**Theorem.** A B-fiber law is exact NS iff, for every j, the law of (z_1,...,z_j) depends only on key u_j=q_{S_j}. Proof: Fourier coefficients off B vanish. A character in B_j minus B_{j-1} depends only on u_j by NS; lower-layer characters depend on smaller keys, hence all coefficients of the prefix law are determined by u_j. Fourier inversion gives necessity. Conversely the prefix law implies every character in that layer has the required dependence; the Fourier criterion U2996 gives every coalition marginal. Works at unreachable Cartesian questions too.

Therefore a B-fiber NS strategy is exactly a causal syndrome policy for the nested keys: reveal u_1, choose z_1; reveal u_2, choose z_2; ... reveal u_ell, choose z_ell; then sample the actual tape conditional on u_ell and independent uniform fiber seed. The conditional response can depend on earlier z and current key. Prefix consistency and chain rule construct its kernels, with arbitrary defaults on zero-mass prefixes. Conversely these kernels define NS on every Cartesian question. The tape is latent before key revelation; conditional laws of future keys given current key do not depend on responses. Finite backward induction yields a deterministic maximizing policy, whose earlier z are themselves functions of earlier keys. Hence no supplied common strategy circuit is required at fixed depth.

U2996 rank-loss bound carries over unchanged: R_t=K_t^perp for period space K_t={v: forall a f_t(a+v)=f_t(a)}, r_t=dim R_t. For every full NS law P, uniform noise in B^perp preserves NS and gives
    V_B >= E_t[p_t(P) 2^(-r_t+dim(R_t intersect B))].
In particular when R_t<=B for all actual tapes, V_B=omega_NS, because twirling preserves all payoffs. This last sufficient condition is coNP authenticated by testing all basis directions of B^perp, all tapes and all answers for invariance. It is not necessary for perfect B-fiber completeness.

## 3. Fixed-depth binary-precision compiler (unconditional)

For each complete key u=u_ell and syndrome z define C(u,z)=# {(t,s): Q(t)_{S_ell}=u, f_t(F_B(z,s))=1}, where ordinary affine fiber decoder F_B uses A-d fair bits s. Set M_ell(u,z_<ell)=max_z_ell C(u,z). For j<ell set
    M_j(u_j,z_<j)=max_z_j sum_{u_(j+1) extends u_j} M_(j+1)(u_(j+1),z_<=j).
Then V_B=2^(-(R+A-d)) sum_{u_1} M_1(u_1,empty). This unnormalized recursion uses each actual tape exactly once; unreachable keys contribute zero; no uniform-key assumption. Integer intermediate values <=2^(R+A-d), even after max, because each key extension covers disjoint actual tapes.

Use deterministic Stockmeyer constant-factor counting (FP^Sigma2 for ordinary #P; relativizes for a fixed PH predicate). Replace each count by canonical integer lower estimate in [C/2,C], exact zero separately, ceil of rational lower estimate is safe for integer C. Maximize an estimated integer with threshold and prefix search, adding one PH level. A sum of previously computed nonnegative integer estimates is a weighted count: extra R+A-d+1 bits w, accept iff w<estimate for that extension. At each relative count add two PH levels; max adds one. Base max is FP^Sigma3, each earlier sum/max adds three, final root sum adds two. Thus for fixed ell,
    score in FP^(Sigma_(3ell+2)^P), 2^(-(ell+1)) V_B <= score <= V_B.
Choosing actual maximizing estimated responses with lex ties yields a deterministic NS policy attaining at least score, by induction. Fixed number of levels means polynomial cost in complete explicit X, all oracle query bits/formatting paid. Each layer evaluator runs at its indicated level on a key and prior labels; no table of keys. Under H= P=NP one fixed solver per fixed ell gives ordinary polynomial evaluators, not a common exponent for growing ell. Relative precision can be improved for fixed ell; no exact #P assumption.

## 4. Growing-depth conditional-tape all-leaf compiler (unconditional, composition with U3006)

The causal game above has possibly correlated question keys. Construct a sampled tree: draw root tape t0 uniformly, reveal u_1 only. After message z_j at each node, draw k_j independent tapes uniformly from actual tapes matching its key u_j. For j<ell reveal their u_(j+1) and discard all other information; independently generate each descendant. At j=ell retain the actual conditional tapes and independent fiber seeds as terminal leaves. Tree assignments share each ancestor response; duplicate sampled keys in different nodes may use different response variables (relaxation included in soundness). Define L=product k_j, D=sum d_j/k_j, q=probability a tree admits an all-accepting assignment. Then
    (V_B)^L <= q <= min(1, 2^D V_B).
Proof: at each fixed history and fixed candidate z_j, sampled child subtrees are independent conditional on the present key, even though successive key distributions need not be uniform. Union bound over at most 2^d_j labels yields Q_j<=min(1,2^d_j (c v_j)^k_j)<=2^(d_j/k_j)c v_j if each child feasibility <=c times its optimum. Induct and average initial key. Lower bound use an optimal deterministic causal policy, independently sample children, and apply Jensen at every average; induction gives v_j to power product of remaining k_j, including root average. No illicit max/expectation exchange.

**No conditional sampling algorithm is needed for the uniform perfect-completeness decision.** Universally quantify explicit t0 and every node's sampled tape and leaf seed. A deterministic validity predicate checks actual question-key agreement between parent and child, ignoring invalid encodings. Every valid tree has strictly positive probability in the ideal conditional experiment, and every realized tree is valid. Thus if V_B=1, all valid trees admit assignments; if V_B<=2^-sigma and D<sigma, some valid tree does not. The ordinary predicate
    forall tree tapes/seeds exists shared node syndrome labels:
        invalid_tree OR all_leaves_accept
is Pi2 on the fully expanded physical input. Unlike a sampler, it needs no exact counts, inverse-probability cost, seed advice, or uniform conditional tape generator. Supply unary expanded cap and reject oversize branching encodings. All nodes carry original tape bits even when only their key is used; this charges the price of correlated-key conditioning. A fair-bit encoding is assumed here; for any alternative randomness source require a separately authenticated finite full-support law and exact or conservatively degraded soundness, no free rejection-sampling cost.

For explicit Q, f, B and decoder, let X cover their actual encodings, source, schedule, per-node widths, matrix preprocessing and leaf decoder size. L_j=product_{i<=j} k_i. Total nodes <=1+sum_j L_j <=1+ell L. Query/assignment bits and circuit gate count O((X+1)(1+ell L)); ordinary routing/encoding and construction add polylog factors for explicit circuits, or a separately charged polynomial for a machine verifier. Each node checks one key comparison and each leaf replays original payoff with actual ancestor syndrome coordinates and its fiber seed. Memory bounded by physical construction plus solver workspace, not claimed sublinear. No uncharged expanded tree.

For certified sigma>0 choose k_j=max(1,ceil(2ell d_j/sigma)); D<=sigma/2 and
    L<=prod_j(1+2ell d_j/sigma)<=(1+2d/sigma)^ell.
If d<sigma, all k_j=1 already sufficient. For fixed family parameter k, fixed ell=ell(k), X<=N^(v(k)+o(1)), d_j+1<=N^(b_j(k)+o(1)), sigma>=N^(beta(k)-o(1)), physical expansion exponent at most
    E_flag(k)=v(k)+sum_j max(0,b_j(k)-beta(k)).
An existential supplied flag with unary representation caps and Pi2 all-tree test lies in Sigma3; prefix search adds no unbounded alternation. Choose actual deterministic solver exponent p for the fixed uniform admission language before scales; do not identify p with original SAT exponent a.

Nonuniform forest variant preserving original SAT exponent a is only valid with a common input-independent conditional-tree distribution (e.g. fixed question map, supports and widths), or a separately paid common sampler circuit. For <=2^m inputs, choose O(1+m/sigma) independent trees, union bound q_no<=2^-sigma/2, and hardwire one successful forest of tapes, not responses; conjunction of existential node assignments is ordinary Circuit-SAT. Then a E_flag(k)<k would close PIAC for the actual hard family if all assumptions hold. If Q(t) depends on the input, sampling per input does NOT automatically give a common forest. No actual PIAC E(k)/k reduction established. The uniform Pi2/3 predicate needs no common distribution.

## 5. Strict improvement and hostile controls (unconditional)

For two players with answer widths (2m,m), use disjoint coordinate blocks and B_1=span of m player-1-only rows, B_2 extends by m parity rows each supported on both players, using fresh player-1 coordinates. Every nonzero top-layer combination has both-player support. Payoff is the test Ba=0 (all m+m equations); questions arbitrary/dummy. R_t=B, chain compiler obtains 1 by zero labels. Every support-homogeneous subspace C of the ambient V has dim(C intersect B)<=m (if support S_1, contained in B_1; if S_2, injective quotient B/B_1). For any C-fiber law, conditional acceptance is either zero or 2^(-2m+dim(C intersect B)), hence at most 2^-m. Attained by C=B_1, zero syndrome. Exponential improvement over U2996 single-homogeneous family already at ell=2; actual unrestricted game has a trivial perfect strategy, so no general time lower bound.

Naive nested basis is false: B_1=<e1>, B_2=<e1,e1+e2>. Taking z_1=q_1, z_2=0 forces a_2=q_1, signals to player 2. The top-layer contains e2, violating exact support flag. Rank checks above reject it.

**Growing-depth hardness:** encode any finite ordinary public-coin causal protocol (messages z_j after revealed random blocks q_j, final challenge can be an additional dummy stage) as an NS game. Player i gets q_i; player i has one private answer block of d_j bits for each j>=i. Define z_j as XOR of those j-blocks over i<=j; disjoint coordinates give support of every nonzero highest-layer combination exactly S_j={1,...,j}. Terminal payoff runs actual protocol on coins and decoded messages. Every full NS law has causal syndrome prefix law because prefix z is computable by coalition S_j; conversely a causal law lifts by uniform affine fibers. Thus FULL omega_NS equals original causal value, not only a relaxation; all payoffs depend on B and flag is explicit. Physical output size polynomial in original protocol (answer width sum_j j d_j, actual verifier circuit and routing). For QBF use fair universal bits, existential responses and Boolean matrix; exact perfect decision PSPACE-complete (upper bound via causal recursion, polynomial-depth path and rational counters). Shamir IP=PSPACE public-coin perfect completeness plus constant soundness amplification gives PSPACE-hard constant-gap value even under supplied exact flag and zero rank loss. No fixed-PH generic growing-ell compiler follows without tree cost; under H such a compiler would imply PSPACE=P, not a known contradiction. This also warns against merging messages across future keys (guess-next-coin games).

Finite controls: executed standard-library Python exact audit (seed 20261216), 2,508 assertions, zero discrepancies: 172 random 1–3-layer games, exact dynamic vs exhaustive policies, 1,324 NS marginal checks, 172 rank-loss and 172 integer-relative estimates; 120 correlated tape-tree games checking both inequalities by integer powers, full valid-tree equivalence and 56 perfect cases; exact cancellation and layer-size controls. Not formal verification, not a KRR implementation or actual Stockmeyer/PH solver.

## 6. Same-source joint-collapse and strict clock

H=P=NP gives coNP=P, fixed PH=P, BPP=P (standard containment), bounded explicit equivalence/minimum circuit search in FP, and E=NE, EXP=NEXP by time-constructible padding paying all padded input and witness lengths. Meyer (Williams survey Theorem 5.5) gives EXP not subset P/poly. Thus H* equivalent to H. Direct stronger canonical example: n=2^m truth table, choose small c>0, count circuit encodings of <=c n/log n gates <2^n. Lex first hard table acquired by explicit n-bit bounded existential table extension/universal circuit predicate, scan n addresses; under H fixed PH collapses, hence N^O(1) generation in E, not small circuits. NEXP not subset P/poly follows by EXP=NEXP. No exact #P or PSPACE collapse assumed.

Use same source U2807: H_W is output range of fixed ordinary clock-blind U programs shorter than s=floor(alpha n), completing n-bit output within external W=n^w, alpha fixed in (0,1). |H_W|<2^s. For w sufficiently large to cover actual circuit printing, each n-bit truth table with CC<=c n/log n lies in H_W. Under H unary-W bounded generation is NP, so lex first nonmember generated with fully charged polynomial(n+W) time, yielding the SAME E hard table at polynomial W, not at stretched exponential W. Fix actual unary generation solver before w. KRR Theorem 4 for deterministic time t between poly(n) and exp(n), integer sigma >= (log t)^c, <=poly(n), provides exact NS soundness <=2^-sigma, verifier time n sigma^2 polylog(t), sigma polylog(t) provers, each message sigma polylog(t). Use information-theoretic MIP, not crypto argument. For native nonmembership under H, t=(n+W)^p0 including actual solver; for polynomial W valid t eventually. Require actual source authentication and perfect completeness (or separately justified conversion); no assumption that KRR's payoff span has a chain flag.

DAG:
H -> H* (proved under H).
H* -> ordinary unary-W canonical nonmember and E hard table outside SAME H_W (proved under H).
H* -> fixed ordinary Sigma3 admission/prefix solver, exponent p fixed independently of numeric w via uniform binary-clock descriptor language (proved under H, all replay caps paid).
KRR verifier + genuine flag with V_B=1 + D<sigma + physical cap X_tree (scoped sufficient conditions; flag acquisition OPEN) -> all-tree admission.
For every y in H_W, soundness + D<sigma -> no admitted flag (proved when verifier is actual, not guessed).
Nonempty admission + n (X_tree+1)^p + setup < W, header length <s (OPEN simultaneous acquisition/crossing) -> lex first admitted word generated inside H_W by U2807, contradicting soundness (proved conditional endpoint).

For X_tree<=n^(kappa+o(1)), require strict 1+p*kappa<w after fixing p; no free W-dependent setup, all descriptors/caps/clock bits included. For stretched W=2^(n^gamma), corresponding strict p*kappa<1 if X_tree<=W^kappa and setup subcritical, but do not identify this same nonmember with E hard table. Exhaustive L = existence of one qualifying genuine native nonmember admission; H AND L with charged crossing impossible; H AND not L unresolved. Large flag depth or payoff supports not forming chain are compatible with qualitative H. Alternative use A1/C4 symbolic invariants: no proven mandatory relation to the same native verifier. Exact source/strategy identity enforced; no optional branch assumed necessary.

## 7. Resource/forbidden-region audit

Let physical Bphys=X_tree; same ordinary collapsed solver T=O(n(Bphys+1)^p+setup), space coarse <=T+Bphys (read-only input convention separate), total live-storage CM<=T(T+Bphys), circuitization poly(T) with paid source setup; no useful universal exponent on T, S, CM, circuit size. Score version fixed ell has distinct actual solver exponent. For unrestricted SAT length N, Lipton–Viglas sqrt2 and FLMV golden-ratio at subpolynomial space; Williams 2013 random access subpolynomial-space time threshold 2cos(pi/7) and Theorem 4.11 general polynomial t*s=Omega(N^(phi-epsilon)) (not 1.8019 general product). No same-machine SAT transfer or forced crossing c+s<phi / c<1.8019 with s=o(1); polynomial T and S can be arbitrarily large. Allender Maj-Maj-SAT small-space bound is different problem/model, no such algorithm obtained. Information transfer: exact projected syndrome bits d, entropy <=d, and causal chain law; no cell-probe/communication-to-unrestricted-time reduction. CM original pnp definition sum of physical live storage per microstep incl still-needed input, explicit tournament Omega(N^2) under no free original copy and bounded acquisition; current indexed tapes not that model. Head moves not charged as RAM steps without simulation. Circuit size: counting/Meyer conditional E hardness, Williams ACC algorithms-to-lower-bounds, Kannan fixed-degree hierarchy lower bounds; no small circuits for same E source, no universal contradiction. Oracle-Levin/FWLD: bounded range theorem used, no unbounded matched Kt gap or uncharged oracle, native search output and clock paid. Proof complexity: fixed-PH all-tree grammar, restricted rank/singleton proof floors from U3008/U3009 not generic; no universal proof-system lower bound. Query/branching/pebbling: no forced read/retention transfer; tree lower bounds scoped. Only established matched contradiction is exact native rank-zero enumeration conditional on missing nonempty subclock admission. As sigma/d rises above 1, k_j=1 works; as ell grows with d/sigma constant, L can grow exponentially. No limit permits uncharged growing PH or simultaneous space savings.

Barrier audit: finite Fourier/causal reduction and conditional-tape union bound are set identities valid with a common arbitrary oracle, as are fixed-PH counting/search relative to that oracle. BGS 1975 gives A with P^A=NP^A (PSPACE-complete oracle), and B separating. A purported universal collapse-to-flag argument plus a fully relativized source transfer would fail on a collapse oracle if all remaining steps held there. Native ordinary source printing and KRR verifier's arithmetization may not relativize, but neither their indispensable nonrelativizing role nor a nonalgebrizing acquisition inference established. AW Theorem 5.1: some A, extension Atilde have NP^Atilde subset P^A; 5.3: some A, Atilde have NP^A not subset P^Atilde. Common-oracle arguments are not the required asymmetric algebraic-oracle analysis. No proof of barrier avoidance. Natural proofs: no useful constructive large property against all P/poly derived; conditional counting selects specific hard table, not a contradiction or cryptographic assumption. Circularity: cannot infer a chain flag from existence of compact causal strategy (or from H); native unary W algorithm is too slow to supply subclock admission.

## 8. Next target

Compute actual tape-normal period spans of KRR final nonlinear conjunctions; test whether a single flag or several authenticated independent chains capture enough payoff, without replacing original NS by a signaling coalition. Seek a shared source-independent tree sampler only if needing nonuniform SAT exponent rather than Pi2. More precise candidate: for actual native nonmember, obtain a B flag with V_B=1, D<sigma and fully paid X_tree=n^(kappa+o(1)) with 1+p*kappa<w; or a sound weighted approximate variant for V_B<1. Complementary branch remains open. Do not assume flag recognition, KRR conversion, compulsory acquisition, actual E(k)/k decrease or separation.

## Sources

U2996: https://github.com/j15marti/pvsnp/commit/cf5875edb0443e4fd60419ba9d586bc8fa341a28
U3006: https://github.com/j15marti/pvsnp/commit/cbed741611caf07da90775a8dfe0a123389fc653
U2807: https://github.com/j15marti/pvsnp/commit/eab09e171b804451ec9e03d9d73bde6d3df3acd1
Stockmeyer, On Approximation Algorithms for #P (1985): https://doi.org/10.1137/0214060
Shamir, IP=PSPACE (1992), public coins and perfect completeness: https://crypto.cs.mcgill.ca/~crepeau/COMP647/2007/TOPIC01/Shamir-IP%3DPSPACE.pdf
KRR Theorem 4, revised 2015 (information-theoretic): https://eccc.weizmann.ac.il/report/2013/183/revision/1/download
Williams ICM survey Theorem 5.5: https://people.csail.mit.edu/rrw/ICM-survey.pdf
Williams 2013 Theorem 4.11: https://people.csail.mit.edu/rrw/automated-lbs.pdf
Baker–Gill–Solovay 1975: https://doi.org/10.1137/0204037
Aaronson–Wigderson, Theorems 5.1,5.3: https://www.scottaaronson.com/papers/alg.pdf
