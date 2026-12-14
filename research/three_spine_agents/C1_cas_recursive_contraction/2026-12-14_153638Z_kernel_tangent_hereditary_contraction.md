# C1: Rank-independent kernel-tangent contraction of the actual PCP score

UTC run identifier 2026-12-14 15:36:38. P versus NP OPEN. Unconditional finite theorem, collapse-dependent ordinary compiler under a separate representation premise, and precise countertest. No literature-priority claim.

## 1. Intake and target

Read current AGENTS.md, targeted current unconditional.txt entries and recent tail through U2555, coordination directive, original U2184, U2260, U2268, U2271, U2275, U2276, literal U2412 matrix and low compiler, U2543/U2545, peer U2549/U2554/U2555 and historical pnp U1063 (targeted, not archive-wide recertification). Consulted the shared PIAC library note, sections on the canonical family and audited sampled causal-strategy compiler. U2545 excludes the global additive-surrogate oscillation guarantee for all fine partitions and all baselines on an appended equality guard. This report replaces a single additive surrogate by a compact bank of lower tangents to a positive semidefinite interaction. It does not alter the actual U2412 verifier in the positive implication.

Originals:
- U2184 https://github.com/j15marti/pvsnp/commit/4da02adfb15609a84ec58ee2a564627ad5416fb3
- U2260 https://github.com/j15marti/pvsnp/commit/2d991db3ba7af6a497964e908003bd67b7dba265
- U2268 https://github.com/j15marti/pvsnp/commit/a45028e338330f343c71024f991490550969664c
- U2271 https://github.com/j15marti/pvsnp/commit/e611977e7d66d6b00850c40f9a75e8abcbef26fd
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2543 https://github.com/j15marti/pvsnp/commit/119c5bfa12688891f9195bdf1bdf619410cb14d5
- U2545 https://github.com/j15marti/pvsnp/commit/396b350ef751efc1a8a75e1816dbd49852d68d66
- U2549 https://github.com/j15marti/pvsnp/commit/89777a086126ef7dd10c8ac3a1c7679d1b94693b
- U2554 https://github.com/j15marti/pvsnp/commit/8d17101ae7322b7ab39a64a649dec3ee2f1bfe72
- U2555 https://github.com/j15marti/pvsnp/commit/8333b5816483f86cd097d6aad2fd5842c3e76fd6
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Primary literature: Ferrez, Fukuda, Liebling, Solving the fixed rank convex quadratic maximization in binary variables by a parallel zonotope construction algorithm, EJOR 166 (2005) 35–50, DOI 10.1016/j.ejor.2003.04.011, preprint https://www.cs.mcgill.ca/~fukuda/download/paper/qpzono0304a.pdf p1 visually inspected; their explicit fixed-rank algorithm is not a succinct arbitrary-rank decoder. Barman, Approximating Nash Equilibria and Dense Bipartite Subgraphs via an Approximate Version of Caratheodory's Theorem, STOC 2015, primary abstract https://authors.library.caltech.edu/records/g253f-z9e39; Maurey's empirical method and elementary Hilbert variance credited. Stockmeyer https://doi.org/10.1137/0214060 checked (approximate, not exact #P). No inference of source-specific representation from these papers.

## 2. Kernel-tangent contraction theorem (unconditional finite statement)

Let F(x) in [0,1] be any finite static proof score, P a partition of its address domain into nonempty finite blocks, and x_C the full assignment to block C. Suppose

 F(x) = c + E_{C~pi} a_C(x_C) + || E_{C~pi} v_C(x_C) ||^2 + R(x),

where pi is any probability distribution on blocks, v_C takes values in a real Hilbert space, and a_C is real. The representation is a hypothesis on the actual score, not necessarily a verifier representation. Denote z(x)=E v_C(x_C), let x* be any reference, V*=E||v_C(x*_C)||^2-||z(x*)||^2, and let omega=osc(R). For any positive integer K, choose K sampled blocks C_i (with repetition) and store their full reference assignments b_i=x*_{C_i}. Put w=K^{-1} sum_i v_{C_i}(b_i). Define local objective

 g_C(b)=a_C(b)+(2/K)sum_i <v_C(b),v_{C_i}(b_i)>.

