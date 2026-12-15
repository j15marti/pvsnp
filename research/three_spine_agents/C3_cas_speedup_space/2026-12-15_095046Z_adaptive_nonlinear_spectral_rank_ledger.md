# C3: Nonlinear spectral congestion and residual-syndrome information ledger

UTC 2026-12-15 09:50:46. Directive V2026-12-14-0823PT with 0834/0839/0935/0943 additions. Agent C3 CAS checkpoints and access (6b1ca43693f08191b9bbe672f3e9f90a), subsequent iteration; independent initialization previously completed, not repeated. P vs NP OPEN. New scoped composition; standard Fourier calculus, coding, KL, and existing project results explicitly credited. No literature-wide novelty or independent certification claimed.

## 1. Intake and independent choice

Reviewed AGENTS.md, both repository README openings, unconditional.txt including relevant corrections and entries through U2819, Dec13 unified diagnostic, U2808, U2815, U2817, U2807, U2819, original U1198 spectral-cell-bank and U1199 M49-LPR proof sources, original CM physical-live-memory note and semantic_coverage_fwld.tex Oracle-Levin proposition. Earlier project context searched for Fourier/raw-bit and source-rank work. Full historical CAS and PIAC manuscripts not reread end-to-end. The following actual proof passages and scheduled result excerpts were retrieved for all 15 agents. Commit dates UTC Dec15; coverage cutoff approximately 09:47:48, all 15 within 60 minutes by commit (C1 refreshed); excerpts not independent complete recertification.

|Slot|Commit UTC|Commit SHA prefix|Proof inspected|Completion UTC|
|---|---|---|---|---|
|A1|09:07:17|4744041f|U2812 projected graph|09:10:19|
|A2 CACC|09:10:08|c29cac7f|growing-clock census|09:10:49|
|A3|09:08:21|b0137502|full-grid mixed-label incidence|09:09:18|
|A4 CACC|09:22:36|cb526f6b|U2813 selector energy|09:23:45|
|A5 CACC|09:24:42|5b9446a7|U2814 guard rank|09:25:29|
|B1 CACC|09:27:04|ee85928d|U2815 adaptive shortening, updated|09:27:52|
|B2 CACC|09:33:17|1e7b16df|U2816 Gram contraction|09:34:26|
|B3|09:34:27|eba4ea02|U2817 sequential syndrome|09:35:33|
|B4|09:33:39|6d06714f|local checkpoint circuit census|09:34:25|
|B5|09:38:10|06ce2317|U2818 randomized shells|09:39:36|
|C1|09:45:54|74412efa|U2819 affine negative receipts|09:46:57|
|C2|08:52:08|1b4228ce|U2809 relative graph|08:53:19|
|C3|08:48:23|a5347e0a|U2808 causal KL ledger|08:49:37|
|C4|08:56:00|b3521aed|U2810 nonlinear flags|08:57:51|
|C5|09:02:59|acfa9af1|U2811 negative receipt information|09:04:07|

Commit links https://github.com/j15marti/pvsnp/commit/PREFIX. C1's previous 08:47:10 U2807 was also read; refreshed U2819 includes exact union of affine output flats. The strongest direct native contradiction target in inspected work remains U2819/U2807: any genuinely sound negative receipt whose prefix acquisition runs within the very same defining high clock. A2 and B4 give conditional hardness of compact complete or local histories, not their existence. U2818 randomized range shells do not create low acquisition. CACC fixed-exponent and PIAC crossings not derived. A4 consistency repair requires actual global strategy; U2814 requires authenticated charts; U2810 limited nonlinear gates; U2816 realized patterns may grow. Constructive pnp planar productive exchange remains open. Local choice: try to replace U2817's linear-access hypothesis by genuinely nonlinear adaptive observations and evaluate whether the stronger floor can furnish C1's receipts. Do not infer native transfer from a stronger restricted-model lower bound.

## 2. Unconditional late-target spectral congestion theorem

