# Independent bitstreams, all-cut proofs, and pointwise source reflection

December 11, 2026, 22:15 UTC / 14:15 Pacific. Diagonal-reflection track. One substantive closure attempt. **P versus NP is not closed.**

This iteration tested the proposed transfer from one proof committed before every later cut/challenge to compulsory recovery of an independent source bitstream. It produced a source-specific nonlinear counterexample to that transfer, and a pointwise strengthening of the consistency-reflection interface. It also reran the supplied ordered-causal audit, checked exact source/scoped proof reuse with forced digest collisions, and independently reconstructed the required Buss-Williams numerical certificate.

## 1. Selected proof spine and weakest remaining lemma

After comparing the current README, original manuscripts, and peer results, the strongest defensible route remains **PACD/CO-SACL plus ABRM, with a cold source-scoped proof DAG**. It requires a weaker resource target than reconstructing every historical value, and charges the collapse slowdown only to explicit residual tests. The following were read before the attempt: AGENTS.md; unconditional.txt through U1576 at intake; the corrections audit; time_indexing_scalability_2026-12-10.tex; semantic_acceptance_frontier_2026-12-10.tex; the specified BSC and HTC notes; PACD, EPD, ABRM; and original U0162-U0164, U0375-U0377, U0473-U0475, U1471-U1472, U1544-U1545, U1570-U1571 and U1575-U1576 sources. Recent pnp signed-DAG searches and the original BD13 proof were also inspected. The source manifest records the local snapshots. This was a targeted audit, not independent certification of the entire registry.

Let N be the complete external input length, and fix d before letting N grow. On a valid prefix, the actual co-source C_d(x) asserts that the encoded ordinary nondeterministic machine has **no accepting branch on the entire x** within H=N^(d-1) native steps. Under NP=coNP fix one ordinary explicit Circuit-UNSAT verifier with slowdown exponent gamma before selecting d.

ABRM, U0341-U0342, gives the following charged admission bound for a supplied authentic decomposition:

\[
T=\widetilde O\!\left(Q+\sum_i\min\{D_i,2^{r_i}L_i,L_i^\gamma\}\right).
\]

Here Q includes acquisition/guessing, complete cold ancestry, source binding, addressed-read authentication, emission and the sum of residual lengths; D_i is an available deterministic checker; L_i is the complete explicit residual encoding. In particular,

\[
Q\le N^{\alpha(d)+o(1)},\quad
\sum_iL_i\le Q,\quad
\max_iL_i\le N^{\lambda(d)+o(1)}
\]

imply the all-collapse bound

\[
T\le N^{\alpha(d)+(\gamma-1)\lambda(d)+o(1)}.
\]

The closing inequality is

\[
\boxed{\alpha(d)+(\gamma-1)\lambda(d)<d-1.}
\]

It must be accompanied by independent projected coverage of the final actual source. A sufficient fixed-scheme condition is vanishing missed accepted-input density along one common infinite length sequence. The EPD/NESD alternative permits an effective sound portfolio, but must reach the portfolio's final self-selected prefix with a fixed subcritical member. Neither choice counts witness-pair mass as source coverage.

**Weakest remaining lemma:** existence of such an authentic, globally compatible decomposition on the final admission's own source, within the joint budget. Efficient checking of already supplied local objects does not prove their existence or coverage. The simpler target a_D(d)+a_U(d)=o(d) would give max(a_D,gamma a_U)<d-1 for large fixed d, but remains unproved.

The attempted repair in this run was to force this missing quantitative property through an independent stream and a proof committed before a later adversarial choice of cut. Sections 2-3 test that exact inference.

## 2. A nonlinear counterexample to compulsory recovery from all-cut verification

All arithmetic is over GF(2). Generate independent bits X=(x_0,...,x_(m-1)), and store both X and

\[
z_i=x_i+x_{i-1}x_{i-2},\qquad x_{-1}=x_{-2}=0.
\]

This is a nonlinear bijection for m>=3. Recover the stream sequentially by

\[
\widehat x_i=z_i+\widehat x_{i-1}\widehat x_{i-2}.
\]

