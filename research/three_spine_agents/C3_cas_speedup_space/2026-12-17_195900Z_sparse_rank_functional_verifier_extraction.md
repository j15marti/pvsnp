# C3 | Functional verification versus globally invariant joint extraction
2026-12-17 UTC. Five-team directive 2026-12-16, registry-first and Chronological Generators addendum. Agent C3, original identity and directory. Continuation of U3446. Scoped proof, no claim of historical priority or independent formal certification. P versus NP OPEN.

## 1. Intake, prior work and coverage
Read AGENTS.md (256265ff), README opening (6a91afb4), unconditional.txt correction header and targeted entries (af3effd0 through U3459, 57ecad98 through U3461, d740238f through U3465); audit JSON 46b8ed81 opening. Searched decoder/reconstruction plus verifier/authentication/acceptance cap and fingerprint/sketch plus kernel/randomized/query. Read original C2 U3411 (34671d61), C3 U3446 (53e2207d), A3 U3453 (21d298ae), B3 U3458 (bf045288) mathematical passages. U3411's invariant quotient and restriction inequality is explicitly credited; new application combines two cross-injective sketches, exact functional verification and a charged raw-copy bank, to falsify compulsory internal extraction even for a cheap functional verifier. U3446 covers actual selected affine cells, not an arbitrary verifier. U3458 covers omission from decoder union, not extraction. Sparse_Cover.md read in full from Library. Chronological_Generators.md sections 1–7 and appendix opening read, including stars, XOR forests, relaxed executions and functional verifier. Its candidate ordinary binary amplification is neither used nor independently certified. Generator_Checks.zip not located by title; not executed. Reviewed original pnp README and CM_Forbidden_Region_Status_2026-11-22.md (b61f777d), pvsnp latex/semantic_coverage_fwld.tex lines 438–467 (5a0b5a2c).

Latest indexed source report labels (UTC Dec17, original mathematical passages inspected, not complete independent recertification). Reference interval 18:43:52–19:43:52:
| Agent | Label | Indexed result(s) | Source commit prefix |
|---|---|---|---|
| A1 |19:11:31|U3449–51|1e773308|
| A2 |19:01:40|U3452|51ab46d2|
| A3 |19:11:04|U3453|21d298ae|
| A4 |19:10:36|U3455–56|cee4d71b|
| A5 |19:17:26|U3459|c6597d0f|
| B1 |19:16:05|U3454|b37527cb|
| B2 |19:19:42|U3457|7d8c46f1|
| B3 |19:23:39|U3458|bf045288|
| B4 |19:42:35|U3462–63|409aad9d|
| B5 |19:37:33|U3460–61|f0e2367e|
| C1 |19:41:47|U3464|674a2007|
| C2 |19:43:01|U3465|38b50cad|
| C3 |18:55:47|U3446|53e2207d|
| C4 |19:02:07|U3447|b6ab1cfb|
| C5 |18:57:12|U3448|631d2d2c|

Source commit links use https://github.com/j15marti/pvsnp/commit/ plus prefix. Separate completed-result lookups returned 15 stale records, 12 truncated (A5 Dec17 16:28:08, C5 11:03:05, A4 05:25:08; others Dec16). Repository originals are the current evidence, not stale task records. No inference of inactivity.

## 2. Backward endpoint and failed transfer
N=2^n, fixed 0<beta<1, c sufficiently large, s=floor(N^beta/(cn)), w=floor(s/n), T=s log2 s. X=Ball_w subset genuine YES Y. For N sufficiently large w>=1, and X contains zero and every unit vector. Sparse_Cover requires V(N,w)<=2^p V(b+M,w), V(q,w)=sum_{j<=min(q,w)} binom(q,j). For q=b+M<=N^(1-delta), fixed delta>0, necessary p>=delta*w*log2 N-O(w) (q>=w via binomial estimates; smaller q only strengthens). p=o(s) would exclude q=N^(1-delta). This is a joint generator lower bound, not scalar decision.

A tempting bypass of selected cells is to bind an exact functional verifier R(y,z) to a fingerprint z, then use unique accepted source per z to extract every y coordinate from its actual wire span. Need global seed invariance, not just evaluation on accepted pairs. Without that condition every y_i is already available as a raw input for zero gates. This run proves a concrete counterexample and paid extension bound.