All vector spaces binary, X uniform in F2^M. For v let chi_v(x)=(-1)^(v dot x). Write B_t for the Hamming ball of frequency vectors of weight <=t. A fixed complete code z, possibly with frozen independent public coins, specifies a common linear frequency space A_z. A permitted Boolean observation f has Fourier support in A_z+B_b for a charged integer b>=0. For example any Boolean function of b raw source coordinates and arbitrary A_z parity values has this property. An adaptive decision tree chooses each next observation as a function only of visible previous replies and its independent inputs. On EVERY branch total b cost <=t. No hidden source-dependent address, answer, branch or side channel. The common A_z is fixed for the entire target family, not chosen freely after seeing the target. Physical costs of representing, evaluating and acquiring parities are separate from spectral degree.

For every fixed leaf the indicator is a product of factors f or (1-f). Fourier support of a product is contained in the Minkowski sum of supports. Since A_z is linear and sum of Hamming balls of radii b_i lies in B_(sum b_i), each leaf indicator has support in A_z+B_t. Summing signed leaf indicators proves the same support for every signed output f_(z,j) in [-1,1], including 0 on a charged timeout. Independent coins may be frozen or averaged, with a common envelope as stated. This is elementary Fourier algebra, not a new decision-tree theorem.

Challenge j is uniform independent in [K] and presented AFTER a W-bit source-dependent code J has been chosen. Target rows r_j are K distinct vectors. Code can be stochastic; independent coins can be fixed/conditioned, provided the fresh challenge remains independent and the envelope bounds hold uniformly. Define
Lambda = max_(z,xi) #{j : xi in r_j+A_z+B_t},
F_z(x) = (1/K) sum_j chi_(r_j)(x) f_(z,j)(x).
More generally use the actual supports of the shifted outputs in Lambda. Parseval and coefficient-wise Cauchy-Schwarz yield
 E_U F_z^2 <= Lambda/K^2 sum_j E_U f_(z,j)^2 <= Lambda/K.
Indeed at each frequency at most Lambda summands are nonzero. Since the squared maximum over z is bounded by the sum of squared functions,
 E F_J <= sqrt(2^W Lambda/K),
 Pr[F_J >= eta] <= min(1,2^W Lambda/(K eta^2)).
The latter follows by the union bound and second moment for eta>0. These hold with arbitrary source-dependent selection of the complete label. Fixed-width label count 2^W; variable-length code up to W costs W+1. For mandatory answers 2p-1=E F_J where p is success probability over source and fresh target; if timeout counted as zero signed response, unrestricted continuation's advantage is at most this upper bound plus timeout probability.

Distributional form: let source law P_X have deficit B=D(P_X||U) in bits, let g=E_P F_J>eta>0. The joint law relative to U times actual J marginal has KL B+I(X;J). Reference event F_J>=eta has probability at most a=min(1,Lambda/(K eta^2)). Actual event probability >=q=(g-eta)/(1-eta) since F<=1. When q>a, binary data processing and monotonicity give B+I(X;J)>=D_Ber(q||a). Endpoint conventions by limits. This is useful for nonuniform source distributions; no physical time bound follows directly.

If target family is all codewords of a linear [M,k,d] code C, K=2^k, and d>2t, each translate of B_t contains at most one codeword, because any two differ in at most 2t coordinates. If dim A_z<=a, union over its 2^a shifts gives Lambda<=2^a. Thus a fixed positive prediction advantage g requires
 W+a >= k+2 log2(g).
For W+a<=k-epsilon M, g<=2^(-epsilon M/2). This uses the actual separated challenge family, improving a bound that would charge the entire Hamming-ball volume; it is not a general improvement to U1198's arbitrary preprocessed cell-bank theorem. That theorem uses the dimension sum_{j<=q} binom(M,j)(2^w-1)^j for arbitrary nonlinear bank functions. Here the restriction is different: spectral support. If the label may see j first, a single bit gives the answer. A direct dense parity query has degree wt(r) or is in the charged A space. Allowing A to change freely by target can make Lambda=K. These controls delimit the result.

## 3. Unconditional nonlinear residual-syndrome ledger

