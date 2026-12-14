# C2: Weighted signed-bucket prediction and address diffusion on the literal PCP progression

UTC identifier 2026-12-14 13:48:02. P versus NP OPEN. Unconditional finite representation bounds and collapse-dependent diagnostic application, not a separation or literature-priority claim.

## 1. Intake and target

Read current AGENTS.md, unified coordination directive, relevant registry entries and tail through U2527, original U2184/U2260/U2268/U2271/U2275/U2276, U2412, U2513 and recent U2527 (targeted portions), historical pnp U1063 (charged-channel accounting only), shared PIAC library note sections 1–4 and operative audited statements. Not an archive-wide recertification. U2513 weak-hard kernels have distinct seeds, but possibly repeated physical addresses. We now quantify the address diffusion required for such a kernel to defeat small deterministic predictors, using signed bucket dictionaries, without the SAT penalty in the final same-H low. U2527 studies score Fourier mass; this result studies the address marginal of adversarial trace distributions, not global Fourier rank.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2467 https://github.com/j15marti/pvsnp/blob/a11cca0ee808bc748d88df858dd5b81721567962/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-14_095108Z_pcp_seed_capped_smooth_margin.md
- U2513 https://github.com/j15marti/pvsnp/blob/d415aecc944276508135d8d42c206d5e098a99a9/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-14_124625Z_distinct_seed_weak_hard_kernel.md
- U2527 https://github.com/j15marti/pvsnp/blob/8c9d0557de7c81c9eddd052c2e7d6d554b3a50af/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-14_134201Z_fourier_heavy_span_conditional_completion.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Primary literature: Carter-Wegman, Universal Classes of Hash Functions, JCSS 1979, Proposition 9 p151 (image inspected), https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/7/36891/files/2020/10/CarterWegmanJrCompSci1979UniversalHashClasses.pdf ; Alon-Babai-Itai, J Algorithms 1986, Proposition 6.3 p576 (image inspected), https://web.math.princeton.edu/~nalon/PDFS/Publications2/A%20fast%20and%20simple%20randomized%20parallel%20algorithm%20for%20the%20maximal%20independent%20set%20problem.pdf ; Ben-Sasson-Goldreich-Harsha-Sudan-Vadhan, Short PCPs Verifiable in Polylogarithmic Time, Definitions 2.2–2.3 and Theorem 2.5 pp4–5 (images inspected), https://people.seas.harvard.edu/~salil/research/polylogPCP.pdf . Classical universal hashing, fourth-moment interpolation, finite minimax and Hoeffding credited.

## 2. Signed bucket prediction (unconditional finite theorem)

Let D distinct L-bit addresses carry consistent labels y_j in {-1,+1} and arbitrary nonnegative weights w_j summing to 1 (aggregate repeated occurrences). Let B=2^d, d>=0. There exists an ordinary deterministic predictor of form

    P(j)=sigma(j) tau[H(j)]

where H is a binary d-by-L linear map, sigma is a sign obtained from one bit of a cubic polynomial over GF(2^L) (use L>=1 and a fixed irreducible polynomial), and tau is a B-entry sign table. It achieves correlation C=sum_j w_j y_j P(j) at least

    (1/sqrt(3)) E_H sum_b sqrt(sum_{j:H(j)=b} w_j^2).

More explicitly there is ONE predictor with correlation at least the maximum of the following bounds:

    (i) W_T / sqrt(3(1+(|T|-1)/B)) for ANY nonempty subset T,
        where W_T=sum_{j in T} w_j;
    (ii) Q^(3/2) / sqrt(3[U+(Q^2-U)/B]),
        Q=sum_j w_j^2, U=sum_j w_j^4.

The same predictor can achieve all the displayed lower bounds because the common expectation bounds each. Agreement is (1+C)/2. In particular for equal weights or taking T=all, C >= 1/sqrt(3(1+(D-1)/B)).