After generation, allow a fresh challenge bit y_i at each scan step and allow stopping at any prefix j. The **same authentic y_i** enters both accumulators:

\[
a_{i+1}=a_i+y_ix_i,\qquad
b_{i+1}=b_i+y_i\widehat x_i,\qquad a_0=b_0=0.
\]

The source accepts at the selected cut precisely when a_j differs from b_j. This is ordinary existential acceptance over actual branches.

Define

\[
\ell_i=z_i+x_i+x_{i-1}x_{i-2},\quad
e_i=x_i+\widehat x_i,\quad d_i=a_i+b_i.
\]

On every Boolean state, including states where the proposed invariant is false,

\[
e_i=\ell_i+e_{i-1}\widehat x_{i-2}+x_{i-1}e_{i-2},
\qquad
d_{i+1}=d_i+y_ie_i.
\]

The authenticated generation rule gives ell_i=0. Finite induction gives e_i=0 and d_i=0. Consequently one fixed proof, chosen before X, j and Y, establishes

\[
\forall m\ \forall X\ \forall j\le m\ \forall Y\in\{0,1\}^j:
\operatorname{Accept}(X,j,Y)=0.
\]

The invariant also covers every reachable intermediate cut with its authentic continuation: generation prefixes extend by arbitrary remaining X choices, and scan prefixes extend by arbitrary remaining Y and stopping choices. A fixed native instruction's microsteps have their exact local semantics. It does not claim rejection from arbitrary unreachable configurations.

**Proved all-cut consequence:** universal later choice of the cut and challenge does not force a proof of this relational property to reconstruct the individual stream. The proof needs a shared source-scoped induction, not a concrete value for a_j. This is a refinement of the prior relational-invariant phenomenon, credited to U0164 and U0376; it is not a new hierarchy principle or a claim of priority for relational program verification.

For comparison, if a genuine online response interface must output X dot Y after all access to X and Z has been removed, its retained k-bit state must satisfy k>=m. Distinct X and X' differ at some coordinate h, and Y=e_h separates their required responses. This is the q=0 case of **U0473**, whose original stronger statement is

\[
2^k\sum_{i=0}^{\min(q,m)}\binom mi\ge2^m
\]

with q adaptive raw-bit probes. The lower bound concerns that response interface. It does not apply to the one-bit relational observation d_j=0, which is the same for every history.

Thus the proposed implication

\[
\text{one shared proof valid at every later cut}
\ \Longrightarrow\
\text{an inexpensive history-sensitive response extractor}
\]

is false without an additional observation-preserving extraction premise. Adding this premise as a restriction on certificates would require a separate theorem that all relevant source inputs admit such certificates.

The [complete counterexample proof](2026-12-11_2215Z_bitstream_all_cut_reflection/all_cut_proof.md) gives the ordinary source embedding and resource accounting. Fix r>=1, set m=N^r, scan the whole input, and run the construction on fixed tapes. The time is soft-O(N+m), so d>=r+3 supplies strict native clock slack. Give the fixed source prefix one external flag beta: beta=1 accepts immediately; beta=0 uses the relational test. On this source-specific prefix,

\[
C_d(p_r\,\beta\,u)=1\quad\Longleftrightarrow\quad\beta=0
\]

eventually. Exactly half of that prefix's distinct external payloads are accepted. A near-linear source-specific admission can verify this fact. It makes no claim about the final admission's self-prefix.

The code tests an exact finite transition specification and concrete branch semantics. The ordinary finite-tape embedding is a written construction. The repository's native encoder/interpreter was not available as an executable and was not claimed to have been run.

## 3. Exact hashes verify the source and inference scope

The experiment follows the user's rule: hashes select candidate buckets; exact source bytes, inference, checked parent identities and scope authorize reuse. Every candidate is deliberately assigned the same bucket key. Changed source code, changed scope, changed inference, reordered parent roles and missing parents are rejected.

A universal invariant proof and a concrete execution receipt have different conclusions. A valid theorem about all X can be reused under its exact universal scope. A receipt reporting a particular X cannot be reused for a different X. If every concrete step or every reuse event is retained, its complete record storage and lifetime are charged. A hash of an earlier hash supplies no new semantic inference.