Choose one canonical b maximizing g_C independently for every block (or additive error at most eta per block); these choices define one static xhat. Then some bank yields

 F(xhat) >= F(x*) - omega - V*/K - eta.

Stronger reference-specific form replaces omega by R(x*)-inf_x R(x). No feature rank, dimension, number of blocks or entire reference table occurs in the bank size. If every ||v_C(b)||^2<=B2, V*<=B2; take K>=B2/eps for loss <=eps. An upper bound on the actual second moment at reference suffices too.

Proof: iid sample C_i from pi. Independence and zero-mean centered vectors give E||w-z(x*)||^2=V*/K, so some fixed bank has squared error at most this value. Define A_w(x)=c+E_C g_C(x_C)-||w||^2. Exact square completion gives F(x)-R(x)-A_w(x)=||z(x)-w||^2>=0 for every x. Local maximization yields A_w(xhat)>=A_w(x*)-eta, since pi has total mass one. Thus F(xhat)>=F(x*)-[R(x*)-R(xhat)]-||z(x*)-w||^2-eta. Bound the two errors. All block assignments are static; w is common before any challenge. QED.

Important precision point: finite rational kernel entries, encoded and evaluated at their stated precision, suffice. If each local a entry is approximated within xi and each kernel value within xi, then local scores differ by <=3xi; maximizing approximate score loses <=6xi in true score, weighted total <=6xi. If the kernel approximation is merely approximate rather than exactly PSD, require the true mathematical PSD representation and error bound as premise; no claim that an arbitrary indefinite table is PSD. Exact dyadic circuits below avoid this extra error. The Hilbert vectors are never physically materialized; only a genuine computable kernel on two fully specified block assignments is used. There is no hidden exact #P query.

## 3. Charged ordinary compiler for literal U2412

MARKED CONTRADICTION: assume P=NP. Fix actual ordinary explicit QBF2 algorithm and the literal source-correct proof-oracle V of U2412 on unchanged U2184 Q1(m), M=m^(A+o(1)). Read source descriptor only as in that original theorem: explicit QBF2 decides source after actual M-size materialization, hence binary descriptor language is in E; efficient PCP yields polylog time, seed, query and address widths. It is not inferred to be PH on binary descriptor length.

Supply a common physical descriptor K0 containing exact partition Color/ordered List circuits with cap J (unary), block/slot widths, and ordinary circuits evaluating a_C(b) and kernel k(C,b,D,e)=<v_C(b),v_D(e)>. Finite signed dyadic outputs have explicit precision and all bits charged. Bank stores K full ordered assignments (at most J bits each), their block identifiers, lengths and routing metadata. Fixed polynomial-time matrix on explicit input verifies formats, obtains the actual block and ordinal for a requested address, evaluates the local score for a proposed b by K complete kernel evaluations, and uses exact rational comparisons. For a variable number of bank entries, K is explicit, no succinct repetition count. Rational division by K can be removed by multiplying the whole local objective by K; dyadic sums are aligned with charged polynomial bit arithmetic. Inputs include every port, full circuit code and bank bits. Global representation/partition validity is a sufficient existence premise, NOT assumed checkable in polylog time; malformed inputs are totalized with deterministic defaults, and final H checks actual proof, not its purported representation.

Fix once and for all the ordinary polynomial algorithms for the fixed NP prefix/threshold languages on these complete explicit descriptions and their finite exponents. To return the lexicographically first locally maximizing assignment, first binary search the bounded integer score range (output length explicitly charged), then use ordinary NP prefix decisions to find the lex-first attaining row. A fixed deterministic circuit BIT is obtained by circuitizing this algorithm at each physical input bound. No membership in NP on a logarithmic descriptor of a large query is asserted.

Pseudocode:
  BIT(m,K0,bank,address):
     identify block C, full ordered list and slot (cap J)
     if malformed: return 0
     calculate maximum over b in {0,1}^{|C|} of
        K*a_C(b) + 2 sum_i k(C,b,C_i,b_i)
        via exact fixed ordinary threshold and prefix decisions
     choose lex-first b attaining maximum
     return b[slot]