Proof. Choose the matrix H uniformly at random (collision probability 1/B for each distinct pair, including zero address), independently of uniform cubic field coefficients. Evaluation at at most four distinct field points gives independent uniform values by Vandermonde interpolation, so the extracted signs are 4-wise independent and fair. For fixed H let X_b=sum_{j:H(j)=b} w_j y_j sigma(j). Choose tau_b=sign X_b, arbitrary if zero. Then C=sum_b |X_b| exactly. Put Q_b=sum_{H(j)=b} w_j^2, U_b=sum_{H(j)=b} w_j^4. E_sigma X_b^2=Q_b and E_sigma X_b^4=3 Q_b^2-2 U_b. Hölder yields E|X_b| >= Q_b^(3/2)/sqrt(E X_b^4) >= sqrt(Q_b/3); empty buckets give 0.

For any T, sum_b sqrt(Q_b)>=sum_b sqrt(sum_{j in T,H(j)=b}w_j^2)>=sum_{j in T}w_j/sqrt(n_{H(j),T}), with n_{b,T} the distinct T-address count in bucket b. For j in T, E_H n_{H(j),T}=1+(|T|-1)/B. Jensen for x^-1/2 gives (i). Alternatively Q=sum_b Q_b <= (sum_b sqrt(Q_b))^(2/3)(sum_b Q_b^2)^(1/3) by Hölder. E_H sum_b Q_b^2=U+(Q^2-U)/B, so Jensen gives (ii). Average over H,sigma to choose ONE concrete table and both hash seeds. QED.

Physical encoding: H requires dL bits, cubic coefficients and field polynomial O(L) bits. Ordinary field multiplication/reduction uses O(L^2) Boolean gates per multiplication; Horner needs constant many. Table implemented as a binary multiplexer tree of O(B) gates, NOT an oracle/table pointer. Complete gate/port/wire encoding bounded by O((B+L^2+dL+1) log(B+L+d+2)) bits with fixed ordinary gates. B can exceed number of addresses but then the bound is not a saving. Labels need not have any algebraic structure. No contradictory labels at a repeated address: the trace reference is static. No probabilistic claim about the final predictor. All chosen objects are fixed before verification challenge.

If every such predictor has agreement <1/2+2gamma, then for ALL nonempty T:

    W_T < 4 gamma sqrt(3(1+(|T|-1)/B)).
    D > 1+B(1/(48 gamma^2)-1).
    Q^3 < 48 gamma^2 [U+(Q^2-U)/B].

For the original minimax hard distribution with threshold 1/2+gamma, replace 4gamma by 2gamma and 48 by 12. These are actual necessary address marginal diffusion bounds, not seed-count statements.

## 3. Fixed PH predicates and costs on explicit batches

For a supplied bank of K actual distinct seeds, complete accepting transcripts and one selected occurrence per seed, verify consistency by replay and sorting by physical addresses. Define HASH-AGREE(m, bank, 1^B, rational theta): exists physical H, irreducible field polynomial, cubic coefficients and B table bits with agreement >=theta on all selected labelled occurrences in the aggregate threshold sense. This is one fixed NP predicate: use exact integer counts (weights uniform on occurrences; rational weights also allowed with their full bit encodings), polynomial-time irreducibility test over GF(2), actual replay and explicit hash evaluation. Invalid banks reject. A candidate is allowed to fail some occurrences, not to alter their labels. The output object has O(B+L^2+dL) gates as above. Prefix extension stays NP. Given a legal explicit bank, the mathematical lower bounds guarantee YES at corresponding thresholds (use a rational threshold below the proven bound). Under marked collapse fix the actual ordinary polynomial prefix algorithm with exponent c before scales. For full input U0=soft-O(K*polylog M+B), search at most O(B+L^2+dL) prefix bits and pay soft-O((B+polylog M)*U0^c) time, workspace <= time, then pay physical circuit output. This is not a descriptor-scale search or a proof of compactness on arbitrary banks. Existence of the global high root does not require efficient acquisition.

For a hard bank for ALL ordinary deterministic <=s-bit predictors, BAD(bank) asking for an ordinary deterministic circuit with accuracy >=theta is NP (no one-sign receipts). Therefore hard-bank+consistent-trace prefix extraction belongs to fixed Sigma2 on physical unary caps, one lower than U2513's unrestricted one-sign version. Fixed ordinary evaluator exponent c2 yields time soft-O(U0^(c2+1)) for extracting the full bank with s and K physically charged. This does not compress its labels below their cap. It does not imply exact #SAT.

## 4. Actual U2412/U2260 transfer; marked contradiction