The audit uses a small fixed proof kernel whose listed identities were independently verified, not an unrestricted theorem prover. Its immutable proof-node DAG and append-only reuse-event log are retained exactly. The [results](2026-12-11_2215Z_bitstream_all_cut_reflection/all_cut_nonlinear_source_results.json) expose node/event byte counts and exact comparison work. This is an independent narrow audit of the stated mechanism, not a claim to have rerun the original 52-test implementation.

## 4. Pointwise consistency reflection: a useful strengthening in the assigned lane

The original U1575-U1576 reasoning survives the audit. A concrete false bounded source assertion has a finite accepting computation as a counterexample; PA can prove that counterexample. Mere consistency of a fixed effective T extending PA therefore suffices for the specified finite assertions. No proof of Con(PA), or general semantic soundness theorem for T, is claimed.

The conclusion interface can be weakened. Let K be one ordinary uniform nondeterministic cold checker, with all branches bounded by N^(u+o(1)), where u<d-1. Suppose every accepted exact receipt establishes

\[
T\vdash C_d(\bar x)
\]

for the **complete actual input x** and exact source/clock. A conventional proof or a soundly expandable finite inference DAG suffices; checking source, parent scopes and all cold dependencies is charged.

Take p*=code(K). On the valid direct self-prefix cylinder, an accepting K branch would imply both

\[
T\vdash C_d(\bar x)
\quad\text{and}\quad
\mathrm{PA}\vdash\neg C_d(\bar x).
\]

The second theorem follows from the very same concrete accepting branch, which fits inside the native source clock. Consistency rules out acceptance. Hence, at every sufficiently large length, the entire self-prefix cylinder belongs to C_d and K misses it.

This also holds in U1570's nested interpreter q p* with the charged quasilinear overhead. It extends the effective proof-certified portfolio version to exact **pointwise** implications Acc_B(x) => C_d(x); the whole-cylinder conclusion used in U1576 is stronger than needed. Fixed enumeration delays are eventually absorbed, but input-dependent proof search and checking remain paid. The [full proof and portfolio quantifiers](2026-12-11_2215Z_bitstream_all_cut_reflection/pointwise_reflection.md) state the strict-cap theorem and the EPD actual-clock refinement separately.

A relevant encoding correction accompanies the extension. A compact arithmetic cylinder sentence has O(log N) syntax, while a sentence naming an arbitrary N-bit x has O(N) syntax. With only a generic k-exponent proof-checking guarantee and proof cap N^b,

\[
\text{pointwise check time}\le
\widetilde O((N+N^b)^k)
=N^{\max(k,kb)+o(1)}.
\]

The sufficient pointwise cutoff is max(k,kb)<d-1. The compact-cylinder expression max(1,kb) must not be imported without a separately proved faster checker or representation.

**Backup repair:** under an assumed actual correct fixed collapse solver, adding its exact true soundness assertion as one finite axiom can make suitably formalized kernel implications provable. This repairs a proof-certification issue. It does not shorten the explicit native tableau, produce a compact residual family, or prove coverage of the strengthened checker. Adding a rule changes its code and therefore changes its self-prefix.

Cook-Reckhow's polynomial-proof equivalence concerns explicit propositional formula length. Even granting a favorable quasilinear encoding of horizon H, polynomial verification on that encoding scales as N^(gamma(d-1)+o(1)). A short description of H is not that explicit input. The first invalid inference remains the transition from checking supplied authentic residuals to affordable, independently complete residual-family existence.

## 5. SRGD integration and exact limitations

The nonlinear example uses shared labels and repeated variables without a high-width read-once expansion. Backward pullback of the actual error produces d+y_i e_i and the displayed decode identity. These are U0164's **state-dependent multiplier** rules preserving simultaneous zero features. Source guards, repeated labels, authentic challenge identity, and terminal acceptance are retained. XOR cancellation is used only inside a pointwise Boolean identity; accepting branches are tested by actual reachability.

The mandatory original statements were reconstructed as follows.

