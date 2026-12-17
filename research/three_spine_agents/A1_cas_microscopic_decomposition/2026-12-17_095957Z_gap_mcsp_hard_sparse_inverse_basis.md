# A1 | Exact adaptive basis acquisition and a low-rank involution counterexample

Directive 2026-12-16 five teams, Spine 1 Gap-MCSP magnification, A1 Anti-checkers (6b1ca3eef6d88191a2ac7fa8d3d47ccf). Reference UTC 2026-12-17 09:59:57. Continuation U3290, not independent initialization. P versus NP OPEN. Scoped unconditional mathematical results; no claim of historical priority.

## 1. Intake and comparison

Read AGENTS.md, both repository README openings, relevant unconditional.txt entries and audit tail (through U3305 at latest retrieval, not all historical manuscripts), original U3290, B1 U3296 and C1 U3302 mathematical sections, C3 U3287 main proof, pnp CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex lines 438–467. Read full Recursive_Matrix.md (67 lines) and Layout_Bounds.md (59 lines) from Library. Both charge fixed communication interfaces and physical routing, not unrestricted distinct gates. Searched both repositories for anti-checker affine kernels, random bases and low-rank involutions; prior U3245, B3 rank results and historical involutions have related but different hypotheses. Novelty search not exhaustive.

Latest located substantive commits at intake, UTC December 17; all within 08:59:57–09:59:57:
A1 09:10:50 d78d8d0fa21cc2f906690f4f465b4064c0ba1205 (U3290);
A2 09:19:59 7ec5b2bcedfde4578893931fed6ca153253a98ed;
A3 09:15:55 52e5a419257d12fa7ff298ad119d5a9593504158;
A4 09:18:38 151fb7df5c75ded3b7ccedaf09c33bd0427d4cbc;
A5 09:24:20 bb3271b7be74ebdd6d5af620a51120101b42f7c6;
B1 09:28:23 940302844a7f42cb3fb247aec26cfe83087e82ea;
B2 09:30:59 105fc51720f4ffb9fbd49fe0b547ae83f05c44e3;
B3 09:46:33 f1f3d897482a45a80ae1134a66af8ca188ecdbfb;
B4 09:37:15 880db8e0e091703bad8144c4b4ee8d794c0e0629;
B5 09:42:05 c6e626c9295c64f1d4a8e0b27aa8dec4dcc3c2bf;
C1 09:53:14 24b4e245e2b2d8469d309cfe4945b6e10889fac9;
C2 09:50:05 f34bd87ed164048cfa21f81e1f3b190148620a5f;
C3 09:01:47 bed4ade0794473654086a3cacd471e941e22e56c;
C4 09:57:13 b3a898b3a66ee77568659adc68ccf23ba2414d5b;
C5 09:18:02 5245192535cf6121cd96b66db8af3566b552c254.
Commit links https://github.com/j15marti/pvsnp/commit/SHA. Actual mathematical passages inspected from all 15, not full independent recertification. Separately retrieved all 15 scheduled-result records; 13 truncated, all stale relative to reference hour (A5 08:25:52, C5 08:00:27, A4 05:25:08 Dec17, others Dec16 13:17–16:04). Repository proof passages take precedence; no inference of inactivity. Later registry entries U3304–3305 were seen, not counted as fresh independent proof reviews.

B1 U3296 derives degree >=N-L from sparse acceptance and local union rank >=N-t-k-L after shared nonlinear preprocessing; only a linear ordinary gate bound. C1 U3302 extends native periodic decoding to sparse vertical derivatives and one fixed subpolynomial threshold, but random splices escape its promise. A2/B2 improve linear gate coefficients, A3's observation bound requires fixed interfaces, B3 uses quadratic omitted-point arguments, C3 constructs linear sparse regeneration despite superlinear incidence. C2 excludes sparse ANF in all affine address frames for a structured example. A4/B4/C4 separate immutable reconstruction from intrinsic gate complexity; A5/B5/C5 concern implicit source-bound verification. These motivate an exact rank bound with no counting slack, then a direct attempt to charge the entire change of basis rather than repeatedly charging individual cuts.