One complete query scale U=soft-O(|K0|+(K+1)(J+L+1)+P+polylog M), where L bounds all ID widths and P is physical output/precision width (all circuits and explicit data counted). Threshold search makes O(P+log K) calls, prefix search <=J+1 calls. A fixed ordinary exponent p bounds each explicit call including kernel computation and copy, buffer and failed queries. Thus total time <=U^(p+O(1)), space <=same on the same realization (sequential reuse gives a smaller cap only if actually proved). Let a_* be a sufficient fixed complete encoded circuit exponent for BIT, including the ordinary simulation overhead, with hardwired common input data. Fix before fractional scales. If U<=M^(d+o(1)), then |B|<=M^(a_*d+o(1)). Bank existentially hardwired, no algorithmic acquisition claimed for K0 or reference. If actual construction time for the bank is demanded, additional fixed-PH approximate score search on the complete bank description and actual deterministic proof evaluator works under strict acceptance slack, but its exponent must be separately charged; not used here. In particular no exact counting.

A sufficient actual source representation has all K0,J,L,P and K(J+L+1) inside U, and for some perfect reference
  R(x*)-inf R + V*/K <= 1/3.
With approximate kernels add 6xi; use strict slack if needed. Select K after actual exponent. If V*<=M^(b+o(1)) and fixed positive loss eps, K=M^(b+o(1)) suffices (with adequate constant); if J=M^(j+o(1)), the bank exponent includes b+j, not max(b,j). For a finite hereditary partition with child exponent theta<1 per level, fixed depth l reduces a parent block exponent j0 to j0 theta^l; this only helps if the SAME final partition admits the kernel representation, precision and second moment. No inherited kernel property or universal splitter asserted.

Retain literal U2412 H, not an H checking a guessed score model. Its R_H(m,v,u,z): validate B and shifts; replay the actual amplified V at all shifted seeds under universal hypothetical answer transcripts and supplied positive witnesses; accept immediate actual replay success or invalid claimed-one witness; otherwise require z select an actual reached claimed-zero occurrence and a genuine B witness there. The original covering construction gives high coverage if static B achieves >=2/3. For deterministic B, encode as B(j,w) ignoring witness w, with legal canonical zero width/assignment, and the same literal matrix. Exact same-H low: run its mandatory validation and immediate branches, then try each actual claimed-zero occurrence using canonical zero witness; each acceptance is an actual z, even on malicious arbitrary relational B. This deterministic subset low is complete on the constructed deterministic B and requires no extra common c. The entire first tape includes B, all shift generators, headers and padding; all actual universal transcripts and replies charged as U2412. Thus with a_*d<rho<delta/A and fixed strict slack, f=kappa=alpha=q=rho; Af<beta and A*kappa<delta, q<1, e=max(delta,Aq). No generic SAT on a full high-size residual needed. Fix H and exact low code once, including finite cutoff, before m varies. U2260 then gives D'<=H<=1-D' and genuine FALSE along its own progression. If the actual representation condition holds there for any sufficiently large m, the bank yields a winning deterministic root with all-u same-H admission, forcing D'=1 against D'=0. This is an explicit conditional route into the original target, not an acquisition from collapse.

END MARKED CONTRADICTION.

## 4. Countertests and improvement over global oscillation

U2545 equality guard on N fresh dummy bits x_i in {-1,1} has G(x)=(1+(N^{-1}sum_i x_i)^2)/2. At singleton partition take pi uniform, v_i(x)=x/sqrt(2) in R, c=1/2 and R=0. Exact dyadic kernel =x_i x_j/2. A perfect guard reference has V*=0 and one sampled bit suffices: tangent optimizer sets all bits to the common reference sign. U2545 excludes a single global additive approximation of small oscillation on this guard even for every baseline; a tangent bank succeeds with constant size. This is a strict improvement on that particular sufficient-condition countertest, not a proof about the full original PCP score. It shows cross-block correlations need not entail large bank cost.

