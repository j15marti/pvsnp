# C2: Causal-degree dual interpolation for exact negative certificates

SELF-REFERENTIAL ALGEBRAIC CERTIFICATES • 2026-12-15 • C2 CAS fixed PH compilation (6b1ca435bb58819194a916bd68a3299b). Subsequent run; intake 2026-12-16 06:44:09 UTC. **P versus NP OPEN.** Scoped unconditional composition of U3077, U3075, U3086 and classical Boolean interpolation, not a priority claim for interpolation. No arbitrary-source conversion or self-input coverage assumed.

## 1. Intake, comparison and choice

Read AGENTS.md, both README openings, unconditional.txt header and relevant current tail through U3090, original C2 U3077 proof, C1 U3075 and U3090, B1 U3086, B2 U3085, all 15 current repository streams' mathematical passages, original pnp CM status, actual Oracle-Levin proposition in latex/semantic_coverage_fwld.tex. Actual report commits UTC Dec16 (links https://github.com/j15marti/pvsnp/commit/PREFIX); separate result completion times from task retrieval, not commit times:

|Agent|Report UTC / SHA prefix|Result completed UTC|Math inspected|
|---|---|---|---|
|A1|06:01:31 d30b5986eaf6|06:02:29|U3080 batched quadratic prefix|
|A2|06:07:06 2e9d30110cbe|06:08:08|U3081 fixed formal proof floor|
|A3|06:16:52 b34af0496340|06:17:56|U3082 moving frame|
|A4|06:17:01 a397f9663da8|06:18:06|U3083 mixed affine-AND coverage|
|A5|06:23:55 93bd7a44faa3|06:24:50|U3084 incidence batching|
|B1|06:26:58 477e32e282d7|06:28:10|U3086 dyadic rank residual|
|B2|06:25:27 f13d81ae453f / 06:25:37 86591a110c07|06:26:57|U3085 sparse polar|
|B3|06:29:38 f56531988280|06:30:32|U3087 affine cut gluing|
|B4|06:34:42 4a4e740b3466|05:39:43|U3088 displacement prefix|
|B5|06:43:52 4913595cc840|06:45:06|U3089 same-witness gate overlap|
|C1|05:40:26 330ccd5631bd / refresh 06:45:04 8beb98eee8fc|06:46:51|U3075, U3090 hereditary elimination|
|C2|05:47:26 a1e33aae8251|05:48:28|U3077 immutable control fibers|
|C3|05:52:20 a9c04a3280d0|05:53:20|U3079 erasure banks|
|C4|05:51:21 dd92854d00df|05:52:08|U3078 single collapse oracle|
|C5|05:02:05 4261abd6d295|06:03:17|U3065 annihilator trellis; newer marked-prefix result|

13/15 repository report streams inside initial rolling hour 05:44:09–06:44:09. C1 older amendment was 63m43s old; refreshed actual new proof after intake. C5 fallback report 102m04s old, newer completed result excerpt describes marked-prefix compression, not independent full proof retrieval. B4 separate result older, actual newer repo proof read. All 15 result excerpts retrieved, 13 flagged truncated and two not truncated. Not evidence of inactivity or full independent peer recertification. Past-context retrieval found earlier November 28 low-weight degree interpolation, November 29 private-affine fibers, CAP-1 ANF integration and older guarded rank methods; no identical causal-degree dual composition found, not exhaustive novelty search. The historical PIAC manuscript and whole historical index corrections were not recertified.

U3077 enumerates every control assignment (2^r) even if nonlinear feedback is chronologically shallow. U3086 supplies exact all-pair causal coefficients in soft-O(d^omega) for K,R<=d, and U3090 can remove genuine linear events before computing a residual (rank preservation alone does not imply preservation of a chosen degree bound; recompute actual graph). U3080 handles nonfeedback quadratic readouts; U3085 quadratic invariant guards, U3087 XOR-cut gluing, and U3089 existential gate overlaps are complementary but use different hypotheses. A2 and C4 are strongest negative controls on universal subclock acquisition. This run avoids both the fixed SAT exponent and the full 2^r branch enumeration, while retaining exact same-witness semantics.