## 2. Exact magnification reconstruction

Physical input N=2^n bits, ordinary fan-in-two Boolean basis, free constants/complements/fanout. Fix rational 0<beta<1, S=N^beta, s=floor(S/(cn)), K=ceil(S)-1, fixed c>=10 (enlarge if basis requires). YES CC(f)<=s, NO CC(f)>K; arbitrary answers within gap. OPS Theorem 1.4 and Lemma 4.1 use a fixed epsilon>0 and all sufficiently small fixed beta, with published strict NO threshold in the lemma. The following first-failed-merge argument covers the >=S convention as well. U3230/U3290 and MMW credited.

Padded size-s circuit descriptions have length L_s=O(s log(n+s))=O(S). For a function of at most n variables with CC>K, suppose the surviving size-s circuits disagree with it with probability <1/16 at every address. Majority of 2n+1 independent draws matches all addresses with positive probability by the binomial tail bound 2^(2n+1)(1/16)^(n+1) at one point and union over at most N. Majority circuit cost (2n+1)s+O(n^2)<S eventually, contradiction. Thus repeatedly choose an address eliminating >=1/16 surviving descriptions. At most T0=16(L_s+1)=O(S) samples refute every size-s candidate.

Under NP subset P/poly each fixed PH predicate has polynomial circuits, by induction using lower-level circuit descriptions as explicit advice in a fixed NP relation. Process the binary restriction tree bottom-up. Merge two authenticated <=K-gate child descriptions by a mux (<=2K+3 gates); bounded equivalent circuit synthesis is fixed Sigma2 search via prefix queries with unary K, and returns failure if none exists. The first failed merge yields a compact source of CC>K. Use fixed Sigma2 search for a sample list of <=T0 addresses on which every size-s circuit disagrees somewhere. Lift through the restriction prefix; restriction cannot increase a global candidate's size. If no failed merge return an arbitrary list; any list from a YES input is consistent. On NO a failed merge must occur. Fixed PH predicates have physical length poly(Sn); charge O(N) merges, all prefix searches, flags, source circuit construction, input parsing and output. Route labels using O(N+T0 n^3) multiselection or elementary O(N T0) muxes. A fixed NP consistency predicate on O(T0 n+s+n) bits completes the separator. Thus, for fixed finite A before choosing beta, total ordinary size <=N^(1+A beta+o(1)). OPS's published anti-checker length N^(10 beta) differs; this independent merge variant yields the same qualitative target. No new full-promise exponent claimed.

A lower bound excluding SIZE(N^(1+epsilon)) infinitely often for one fixed epsilon>0 and cofinally small fixed beta implies NP not subset P/poly, hence P != NP. The analogous lower bound for every valid anti-checker generator (length O(S) as above, even without the final verifier) also suffices, since collapse supplies such a generator.

## 3. Iteration 1: exact adaptive basis acquisition (unconditional)

Let T=ceil(C0 S) for a fixed sufficiently large constant C0 and t=T+1. Let h=floor(N/(10n)). The set F_h of truth tables of address circuit size <=h has cardinality <=2^L_h where L_h<=2h log2(n+h+2)+O(h+log N)<=N/3 eventually. For every fixed beta<1, h>K+s+1 eventually and log2 V(N,t)=O(Tn)=o(N), where V is binary Hamming-ball volume.

Call an invertible binary N by N matrix B hard-sparse-inverse at t if every nonzero z of weight <=t satisfies CC(B^(-1) z)>h.

Theorem: consider any deterministic adaptive procedure on the full Gap-MCSP promise that observes individual rows of Bf and may separately read raw bits, and outputs a list of raw addresses (or a failure flag). On every NO it must output a genuine anti-checker against all size-s circuits. On YES arbitrary lists or failure allowed. On each execution let r be the number of distinct observed basis rows and Y the union of all raw positions read and output sample positions; suppose |Y|<=T. Then on every YES input f0,
    r+|Y| >= N.