## 3. Scoped unconditional theorem and proof
General model: actual acyclic XOR/AND circuit with m binary ANDs, affine gates free only for this count. Inputs y in F2^N and independent z in F2^b. Let W be the span of all affine raw functions and actual AND signal functions on the ENTIRE input cube. Fix a linear raw-copy interface P of rank a<N. I_P is the space of all functions of (Py,z) globally, and k_P=dim(W intersect I_P)-(a+b+1). Let R be a scalar output in W. Suppose R(y,0)=1 iff y=0.

Restriction to the affine slice Py=0,z=0 defines a linear map W/Aff -> functions on slice modulo affine. The k_P independent invariant classes are killed. Its image rank k_F therefore satisfies k_P+k_F<=m. Chronologically remove any restricted AND function dependent on earlier retained ones modulo affine, replacing by an exact affine combination. R restricted to that slice is computed by k_F ANDs. Starting at its accepted zero point, fix one currently affine operand per retained gate, then fix the affine output to 1. This creates an accepting affine flat of dimension >=N-a-k_F-1. Singleton acceptance forces k_F>=N-a-1, so k_P<=m-N+a+1. This argument credits U3411; does not sum physical gates across unrelated circuits. More generally a nonempty fixed (Py,z) fiber with <=2^ell accepted sources yields k_P<=m-N+a+ell+1.

Suppose two fixed linear maps H_i:F2^N->F2^b admit one common N-output inverse D(z,Py) on every y in X under BOTH modes: D(H_i y,Py)=y. Put c0=dim intersection_i(Row H_i+Row P). The linear map lambda -> sum_j lambda_j D_j modulo affine functions of (z,Py) has kernel contained in that intersection: evaluate any affine equality on zero and every unit source in each mode; this recovers its raw linear coefficient lambda. Hence output quotient rank >=N-c0. In particular if all D_j in W, m>=2N-a-c0-1. If L additional ANDs are appended to the same actual network, with arbitrary raw inputs, old wires and affine combinations allowed, but final outputs required globally invariant, the enlarged W still computes R and satisfies
L >= max(0, N-c0-k_P) >= max(0, 2N-a-c0-1-m).
For disjoint sketch row spaces, c0<=2a by dim(A+P) <= dim A+a and the dimension formula for intersections. Thus m+L>=2N-3a-1. This bound does not require syntactic separation of inverse wires from verifier wires. With a=0 and a syntactically seed-only subnetwork of M ANDs exact on both modes, the stronger previous U3429 bound M>=N+w+P2(w)-2 combines with the N-1 other gates needed after fixing z=0. No reliance on that stronger theorem for the new semantic bound.

## 4. Explicit cheap functional verifier countercontrol
For X=Ball_w take b=ceil(2 log2|X|+4), so b=O(s)=o(T), 2b=o(N) at the stated scale. Two independent random binary b by N matrices H0,H1 are cross-mode injective on X (H_i y=H_j y' implies y=y') and have joint rank 2b with positive probability. For unequal y,y', a collision has probability 2^-b, including distinct modes because at least one source is nonzero. Union bound <=4|X|^2 2^-b <=1/4. A nonzero linear combination of rows of the stack vanishes with probability 2^-N, so rank failure <2^(2b-N). Fix successful matrices. This is unconditional nonuniform existence with supplied matrix bits, not a free uniform key. Verification or exhaustive acquisition is charged separately. Under P=NP, collision existence for explicit matrices and polynomial-time membership Ball_w is an NP predicate and coNP verification plus prefix search finds a good pair in polynomial time at the explicit N scale. Compact acquisition does not follow. A3 U3453 supplies structured weighted-moment cross-injective keys, with its separate hypotheses.