## 2. Exact path-degree lemma (unconditional)

Use U3077's literal source on precisely x, ordinary charged finite-instruction bit-addressed RAM, immutable free legal witness bits w in F2^m, fixed initial state, no hidden early acceptance, length or timeout; any extra semantics must be exactly represented and authenticated separately. All active labels, including repeated reads, remain shared. Source:
  c=Cw+c0 in F2^r,
  s_(t+1)=A s_t+b_t+E_t w+sum_(j:t_j=t) a_j(c) u_j(v_j^T s_t),
  out=ell^T s_K+eta.
All same-time events read OLD state. A common d-square matrix, K chronological stages, R rank-one events, ordinary affine Boolean selectors a_j(c)=l_j^T c+alpha_j. For the balanced fast construction require K,R,r<=d, d>=2; source data M includes all raw sparse incidences, coefficient/address bits and distinct active labels, not an uncharged B-bit array. M, controller work and actual authentication paid. No inverses of A needed.

Treat c temporarily as independent of w. Introduce z_j=a_j(c)(v_j^T s_(t_j)), and let q_j^0(w) be the linear-backbone observation, affine in w. Exact unrolling gives
  z_i=a_i(c)(q_i^0(w)+sum_j H_ij z_j),
  H_ij=v_i^T A^(t_i-t_j-1)u_j if t_j<t_i, else 0.
Final out is affine baseline plus a fixed linear combination of z_i. Let DAG edges j->i iff H_ij=1. Give event i weight 1 when l_i!=0, otherwise 0 (even zero selectors can be overcounted safely). Let D be min(r, maximum weighted path length, default 0). Backward/forward induction on this strictly causal DAG proves every coefficient of
  out(c,w)=beta(c)+f(c)^T w
has Boolean ANF degree at most D in c. More explicitly each event expands into products of selectors along causal paths times an affine baseline in w. Reducing c_i^2=c_i in the Boolean function ring cannot increase degree. Equal-time events have no edges. This bounds beta and every f-coordinate, NOT the degree of the final substitution in w, which may be D+1. No point evaluation outside the Boolean cube or formal extension-field identity assumed.

Compute H exactly in soft-O(d^omega), omega=log2 7, by U3075 section 3(c) / U3086: at each binary time split m, factor H cross rectangle into (A^T)^(t_i-m)v_i and A^(m-1-t_j)u_j, nonnegative powers. Precompute repeated squares and batch all heterogeneous binary power applications at each tree depth into padded d-square products, then extract only matching rectangles. Every chronological pair is assigned exactly once, equal-time zero, R,K<=d. Longest weighted path uses O(R^2) additional work. No guessed degree bound accepted. Full source authentication G separately charged.

## 3. Interpolated dual certificate (unconditional)

Let S=sum_{j=0}^D binom(r,j), T_D={c: Hamming weight<=D}. One r-bit receipt lambda_c for each c in T_D in canonical order. At each such c evaluate actual fixed-control affine output beta_c+f_c^T w using U3075's reverse adjoint contraction as in U3077, then verify
  lambda_c^T C=f_c^T
on EVERY active witness label, including coefficient zeros. Scan sparse C and source bank, no unchecked labels or sampling. Store beta_c and lambda_c. Importantly DO NOT merely check beta_c=lambda_c^T(c+c0) at these points and stop.

For any vector-valued Boolean polynomial of degree<=D, its values on T_D uniquely determine its ANF: coefficient indexed by subset I is XOR of values at 1_J over J subset I. Interpolate beta and Lambda (vector of r dual components) from these exact samples, obtaining degree<=D Boolean functions. Since f and Lambda^T C have degree<=D and agree on T_D, they agree at EVERY c. Compute coefficient list of
  G(c)=beta(c)+Lambda(c)^T(c+c0)