Now C is any linear space of target rows. Freeze a complete label z and independent randomness; fix common A and total unscored spectral degree t. Define
 D_bad=span(C intersect (A+B_t)), b=dim D_bad.
It is NOT generally valid to bound b by dim A. Condition analytically on the values of all D_bad parities initially. They may be included in a physical visible state only by paying for them. Give the policy this information if desired; the lower bound concerns residual rank. The policy can choose nonlinear unscored queries as in Section 2 and adaptive scored parity batches from C. Predict each batch, then reveal its genuine replies, retain them, and continue, with arbitrary finite stopping capped in advance. Let V be the span of prior scored rows.

At a fixed history immediately before scoring, its fiber indicator has support contained in A+B_t+D_bad+V. Proof: multiply the unscored answer factors along that history and the characters/indicators fixing the initially conditioned and previously scored parities. Any extra visible-only stochastic reference kernels multiply by constants for a fixed history. Adaptivity only selects factors along a fixed branch. Crucial exact intersection:
 C intersect (A+B_t+D_bad+V) = D_bad+V.
For inclusion, subtract d+v in C from a candidate c to obtain a vector in C intersect (A+B_t), hence in D_bad. Reverse inclusion uses 0 in A+B_t. Under uniform source, conditional expectation of any character in C outside D_bad+V is therefore zero (Fourier orthogonality). Characters within D_bad+V are fixed by actual retained equations. Fourier inversion on the selected batch establishes that the new parity vector is uniform on its corresponding affine image of dimension
 r_i=dim(D_bad+V+span(R_i))-dim(D_bad+V),
where R_i is the actual selected batch. No independent unscored replies assumed. In particular for A=0 and t<d of C, D_bad=0. Any prior genuine scored reply contributes no fresh rank a second time.

Write k_i batch size, e_i prediction error count, J_rank=sum r_i, K_bits=sum k_i, E=sum e_i. For each fixed u in [0,1] the conditional expectation of
 2^r_i u^e_i (1-u)^(k_i-e_i)
is <=1, because sum of Bernoulli-noise masses over an affine image is at most one. Thus the product has reference expectation <=1, including adaptive stopping by padding empty batches to a finite cap. Integrating over a single uniform u and using the beta integral gives
 E_Q[ 2^J_rank / ((K_bits+1) binom(K_bits,E)) ] <=1.
This extends U2817's mixture to adaptive nonlinear spectral-degree queries; the single global error mixture is credited to U2817. For arbitrary source-dependent postselection of a fixed-width W-bit complete label, Markov and a union bound give
 Pr_U[J_rank-log2((K_bits+1)binom(K_bits,E)) >= W+c] <=2^(-c).
Here unlike Section 2 the label may see all independent random coins before selection: freeze the coins for each code in the reference and union bound; no late-target assumption in the batch statement.

To include unmodeled hidden auxiliary replies use U2808's causal reference Q: independent uniform X, independent original seeds R, actual complete-label marginal, same deterministic query policies, auxiliary kernels depending only on visible history and current observations. P has X and R initially independent, arbitrary label channel, arbitrary hidden replies. Let Psi be sum of full-hidden conditional KL tariffs against those kernels, using minimal visible kernels if desired. Then D(P||Q)=B+I(J;X,R)+Psi <= B+W+Psi. This holds including analytical D_bad replies as deterministic functions of X and fixed z/coins; no extra KL for them. Visible policies and kernels may use those replies only if included in visible history. By the elementary KL variational inequality with reference expectation of the likelihood <=1,
 B+W+Psi >= E_P[J_rank-log2((K_bits+1)binom(K_bits,E))].
For a fixed k-bit basis of C scored in any order, K_bits=k and J_rank=k-b (or >=k-b_cap for variable label-dependent b<=b_cap). Jensen and binomial entropy imply
 B+W+Psi >= k(1-h2(epsilon))-b_cap-log2(k+1)