Proof: otherwise choose |Y|+1 unqueried row indices. Seek z supported there with (B^(-1)z)|_Y=0. A homogeneous system of at most |Y| equations in |Y|+1 variables has a nonzero solution. Let v=B^(-1)z and f'=f0+v. If CC(f')<=K, then CC(v)<=s+K+1<h by XOR composition, contradiction. Hence f' is promised NO. The adaptive transcript is identical because every queried basis coordinate and raw coordinate is unchanged. The output, including any failure flag, is identical. All sampled labels agree with f0, so the output cannot be a valid anti-checker. Contradiction.

This removes the O(Sn) counting slack in U3230 for this specified basis interface. It does not cover arbitrary adaptive linear combinations of rows, arbitrary nonlinear queries, or arbitrary ordinary circuits. No premise on off-promise behavior.

For uniformly random B in GL_N(F2), each fixed nonzero B^(-1)z is uniform nonzero. Union bound gives failure <=(V(N,t)-1)2^L_h/(2^N-1)=2^(-Omega(N)). On the other hand almost all such B require Omega(N^2/log N) gates for the full transform; counting circuits with N inputs, N outputs and g gates gives <=2^O((g+N)log(g+N)), versus |GL_N|>=2^(N^2-N). Even a single evaluator (f,i)->(Bf)_i required correct for every i and every YES f determines B from its values on unit vectors e_j (which are genuine YES at large n). The same counting bound, including n address input bits and one output, excludes generic evaluators of that size. This is not a lower bound for an arbitrary adaptive algorithm that need not implement that whole evaluator. The candidate win-win was: if a hard basis forces all observations and its evaluator is generic, perhaps total acquisition necessarily exceeds the target. Iteration 2 refutes the compulsory genericity premise.

## 4. Iteration 2: low-rank involution with identical hardness property (unconditional)

Construct a binary linear map V whose rows are the independent rows of the first t field-valued Vandermonde moments on GF(2^n): column indexed by a has entries a^j for j=0,...,t-1, with a^0=1 also at zero. Expand field values into n binary coordinates and discard dependent rows, preserving the kernel. Its rank k<=nt=o(N). For every nonzero sparse z with weight <=t, Vz!=0, by the invertible square Vandermonde matrix on its support.

Choose U (N by k) by independently sampling each column uniformly from ker V. Set
    B=I_N+UV.
Then VU=0, (UV)^2=0 and B^2=I_N; B is its own inverse. For every fixed nonzero z of weight <=t, Vz is nonzero and U(Vz) is uniform in ker V, because it is a nonempty sum of independent uniform kernel columns. Thus Bz is uniform on the coset z+ker V, of cardinality 2^(N-k). The probability any sparse z has CC(Bz)<=h is at most
    2^(log2 V(N,t)+L_h+k-N)=2^(-Omega(N)).
Therefore a single nonuniform B simultaneously satisfies the exact acquisition theorem and has forward AND inverse ordinary gate cost O(Nk+N)=O(N T n)=N^(1+beta+o(1)). This uses two rectangular matrix-vector multiplications over F2 with ordinary XORs counted, then N output XORs. No free field operations at runtime. A row evaluator adds O(N) mux gates; t queries can use known multiselection. The fixed matrices require O(Nk) bits; standard wire-list encoding O(Nk log(Nk)), evaluation O(Nk) gate signals, or direct sequential parity evaluation with O(N+k) additional bits given explicitly stored matrices (routing on tape is not claimed free). All inputs N bits. Existence via probabilistic method, not a uniform efficient algorithm for finding U; no random verification or input-dependent advice. The output property is a universal statement about all sparse combinations, not merely individual hard basis columns.

For each sufficiently small fixed beta the transform fits the magnification-scale upper exponent. Taking beta<epsilon makes its exponent less than 1+epsilon. Under NP subset P/poly the near-linear-exponent full-promise generator can simply be preceded by forward and inverse B, at added O(N T n) gates; no required increase in fixed exponent independent of beta. The structured basis is compatible with the exact acquisition bound. The unrestricted gate floor is still missing.

