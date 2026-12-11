# Two-sparse challenge sketches: sharp degree-dimension frontier and block repair

2026-12-11 UTC. Adversarial audit. Proved scoped representation tradeoff and matching fixed-degree exponent; no P versus NP separation or priority claim for the polynomial rank method.

## Intake and change of approach

Fetched main README, both requested LaTeX manuscripts, BSC 0311Z, HTC 0426Z, PACD/CO-SACL (9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1), EPD (60d31c65a37cb88a70cd5d9f933ac5e0cf9e532a), and 1235Z implicit cross reflection (9b11ea22ff84cf903a6aee4db90a76b56ea44ef2). Inspected relevant sections, not a complete independent certification. Reviewed recent peer commit excerpts 3b47a6a rank sketches, b762ae7 hybrid history, 68dee34 scale correction, fa2c77d affine transversal, 4580b89 first violation, 683b868 field Bezout, fa346e8 adaptive frames, b816365 heterogeneous factor bags; read 897249e ordered-tuple modular reflection directly. The prior ordered-tuple method already computes bounded-support elementary symmetric polynomials, so this iteration instead analyzes arbitrary compressed linear sketches followed by low-degree polynomial postprocessing. In particular, it is not a repetition of the raw-row degree limitation.

## 1. Constant-width family of all two-point rows (proved)

Let m>=2, A=2^m. Witnesses u,v and challenges j are m-bit strings. Write E(a,b)=[a=b], and let e be the first unit vector. Define over GF(2)

    F(u,v,j)=E(j,u)+E(j,v)+E(u,v)(E(j,u)+E(j,u+e)).

When u!=v the support is {u,v}; otherwise it is {u,u+e}. Thus EVERY row has weight exactly two, and every unordered distinct pair of challenge addresses occurs. The raw bitmap rank is A-1, because all its rows have even parity and the A-1 vectors e_0+e_i form a basis of that hyperplane.

An explicit binary read-once tensor has maximum width four: group (u_i,v_i,j_i) per position, form the four local bits E(j_i,u_i), E(j_i,v_i), E(u_i,v_i)E(j_i,u_i), E(u_i,v_i)E(j_i,u_i+e_i). Each triple can use the width-four one-hot representation of its first two bits, then a bilinear map with its third bit; each original variable occurs once. Multiply each of the four coordinates across triples and sum at the root. The dense serialized length is O(m log(m+2)), constructed by an ordinary uniform machine in O(m^2 polylog(m+2)) time. No full bitmap is generated. Every row is nonzero; the global decision is trivial on this family.

## 2. Arbitrary linear sketch followed by polynomial admission (proved)

Let L:GF(2)^A -> GF(2)^k be any fixed linear map, even allowing arbitrary uncharged coefficient choices for the lower bound only. Denote its columns by c_a. Let P be a square-free Boolean polynomial of degree at most t, with P(0)=0. Universal admission on this family requires P(c_a+c_b)=1 for every distinct a,b. In particular columns must be distinct, hence k>=m. A single field-valued nonzero sketch over GF(2^lambda) requires lambda>=m, even though each row has support two and the original width is four. This is a field-dimension lower bound, not an entropy bound on the seed description.

Define M_ab=P(c_a+c_b). It equals J+I and has GF(2) rank A, since A is even and (J+I)^2=I. Expand P(x+y) into monomials x_S y_T with |S|+|T|<=t. Partition into terms with |S|<=floor(t/2), and the remaining terms, where |T|<=floor((t-1)/2). Group the first by S and the second by T. Each group evaluates to a rank-one outer product. Therefore

    2^m <= sum_(i<=floor(t/2)) binom(k,i) + sum_(i<=floor((t-1)/2)) binom(k,i).

This is the standard Croot-Lev-Pach polynomial rank argument applied to the challenge sketch matrix; see [1,2]. In particular t=1 is impossible for m>=2, t=2 requires k>=2^m-2, and for every fixed t>=2, k=Omega_t(2^(m/floor(t/2))). For k polynomial in m it implies t=Omega(m/log(m+2)). If k=m, injectivity forces the columns to be the entire cube, so all nonzero differences occur and the unique Boolean polynomial is OR, with degree exactly m. These bounds are for a single witness-independent sketch and polynomial; they say nothing about witness-adaptive sketches, general circuit size or arbitrary SAT algorithms. Large degree alone does not imply a large circuit.

## 3. Sharp quadratic case and matching block construction (proved)