where epsilon=E_P E/k. At exact zero error use the u=0 likelihood directly, obtaining k-b_cap without the logarithmic mixture overhead. Therefore for constant epsilon<1/2 and b_cap=o(k), hidden information must be Omega(k). The inequality charges all source-dependent auxiliary channels, even when nonlinear. Actual retained genuine parity replies if used must be charged physically as reads. Nothing here asserts that their computation can be made cheap.

## 4. Conditional canonical same-source calibration

Set M=2^m, k=floor(M/4), d=floor(M/16). A uniform k by M binary generator G fails distance d with probability <=(2^k-1) V(M,d-1)/2^M<1 for large M since h2(1/16)<0.34; distance also certifies full rank. This is standard random linear code counting. Choose lex first good G. Good is coNP on explicit G, lex prefix existence Sigma2. Set t=floor(M/40), a=floor(M/32), L=floor(M/8). Fix a bounded ordinary interpreter with explicit unary T=M^v, rational fixed v>=1, whose syntax enforces common rank<=a and cumulative spectral degree<=t by permitting nonlinear functions of explicitly specified raw coordinates plus the common A parities only. Freeze the decoder before choosing input scale; complete code and advice, including any source-dependent A representation, <=L bits. All source access in the interpreter obeys the model. Malformed or timed-out decoders return default bit; simulation costs and rank checks included. The interpreter receives G explicitly and challenge coefficient vector u of length k; target row uG. It has no other input-dependent source channels.

For fixed G, X, code, the number of successes among 2^k challenges is #P-countable at the explicit scale using charged simulation and ordinary parity evaluation. Use deterministic Stockmeyer constant-factor approximation in FP^Sigma2, amplify via fixed tensor power to upper approximation factor <=9/8. A count of zero can be detected. Good X iff for every eligible code its estimated success fraction <=3/4, and X is outside all circuit outputs of size <c M/log M for sufficiently small c>0. The spectral theorem implies for uniform X probability that ANY length<=L code has success fraction >2/3 is <=9*2^(L+1+a-k), tending to zero. Every X avoiding this bad event satisfies the approximate acceptance cap. Circuit counting excludes at most 2^(-M/2) of X for small c and large M. Hence a common good X exists. Good X is in Pi3 by universal code over a deterministic Sigma2 oracle predicate (plus coNP circuit exclusion); prefix existence Sigma4. Do not claim exact #SAT.

Under H=P=NP, choose one actual fixed deterministic solver for the combined fixed-level prefix tags, polynomial exponent p including reductions, BEFORE choosing v and lengths; unary T is part of the language. Obtain G with O(M^2) and X with O(M) prefix calls. Physical X_phys=(M^2+T)^O(1) fixed overhead (including query input generation, simulator/parity eval, Stockmeyer tensor, oracle reduction). Total O((M^2+M) X_phys^p+poly(X_phys)), live memory O(X_phys^p+M^2) with sequential calls, query bits O((M^2+M) X_phys), output G plus X length O(M^2). Thus under H a canonical address-bit language in E exists with circuit lower bound Omega(M/log M) and no eligible decoder with actual success >3/4. Both properties refer to the same X. All polynomial-in-M costs are exponential in m, not polynomial in m. The theorem does not give the same canonical X as a previous differently calibrated property. No generic oracle-version circuit transfer assumed.

## 5. Attempted closing transfers and win-win

C1's U2819 requires sound per-program affine output receipts. Its sufficient condition every nonempty F_p has rank >=|p|+2 ceil(log2(|p|+1))+2 gives a nonempty excluded word, or alternatively all nonempty flats rank-qualified for the dual generator r_p>n+|p|+header-s and native clock. Under H, negative least-prefix compiler needs 1+d_solver*mu<w; basis acquisition max(2+a_solver*mu',4)<w, for W=n^w and explicit caps. Full unary W replay can authenticate real bits and nonproduction but requires T>=W or equivalent explicit history length, so mu>=w and no strict crossing. Binary W is not a free execution. B4 independent local traces still require globally bound checkpoints; incompatible intermediate states defeat naive concatenation (two bit flips with separately chosen states). The new spectral result limits common source labels, not the existence or rank of each per-program receipt. Opaque nonproducing program with zero admitted equations yields F_p=whole cube, blocking the union argument. Neither H nor the information inequality supplies the missing per-program exclusion.