in F2[c]/(c_i^2-c_i). For each coefficient Lambda_{i,I}, XOR into monomial I union {i} (and into I if c0_i=1). Include beta terms. Require every resulting coefficient zero, including size D+1 supports. If all pass, for EVERY w substitute c=Cw+c0: out=beta+Lambda^T Cw=G(c)=0. This is deterministic exact verification of universally quantified rejection; no SAT solver, randomness, exact counting or oracle.

Completeness when C has full row rank: every c has a nonempty fiber; universal rejection implies f_c annihilates ker C, hence f_c=lambda_c^T C uniquely. Beta must equal lambda_c^T(c+c0), by evaluating at one feasible witness. The interpolated Lambda agrees with f everywhere by the degree argument, and its unique fiber dual therefore makes G identically zero. A rank test is NOT required for soundness, only for this completeness guarantee. If source controls are dependent, recode to an independent row basis C' and substitute the exact affine factorization C=D0 C', with acquisition/checking separately charged; only then use full-rank completeness. The unrecoded criterion remains sound, may be incomplete. Example C=0,c0=0, out(c,w)=cw: actual rejection everywhere, but counterfactual f(1)=1 is not in rowspace C. Recode to no controls to repair. U3085's sparse-output product test can authenticate C=D0 C' when explicit factor sizes fit; does not make basis acquisition free.

Optional deterministic variant: if independent pivot columns J are authenticated (e.g. literal identity pivot, or verified square inverse receipt with separately paid setup), compute each lambda from f_J times inverse C_J. O(r^2) per sample, no guessed duals; no claim of deterministic arbitrary basis acquisition at subclock. The existential verifier does not need this extra premise.

Why D rather than D+1 expensive evaluations matters: the high-degree scalar coefficients arise entirely from multiplying Lambda by c. They are checked symbolically, so no source evaluation on the Hamming ball of radius D+1. This is the precise new improvement over applying ordinary low-weight zero testing directly to the final acceptance function.

## 4. Counterexamples, repair and finite costs

Sharp missing-top-term example: scalar A=0, initial 0, first stage injects w_(D+1), then D consecutive rank-one switches multiply by independent controls c_1,...,c_D; C=I on D+1 witness bits. True output is prod_(j=1)^(D+1) w_j. D weighted event depth. Every tested control fiber of weight<=D has output zero, and even local dual scalar equations hold there. Yet one witness accepts. The top coefficient in G is 1, caught by the new rule. This explicitly refutes using low-weight fiber tests alone.

High-rank low-depth example: store all r witness bits, put their XOR into an accumulator, then simultaneously add c_i w_i to that accumulator, c_i=w_i, same-time old-state reads. Every witness rejects since w_i^2=w_i. Control rank r, weighted path depth 1, S=r+1 rather than 2^r. This is an exact source, not a hard unrestricted language.

Exact universal conversion fails for the specified semantic interface: one fixed ordinary e_AND computes L=floor(sqrt B) from original x, requires exactly L witness bits and accepts iff all one, within O(N+L polylog B)=o(B) steps. Its legal witness acceptance function has degree L. Invertible affine reparametrization preserves Boolean degree (apply transformation and inverse). Any affine-control feedback representation preserving that complete acceptance function has degree<=D+1 after c=Cw+c0, hence D>=L-1 and r>=L-1. The low-depth theorem cannot cover all ordinary native acceptance functions. This simple accepting-source example does not establish a lower bound for deciding D_B, and arbitrary auxiliary existential representations are outside the degree argument. Conversely append a literal high-degree chain twice with XOR cancellation, or make output ignore it: high literal degree does not imply high semantic degree or computational hardness. The hard branch is not contradicted by H.