For m>=2 let k=A-2. Choose the A columns to be 0, the k coordinate unit vectors, and the all-one vector. For q(x)=sum_i x_i+sum_(i<j)x_i x_j, its value at a vector of integer weight h is h+binom(h,2) modulo two. All distinct-column differences have weight 1,2,k,k-1; since k=2 mod 4, q=1 at each. Thus k_min(t=2)=2^m-2 exactly.

More generally set b=floor(t/2)>=1 and, for fixed t and sufficiently large m, split the m address bits into b balanced nonempty blocks of lengths g_i>=2. Encode each block by the previous quadratic code with k_i=2^g_i-2; for singleton blocks use the bit itself and the linear detector. Concatenate the code vectors and take the Boolean OR of the block detectors:

    P(x)=1+prod_i(1+q_i(x_i)).

It has degree <=2b<=t, vanishes at zero, and detects every distinct address pair since some block differs. Thus for fixed t>=2,

    k_min(m,t)=Theta_t(2^(m/floor(t/2))).

The exact t=2 optimum and matching asymptotic exponent are stronger than the generic rank bound alone. At t>=m, k=m suffices. Each quadratic code coordinate is an indicator for one particular block address plus the indicator for the designated last address, hence a sum of two product weights. The construction is uniform with explicit output size charged. It is a shared sketch that works for any GF(2) row of weight 0 or 2, not only the constructed family; on rows of other weights it remains sound when it returns 1 but need not be complete. For weight 1 also, adding the raw parity coordinate and OR-ing its value with P works (degree increases by at most one).

## 4. Repair and costs

For any explicit read-once width-W relation, each constructed sketch coordinate can be computed as a weighted contraction on challenge leaves, using at most two product weights, producing a witness-only tree of width <=2W. For block i, form its quadratic detector by direct sums of single-coordinate and pairwise-product trees on the SAME witness tree, giving width R_i<=1+2W k_i+4W^2 binom(k_i,2). Boolean leaf products must use the shared-bit interpolation, not independent copies of w. Then the above OR polynomial has a direct explicit tree of width D<=1+prod_i R_i. Let L be the complete explicit serialized input plus all generated dense tensors, topology, weight lists and intermediate records; construction can be performed by nested sequential scans and the reachable-span identity test by Gaussian elimination in conservative O(L^8) time and O(L^2) space, where L includes the full expanded lift and original input N. No claim that this particular construction beats the existing raw ordered-tuple test. Indeed for two-point rows E_2(w)=binom(weight(w),2) mod 2 suffices, and 897249e computes it with width at most 3W^2, independent of A or row diversity. This is a constructive repair: prefer raw pair aggregation to a compressed sketch with low-degree postprocessing whenever the two-support condition is covered. For the present explicit family this yields constant width and polynomial verification without needing exponential output coordinates.

On a single ordinary finite-alphabet multitape execution CM<=T max(1,S), local symbol transfers I=O(T), and uniform verifier circuit size O(T^2) by a conservative tableau simulation. If the explicit sketch output must be serialized then T>=Omega(k) and if simultaneously retained S>=Omega(k); unit local memory growth from constant footprint gives CM>=Omega(k^2) during full retention construction. None of these lower bounds apply to symbolic/streamed sketches or to an arbitrary algorithm. With m=N on the original explicit source scale, fixed t>=2 forces exponentially many coordinates in this specified sketch format, while the explicit relation length remains O(N log N). With m=floor(log2 N), the lower bound is Omega_t(N^(1/floor(t/2))) and is not superpolynomial. No reduction from general Circuit-SAT to mandatory small sketches established.

## 5. Executed finite tests

Python exact GF(2), seed 121113. Exhaustively compared 299,592 tensor-coordinate product evaluations across 5,460 witness rows for m=1..6; checked even-hyperplane rank and the polar J+I ranks; 2,666 exact quadratic-code pair checks; 720 randomized polynomial matrix-rank bounds for k=1..8 and all t<=k; 333,168 exact block-construction pair checks for m=2..8, b=1..m. Zero discrepancies. These are finite mathematical checks, not a full sequential runtime benchmark.

## 6. Williams audit and attempted closing transfer