Assume P=NP. Fix actual ordinary explicit QBF2/Circuit-SAT algorithms and the fixed source-correct local PCP V of literal U2412 (via the efficient PCP theorem for the E descriptor language after full physical Q1 generation and decision), plus actual NP/Sigma2 prefix algorithms and their finite exponents. No membership on binary m inferred. Retain the exact U2184 physical source M=m^(A+o(1)). Choose rational scales afterward: B=M^(b+o(1)) a power of two, gamma=M^(-g+o(1)) dyadic in (0,1/8], with b>0,g>=0, b+2g<rho<delta/A and A*rho<beta<1<A. All codes fixed before m varies. The high H is literal U2412: root v contains a capped ordinary one-sign circuit B_root and additive shift generators (complete encoding M^(rho+o(1))). It universally replays the actual shifted amplified V paths with hypothetical replies and valid claimed-one receipts; it accepts on any accepting hypothetical replay or invalid claimed-one witness, else z selects an actual claimed-zero occurrence and authenticates a genuine B_root witness. Every branch and port charged. Pointwise exactness: first divergent actual address of an accepting path is a false claim; if all true paths reject, actual transcripts and true positive witnesses defeat every z. Same source, same matrix, fixed caps.

Low L uses the original frozen matrix, source/code guard and canonical-zero witness trial (only a SOUND underapproximation for arbitrary nondeterministic roots): on each actual u perform mandatory validation and immediate checks; otherwise enumerate all actual reached claimed-zero occurrences and evaluate B_root(j,0...0) with legal witness padding, accepting iff one passes. Every accepted result gives actual z, even for malicious roots. For deterministic zero-witness roots L covers every actual u of a winning v exactly. Common c is empty. All O(polylog M) circuit evaluations, shifts, address arithmetic and source access paid in the same ordinary realization. f=kappa=alpha=q=rho with strict cap slack, e=max(delta,A*q) including the U2184 external m^delta padded v. High's own complete root choice cap M^rho, not that external padding. No SAT-exponent factor is necessary for this particular low, unlike the exact all-root low in U2513.

For any perfect reference proof P*, consider nonempty actual accepting reference traces and seed-capped distributions mu on their genuine occurrences, each seed marginal <=8/N where N is the number of nonempty uniform seed strings. Aggregate the address marginal, preserving static labels. SUFFICIENT ACQUISITION: for EVERY such mu there is a subset T of distinct addresses with mass W_T and

    W_T / (2 sqrt(3(1+(|T|-1)/B))) >= gamma

(or half the moment bound (ii) >=gamma). Then signed-bucket deterministic features achieve weak margin gamma on every mu. By U2467/U2513 finite minimax and majority, a distribution over the finite predictor class gives margin gamma at every occurrence on all but <=N/8 seeds; J=smallest odd integer >=ln(8h)/(2 gamma^2) iid features have probability <=1/8 of any wrong reference answer on the remaining seeds. Adaptive first discrepancy implies one fixed majority scores >=3/4, including zero-query seeds. Its complete ordinary deterministic encoded size soft-O(J*(B+polylog M))=M^(b+2g+o(1)) < M^rho. Install that circuit in actual H with its genuine shift cover; zero-witness L covers all challenges of that one root. There is no free proof access or output of an exponential transcript table.

On actual final-pair progression (L,complement H), U2260 gives D'<=H<=1-D', hence D'=0 and Q1 FALSE. A deterministic capped proof of score >=2/3 would force D'=1, so none exists on that progression, even if a nondeterministic winning root is present. Thus for EVERY perfect reference there is a capped hard mu violating the sufficient concentration condition, and satisfying ALL inequalities in Section 2 with threshold gamma. If N=0 the constant proof succeeds, impossible here. This is an address-level necessary condition on actual missed deterministic acquisitions, not a statement that H=0 for canonical-zero low.

For an explicit finite kernel apply U2513's Bernoulli thinning proof to the class of deterministic <=s-bit circuits (s bounds all signed buckets and constants, s=M^(b+o(1)) with enough polylog slack). The deterministic majority fits the same cap rho. For t=ceil(128(s+4)/gamma^2) and N>=8t it gives K=(1+/-gamma/4)t distinct seeds with one consistent selected address each, all capped deterministic circuits scoring <1/2+2gamma. If N<8t direct positive-address lookup on the reference traces fits M^(b+2g+o(1)) and succeeds, impossible on that progression. Thus every sufficiently large actual progression member has the finite address-diffuse sample, with K=M^(b+2g+o(1)) and D>1+B(1/(48gamma^2)-1); same subset/moment inequalities. K and D share the exponent b+2g (gamma<=1/8), not merely a distinct seed count. The kernel extraction predicate is Sigma2 as above; no concrete large kernel computed.