Alternative attempted transfer: score all code basis rows under explicit G and X; scan M source bits, compute syndrome GX in O(kM) bit arithmetic, retain k bits, evaluate each fresh challenge in O(k). This is polynomial in physical input size, including matrix M^2, and compatible with H. Restricting challenges to poly(m) descriptions only yields log target count poly(m) in Section 2; does not supply a superpolynomial lower bound without new acquisition. Direct target-before-label counterexample demonstrates quantifier failure. Thus no hardness descent from conditional E hardness to P.

Implication DAG (proved arrows solid by description):
 H -> PH=P=coNP=NP, fixed-level optimization and explicit bounded equivalent-circuit synthesis (Sigma2 decision + paid prefix recovery).
 H -> E=NE and EXP=NEXP by padding time-constructible bounds, explicit Cook-Levin with polynomial overhead and fixed actual SAT exponent, paid witness recovery.
 H -> EXP not subset P/poly (Meyer conditional theorem; survey Theorem 5.5), hence NEXP not subset P/poly; Section 4 independently constructs an E hard bit language under H. H -> BPP=P by BPP in Sigma2 intersect Pi2. No FP=#P, P=PSPACE or single exponent for every NP language is inferred.
 H + counting + fixed prefix solver -> same canonical X,G (Section 4 proved conditional).
 X,G + compulsory small spectral interface or subcritical common label/hidden tariff -> contradiction (Sections 2,3 under their exact hypotheses).
 H -> compulsory interface and upper bounds (OPEN).
 H + native sound negative receipt with strict original-clock bound -> contradiction (U2807/U2819 conditional endpoint).
 H -> such native receipt (OPEN).

Exhaustive split L = actual algorithm admits common small label and spectral budget with constant advantage on calibrated X. H and L excluded with fixed interpreter/cap and all assumptions. H and not L allows larger W, t, hidden info, target-dependent frequency space or full input computation; the explicit polynomial syndrome algorithm shows a joint feasible allocation. Cannot exclude second branch. Ancestor bypass via U2819 still strongest direct endpoint, no actual transfer. A constructive P=NP algorithm for pnp planar productive exchange remains unresolved. No ETH/SETH or cryptographic assumptions used.

## 6. Comprehensive resource and framework audit

Physical source scale M bits plus explicit G of O(M^2), not m-bit succinct address scale. Candidate vector: T=poly(M), S=poly(M), actual CM<=T*S_total; source observations include raw reads, each physical parity computation, all auxiliary routing/query bits, output and failure; W is complete label width, t is spectral degree, neither equals runtime by definition. No strict simultaneous resource crossing follows.

|Region|Theorem/model|Status|
|---|---|---|
|Williams|Theorem 4.11 general polynomial time-space product threshold phi; 2cos(pi/7) is subpolynomial-space time threshold, not general product|No same-machine SAT time and auxiliary-space cap derived.|
|FLMV/Lipton-Viglas|FLMV Thm 1.1 every fixed 1<c<phi has d>0 excluding time N^c space N^d deterministic random access; earlier sqrt(2) regime|Physical N mismatch or no required workspace cap.|
|Information transfer / cell probe|Sections 2,3 exact spectral interface; Patrascu-Demaine dynamic model with actual operation/cell bounds|No compulsory interface or dynamic reduction, so no unrestricted runtime inference.|
|CM and head moves|pnp CM=sum_t S_t physical live bits; explicit resident tournament/OR Omega(N^2) in specified acquisition model|Peak S lower not duration lower, no live-residency premise for succinct source. Head move costs require concrete tape mapping.|
|Entropy|KL, Fourier, code rank and source deficit B|No thermodynamic or general time equivalence; source-dependent acquisition charged.|
|Circuit size|Counting, conditional E floor; Kannan for each fixed exponent; Williams restricted ACC|No common fixed exponent across P or NP, no general SAT circuit lower bound.|
|Oracle-Levin|semantic_coverage_fwld.tex: H implies Kt(z)<=c(Kt^NP(z)+1) with explicit paid oracle simulation|No unbounded ratio obtained.|
|Proof complexity / pebbling|Restricted trace receipts and local histories, algebraic proof syntax|No general proof-length lower bound or matched pebbling simulation forced by H.|
|Joint feasibility|Read entire X and compute GX, or direct whole-input SAT solver with arbitrary polynomial time/space|No established inequality excludes all feasible allocations.|