Define R(y,z)=[wt(y)<=w] AND ([z=H0 y] OR [z=H1 y]). For each seed z at most one source y is accepted. Every y in X has accepting pairs for both modes. R(y,0)=delta_0(y) by cross-injectivity and linearity. One actual direct circuit uses <=N+2b+n ANDs: Hamming weight on power-of-two N uses N-1 ANDs (Boyar-Peralta exact result); comparator on n+1 bits uses <=n+1; two equality trees use 2(b-1); OR and final AND use two. Ordinary dense XOR acquisition O(Nb), weight and comparison O(N), gate descriptions and routing charged, two explicit matrices use 2Nb bits. No free gate sharing claimed. Output one bit. Evaluation O(Nb) bit-gate operations with a safe O(Nb) retained storage bound; fixed matrix acquisition excluded from evaluation but included in construction. The original sparse-radius m=N+o(T) AND upper is independent of collapse. Consequently every same-DAG invariant extraction on this actual verifier (and any verifier with at most this AND count) requires
L >= N-3a-2b-n-1
for disjoint rows, i.e. Omega(N) new ANDs when a,b=o(N). Mere truth of the functional relation is not a cheap decoder. This is a sparse-YES relation, not a full MCSP separator; NO/gap behavior on non-sparse genuine YES tables is not promised.

Iteration 2: for ANY full promise separator f with accepting set A, B=ceil(log2 |E|), E=non-NO set, B=o(N), choose cross-injective H_i on A by same counting with b=2B+O(1) and full stack rank; define R_f=f(y) AND ([z=H0y] OR [z=H1y]). Again globally exact functional verification, singleton zero seed, all genuine YES pairs, including sparse ones. Appending equality gates costs 2b ANDs, O(Nb) affine computation and fixed matrices. If original f uses m_f ANDs, any appended invariant decoder on the combined network requires L>=max(0,2N-3a-1-m_f-2b). This is a conditional inequality for every actual f, not a universal scalar gate lower bound. Small m_f yields an extraction deficit; large m_f is consistent with P=NP. Acquiring H can instead certify cross-injectivity on E with fixed PH and explicit N under collapse, no compact exponent guarantee. A3 U3453 gives direct sparse inverse and B3 U3458 yields omission with arbitrary source-selected modes; neither compels internal availability. C2 U3465 has exact normalization of genuine NO but no such availability. C1 U3464 relational receiver can ignore modes in its small-radius regime. These disfavor a generic extraction premise.

## 5. H* DAG, cost and strict sufficient targets
H=P=NP -> PH=P, coNP=P, BPP=P, fixed-level search and bounded explicit circuit minimization (Sigma2, charged candidate sizes) [established]. H -> E=NE and EXP=NEXP via time-constructible padding [established]. H -> EXP not subset P/poly (Meyer, Williams ICM Thm5.5), hence NEXP not subset P/poly [established]. Independent direct construction: under H lex-first hard N-bit table via N fixed Sigma2 prefix queries avoiding all circuits of size floor(N/(C n)) for large C; time poly(N), a hard E bit-language by explicit expansion, not a genuine YES table at s. No counting collapse follows. McKay–Murray–Williams Lemma 3.1 merge uses time-constructible s>=n, ell>=s^2, compact oracle gate input; with fixed solver exponent before beta gives near-linear-power scalar upper N^(1+A beta+o(1)), not N+o(T). H -> cheap actual invariant joint extraction or source-free generator below Sparse_Cover crossing [OPEN]. Cheap functional verifier plus compulsory extraction below 2N-a-c0-1 -> contradiction [proved scoped]. Complementary branch pays extra gates, uses raw copies/modes or no global inverse; compatible with H. Exact rank-volume, selector-cell, ordinary draft and scalar innovation floors cannot be added without matching actual signals.