| Result | Valid statement and required charges |
| --- | --- |
| U0162 quadratic test | For an authenticated degree-at-most-two map on a k-bit affine chart, F(0), F(e_i), F(e_i+e_j) generate the exact affine hull of its image. The count is 1+k+binom(k,2). These samples do not prove the degree promise or exact nonlinear reachability. |
| U0162 selected-operand switching | Choose one affine operand per quadratic product; the rank rho of their linear parts gives at most 2^rho affine fibers. Verify the selection and rank, then charge all emitted fibers. Optimizing this syntactic rank is NP-hard by the stated vertex-cover reduction. This must not be conflated with a different semantic switching definition. |
| U0163 backward suffix spaces | The span of all authentic suffix acceptance pullbacks is exact, and minimal among full-state scalar-linear feature spaces. This does not bound construction or imply optimality against state-dependent multipliers. |
| U0164 sparse local compiler | For fixed-radius rules, k named bits per feature, ell predecessor features, full serialized circuit/accessor description G, and real initialization cost A_k, the local residual emitter has K=soft-O(N+A_k+(ell+1)G+(ell+1)k), including logarithmic labels and any extra multiplier support. Source/state conversion and residual decision are additional if not already included. |
| BD13 actual-witness spans | Bilinear single-occurrence tree contexts require compatible actual shared boundary characters and source-authenticated nonzero support. Shared nonlinear DAG uses require a joint representation or paid unfolding. Arbitrary signed path sums are not existential reachability. |

The local decode identity uses six explicit bits, so the quadratic sample count is 22; the accumulator identity uses five, giving 16. The executable conservatively checks all 64 and 32 assignments. The globally composed nonlinear inverse need not stay quadratic. No global optimal rank is assumed.

BSC/HTC are retained as sound source-bound certificate formats in their known order/common tree settings. Repeated shared variables in this experiment are handled by the relational invariant. No general conversion from arbitrary PACD sources to compact SRGDs, ROABPs, tensor trees or static-key grammars is asserted.

**How SRGD helped this track:** it provided the exact compact counterexample and a pointwise source-proof interface that fits bounded reflection. It did not supply independent self-prefix coverage or a_D+a_U=o(d).

## 6. GCCM-1 and Williams audit

The native model is a fixed finite-alphabet uniform multitape bit machine with sequential input, unit movement, blank initial work tapes and fully serializable control, heads, tapes and clocks. Binary fields have O(log N) bits for each fixed polynomial clock. Use

\[
R=(T,W,S,M,Q,I,A,R_{\rm rand},O),\qquad
M=\sum_{\tau=1}^{T}\max(1,s_\tau).
\]

Input scans, building/guessing, residency, exact lookup, replay, monitoring, interfaces, source conversion and output are charged on the same execution. Work storage is the convention for comparisons to the cited SAT bounds; counting resident read-only input separately adds its full residency cost and does not authorize importing a different work-space figure. A is the explicitly accounted description/advice coordinate; fixed uniform code is constant, and there is no external advice. Ordinary nondeterministic choices are paid branch work, not random bits. O is one decision bit unless an explicit proof/log is required.

Bounded local growth gives max(t,2s)<=m<=t+s and s<=t at exponent scale, not for arbitrary RAM address-span conventions. With H(u)=#{tau:max(1,s_tau)>=u}, M=sum_u H(u) exactly. The actual nonlinear source stores Theta(m) history cells and incurs quadratic-in-stream-length occupancy during generation. The short source-specific admission is a separate execution. No cost lower bound for the source is assigned to that admission.

ACL-1's minimum complete configuration per L-step block gives checkpoint length soft-O(1+M/L) and replay gaps <=2L, with the advertised authentication time only under full restoration and charged source access. No eta>1 improvement is established. Compulsory demands may be summed as W>=sum h_j/kappa only after proving both their necessity and an overlap cap on the same execution. Merely quantifying over all cuts does not do this.

**Corrected literature boundary:** 2cos(pi/7) is the subpolynomial-space SAT time threshold. The published general polynomial time-space product theorem gives t+s>=phi. Williams's Section 4.5 footnote 9 corrects the older general-product claim with exponent 1.801. This correction was already reflected in newer peer notes and is recorded here explicitly.