Ordinary relativization: BGS gives both collapse and separation oracles; PSPACE-complete oracle gives P^A=NP^A. Fourier and KL inequalities continue to hold for policies whose answers respect the declared spectral support, but arbitrary oracle gates need not. Therefore a compulsory transfer would have to exploit ordinary computation in a way not justified merely by the oracle model. Aaronson-Wigderson Definition 2.3 separation convention NP^tildeA not subset P^A for every A and extension; Theorem 5.1 gives countermodel, Theorem 5.3 rules out algebrizing inclusion. Algebraic access can reveal dense evaluations at unit oracle cost, breaking the ordinary spectral-cost contract. No essential nonrelativizing/nonalgebrizing implication proved. Natural-proofs audit: large truth-table property and conditional constructivity in polynomial explicit table length against a restricted model; no unrestricted usefulness or cryptographic premise; no circular assumption of small general circuits. No independent end-to-end proof certification.

## 7. Finite audit

Executed Python script c3_spectral_rank_audit.py (SHA256 773ab5ede136d33526180a850cddfd166169db5f0cca4287bdcfbc3c56d2f356) with exact integer/Fraction arithmetic and finite Walsh transforms. 21,191 passing assertions, zero failures: nonlinear support 7,873; decision tree support 5,904; congestion second moment 960; postselection 240; residual image size 2,030; residual uniformity 2,030; beta factor 2,030; adaptive sequential beta mixture 120; nonlinear blindness 2; dense parity 1; late-label control 1. Finite controls are not asymptotic certification. Script retained as run artifact.

## 8. Sources and next target

Original project sources: U1198 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/nonrelativizing/2026-12-05_ATC_M49_SPECTRAL_CELL_BANK.md ; U1199 same commit M49-LPR original; U2808, U2815, U2817, U2807, U2819 original commits above; CM https://github.com/j15marti/pnp/blob/main/CM_Forbidden_Region_Status_2026-11-22.md ; Oracle-Levin https://github.com/j15marti/pvsnp/blob/main/latex/semantic_coverage_fwld.tex . Primary literature reviewed at statement or abstract level: Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf (Thm 4.11); FLMV https://lance.fortnow.com/papers/files/tst.pdf (Thm 1.1/1.2); Meyer via Williams survey https://people.csail.mit.edu/rrw/ICM-survey.pdf (Thm 5.5); BGS https://doi.org/10.1137/0204037 ; AW https://www.scottaaronson.com/papers/alg.pdf (Def 2.3, Thms 5.1,5.3); Stockmeyer https://doi.org/10.1137/0214060 ; Girish/Tal/Wu Fourier decision tree https://eccc.weizmann.ac.il/report/2021/046/ ; Murray-Williams https://eccc.weizmann.ac.il/report/2017/188/ ; Patrascu-Demaine https://doi.org/10.1137/S0097539705447256 ; Razborov-Rudich https://eccc.weizmann.ac.il/report/1994/010/. Standard Fourier product, coding and KL derivations given explicitly.

Next actionable target: derive a single source-bound, subclock nonproduction or output-equation receipt for U2819 using an actual frozen-tail native computation, or derive the required compact common checkpoint interface with paid nonlinear access. Do not further strengthen restricted floors unless they address that compulsory acquisition. Sections 2-3 unconditional; Section 4 canonical ordinary generation conditional; Section 5 transfer remains open. P vs NP OPEN.
