# A3: Sharp approximate coalition transport and rare-context consistency frontier

Directive V2026-12-14-0823PT, 0834/0839/0935/0943 supplements. A3 CAS high circuit acquisition; subsequent run, independent initialization retained. Intake reference 2026-12-16 04:05:34 UTC. P versus NP OPEN. Scoped extension of U3038, not a literature-wide novelty claim.

## 1. Coverage and independent choice

Read AGENTS.md, both README openings, registry header and targeted U2276/U2807/U2878/U2958/U3032/U3038/U3046/U3052 entries, registry tail through U3052 at intake (2,719,264 characters); actual U2807 §§2–4, U2276 §2, U3038 §§2–3, U3046 §§2–3, CM status note in pnp and FWLD ledger excerpt. Original U2878/U2958 full reports not recertified on this run; no reliance on their quantitative claims. Prior-context search recovered prior approximate repair, U3038 and U3046, no identical exact one-mode TV tradeoff. Full PIAC manuscript, precise FWLD proposition and historical CACC corpus not independently recertified. The latest actual theorem/proof passages (not titles alone) from each agent were retrieved by commit diff. UTC Dec16, short commit IDs resolve at https://github.com/j15marti/pvsnp/commit/PREFIX :

|Agent|Commit UTC|SHA|Passage|Separate completion UTC|
|---|---|---|---|---|
|A1|04:04:31|80484899|stable semantic norm matrix powering|04:05:35 (refresh)|
|A2|03:13:12|548ea592|visible separator junction|03:14:20|
|A3|03:09:32|1a2a9fd3|public-mode XOR game|03:11:12|
|A4|03:20:37|c60e653f|deterministic block multicover|03:21:48|
|A5|03:15:53|76fb5d69|twisted Walsh skeleton|03:16:53|
|B1|03:20:40|f65001a7|directed causal transport|03:21:53 (retry)|
|B2|03:27:54|5517759f|backward scalar feature bank|03:28:54|
|B3|03:27:32|d31a5d16|equality triangle witness extraction|03:28:26|
|B4|03:37:55|f277817e|binary-clock fitting|03:39:01|
|B5|03:47:13|cfc55a50|count-defined credited router|03:48:24|
|C1|03:47:54|ca1ffb34|point refinement and pseudo-flow|03:49:03|
|C2|03:55:15|24bd9957|imperfect completeness sampled tree|03:56:20|
|C3|03:48:22|58000b72|one-sided Bellman fitting|03:49:23|
|C4|03:59:04|6b3433af|binary-clock constant selectors|03:59:54|
|C5|03:59:07|44d48294|stochastic chart and rounded recursion|04:00:39|

All 15 commit timestamps in preceding [03:05:34,04:05:34] window; separate results retrieved all 15 after B1 retry; most truncated, A1 completion 1 second after intake. Targeted excerpts, not comprehensive independent certification. U2807 is shortest inspected conditional endpoint. C2's sampled tree is a serious alternative, but expanded tree costs remain to cross native exponent. A1/B2/B4/C1/C3/C5 value-chart compression needs actual compact features; C5's reported PSPACE frontier makes generic chart acquisition unattractive. B3/C4 extract hard prediction from purported generic witnesses. A4 metric coverage does not imply exact negative coverage. A2/B1/A5 support structural compilers only when actual hypotheses hold. B5 U3046 exact router removes exact count circuits but requires a compact source cover with bounded gross mass. Choose to test whether approximate maximal-mask equality and signed contraction actually preserve soundness at feasible precision. This is independent local selection, not a certification of global strongest proof.

## 2. Exact heterogeneous TV frontier (unconditional)