The [full current literature audit](2026-12-11_2215Z_bitstream_all_cut_reflection/williams_audit.md) states the exact Buss-Williams seed, composition and master theorem. With c=623/500 and epsilon=623/1000, an independent exact Fraction derivation obtains

\[
\rho=0.9899154529293223\ldots<1,\qquad
c\mu\epsilon=0.8932246881576656\ldots<1.
\]

The script checks every composition, the unrearranged printed formula, weakening conditions, and a second independently expanded tree. This excludes m<1.246 for a compatible total deterministic SAT decider with bounded local growth. It provides no forced crossing for the present partial source admission.

General Circuit-SAT algorithms-to-lower-bounds requires algorithms for every fixed polynomial gate-size regime and a common superpolynomial savings function over 2^v times the polynomial gate-size factor; the full audit also states the stronger exponential-saving theorem and its size conditions. ACC fixes depth and modulus and has its own class/closure hypotheses. No general SAT algorithm satisfying these hypotheses is obtained.

Williams STOC 2025 gives O(sqrt(T log T)) work-space simulation for deterministic multitape time T. Shalunov CCC 2026 gives O(sqrt(C log C)) for explicit bounded-fan-in circuit evaluation. The September 2026 one-writable-head result gives soft-O(T^(2/5)) under its symbol-access and output conditions, with unrestricted simulation time; the October 2026 external-memory theorem has different access hypotheses. Their conversions are charged and their space bounds are not combined with another machine's time.

The CMG-1 recurrence and the interval c^2<r_0<c/(c-1) are algebraically valid when 1<c<phi. The deterministic CM-preserving slowdown remains unproved. Explicitly materializing L bits in counted locally growing workspace already costs Omega(L^2) cumulative occupancy, so a generic materialize-and-run Cook-Levin argument does not prove the proposed L^c slowdown for c<2. A virtual input must pay for source-bit access, witness residency and restoration. U1407's one-sided conceptual-run/time-only verification argument is a separate registered result with its exact full-encoding/acceptance hypotheses; it does not establish that arbitrary collapse solvers have subcritical CM.

The new GCCM contribution is negative but precise: all-cut semantic verification does not supply compulsory history loads, and exact reuse events must be charged in addition to the shared theorem nodes.

## 7. Executed evidence and source identity

These are finite checks supporting the written proofs, not proofs of an asymptotic separation or of PA consistency.

| Experiment | Verified result |
| --- | --- |
| New nonlinear branch audit | 174,251 actual history/cut/challenge branches, widths 0 through 8; zero accepting branches for the correct source |
| Local multiplier identities | All 96 local assignments passed |
| Response distinguishability | 43,435 distinct history pairs separated by a legal unit-vector response query |
| Hostile source controls | Five controls produced the expected actual accepting branches |
| Hash collision/scope controls | All bucket keys forced equal; five source/scope/inference/parent mutation classes rejected; reuse events retained and checked |
| Projected source test | 128 distinct external inputs, 64 accepted by the co-source on the fixed test prefix |
| Pointwise/whole-slice logic | 87,380 finite source/admission pairs; strict pointwise weakening for at least two points; only the rejecting admission survives the diagonal equation |
| Supplied ordered-causal script | 800 grammars, 28,944 seed evaluations, 800 guarded comparisons, 2,100 singular-leaf controls, 800 symbolic-key specializations passed |
| Supplied large-horizon case | Exact position 2^100 preserved in horizon 2^100+1 |
| Supplied source-specific controls | 510 external payloads, 255 co-source yes cases, 1,020 branch checks, 16 causal truth tables |
| Independent Buss-Williams check | Both exact master inequalities passed in two composition trees |

Eight freshly retrieved mandatory source texts at repository commit d093e85da5ec24817fd1f433e1d3c647d885d28c were independently checked against their reported Git blob identities; all eight matched. The complete identity results are in the companion directory. This identifies the inspected source bytes and does not replace the mathematical proof checks.