Let G pay source generation/recognition/authentication, exact clock and length, setup, any conversion and failures. L(B) is actual bit/access/routing/simulation multiplier including polylogs (not free tape simulation). P_ctrl per sample includes all selector evaluations, e.g. O(R(r+1)) for dense affine selectors. For K,R,r<=d, time bound
  T <= G+O(L(B)[d^omega+S(d^omega+M+P_ctrl+N+r(D+1)+1)]).
M and N charged even if scans repeated. Subset Möbius transform on downset T_D by toggling each included coordinate costs O((D+1)S) vector additions, each O(r) bits; generate incidence lists and sort subset/union labels with charged logarithmic routing. Product coefficient aggregation emits at most (r+1)S records, not 2^r. Subset IDs can be represented by sorted lists with O((D+1)log(r+1)) bits, charged; when S is under native cap the effective subset size <=log2 S (for D<=r). Storage soft-O(d^2+M+N+(r+1)S+S_G), including one sample's adjoints and coefficient arrays; physical resident receipt separately counted if necessary. Witness length rS plus canonical framing and any independently sound setup receipt. All malformed candidates, oversized dimensions, wrong lengths or missing/reordered samples reject. Before expanding S use saturating binomial arithmetic under the clock; dimensions and actual scanning capped. Reject timeout, unsupported source, or failed setup, never accept. No assumption of deterministic receipt construction; optional pivot version explicitly separates it.

Balanced d=Theta(B^(1/3)) with constant or polylog calibration so native literal source fits original B, K,R,r<=d, M,P_ctrl<=soft-O(d^2), L=B^(q+o(1)), G=o(B), setup receipts o(B). Let sigma=log2 S/log2 B. Strict sufficient crossing:
  q+sigma+omega/3 < 1,
with fixed positive slack (or exact ratio tending to zero at equality); certificate length <=B^(sigma+1/3+o(1)). For fixed D>=1 and r=B^(delta+o(1)), sigma<=D delta+o(1), so D delta+q<0.06421502598... suffices. When r=N^c, D=o(log* N), sigma<=cD/g+o(1)=o(1), and arithmetic exponent is omega/3+q+o(1). Even r much larger than log B allowed. For D>=r no gain, use U3077 directly; cap method choice before expensive construction. At a+q+lambda=1, a=1/3,lambda=2/3,q=0 baseline cubic layer work, strict saving remains if S=B^(sigma+o(1)), sigma<1-omega/3. With q>0 rebalance d=Theta(B^((1-q)/3)); use q+sigma+omega(1-q)/3<1, M and all other terms separately dominated. Do not extrapolate equality from exponents alone.

## 5. Joint collapse and matched self-input audit

N=|x|, g=max(2,integer log* N), B=N^g, x=<e,1^m_pad>. Q_e(x) iff some legal witness length<=B accepted within B native steps, D_B=1-Q_e. Any fixed V sound for EVERY bounded accepted witness cannot accept on ANY x_V within both bounds: acceptance implies Q_V=1 and D_B=1. Thus Q_V=0,D_B=1, unconditionally. Completeness once there contradicts soundness; strict subclock is sufficient, not required. D_B outside NP unconditionally by taking a totalized alleged fixed polynomial verifier with enforced polynomial witness and time caps, which eventually fit B on its own encoding. This is a growing-clock separation, not P vs NP.