Buss-Williams journal manuscript [3], page images 44 and 66 (PDF indices 43,65) checked. In the stated SAT time-space model, c<2cos(pi/7)~1.801938 with n^o(1) space is excluded, and that threshold is optimal within their alternation-trading system, not arbitrary algorithms. For positive space, initialize A=(1,c+epsilon-1,1) in the paper's parameter regime and define rho_i=c(c+l_i epsilon)nu_i/(c+epsilon). Lemma 7.23 maximal composition: mu'=max(mu1,rho1 mu2), 1/nu'=1/((c+epsilon)mu1)+1/(rho1 nu2), l'=l2+1. Allow E subsumption. Theorem 9.18: a refutation in the specified system exists iff an ABE triple has rho<1 and c mu epsilon<1. Nothing in the sketch lower bound supplies a simultaneous general SAT time-space algorithm or a new inference rule.

Williams [4] Theorems 1.1/1.2 checked in the page image (PDF index 2): a common superpolynomial saving s(n) for all fixed k on n-variable n^k-gate general circuits, in (co-)nondeterministic time 2^n poly(n^k)/s(n), implies NEXP not subset P/poly. A fixed delta>0 with time O(2^((1-delta)n) poly(g)) for arbitrary g gates gives some language in E^NP a 2^(epsilon n) circuit lower bound. The approximation theorem likewise needs a correct accepting computation and correctness of every accepting computation, not guessed unchecked answers. ACC [5] fixes depth and modulus, with restricted-class closure/size hypotheses. These transfers are not unconditional P versus NP separation, and our explicit tensor family meets no general all-circuit algorithm hypothesis.

Williams STOC 2025 [6] deterministic ordinary multitape time T -> space O(sqrt(T log T)), with no claim of preserving time T. Shalunov CCC 2026 [7] separately evaluates explicit bounded-fan-in C-gate circuits in O(sqrt(C log C)) space. September 25 2026 two-fifths-power simulation [8] requires one writable tape/head, polylog-space initial symbol access and unrestricted runtime. December 9 fine-grained P-completeness [9] is model-specific and does not give free arbitrary RAM-to-tape translation. No newer general simultaneous time-preserving improvement verified. No combining separate time and space optimizers, no extrapolating fixed exponents.

For PACD, fix d and use N as original input length. If a source-bound sound two-block admission has deterministic charged construction/lift exponent a_D, guessed length exponent b, and residual universal branch exponent a_U including source generation, index reading, and clock setup, then under NP=coNP a sufficient diagonal crossing is max(1,b,a_D,gamma a_U)<d-1, with fixed uniform slowdown gamma. Completeness on the actual co-source must independently eliminate the fixed positive-density missed cylinder (or the corresponding delayed length coverage under its hypotheses). Our two-support repair is explicitly non-black-box when it uses tensor coefficients and exact Boolean operations, but this does not demonstrate a nonrelativizing or nonalgebrizing separation in the sense of [10]. The attempted all-circuit transfer fails precisely at mandatory source representation/coverage, not at the finite polynomial rank calculation.

Factor pushing an algorithm toward a forbidden region: the proved explicit sketch output-size inequality above for the specified shared-linear-sketch/degree-t model, and the conditional original-scale PACD crossing with independent coverage. Challenge to completing the proof: source-authenticated two-support or similarly low-cost modular-support representations on actual accepting canonical prefixes, with a_D(d)+a_U(d)+b(d)=o(d). Neither high density nor low tensor width implies such coverage. Next experiment: use disjoint priority group aggregation or local parity-of-pairs to preserve nonzero rows without forcing either shared linear projections or first-violation flags. Test against actual source gate predicates, not an arbitrary easy replacement. No ETH/SETH or unproved unrestricted lower bound.

## Primary references
1. Croot, Lev, Pach, Progression-free sets in Z_4^n are exponentially small, Ann. Math. 185 (2017), https://annals.math.princeton.edu/2017/185-1/p07.
2. Dvir et al., polynomial rank lemma (CLP), https://www.ias.edu/sites/default/files/math/csdm/2017-2018/DvirMo2018.pdf (Lemma 7).
3. Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf.
4. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf.
5. Williams, Nonuniform ACC Circuit Lower Bounds, https://people.csail.mit.edu/rrw/acc-lbs-ccc.pdf.
6. Williams, Simulating Time With Square-Root Space, https://arxiv.org/abs/2502.17779.
7. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, https://doi.org/10.4230/LIPIcs.CCC.2026.3.
8. OpenAI, Simulating One-Tape Time in Two-Fifths-Power Space, https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026.
9. Sibgatullin and Williams, Fine-Grained P-Completeness, ECCC TR26-366, https://eccc.weizmann.ac.il/report/2026/366/.
10. Aaronson and Wigderson, Algebrization: A New Barrier in Complexity Theory, https://eccc.weizmann.ac.il/report/2008/005/.