The supplied file's SHA-256 is 0e92e59556e83f19551b0cfb53c755da54df827ba16e440f4772d759d6e226af. Its original bytes and execution output are included in the companion directory. Its internal finite prefix test is not a run of the repository's complete native interpreter.

The source/specification hash in the nonlinear audit identifies the candidate. Reuse safety comes from exact byte and parent/scope comparisons, even when candidate hashes collide. Source identity by itself does not prove the mathematical inference.

All complete scripts, results and supporting proofs are in the [companion directory](2026-12-11_2215Z_bitstream_all_cut_reflection/). No original manuscript or peer proof was overwritten.

## 8. Status and next concrete experiment

**Proved:** the nonlinear all-cut counterexample to mandatory response extraction; the pointwise consistency-reflection corollary and its proof-certified portfolio extension, under their explicitly stated source/model/theory hypotheses.

**Failed closing attempt:** postcommit universal cuts, fresh bits and exact source hashing do not turn a relational rejection proof into a history-sensitive response interface.

**Conditional closing chain:** independent canonical projected coverage plus the ABRM budget below d-1 would contradict NP=coNP through PACD/EPD. No such coverage or budget is established here.

The attempted mandatory transfer uses exact source-level Boolean operations and shared provenance rather than a generic oracle simulation. Its failure is explicit. No successful nonrelativizing or nonalgebrizing separation is claimed.

The next experiment should fix the actual final hybrid admission code, including its cold checker and residual emitter, and enumerate source-authentic continuation contexts on its own prefix. Seek two reachable states differing in a fresh history bit and determine whether any legal continuation changes the required acceptance observation. A positive transfer needs authentic distinguishing contexts, an observation-preserving extraction theorem and a same-execution compulsory-load/overlap bound. Relation-preserving challenges are rejected as insufficient by the present counterexample. This changes the target from repeating parity storage bounds to testing whether those distinctions are required by the canonical decision problem itself.

## Primary literature consulted this iteration

[1] Cook and Reckhow, *The Relative Efficiency of Propositional Proof Systems*, JSL 1979. https://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf

[2] Pudlak, *Reflection principles, propositional proof systems, and theories*, 2020. https://arxiv.org/abs/2007.14835

[3] Krajicek, *Interpolation theorems, lower bounds for proof systems, and independence results for bounded arithmetic*, JSL 1997. https://doi.org/10.2307/2275541

[4] Barthe, D'Argenio and Rezk, *Secure information flow by self-composition*, MSCS 2011. https://doi.org/10.1017/S0960129511000193

[5] Muller-Olm and Seidl, *Computing polynomial program invariants*, IPL 2004. https://doi.org/10.1016/j.ipl.2004.05.004

[6] Williams, *Alternation-Trading Proofs, Linear Programming, and Lower Bounds*, 2013, Section 4.5 footnote 9 and Theorem 4.11. https://people.csail.mit.edu/rrw/automated-lbs.pdf

[7] Buss and Williams, *Limits on Alternation-Trading Proofs for Time-Space Lower Bounds*, Lemmas 7.12, 7.13, 7.23 and Theorem 9.18. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf

[8] Williams, *Improving Exhaustive Search Implies Superpolynomial Lower Bounds*. https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf

[9] Williams, *Non-Uniform ACC Circuit Lower Bounds*. https://people.csail.mit.edu/rrw/acc-lbs.pdf

[10] Williams, *Simulating Time With Square-Root Space*, STOC 2025. https://arxiv.org/abs/2502.17779

[11] Shalunov, *Improved Bounds on the Space Complexity of Circuit Evaluation*, CCC 2026. https://doi.org/10.4230/LIPIcs.CCC.2026.3

[12] OpenAI, *Simulating One-Tape Time in Two-Fifths-Power Space*, September 25, 2026 preprint, stated one-head/symbol-interface model. https://github.com/openai/math/blob/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026/article.pdf

[13] Sibgatullin and Williams, *Space-Efficient Simulations Beyond Multitape Turing Machines*, October 2, 2026. https://eccc.weizmann.ac.il/report/2026/223/