Conversely, use N disjoint dummy pairs, mandatory uniform pair inequality. G=(1/N)sum_i 1[x_{2i-1}!=x_{2i}], has perfect reference (+1,-1) in every pair. For singleton blocks, pi uniform over 2N addresses, use v_{2i-1}(x)=sqrt(N)*x*e_i, v_{2i}(x)=-sqrt(N)*x*e_i; then ||E v||^2=G, exact integer kernel, R=0. For any bank of K singleton entries (even arbitrarily labeled), unprobed pairs get identical zero local objective, so the canonical lex-first choice (-1,-1) fails there. Score <=min(1,K/N); hence K>=2N/3 needed by THIS decoder/representation. Yet a compact alternating dummy assignment is perfect, so no general proof-circuit lower bound.

Moreover any exact singleton Gram-plus-additive representation with constant residual has total second-moment upper envelope >=N. Let d_i=pi_i(v_i(+)-v_i(-))/2. Its pairwise Fourier cross coefficient is 2<d_i,d_j>. For each matching edge magnitude is 1/(2N), hence ||d_{2i-1}||||d_{2i}||>=1/(4N). AM-GM gives sum_i ||d_i||>=sqrt(N). By Cauchy-Schwarz and ||d_i||<=pi_i max_x ||v_i(x)||, sum_i pi_i max_x||v_i(x)||^2>=N. This is a representation second-moment bound, not a bound on every bank strategy or on reference variance for arbitrary Gram factors. Grouping the actual matching pairs into size-two blocks trivially removes this particular interaction. No universal failure for all partitions claimed.

Both guards can be appended independently to actual V using a power-of-two N=Theta(M) and O(log M) coin bits, two addressed proof queries, tagged dummy routing. AND with original V preserves perfect completeness and soundness. Restricting original coordinates to a perfect reference recovers the guard score exactly; any full representation specialized to such coordinates must respect the relevant restricted score. Modified V*, H*, L* have their own U2260 progression; no inference about literal V from padding alone.

## 5. Finite tests

Executed independent exact rational tests (Python seed 14122026), 300 random 2–5 block binary assignment models with feature dimensions 1–4, random integer a and vectors, random rational residuals; enumerated all K=1–3 bank tuples (6997 total). Checked pointwise bound F(xhat)>=F(x*)-osc(R)-||w-z*||^2, expected squared error <=B2/K and existence bound. Zero discrepancies. Also enumerated singleton banks of size 1–3 on up to six disjoint anti-aligned pairs; no failure of K/N decoder bound. These are finite identity checks, not empirical coverage for the diagnostic PCP or asymptotic runtime.

Reproduction core:
    for bank in product(range(n), repeat=k):
        w = [Fraction(sum(vs[i][ref[i]][j] for i in bank), k) for j in range(dim)]
        xhat = tuple(max(range(2), key=lambda a: aa[i][a] + 2*sum(w[j]*vs[i][a][j] for j in range(dim))) for i in range(n))
        err = sum((w[j]-zr[j])**2 for j in range(dim))
        assert F(xhat) >= F(ref) - osc - err
    # Average errors, then check best score versus B2/k.

## 6. PIAC and next missing edge

If an independently acquired source-correct PCP for the exact canonical PIAC YES function admits this representation, then a deterministic proof circuit of exponent b(k) gives a one-round commitment before a random verifier seed. With complete remaining verification cost n^(v0(k)+o(1)), the shared audited sampling ledger gives E(k)<=max(b(k),v0(k))+b(k); for subpower overhead E<=2b(k). Fix actual SAT circuit exponent a first, then require aE(k)<k. No canonical source representation or crossing acquired. This nonuniform implication does not produce an ordinary CAS evaluator.

Smallest remaining edge: on the literal U2412 source, acquire one compact ordinary block kernel/score representation with reference-specific residual loss strictly <1/3 and variance/sample-size exponent small enough that the full K*J bank and local evaluator satisfy a_*d<rho<delta/A. No universal PSD low-variance premise follows from perfect completeness or P=NP. All finite Hilbert and prefix-search arguments relativize with matched charged oracle semantics; no nonrelativizing or nonalgebrizing hinge. No deterministic FLMV/Williams lower-bound inference. P versus NP OPEN; both strict high acquisition and joint coverage still unproved.