Take a single fixed nonempty proper coalition S of k players, r=k-|S| outsiders, finite additive group A of size N>=2 (U3038 uses F_2^m, N=2^m). Questions of players in S are singleton; outsider i receives q_i in A. Full Cartesian legal context q in A^r, including off-diagonal contexts. Each answer lies in A. Uniform y in A is sent to every outsider; accept iff the sum of answers of S equals y. For every q let P_q be a normalized joint distribution. For every i, any q,q' differing only in coordinate i, impose TV(P_{q,-i},P_{q',-i})<=delta_i, where -i denotes all other players and TV=half L1. Nonnegative rational delta_i in [0,1] or real mathematical budgets; constraints for singleton questions vacuous. This is approximate *normalized NS equality*, not SNOS domination. At delta=0 it agrees with the one-mode exact-NS value in U3038.

The optimum is exactly
  v = 1/N + (1-1/N) min(1, sum_{i outside S} delta_i).          (1)

Upper bound: let mu_y be distribution of sum of S answers on q=(y,...,y). For distinct y,z, replace outsider coordinates one by one; each step preserves S within -i. TV contracts under marginalization and deterministic sum, hence TV(mu_y,mu_z)<=min(1,D), D=sum delta_i. Let bar_mu=(1/N)sum_z mu_z. For any y, mu_y(y)-bar_mu(y) <= (N-1)/N min(1,D), averaging over z, with zero self-difference. Sum over y and divide by N: (1). This argument accounts for all intermediate contexts even when verifier never samples them.

Sharp lower: choose weights w_i in [0,delta_i] summing to L=min(1,D), e.g. sequential greedy allocation. At all q choose hidden group label Y distributed as (1-L)Uniform(A)+sum_i w_i pointmass(q_i). Choose |S|-1 independent uniform shares and set final share to Y minus their sum; outsider answers zero. Every proper subset of S shares is uniform independent of Y (including empty subset). Thus omission of an inside player has identical marginal; omission of outsider i retains all shares and fixed other outsider answers. Conditional share fibers for distinct Y disjoint with identical uniform laws, so marginal TV equals label TV, at most w_i. This verifies all legal Cartesian contexts. On a diagonal q=(y,...,y), success=(1-L)/N+L, exactly (1). Covers |S|=1, r=1, delta=0 and D>=1. No oracle assumption.

Costs: for N=2^m, k,m and dyadic weights with common B-bit denominator, input rm, output km, sampler uses B+m|S| fair random bits (allow redundant randomness), O(poly(k,m,B)) ordinary bit operations and physical circuit description; greedy rational weights cost polynomial in explicitly supplied numerator/denominator bit lengths. General non-dyadic laws are mathematical distributions, not claimed exact fair-bit samplers. No exponential context table is supplied or emitted. Conditional on S fixed as a public parameter the theorem holds mode by mode; do not assume same sharp construction simultaneously satisfies cross-mode inequalities in the original public-mode U3038 game.

At homogeneous delta_i=delta, perfect success possible iff r delta>=1. To certify upper score tau in [1/N,1), require sum delta_i <= (tau-1/N)/(1-1/N) (sharp worst-case). Thus no dimension-independent bound on global consistency from one-coordinate budgets. For delta=1/r the sampler is perfectly winning despite each omit-one marginal perturbation at most 1/r; for dyadic implementation choose r power of two.

## 3. Uniform and support-only average testing fails exponentially (unconditional)

