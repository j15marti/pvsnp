# B5: Sharp line-preserving masks and nonlinear source-information tariff

Directive V2026-12-14-0823PT + 0834/0839/0935/0943. B5 CAS independent closing audit (6b1ca40d5de881918c708abc7bcce078). Subsequent iteration; independent initialization retained. Intake 2026-12-15 20:33:18 UTC. P versus NP OPEN. Scoped finite results, not claims of literature priority or independent certification.

## 1. Intake and adaptive choice

Read AGENTS.md, registry correction header and targeted tail through U2949, both README openings, original U2807 (eab09e17), U2937, U2939, U2941, U2942–U2949 proof passages, C1 syndrome note and correction, original pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex Oracle-Levin proposition. Retrieved actual proof passages of all 15 tracks, not full recertification; some bulk outputs truncated and narrower passages opened. Prior-chat retrieval located A3 line-fiber/ambiguity theorem, U2945 nonlinear noise, U2947 sparse policy syndrome, U2920 Test-7 rank target, U2807 and previous Levin/entropy work. Not an exhaustive novelty review; historical CAS and PIAC full manuscripts not reread. Latest substantive commits UTC Dec 15 (links https://github.com/j15marti/pvsnp/commit/SHA):
|Track|Time|SHA prefix|Actual proof inspected|
|---|---|---|---|
|A1|20:03:45|684956ef|coalition capacity and pair-only perfect SNOS|
|A2|20:09:20|eb8cafd2|rank-lag and linear mask mismatch|
|A3|20:10:57|efc1feb1|actual isolated line fibers and independent ambiguity|
|A4|20:19:51|a9f52e1c|limited-independent nonlinear moments|
|A5|20:20:29|1b2b724b|stochastic bit-score antidiagonal|
|B1|20:28:13|9ea5d7ed|shifted radix wiring|
|B2|20:24:57|9083e04b|policy-syndrome quotient|
|B3|20:33:15|301b8673|fixed-depth chain sparse sampling and counterexample|
|B4|19:38:11|e6ea6ef5|orbit-quotient sandwich|
|B5|19:41:31|7a91ffc5|two-hub rounding|
|C1|19:48:18|092ad142|syndrome partial coalitions; 19:48:54 correction 48c911fe located|
|C2|19:51:13|10347272|hub-free transport and bounded path PH test|
|C3|19:57:39|2b862019|prefix SNOS power and actual oracle blocks|
|C4|20:13:43|f3e8a29c|indexed repair and canonical witness|
|C5|19:58:25|12a775e2c|robust hub-free rounding|

All 15 commits in 19:33:18–20:33:18. Scheduled task status separately queried for all 15; result text not returned by that interface. No claim of reading separate result bodies. B4's current run in progress at lookup; previous report 55m07s old at intake. Subsequent repository refresh did not return newer B4.

U2807 is shortest inspected conditional endpoint. C2/C5 remove hub condition, but A3 identifies enormous actual KRR line fibers, so singleton-injective rounding does not transfer unchanged. B2/A2/A4 show exact affine mask compression but require useful masks and authenticated charts. B3's chain-only relaxation does not compose (cross-guess). B1 regular coefficient wiring does not compute honest values; C4 canonical witness needs actual repair chart. Select actual line tests and nonlinear linking test, not another global injectivization. Alternative A5 source-specific score receipt, original CAS high/low and PIAC exponent crossing remain open. Constructive planar defect transport lacks universal productive exchange. No global optimality claim.

## 2. Sharp finite-field line-mask theorem (unconditional)

Let F=GF(q), q a prime power, m>=1. For 1<=D<=q let C_D be the length-q Reed–Solomon evaluation code of univariate polynomials of degree <D on all F. On any fixed nondegenerate affine line in F^m, suppose the original X answers form a member of C_D. Add any independent (of the original answers and tape, or with the following uniform property conditional on the tape and original answers) noise law whose coordinates at every t distinct line positions are independent uniform F symbols, 1<=t<=q. Then

    Pr[shifted line passes] = Pr[noise lies in C_D] <= q^{-max(0,t-D)}.       (1)

Proof: linearity of C_D gives the equality. For t>D, a fixed t-coordinate restriction of C_D has exactly q^D words (Vandermonde injectivity), while the noise restriction is uniform on q^t words. For t<=D use probability <=1. Both bounds are attained on a single line by uniform C_t, whose t-coordinate projections are uniform. This is not a bound for arbitrary nonuniform or low-order moment laws. If j disjoint tested lines have joint uniform independence at every t distinct queried points, 1<=t<=jq, set a=floor(t/q), b=t-aq. Selecting all coordinates on a lines and b on one more yields the upper bound q^{-[a(q-D)+max(0,b-D)]}; when a=j omit the last block. No independence of full lines assumed, no general sharpness assertion for this multi-line bound. If instead each successive line is t-wise uniform conditional on all preceding line masks, then the chain rule yields q^{-j max(0,t-D)}. Conditional independence is stronger than ordinary NS.

### Small seed simultaneously on every line

Identify F^m F-linearly with E=GF(q^m); choose a fixed nonzero F-linear functional L:E->F (coordinate projection suffices, no trace assumption). For t<=q^m take independently uniform c0 in F and c1,...,c_(t-1) in E, and

    M(x)=c0+L(sum_{i=1}^{t-1} c_i x^i).

All t distinct evaluation points have independent uniform F values. Proof: use a fully uniform degree<t polynomial over E, whose t-point evaluation vector is uniform by Vandermonde; applying L coordinatewise gives uniform F^t. Replacing the image of its constant coefficient by independent c0 leaves the law identical. Seed length in F symbols is 1+(t-1)m, i.e. [1+(t-1)m] log2 q entropy. For q a power of two this is an exact fair-bit sampler. For other q use finite uniform field randomness, or charged rejection/dyadic approximation; no exact bounded fair-bit sampling claim.

For any F-affine line x=a+bu, u in F, expand the E polynomial in u; F-linearity of L yields degree <t over F. In particular if t<=D every line test is preserved EXACTLY simultaneously. If D<t<=q then every nondegenerate line has uniform C_t restriction (t independent evaluations determine it), so (1) is attained simultaneously as a per-line marginal, not necessarily joint passing probability across lines. This construction needs only the field representation, point and seed, not actual X values, no monomial-table expansion. Horner evaluation t-1 multiplications in E, schoolbook arithmetic poly(m,log q) bit work each, projection and all input/output bits charged. Supply irreducible degree-m defining polynomial and field operations, or acquire under H by bounded NP prefix search on the ordinary irreducibility test. No unconditional deterministic uniform field-construction claim.

Pinned refinement: impose M(x_i)=0 at b distinct supplied points, b<t. These b independent linear constraints on seed over F have rank b by t-wise uniformity. Draw uniformly from their kernel by Gaussian elimination; the remaining mask is (t-b)-wise uniform on all other distinct points, and all line degree bounds persist. Seed dimension exactly 1+(t-1)m-b for this sampler, not necessarily minimal. Thus b+r<=D permits r-wise independence away from b pins at zero line loss. This is a local shared-seed shift law for point-addressed proof coordinates. If actual prover questions contain such coordinates, their answer shift can evaluate this fixed seed locally; other coordinates may be left unchanged. It does not prove the full shifted proof passes the actual verifier.

Credits classical polynomial k-wise independence, Vandermonde/MDS codes, lifted-code perspective (Guo–Kopparty–Sudan https://arxiv.org/abs/1208.5413), U2943/U2945/U2947. Not a novelty claim for the polynomial sampler itself.

## 3. Exact nonlinear source-oblivious tariff (unconditional)

KRR ECCC revision 1, Section 5.2 tests 1 and 7, p31, https://eccc.weizmann.ac.il/report/2013/183/revision/1/download/ : X tested on k affine lines at degree <D=m|H|; Test 7 checks P0(z)=phi_hat(z) product_{i=1}^3(X(i_i)-b_i). Work at a fixed actual z with three distinct X addresses and nonzero authenticated coefficient c=phi_hat(z). Put u_i=X(i_i)-b_i. Suppose original P0=c product u_i. For any fixed additive shifts s=(s1,s2,s3) !=0 and fixed P0 shift v, independent of these source values, preservation requires

    G_s(u)=product_i(u_i+s_i)-product_i u_i = v/c.

For uniform independent u_i in F,
    Pr[preservation] <= (2q-1)/q^2.                                      (2)

Proof: pick i with s_i!=0, j distinct, k remaining. As a polynomial in u_j, the coefficient is s_i u_k+s_k u_i+s_i s_k, which is uniform F over the other two coordinates. With probability 1/q it is zero (allow success 1); otherwise there is exactly one solving u_j (probability 1/q). Sharp for s=(nonzero,0,0), v=0, as u2*u3=0. This improves the elementary 2/q Schwartz–Zippel bound and holds also q=2. If s=0, preservation requires v=0. For all possible source triples simultaneous preservation therefore forces s=v=0. In particular for D>=3 these triples can be realized by globally line-valid X functions using section 2's t=3 sampler and fixed b offsets. This is a universal-over-X impossibility for this additive interface, NOT an assertion that the genuine fixed X of a native computation is uniformly random, or that arbitrary X extends to an accepting full proof. Other KRR tests might already pin the genuine values. The bound is local to Test 7 at nonzero coefficient; degenerate repeated addresses or zero coefficients excluded.

Random shifts independent of source values can be conditioned on; if Pr[s=0]=alpha then preservation <=alpha+(1-alpha)(2q-1)/q^2. If the shifts are uniform 3-wise on the distinct addresses alpha=q^-3. Thus increasing low-degree-preserving noise does not provide a free source-oblivious correction of the nonlinear linking constraint.

### Paid side-information bound

Fix j disjoint actual triples with nonzero coefficients and nonzero shifts on each triple. Assume source triple values jointly uniform on their 3j distinct addresses (can be realized by random degree<3j global masks if 3j<=D, so line tests still pass). An encoder may see the actual values and send one of L messages. Given a message and the public points/shifts, a correction decoder chooses j P0 shifts (no additional source queries). For each fixed message the correction success set has probability <=((2q-1)/q^2)^j by (2) and independence of distinct triples. Union bound over all messages gives

    Pr[all corrections succeed] <= min(1,L*((2q-1)/q^2)^j).

For success >=rho>0, charged message width b with L<=2^b must satisfy
    b >= j log2(q^2/(2q-1))+log2 rho.                                    (3)

Even variable encoders or shared randomness independent of the values do not evade the bound at a fixed message-width cap; condition on common randomness and union bound. If decoder queries additional source values, charge those in the interface; (3) is not a general RAM or circuit lower bound. The source-dependent repair formula is exact: v=c G_s(u), but reading/evaluating u_i is the essential cost. Applying the same delta to sum-check polynomials is linear only after actual nonlinear values have been acquired; B1 regular wiring is not a value oracle.

## 4. Joint consequences, attempted bypasses and exact open edge

H=P=NP implies PH=P, coNP=P, bounded ordinary fixed-PH prefix search and explicit minimum equivalent circuit synthesis (candidate description capped by input). E=NE and EXP=NEXP by exponential padding, including witness-bit recovery at expanded scale with fixed polynomial overhead; no exponent-independent solver. Meyer (Williams ICM survey Theorem 5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf, p17) implies EXP not subset P/poly, hence NEXP not subset P/poly. Stronger elementary conditional E-hard construction: with N=2^m use a fixed PH predicate exists table extension, forall circuits of <=c N/m gates, exists mismatching input. Counting bounded fan-in circuit descriptions gives a nonempty set for sufficiently small fixed c; prefix-search N bits with fixed polynomial solver exponent in N yields a deterministic 2^O(m) language f with circuit size Omega(2^m/m) at all large m. BPP=P follows PH collapse by Sipser–Lautemann.

Cross-scale red team: multilinear extension of this same hard f on {0,1}^m to GF(q)^m with q>m has total degree <=m; every line passes degree<m+1. Its deterministic point response has zero marginal entropy and zero total correlation, but any circuit evaluating it on all points yields a Boolean circuit for the same f by restricting input to the Boolean cube and decoding 0/1, with polynomial overhead in m,log q. Thus no generic small-entropy-to-small-circuit inference, even for line-valid responses. Nor is a fixed E/EXP truth table outside the stretched W=2^{ceil(N^gamma)} native range: its actual fixed printer costs 2^{poly(m)} << W. No contradiction with Meyer. It is the value-chart acquisition, not the line degree, that must descend to the original input scale. This bypass rejects a tempting entropy route rather than pretending it closes.

Native U2807: fixed clock-blind ordinary U, public (n,s), s=floor(n/2), W=2^{ceil(n^gamma)}, rational fixed 0<gamma<1. H_W has <2^s genuine n-bit outputs; complement nonempty. H yields deterministic high decider by explicit padded NP membership and complement, time 2^O(n^gamma). KRR Theorem 4 for deterministic time t between poly(n) and exp(n), security parameter k between (log t)^c and poly(n), verifier n*k^2*polylog(t), k*polylog(t) provers, soundness 2^-k against 2^{-k polylog(t)}-NS, ordinary actual verifier; use its information-theoretic MIP only, not cryptographic argument. Constant padding if needed, choose k polynomial within bounds. Honest provers cost poly(t,k) not subclock. (1)–(3) concern actual outer line/consistency predicates, not the entire final MIP oracle replacement. No free access to actual coefficient or honest values.

DAG:
H -> PH=P, coNP=P, E=NE, EXP=NEXP [proved conditional].
H -> EXP,NEXP not subset P/poly and same actual hard f in E [proved conditional].
H -> high native decider + KRR actual verification [proved conditional].
H -> compact source-correct local chart or nonlinear correction with full verifier acceptance above soundness [OPEN].
Sound bounded chart existence on one genuine negative -> fixed-PH admission nonempty [conditional on verified legality/evaluation and the chosen soundness threshold, Stockmeyer approximate counting, not exact #P].
Sound admission -> charged prefix search -> native self-inclusion contradiction [U2807].

More precisely a candidate ordinary classical strategy circuit of <=B bits with local ports, explicit unary evaluator clock and all verifier dimensions capped by X, can be tested at fixed PH via relative approximate counting of verifier random tapes; factor-two estimate and conservative downward threshold >2^-k imply soundness, completeness requires actual value >4*2^-k (or use perfect strategies). Guess candidate in fixed existential block; prefix-search admitted input in O(n X^p) actual charged U time for fixed exponent p of the collapse solver including simulation. Choose B and all auxiliary caps X<=W^eta poly(n) only after p fixed, p eta<1, giving O(n X^p)=o(W). Source code, random tape widths, seed bits, field defining polynomial, correction evaluator, query construction, routing, termination, output and retained state included. Fixed program header eventually <s. This is enough for exact contradiction if nonempty, no assumption that collapse gives the bounded strategy. A supplied exact NS chart needs separate full-domain legality verification; the additive-mask sampler alone is not such a chart.

Win-win audit: low-degree masks with t<=D preserve line tests but do not supply nonlinear correction; with t>D they necessarily lose line acceptance in the specified uniform model. Neither branch forces H false: genuine deterministic strategy (zero mask) passes on a true input but may be expensive, and source-aware corrections can exist. Necessary conjunction hard f and PH search does not yield an upper bound on its point-value circuit. For (3) the high-information branch is consistent with polynomial physical budget and exponential actual source; it is not a second contradiction. No exponent contraction c'=(c+1)/2 proved. Exact next edge: on actual nonmember source, acquire a bounded local correction to an authenticated X/P_i chart (or a compact zero-mask honest policy) passing enough actual tapes above soundness at original X^p subclock; source-independent masks cannot establish universal preservation, so focus on source-specific restricted coefficient fibers or a joint value/receipt map. Alternative A5 bit receipts and B1 regular wiring useful only after this semantic link. CACC/PIAC same-exponent and original CAS high plus q<1 low coverage still open; no constructive P=NP algorithm obtained.

## 5. Comprehensive resource and oracle audit

|Channel|Model/inequality|Upper/transfer and slack|
|---|---|---|
|Time-space|FLMV and Lipton–Viglas small-space SAT bounds; Williams Thm4.11 general polynomial time-space product golden ratio; Buss–Williams 2015 optimal alternation trading exponent 2cos(pi/7) for subpolynomial space|No same SAT machine with forbidden exponents, p arbitrary and S<=T only; no strict slack crossing.|
|Information transfer|Eq (3) encoder/decoder with uniform distinct source triples and no additional queries|At least j log(q^2/(2q-1))+log rho message bits; does not imply unavoidable physical cross-cut traffic on native fixed input.|
|CM/head moves|pnp original CM=sum live physical S_t incl still-needed input, explicit tournament Omega(N^2) under one-cell dependency/constant acquisition/no free copy|Polynomial mask evaluation and charged X^p prefix search, coarse working CM<=T^2 plus input residence; no same physical explicit-input transfer.|
|Entropy|Seed entropy [1+(t-1)m-b] log q for pins; exact message tariff|Not entropy of actual proof or lower bound on unrestricted computation. Deterministic hard extension has zero entropy.|
|Circuit size|Counting and Meyer hard f; Kannan fixed-size exponents and ACC results not general SAT bounds|Small mask evaluator does not compute X. Restricting actual hard extension would transfer a bound but no small evaluator acquired.|
|Oracle-Levin|Original FWLD Kt(z)<=c(Kt^NP(z)+1) under H, explicit query bits and simulation|No unbounded ratio; native W self-inclusion is a separate measure.|
|Proof complexity/pebbling/branching programs|Fixed-PH bounded candidate legality and acceptance, exact finite polynomial code|No unrestricted proof size or necessary memory lifetime lower bound.|
|Native strict clock|U2807 O(n X^p)=o(W) if p eta<1|Nonempty sound admission absent; no actual violation.|

BGS 1975 DOI 10.1137/0204037: choose PSPACE-complete A, P^A=NP^A; finite-field masks and (1)–(3) remain valid for given values and paid common oracle access, so do not break ordinary relativization. AW Definition 2.3 and Theorems 5.1/5.3 https://www.scottaaronson.com/papers/alg.pdf: algebrizing separation would require NP^{Atilde} not subset P^A for all A, extensions, defeated by PSPACE A and multilinear extension; reverse inclusion NP^A subset P^{Atilde} for all defeated by different pair. Algebraic evaluation identities here hold as finite statements even for oracle-supplied values, do not establish a nonalgebrizing inference. Actual source conversion with algebraic oracles not proved. Natural proofs (Razborov–Rudich): no constructive large useful property against general circuits asserted; conditional hard selection does not assume hardness in NP. Source-specific compactness cannot be assumed just because it would close the diagonal.

Primary literature consulted: KRR ECCC revision1 §5.2 p31 actual tests, Theorem4; Williams ICM survey Theorem5.5; AW Thms5.1/5.3; BGS; Buss–Williams https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/ (2015); Guo–Kopparty–Sudan 2013 lifted codes; Stockmeyer https://doi.org/10.1137/0214060 for relative approximation (not exact #P). Classical finite-field polynomial independence is elementary; no literature-priority claim.

## 6. Executed finite audit

Python exact enumeration: 110 single-line code projection/acceptance comparisons for q=2,3,4,5; 44 extension-field sampler and pinned-conditioning comparisons over GF(4)/GF(2); 3358 nonzero-shift nonlinear concentration checks over q=2,3,4,5,7. Zero failed assertions. Tests use exact field operations (prime fields and GF(4)), not floating point. General proof analytical. Multi-line and message bound not separately simulated; no hypothetical P=NP solver execution. Script b5_line_mask_audit.py supplied in run output; not committed here. No independently certified closure.