END marked contradiction. Missing: prove the sufficient concentration OR some other source-specific predictor for every capped mu on required FALSE sources. The algebraic local structure of BGH+05 gives polylog replay and randomness log T+O(loglog T); it does not bound the address marginal of arbitrary adversarial mu at these fractional scales. T includes the real explicit QBF2 evaluator and is not a subunit bound. The address-based sufficient condition essentially needs a power saving in relevant support relative to M; universal hash by itself cannot give it. No general lower bound on PCP proof circuits, SAT or unrestricted machines.

## 5. Adversarial tests and generic limit

(a) Add a mandatory test of one uniform random auxiliary address from a fresh D0-bit region, requiring its bit to be zero, independently of actual V. This preserves source soundness and perfect completeness. On any perfect reference, the uniform distribution on enlarged seeds with the dummy occurrence selected satisfies the seed cap and has uniform address marginal on D0 addresses, so W_T=|T|/D0. With D0=M^(2+o(1)), B=M^b and b+2g<rho<1, the largest subset lower-bound expression in Section 4 tends to zero faster than gamma; the moment bound does too. This refutes deriving the concentration criterion merely from succinct address generation and perfect completeness. All dummy labels zero, so a constant predictor escapes. This modifies the verifier, not the source Q1, and is not a counterexample for literal V.

(b) For D distinct addresses with independent fair random labels, any fixed ordinary one-sign or deterministic <=s-bit circuit has agreement >=1/2+2gamma with probability <=exp(-8D gamma^2). Union bound over fewer than 2^(s+1) encodings yields a label table defeating all circuits at D=ceil((s+2)/gamma^2). This demonstrates near-sharpness of the generic address-count floor up to physical polylog overhead, not an acquired succinct source. The arbitrary label table must be fully paid; appending such a table does not establish a microscopic uniform local verifier.

(c) Dropping sigma is not generally safe: with one bucket and balanced labels an unsigned constant table has zero advantage. The signed family still has the stated bound.

## 6. PIAC assessment

If a genuinely source-correct canonical PIAC PCP verifier separately meets the same margin premise at B=n^(b(k)+o(1)), gamma^-1=n^(g(k)+o(1)), with local verifier/address/coin costs subpower, then the deterministic majority of size n^(b(k)+2g(k)+o(1)) gives a paid one-round protocol. Commit the full circuit before randomness; ordinary deterministic evaluation charges the entire circuit and shifts. The shared audited sampling compiler gives E(k)<=2(b(k)+2g(k)), and a sufficient crossing is 2a(b(k)+2g(k))<k for the actual fixed Circuit-SAT circuit exponent a. No canonical source premise obtained and no nonuniform-to-uniform transfer.

## 7. Executed finite audit and next target

Python audit (GF(8), all 4096 cubic sign seeds, all linear bucket matrices for B=1,2,4,8; weighted consistent labels): 162 exact sign marginal checks; 200 weighted full-family means; 1474 subset concentration inequalities; 2846 exact second/fourth moment checks; all passed. Smallest observed mean / cardinality bound 1.417428. Exact rational comparison for squared collision and subset bounds; floating tolerance for displayed cardinality ratio. These are finite abstract tests, not native PCP benchmarks. Code available in conversation artifact; no asymptotic acquisition demonstrated.

Next smallest target: inspect actual BGH+ proof-address maps to bound the mass of hard minimax distributions on structurally repeated blocks (or supply a compact label predictor exploiting actual algebraic values). In particular, require a source-specific improvement over generic distinct-address count, which is nearly sharp here. Fix actual evaluator exponents before scales and retain the original H/zero-witness L progression. No barrier bypass claimed: the finite proof is elementary and the application uses an ordinary PCP theorem under collapse; no independent deterministic FLMV/Williams crossing, CM lower bound, formal proof-assistant verification, or algebrization/relativization bypass.