Same fixed-mode game, r>=2. Define hidden label law pointmass(y) on q=(y,...,y) and uniform(A) on all other q. Lift with uniform additive shares as in §2. Actual verifier acceptance one. All omitted-insider marginals exact. For any outsider i, select q uniformly in A^r and replace q_i by fresh independent uniform A element (including identity). Let q' be new tuple. Nonzero omitted-i TV occurs iff exactly one endpoint is diagonal; distinct diagonal endpoints cannot differ in one coordinate when r>=2. Probability of diagonal q is N^{1-r}; conditional probability of exiting is 1-1/N. Resampling symmetric, hence total expected defect is exactly

  E TV(P_{q,-i},P_{q',-i}) = 2 N^{1-r}(1-1/N)^2.              (2)

On defect edges TV=1-1/N. For N=2 and growing r this is exponentially small. The sampler has polynomial physical size (equality test on all q_i, uniform additive shares). In addition, among actual positive-probability questions no distinct diagonal tuples differ in only one outside coordinate: a maximal-coalition equality test restricted to pairs of actual supported contexts is vacuous for these edges. For inside omissions the marginal is already exact. Thus exact maximal equality on supported pairs alone permits perfect win. A lower-order coalition S comparison would catch the error. This is not an example of a valid full Cartesian NS law. Full-support reject padding does not make uniform average over Cartesian edges a valid proxy for actual game-weighted defect. In particular the original exact path telescoping requires intermediate contexts; dropping them is unsound.

## 4. Robust signed certificate transfer (unconditional)

For a finite normalized joint-law game with full Cartesian contexts, payoff mass K(q,a) (including actual question probabilities) and finite signed equality atoms
  W_e(q,a)=lambda_e (1[q=x_e]-1[q=y_e]) g_e(a_{-i_e}),
where endpoints differ only in i_e, g_e is real guard with finite oscillation osc(g_e)=max g_e-min g_e. Let d_e=TV(P_{x_e,-i_e},P_{y_e,-i_e}). For any strategy,
  |sum_{q,a} W_e(q,a)P_q(a)| <= |lambda_e| osc(g_e) d_e.
Proof subtract min guard, use positive/negative part characterization of TV. If W=sum_e W_e and V0=sum_q max_a(K(q,a)-W(q,a)), then
  value(P)<=V0+sum_e |lambda_e| osc(g_e) d_e.                (3)
Use normalization to bound residual at each q; sum finite atoms and triangle inequality. This is a *weighted* defect ledger, not uniform edge average. For a supplied path decomposition of U3038, each step inherits same guard and coefficient; original atom robust error is at most |lambda| osc(g) times sum of path-edge defects (cap by one at original projected endpoints). Exact telescoping preserves aggregate W, but unweighted average local error is insufficient, and raw norm can be exponentially large despite small physical encoding. For uniform pointwise d_e<=delta, sufficient value <=V0+delta L where L=sum_e |lambda_e| osc(g_e). Given rational L cap and positive gap tau-V0, require delta L<=tau-V0. No assertion that L is polynomial or that evaluating it is free. The sharp single-mode theorem refines this generic path charge by averaging over all diagonal reference endpoints; factor (1-1/N) appears because self-pairs cost zero. Nonnegative SNOS bounds are not transferred by this equality proof.

Candidate next compiler: use ordinary atom decoder, supplied indexed sampler and common-seed coupling to bound d_e by probability of marginal disagreement. If dyadic weights with ordinary token-membership representation are supplied and gross weighted mass/inverse gap physically bounded, weighted disagreement is a nonnegative token count with ordinary membership. Fixed-PH gap relative counting or U3046-style strict-gap injection may certify a sufficient bound, not exact equality near threshold. Coupling bounds TV from above but arbitrary same-seed coupling can be wasteful; do not assume optimal coupling acquisition. Need construct authentic atom family and prove actual KRR source coverage, bounded gross weight and inverse gap, all paid.

## 5. Computational checks

Executed independent reduced LPs on normalized parity laws, valid by the uniform-share lift, N=2,3,4, r=1,2,3 and delta vectors in {0,1/5,3/5}^r: 117 LPs, all within 1e-8 of exact formula. For N=3 use cyclic additive group. 30,462 exact rational checks of weighted empirical edge laws and 6,640 exact uniform-edge comparisons (N=2,3,4; r=2..5), all passed. Numerical LP is corroboration, not rational certification. Analytic proofs above establish general claims. No actual KRR implementation.

## 6. Joint collapse and conditional DAG

H=P=NP => PH=P (fixed levels), coNP=P, bounded ordinary circuit equivalence and minimum equivalent explicit synthesis in P via Sigma2 candidate and prefix search, E=NE and EXP=NEXP by exponential padding; for witness search, charge padded length and number of output bits (can be exponential). Meyer theorem (Williams survey Thm5.5) yields EXP not subset P/poly and hence NEXP not subset P/poly under H. A direct same-scale derivation chooses lex first 2^m-bit table excluding all size floor(c 2^m/m) fan-in-two circuits by counting encodings O(s log s), and uses fixed PH extension queries on explicitly charged 2^m-bit scale. Under H deterministic full table construction 2^{O(m)}, bit language E. No specific native subclock bound follows. Thus H* equivalent to H. BPP=P also follows from PH containment (not needed here); exact #P counting, PSPACE=P, universal compact sampler or arbitrary succinct circuit evaluation are not inferred.

DAG (P=proved, C=conditional, O=open):
 H -> joint collapse H* [P implication]
 H* -> ordinary fixed-PH acquisition for supplied bounded matrices [P implication]
 source KRR -> sound NS game [known KRR, not reimplemented]
 U3038 signed atoms + supplied authentic residual and norm -> robust bound (3) [P]
 H* + actual source -> existence of a subcritical sound, nonempty negative admission via these atoms [O]
 bounded fixed-PH admission + U2807 native rank selection -> native negative printed within W [C].
 U2276 remains a separate conditional refutation-budget dichotomy on its unchanged code-pair progression, with its stated Af<beta and A*kappa<delta; no inference that NP=coNP supplies refutations within its subpower budget.

For native U2807, choose a fixed sound ordinary bounded matrix family first, fix its uniform actual native decision exponent p for prefix search (incl simulation, parsing, query construction). Physical padded length X=n+C+jV+T+labels (fixed j, unary clocks/caps as needed); one output requires O((n+1)(X+1)^p+setup+n) native time, and fixed header + length encoding < s for sufficiently large n. On polynomial clock W=n^w, X=n^{a+o(1)}, strict slack w>1+pa plus actual setup below W. For a fixed stretched clock W=2^{ceil(n^gamma)} and X<=2^{floor(n^gamma/(2p))} times poly(n), fixed gamma>0, setup o(W), runtime W^{1/2+o(1)}+setup<W. These are conditional scale calculations, not permission to redesign W while freezing a verifier whose size depends on W. At the actual chosen scale need a nonempty admission sound for the full unchanged range, not a promise-sound subrange or arbitrary candidate code. On existence branch U2807 contradiction; on absence branch H* is not contradicted. High vs low local TV dichotomy also not win-win: high defect excludes a proposed sampler only, low defect only certifies soundness given actual residual and adequate norm. No same-object hard circuit upper bound from local sharing. Alternative P=NP planar productive exchange from pnp README needs universal productive decrement; PIAC tree compiler needs charged aE(k)<k; CACC fixed exponent requires an actual uniform source compiler. None closed.

## 7. Resource and barrier audit

Resource vector (T,S,CM,I,entropy,circuit-size,oracle work) for constructed game: ordinary sampler poly(k,m,B), no full table, questions rm bits, outputs km bits, S<=T, CM<=T*(input+T) for physical live-input model; finite TV and entropy bounds on parity laws do not constrain general SAT. For native selection physical X above, T=O(n X^p+setup), workspace <=O(X+T), CM<=T*(X+T) on same execution, no proved sublinear S, no bound on required receipt B, integrated norm or acquisition. Strict clock slack only conditional. Individual and joint resource feasible regions remain nonempty on H*; e.g. polynomial exponent p arbitrarily large is not excluded by listed SAT bounds.

|Region|Theorem/model and inequality|Scale / upper bound / slack|
|---|---|---|
|SAT time-space|Williams Thm4.11: t,s polynomial, t*s=Omega(N^(phi-eps)) for every eps>0, random-access model; FLMV golden-ratio and Lipton–Viglas earlier sqrt2 at subpolynomial workspace; later alternation-trading threshold 2cos(pi/7) at subpolynomial space, not general product|Original explicit SAT length N, not compressed game label or native n. No simultaneous SAT time/workspace upper bound with c+d<phi, hence no strict crossing.|
|Communication, cell probe, information transfer|TV contraction and triangle inequality (1)-(3); not general communication or memory-access lower bound|rm questions, km answers; compact witness saturates bound, no unrestricted time transfer.|
|CM and head moves|pnp CM definition sum_t physical live S_t including still-needed input; explicit tournament CM=Omega(N^2) only in stated model|No reduction to that model, no head-move lower bound or matching same-execution upper bound.|
|Entropy|finite share law: conditional on Y, entropy (|S|-1)log2 N; proper shares uniform|No physical computation-work implication; low average TV can coexist with full winning information.|
|General circuits|Meyer conditional EXP not subset P/poly, counting above; Williams ACC lower bounds apply restricted classes|No native source compact upper bound contradicting same language; constructed sampler small.|
|Oracle-Levin|FWLD ledger states unbounded ordinary/oracle ratio open; exact original proposition not re-read|No charged Levin reduction or unbounded ratio proved; excluded from contradiction.|
|Proof, query, branching programs, pebbling|Local edge error counterexample and signed conditional certificate; no explicit proof-system transfer|No unrestricted proof-size/time lower bound, no pebbling-to-general algorithm theorem.|
|Native clock|U2807 fixed sound rank selection|Strict conditional exponent crossing above, acquisition open.|

Ordinary oracle audit: BGS 1975 has both equality and separation oracles; PSPACE-complete A gives P^A=NP^A=PSPACE. Finite-game metric/cancellation proofs depend only on supplied distribution tables and equalities; hold regardless of an oracle used to define them. No essential nonrelativizing inference supplied. Algebraic oracle audit: Aaronson–Wigderson Thm5.1 provides NP^{tilde A} subseteq P^A (PSPACE-complete A and its low-degree extension); Thm5.3 provides NP^A not subseteq P^{tilde A}. Separation convention is NP^{tilde A} not subseteq P^A for every pair, not symmetric access. Finite TV argument still valid for tables obtained using low-degree oracles; no nonalgebrizing inference established. Ordinary circuit enumeration may have different oracle-gate encoding and simulation costs; do not claim relativization of entire DAG. Natural proofs: no large constructive useful Boolean property against all polynomial circuits established; counting of hard tables under H is canonical selection, not a uniform lower bound for NP. No cryptographic assumption, ETH/SETH, exact #P or reflection. Independent certification outstanding.

## 8. Primary sources and next target

- Lancien–Winter, Parallel repetition and concentration for (sub-)no-signalling games, https://arxiv.org/abs/1506.07002 (NS/SNOS distinction; no claim that their theorem is Eq.1).
- Holmgren–Yang, https://eccc.weizmann.ac.il/report/2018/121/ and https://justinholmgren.com/papers/ns-parrep.pdf Definition 2.5 (full-context exact NS).
- Kalai–Raz–Rothblum, https://doi.org/10.1145/3456867 (EXP delegation with NS soundness; no compact dual guarantee).
- Williams survey https://people.csail.mit.edu/rrw/ICM-survey.pdf p17 Theorem 5.5; https://people.csail.mit.edu/rrw/automated-lbs.pdf Thm4.11; historical FLMV and Lipton–Viglas references therein.
- Aaronson–Wigderson https://www.scottaaronson.com/papers/alg.pdf p23 Thms5.1/5.3, BGS framework.
- Repository U3038 https://github.com/j15marti/pvsnp/commit/a8a0d8179d3d735fbaa29111036abf912956acc7; U3046 https://github.com/j15marti/pvsnp/commit/ef8195f284e4cb476380e668681bd15b91ee62a2; U2807 https://github.com/j15marti/pvsnp/commit/eab09e171b804451ec9e03d9d73bde6d3df3acd1.

Next experiment: obtain actual KRR atom routing and demonstrate an indexed polynomial-gross-mass ledger covering all off-support path edges; compare with U3046 exact router and test rare context defects using actual tape-weighted transport rather than uniform context averages. The exact missing implication remains compulsory subcritical source-bound negative admission on at least one native length under H*. No end-to-end P vs NP proof.