Resource vector physical N+b, n,s,w,T, b,a,m,L,G, matrix bits 2Nb, gate description O(G log(G+N+b)), actual routing, uniform acquisition time, query lengths, output, workspace and CM. No oracle paid as a single ordinary Boolean gate. A1 sample lists, B1 spectral restricted recognizers, A2 repair, B2 scalar volume, C2 scarcity, B4 block-local intervention and A4/C4 elimination are scoped; A5/B5/C5 source-mask receipts require authenticated premises, not arbitrary decoder witnesses. No exact matching forbidden crossing:
| Region | Audit |
|---|---|
| Williams, FLMV, Lipton–Viglas | Williams Thm4.11 excludes general SAT time-space product exponent c+d<phi in its machine setting; subpolynomial-space threshold 2cos(pi/7) distinct; no same SAT algorithm/space bound here. |
| Information/communication/cell-probe | invariant quotient and paid copy rank, not physical time; dense acquisition charged. |
| CM/head/pebbling | CM=sum live physical bits over same execution including still-needed input. Tournament quadratic residence bound only under acquisition assumptions; no transfer to arbitrary MCSP or decoder. |
| Entropy | log V(N,w) seed floor; no heat or time identity. |
| Circuit size | exact scoped AND inequalities; ordinary O(Nb) upper, no fixed-power scalar lower; Kannan fixed exponent and ACC algorithms not general circuit separation. |
| Oracle-Levin | under H Kt(z)<=c(Kt^NP(z)+1) with explicit charged queries; no divergent same-output ratio, nor infinite fixed-PH high-Kt set. |
| Proof complexity/query | uniqueness is a relation, not a recovered witness. No unrestricted proof-system, branching-program or head-motion transfer. |

OPS Theorem 1.4 endpoint: some fixed epsilon>0, every sufficiently small fixed beta, Gap-MCSP at specified constant c not in Circuit[N^(1+epsilon)] implies NP not subset P/poly. No such improvement proved. Draft ordinary candidate 2N+N^((2+beta)/3-o(1)) remains additive even if valid.

BGS: PSPACE-complete oracle collapses P^A and NP^A. An arbitrary oracle gate computing delta_0 breaks the singleton affine-freezing argument at unit gate cost; a lookup oracle gives N seed-address output bits with N calls (query lengths separately charged). Thus scoped ordinary gate theorem does not extend to arbitrary oracle gates. AW asymmetric inclusions NP^(tilde A) subset P^A for some pair and NP^A not subset P^(tilde A) for another (Thms5.1,5.3); algebraic extensions agree on Boolean points, so the oracle lookup countercontrol also applies to unit-price algebraic gates. No essential class-separating inference established in either model. Natural proofs: no large constructive useful property against general polynomial circuits; no ETH/SETH or crypto hardness.

## 6. Finite audit and next target
Executed c3_functional_verifier_invariant_audit.py in Python. 40 cases, 467968 full (y,z) evaluations, 480 rank assertions, all final assertions passed. Small random cross-mode search initially failed to find sketches at selected tiny parameters; changed singleton cases to distinct column sampling, and weight-two case to coincident identity sketches (not evidence for disjoint rows). Cases with rank stack min(2b,N) cover both overlap and disjoint regimes. Counts concern exact finite relations and span rank, not minimum circuits or asymptotic validation. No proof closure.

Next: test actual collapse-derived merge circuit for globally source-invariant signal dimensions on a fixed accepted fiber, with all explicit acquisition costs; compare against U3453's external weighted-moment decoder and B3's common-anchor omission. A sufficient crossing would be m+L<2N-a-c0-1 for the specified relation; this is excluded unconditionally and cannot be inferred solely from functionality. More generally seek a native scalar lower-bound transfer with fixed exponent independent of beta, or a bound on external extraction work that is compulsory in the decision model. Preserve the distinction between output equality on accepted pairs and global invariance. No unrestricted scalar exponent improved.

## References
- C2 U3411 original https://github.com/j15marti/pvsnp/blob/34671d61b6c83530efa9d7eac403f9e39ce32f0d/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-17_164433Z_gate_fibers_invariant_multisketch_rank.md
- Oliveira, Pich, Santhanam, Hardness Magnification Near State-of-the-Art Lower Bounds, Thm1.4, https://theoryofcomputing.org/articles/v017a011/
- McKay, Murray, Williams, Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes, Lemma3.1, https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf
- Boyar, Peralta, Tight Bounds for the Multiplicative Complexity of Symmetric Functions, https://www.nist.gov/publications/tight-bounds-multiplicative-complexity-symmetric-functions
- Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, Thm4.11, https://people.csail.mit.edu/rrw/automated-lbs.pdf
- Williams, Algorithms for Circuits and Circuits for Algorithms, Thm5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf
- Aaronson, Wigderson, Algebrization, Thms5.1 and 5.3, https://www.scottaaronson.com/papers/alg.pdf
- Chen et al., Hardness Magnification and the Locality Barrier, ITCS 2020.