Under H=P=NP, fix actual PH solver exponents first. A canonical U can be acquired via a fixed Sigma3 prefix-extension predicate: exists completion U with VU=0, forall nonzero z of weight <=t and valid size-h code C, exists address a with C(a)!=(Bz)_a. Matrix entries and all quantified strings are polynomial in physical N. Construct the field deterministically in poly(N) by enumerating irreducible degree-n polynomials and testing divisors, then compute V by elimination. At most Nk prefix queries and output bits, all charged. Therefore total construction is polynomial in N, not claimed sublinear or near-linear. The language whose n-bit address x reads the x-th bit of B_n e_0 is then in E and has address circuit complexity >h for every sufficiently large n. This is a same-object conditional hard E language and cheap (in N) basis transform, with no contradiction: address length n is not physical length N. Its canonical generation and explicit matrix storage cannot be silently depadded. This supplies a counterexample to the inference that exponential address hardness of basis columns forces generic matrix-transform complexity.

## 5. Finite exact tests

Used deterministic seed 20261217; GF(2^n) for n=5,6,7 with irreducible polynomials 0x25,0x43,0x83; respectively N=32,64,128, t=2,3,3 and k=6,7,8. RREF selects independent moment rows; independent kernel columns sampled. Verified Vz nonzero and weight of Bz on every sparse nonzero z in each regime: 528+43,744+349,632=393,904 controls; minimum weights 8,19,44. Verified involution on 224 standard basis vectors and 6,000 random omitted-row/sample collision tests (2,000 per regime), using zero or unit source, checking basis transcript unchanged, sampled bits unchanged and f' weight>2. Zero failed assertions. Weight here is a toy proxy for address-circuit hardness; not a test that these finite tables satisfy the asymptotic CC>h conclusion. Proof of existence is counting above, not empirical. No native-time or circuit implementation benchmark.

## 6. Joint consequence DAG and win-win audit

H=P=NP => PH=P and coNP=P, fixed-level explicit synthesis/search, BPP=P by PH containment.
H => E=NE and EXP=NEXP by fixed time-constructible exponential padding.
H => EXP not subset P/poly (Meyer, Williams ICM survey Theorem 5.5), hence NEXP not subset P/poly.
H => NP subset P/poly => U3230/OPS-style full-promise anti-checker generator of size N^(1+A beta+o(1)).
H => canonical structured hard-sparse-inverse basis (fixed Sigma3 search) => hard E-language plus N^(1+beta+o(1)) nonuniform basis evaluation.
Unconditional hard-sparse-inverse property => r+|Y|>=N for restricted observation grammar.
OPEN: derive a compulsory ordinary distinct-gate lower bound excluding N^(1+epsilon) for cofinally small beta, OR derive compulsory expensive basis representation on the SAME generator. Neither follows from the above branches. Exhaustive generic/structured basis split does not close: generic full evaluators have large cost but structured hard bases do not; arbitrary generators need not use either interface. The E hardness and anti-checker upper bound are mutually compatible at distinct physical scales. No #SAT collapse, unbounded PH alternation, cryptographic assumptions or additional class equalities used.

## 7. Resource and proof-method audit

Physical vector: N input bits, S=N^beta, T=O(S), t=T+1, r>=N-T on YES; L_h<=N/3, k<=nt, O(Nk) fixed factor bits and gate cost, O(Nk log(Nk)) explicit gate-description bits; output O(Tn) bits; no uncharged advice depending on f. Random full basis generic evaluator lower Omega(N^2/log N) is a statement about a population of matrices, not a particular forced representation; structured upper N^(1+beta+o(1)) defeats its transfer. Fixed epsilon slack epsilon-beta>0 for small beta. Prior linear acquisition N-O(Sn) becomes N-T in basis model only. All preprocessing/search/failed prefix candidates accounted polynomially under H; nonuniform acquisition distinct from runtime.