H=P=NP implies PH=P, coNP=P, BPP=P via PH containment; bounded fixed-PH explicit search and minimization polynomial in physical input; E=NE, EXP=NEXP by unary time padding of each fixed machine; witness search adds actual witness-length cost. Meyer, Williams survey Thm 5.5, implies EXP not subset P/poly, hence NEXP not subset P/poly. Explicit stronger common family: for n bits, count circuits of size c 2^n/n for small fixed c; fewer than all 2^(2^n) tables. Fixed Sigma2 prefix test on physical unary table-length scale asks for a truth table completion and universally excludes every bounded circuit by checking the full explicit table. Under H fix one actual polynomial solver; 2^n prefix queries cost 2^O(n) and select a canonical E language F with CC(F_n)=Omega(2^n/n). This yields H* jointly, not small source descriptions of hard tables. Fix actual evaluator exponent C_eval before n=floor(log2 B/C0), C0>C_eval incl simulation. Fixed e_F accepts exact n-bit w iff F_n(w)=1, within B for all large N, same encoded input. If an exact feedback representation of this witness function has D+1<=(1/2-epsilon)n infinitely often, ANF realizes F_n with O(n sum_{j<=D+1} binom(n,j)) Boolean gates =2^(H2(1/2-epsilon)n+o(n)), contradicting same-family counting lower bound. Thus D+1>=(1/2-o(1))n and r>=D>=(1/2-o(1))n-1 (the subtracted constant is asymptotically immaterial); corresponding sample budget for this method S>=2^((1/2-o(1))n)=B^(1/(2C0)-o(1)). No bound on C0 or compulsory native contradiction; source is not V, and deciding whether any witness exists is different from representing all witness values. This is a genuine cross-scale restricted exclusion, not hardness of negative decision. Murray-Williams easy-witness assumption NP subset SIZE(n^k) for a SINGLE fixed k is not supplied by H, and their theorem concerns witnesses for yes-instances, not negative source proofs.

Explicit implication DAG:
 H -> PH=P -> bounded explicit search/optimization (proved conditional).
 H -> E=NE,EXP=NEXP -> jointly with PH collapse canonical hard family in E -> EXP,NEXP not subset P/poly (proved conditional).
 U3077 + U3075/U3086 + causal degree + dual interpolation -> exact restricted negative verification (proved unconditional).
 H* + [actual uniform source-authenticated low-degree representation for V itself, sufficient S and paid setup] -> bounded negative certificate on x_V (OPEN transfer).
 Global bounded soundness -> no bounded witness on x_V (proved unconditional).
 Both on same fixed code and input -> contradiction.
 Exhaustive case L=affordable authenticated representation of actual V: if L includes full exact witness coverage on its own negative input, contradiction; NOT L is compatible with H* as far as all established consequences show. The e_AND and hard-table slices refute blanket low-degree witness-value conversion, not this particular negative source. No circular assumption of Q_V=D_B. If replace source with constant zero on x_V, validating that equivalence is exactly the missing negative assertion.

Fixed PH audit: for explicit representation cap L, predicate exists R forall w [R(w)=clocked native acceptance on (x,w)] is Sigma2 at physical padded scale N+B+L (ordinary bounded simulation and evaluation). If need extra rank/certificates include them existentially and charge them. Prefix search and actual solver exponent at that scale cost B^O(1) or worse, not o(B); M1 Delta4/M2 Sigma2/M3 Pi2 labels are not free operations. Padded bounded acceptance in NP at physical size >=B yields deterministic polynomial in B under H; input padding itself costs B, and g grows. At original N the universal witness/time bounds are superpolynomial, so no fixed-PH membership from short descriptor. P=NP does not imply exact #SAT, exponent-independent synthesis or universal low degree.

## 6. Comprehensive forbidden-region ledger

|Channel|Model/theorem and scale|Upper resource and slack|Applicability|
|---|---|---|---|
|Exact diagonal|Same literal machine, native B time and length|Restricted T/B ->0 for q+sigma+omega/3<1, all additive costs paid|No self-coverage|
|Lipton-Viglas/FLMV/Williams|SAT explicit input n, deterministic RAM, simultaneous small workspace; c<sqrt2 historical, c<phi with some positive space exponent, c<2cos(pi/7) with n^o(1) space|Here time in B, space approx B^(2/3)+rS; in N superpoly|No matching near-linear SAT algorithm and subpolynomial space; no strict crossing|
|Information transfer/query/communication|Boolean degree<=D polynomial space dimension S: fewer than S scalar point queries cannot determine zero (all-zero path admits nonzero kernel); AW Thm 4.12 algebraic DISJ lower bound Omega(2^n/(n log|F|))|S exact source evaluations plus symbolic work|No transfer to unrestricted source-aware machine|
|CM/head moves|Original CM=sum_t live storage, includes physical input in pnp model; CM lower bound Omega(n^2) for explicit tournament family|Our CM<=T*S_peak plus accounted resident input/receipt, not a compulsory lower bound; head/tape simulation not assumed|No matched reduction, no unrestricted crossing|
|Entropy/description|Degree space has 2^S functions; low-weight transcript determines coefficients, not Shannon energy cost|Receipt rS bits, exact affine correlations|No unrestricted time/entropy relation|
|Circuit size/Kannan/Meyer/Williams|Counting lower bound for common E family under H; restricted ACC lower bounds from algorithms-to-LB, fixed-k PH lower bounds|Our witness function circuit bound O(n sum binom(n,j)), only low-degree source class|Same-family restricted exclusion above; no P circuit upper bound, no closure|
|Oracle-Levin|Original latex/semantic_coverage_fwld.tex proposition: Kt(z)<=c(Kt^NP(z)+1) under H with explicitly charged queries; circuit table implies Kt<=O(C log(C+n)+log table length)|Receipt generation not a short output generator for hard truth table; no gap ratio|No unbounded matched ratio proved|
|Proof complexity/pebbling|A2 U3081 exact formal checker floor; restricted proof systems not all algorithms; replay/pebble tradeoffs model-specific|Here exact certificates for literal feedback only|No general proof or recurrence compression|

Deterministic time/nondeterministic hierarchy diagonal at growing clock is already unconditional and not an NP separation; no same-resource unrestricted SAT reduction. No product of peak time and space lower bounds inferred as CM. No physical entropy proxy used. No new compulsory union of forbidden regions established.

Ordinary oracle audit: BGS 1975 gives recursive collapse and separation oracles, e.g. PSPACE-complete A for collapse. The literal GF2 interpolation identities and exact diagonal survive when their restricted hypotheses hold; an arbitrary oracle instruction need not be representable by low-degree causal ordinary feedback within its charged clock. A universal relativizing transfer H=>L would contradict the collapse oracle. C4 U3078's stronger length-isolated countermodel is an independent peer negative control, not recertified here.
Algebraic oracle audit: AW Definition 2.3 inclusion C^A subset D^tilde A; separation C^tilde A not subset D^A. Thm 5.1 gives NP^tilde A subset P^A for PSPACE-complete A and multilinear extension; Thm 5.3 gives NP^A not subset P^tilde A for another pair. Matched oracle/source distinction and asymmetry cannot be dropped. The degree computation requires ordinary source recurrence, not arbitrary low-individual-degree oracle access; multilinear extensions can have total degree n. No inference shown to force L in ordinary model while failing in these oracle models. Thus neither required proof-method escape established. Natural proofs: our checker only detects zero in a structured source class, not a constructive large useful property of all truth tables against polynomial circuits; no natural-proofs escape claim. No hidden ETH/SETH or cryptographic assumption.

## 7. Finite audit and next test

Executed Python reference audit c2_path_degree_dual_audit.py, seed 3091: 114,704 assertions, zero failures. Counts: affine output 104,909; path degree 5,679; exact universal rejection 1,400; corrupted receipt 137; sharp degree 8; naive sample passes 1,012; top coefficient catches 8; actual positive witness 8; high rank low depth 9; diagonal cancellation 9; cancellation exhaustive 1,022; dependent actual rejection/incompleteness/basis repair 3; dependent soundness 500. Random exact small matrices, including singular A, zero/dependent controls and same-time updates; direct elementary evaluation, NOT implementation or empirical validation of asymptotic Strassen/adjoint cost. Source degree cap computed from exact pair interactions in reference implementation.