- Williams/FLMV/Lipton–Viglas: original SAT random-access time-space regimes; Williams Theorem 4.11 polynomial time and space TS>=n^(phi-o(1)) (fixed epsilon formulation), subpolynomial-space exponent 2cos(pi/7); FLMV a<phi with sufficiently small positive workspace exponent; historical LV sqrt2. No near-linear SAT reduction preserving both time and workspace from this truth-table promise, no strict crossing.
- Information transfer, cell probe, communication, layout: exact affine-query transcript lower only; Recursive_Matrix and Layout_Bounds count physical incidences/crossings. Arbitrary nonlinear aggregation and shared gate use remain outside. No repeated-cut multiplication.
- CM and head moves: original pnp definition CM=sum_t live S_t including resident indispensable input in explicit physical model, scoped quadratic floor not general auxiliary space. No transfer from B gate count to head movement or memory lifetime; tape simulation not claimed.
- Entropy: uniform cosets have N-k bits entropy and union counting yields hard sparse inverse images. This is description/statistical counting, no thermodynamic work inference.
- Circuit size: count finite ordinary gates, fixed fan-in, no oracle. Kannan fixed-k PH results and Williams restricted ACC lower bounds do not give needed unrestricted Gap-MCSP bound. No sum with B2 gate floors.
- Oracle-Levin original lemma: H implies Kt(z)<=c(Kt^NP(z)+1) with explicit charged oracle queries, fixed c. Hard address circuit complexity does not imply a high Levin ratio; canonical generation under H can be poly(N). No unbounded ratio.
- Proof complexity, branching programs, pebbling: no model-preserving transfer. Locality issue (Chen et al) explicitly remains. Natural proofs: no unconditionally constructive large property useful against all polynomial circuits has been supplied; hard-sparse property is not established efficiently recognizable in explicit input length without H.

Ordinary oracle audit: BGS gives P^A=NP^A for PSPACE-complete A. Transcript linear algebra survives with observations defined exactly as here, but counting ordinary circuits does not prove hardness against oracle gates; one must count the specified oracle-query encoding, and no same-class forced expensive representation is derived. No nonrelativizing separation inference established. AW Definition 2.3 asymmetric conventions, Theorem 5.1 gives an algebraic extension pair with NP^(tilde A) subset P^A, Theorem 5.3 another pair with NP^A not subset P^(tilde A). Our finite-field Vandermonde operation is ordinary algebra and makes no claim about those oracle classes. No essential nonalgebrizing inference established. No separation.

## 8. Sources and next experiment

OPS, Hardness Magnification Near State-of-the-Art Lower Bounds, Theory of Computing 17 (2021), Thm 1.4/Lemma 4.1: https://theoryofcomputing.org/articles/v017a011/v017a011.pdf .
McKay–Murray–Williams, Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes: https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf .
Holmgren–Rothblum, Linear-Size Boolean Circuits for Multiselection, CCC 2024: https://doi.org/10.4230/LIPIcs.CCC.2024.11 .
Chen et al., Beyond Natural Proofs: Hardness Magnification and Locality: https://doi.org/10.4230/LIPIcs.ITCS.2020.70 .
Williams, Algorithms for Circuits and Circuits for Algorithms, Thm 5.5: https://people.csail.mit.edu/rrw/ICM-survey.pdf .
Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, Thm 4.11: https://people.csail.mit.edu/rrw/automated-lbs.pdf .
Baker–Gill–Solovay, Relativizations of the P=?NP Question: https://doi.org/10.1137/0204037 .
Aaronson–Wigderson, Algebrization: A New Barrier in Complexity Theory: https://www.scottaaronson.com/papers/alg.pdf .

Next A1 test: strengthen the observation interface from a fixed basis to adaptive sparse combinations of its rows, track the actual union rank and support of the constraints, and compare with B1 U3296's shared-preprocessor flat and C1 U3302's promise-preserving derivative chart. In particular, test whether sparse-inverse hardness extends to a sparse support vector in the kernel of every actual queried row bank and whether cheap low-rank involutions remain counterexamples. Do not confuse a fixed basis acquisition floor with a distinct gate bound. Selected the basis and structured repair independently; historical novelty, independent end-to-end formal certification, and the actual unrestricted lower bound remain open.