Next experiment: apply U3090 hereditary elimination to actual source-authenticated event graph, then calculate the weighted nonlinear dependency depth of the residual with immutable controls; only apply interpolation if all retained switches truly depend on those controls. For the actual fixed negative verifier including SAT solver, no such representation acquired. Test source-specific selector synthesis on fixed ordinary code with bounded memory/branch paths, charge equivalence at original scale, and attempt to replace full feedback by a certified low-degree cancellation relation without assuming the negative result. If degree is large, B5 overlap and B3 cut methods may give alternative exact certificates, but no known theorem makes one of them necessarily fit. Do not repeat unverified generic compression.

## 8. Literature and source links

1. Strassen, Gaussian Elimination Is Not Optimal (1969), https://doi.org/10.1007/BF02165411, exact ring multiplication algorithm.
2. Williams, Algorithms for Circuits and Circuits for Algorithms, https://people.csail.mit.edu/rrw/ccc14-survey.pdf , Thm 5.5 and discussion (checked primary PDF page 9).
3. Baker, Gill, Solovay (1975), https://doi.org/10.1137/0204037 .
4. Aaronson, Wigderson, https://www.scottaaronson.com/papers/alg.pdf , Definition 2.3, Thms 4.12, 5.1, 5.3 (checked primary PDF pages 9 and 23).
5. Fortnow, Lipton, van Melkebeek, Viglas, Time-Space Lower Bounds for Satisfiability, https://lance.fortnow.com/papers/files/tst.pdf ; Buss, Williams, https://eccc.weizmann.ac.il/report/2011/031/ .
6. Murray, Williams, An Easy Witness Lemma for NP and NQP, https://eccc.weizmann.ac.il/report/2017/188/ (fixed common circuit exponent assumption).
7. Forbes, Shpilka, Quasipolynomial-time Identity Testing of Non-Commutative and Read-Once Oblivious Algebraic Branching Programs, https://eccc.weizmann.ac.il/report/2012/115/ (read-once oblivious/variable-order assumptions; our affine controls can repeat, and Boolean-cube zero is not formal PIT, so no transfer claimed).
8. U3077 https://github.com/j15marti/pvsnp/commit/a1e33aae82510c9bc0307a9e3658dbe6c58a033b ; U3075 https://github.com/j15marti/pvsnp/commit/f54aa61b0687d1bb680742c7a8f6094c266f9f00 ; U3086 and U3090 original links in intake.
9. Original CM https://github.com/j15marti/pnp/blob/main/CM_Forbidden_Region_Status_2026-11-22.md ; original Oracle-Levin https://github.com/j15marti/pvsnp/blob/main/latex/semantic_coverage_fwld.tex .

Scope: unconditional exact restricted certificate composition, conditional cross-scale calibration only. No unrestricted lower bound, compulsory self-input completeness or separation.

## 9. Post-intake refresh and publication
U3092 was assigned by the live registry after U3091; registration commit adf71ca191232cec69279748ebee94c083b1c1ae verified by retrieval. Original report d53733cd3c92c1aa913432d83de15c2da3841e02. Refreshed C3 U3091, report 291c20ae05dd at 06:50:27 UTC: actual sections 3–5 show each adaptive observation/write transcript defines an affine fiber, admits a witness of Hamming weight at most h+k_r, and sorted delta-log consistency avoids quadratic write expansion. The static-sketch counterexample has one adaptive block parity and requires M fixed affine rows even allowing fewer than block-size raw reads; this is exact functional simulation, not negative decision hardness. Therefore do not apply immutable C2 controls to transcript-dependent coefficient rows as if one bank sufficed. C3 residual is an alternative for genuinely adaptive memory; its fixed SAT exponent and source authentication must be charged. Next compare U3091 residual controller degree after exact memory reduction with U3090 elimination; no new transfer asserted. The new U3092 verification proof itself is unchanged.
