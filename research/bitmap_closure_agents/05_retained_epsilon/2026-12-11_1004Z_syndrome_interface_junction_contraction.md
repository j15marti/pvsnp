# Syndrome-interface junction contraction for independent nonlinear regions

2026-12-11 UTC. Retained-epsilon track. Proved scoped algorithm and one-shared-index refutation compiler, with exact all-tree counterexample for vertex-atomic region coarsenings. No separation or unrestricted lower bound. Related state-space constructions in coding theory are classical; no claim of priority for syndrome trellises or tree realizations.

## Intake

Retrieved main README, both requested LaTeX manuscripts, PACD/CO-SACL (research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), EPD (research/indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), BSC 0311Z and HTC 0426Z at specified paths; reviewed relevant sections, not complete independent certification. Latest observed commit 96a9ba4. Retrieved DSA, previous SCTC, 0928Z adversarial, 0932Z synthesis, 0944Z affine-port, 0946Z batch rotations and 0953Z collective rank IPS reports. Other peer findings considered from synthesis and supplied reports. Change from selector-dependent trees: retain exact partial syndromes, not whole global nonlinear projections. Primary related literature: Kashyap, On Minimal Tree Realizations of Linear Codes, arXiv:0711.1383; Kashyap, Matroid Pathwidth and Code Trellis Complexity, DOI 10.1137/070691152. Our leaf constraints may be nonlinear and need exact actual attainability; linear-code decoding results are not imported as arbitrary SAT algorithms.

## 1. Exact syndrome interface theorem

Input: a supplied rooted full binary tree of disjoint independent Boolean variable blocks. Block i contributes a vector f_i(w_i) in GF(2)^m. Decide whether sum_i f_i(w_i)=t, where t is a fixed target. Add a singleton constant block contributing t, so the target is zero. All variable blocks must be disjoint and all original equations represented exactly. A shared separator assignment, if used, must be fixed before applying this theorem; existential separators in an UNSAT proof must ALL be considered, not chosen separately by different leaves.

Let A_i be the ACTUAL attainable set of f_i, U_i=span(A_i). For a node v, let F_v=sum of U_i inside v, O_v=sum of U_i outside v, D_v=F_v intersection O_v, and d_v=dim D_v. Here sums are subspace sums, except when applied to attainable sets, which mean Minkowski sum over GF(2). Compute F bottom-up and O top-down from O_root={0}, O_left=O_parent+F_right, O_right=O_parent+F_left. D_root={0}. All these are exact finite linear-algebra identities. If f_i is a square-free vector polynomial of bounded degree, its coefficient span equals U_i: evaluations lie in coefficient span, and each coefficient c_S equals sum over T subset S of f_i(1_T), by Boolean Mobius inversion. This authenticates spans from local coefficients without enumerating actual images, but does NOT turn span membership into actual attainability.

Define M_v = (sum_{i inside v} A_i) intersection D_v. Then the exact recurrence is

    M_i=A_i intersection D_i
    M_v=(M_l+M_r) intersection D_v.

Proof: one inclusion is immediate. If a+b is an attainable parent syndrome in D_v, a in F_l, b in F_r, then a+b belongs to O_v. Thus a belongs to F_l intersection (F_r+O_v)=D_l and b belongs to D_r. The disjoint local witnesses can be combined; no witness depends on any later universal challenge. This proves the other inclusion inductively. The original instance is feasible iff 0 in M_root. Replacing M_v by its span would generally be unsound as a feasibility test. Missing root zero in a verified overapproximation, however, is a sound refutation.

## 2. Junction exponent, not a product over levels

Define at each internal v

    j_v=dim F_l + dim F_r + dim O_v - dim F_root.

The kernel of (a,b,c)->a+b+c on F_l direct-sum F_r direct-sum O_v has dimension j_v since its image is F_root. Every legal triple automatically lies in D_l x D_r x D_v, and every (a,b) in D_l x D_r with a+b in D_v corresponds to precisely one such triple (a,b,a+b). Thus exactly 2^j_v legal junction records exist. In particular j_v <= d_l+d_r. Compute a basis by ordinary elimination, and enumerate these records rather than the full Cartesian product. This can be exponentially smaller. Each record needs only polynomial in the explicit encoding length to specify its coordinates.

For explicit bilinear f_i(x_i,z_i) (including affine terms), define r_i as the minimum of its collective column and collective row mixed ranks as in the 0953Z peer note. For each syndrome s in D_i, solve f_i=s by enumerating 2^r_i projected coordinates and linear elimination, not all block assignments. A constant leaf costs only one comparison. Put

    Z = 1 + sum_v 2^d_v + sum_internal v 2^j_v + sum_nonconstant i 2^(d_i+r_i).

For full explicit encoded length L, including the variable and coefficient lists, tree, target and dimensions, a conservative joint ordinary fixed-multitape bound is T=O(L^8 Z), S=O(L^2+L Z) bits. Dimensions and node count <= L under an explicit padded encoding. Explanation: Gaussian elimination on dense coefficient/space matrices with sequential scans costs at most L^6 per local operation/leaf branch. Store tables as lists of basis coordinates and bits. At a junction enumerate legal triples via the kernel basis and convert to the three local coordinates. Sequential merge-sort records by child coordinate, attach child flags by scans, repeat for second child, then sort by parent and OR the valid flags. Fixed-tape merge sort costs O(R log R) record operations for R records, each poly(L) bit cost; log Z=O(L+log L). Scan stored tables as needed once per node, at most O(L) passes, which is absorbed by L^8. Peak retained memory includes all tables plus current sortable junction records and elimination workspace, hence stated S (constant number of copies, record length O(L)). No free random access. This is one joint execution: CM<=T max(1,S), local tape-symbol transfer O(T), bounded-fan-in deterministic decision circuit O(T^2) conservatively; emitting explicit tables also costs their writes. An alternative lower-space recomputation is NOT combined with this time bound.

If there are K=N^(eta+o(1)) nodes, d_v<=delta log2 N, j_v<=zeta log2 N, and r_i+d_i<=theta log2 N, L=N^(ell+o(1)), then the original-scale time exponent is at most

    8 ell + eta + max(delta,zeta,theta).

No multiplicative exponent penalty per depth, no alternation per level. The constants 8 and the displayed max are independent of the fixed source clock d. This is a conditional structural contraction for supplied systems; neither L nor eta is automatically sublinear in d. In particular global collective mixed rank can be high while these parameters are small: take f_i=e_i x_i z_i + e_0 x_i, in private coordinate e_i and shared coordinate e_0. With h blocks, global mixed rank h but local rank 1, every proper cut interface has dimension at most 1 (even after adding a zero target leaf), and all junction exponents <=2. Enumeration overhead is O(h). Conversely a single large leaf or a large explicit source conversion can destroy contraction.

## 3. One-shared-index, one-universal-block refutation

A more useful admission mechanism need not compute or authenticate exact membership of each marked state. Guess one index containing the tree (or use an independently authenticated fixed tree), bases for F_v,O_v,D_v, and bit tables H_v on D_v. Require the following deterministic local checks under one universal selector.

* Source binding: actual block decomposition covers the source equations and preserves satisfiability, all block variables disjoint, coefficients authentic, target constant block present. This is a separate charged obligation, not proved for a generic virtual PACD source. With explicit input coefficients, check these directly; with a succinct source, use an independently verified reduction and indexed retrieval. Require well-formed tree and all node/leaf addresses (e.g. scan explicit tree).
* Check F_i=coefficient span, F_v=F_l+F_r, O_root=0, O_l=O_v+F_r and O_r=O_v+F_l, D_v=F_v intersection O_v. Check equality, dimensions, bases and all range conventions by Gaussian elimination on the actual retrieved local records. No unchecked rank claims.
* For each leaf and actual local assignment w_i, if f_i(w_i) belongs to D_i then its coordinate must be marked. Alternatively for bilinear leaves, challenge (syndrome s, projection p); if s is unmarked, its projected linear system must be inconsistent. Verify all p including infeasible fibers. This alternative can be much shorter than a whole assignment when r_i is small. No need to mark only reachable states.
* At every internal node, universally challenge (a,b) in D_l x D_r. If both marked and a+b in D_v, require that a+b is marked. Require root zero unmarked. All state retrieval and coordinate conversion charged. An alternative enumerates the exact kernel triples, with authenticated kernel basis.

Soundness: inductively H_v contains M_v. All actual leaf contributions in the interface are covered; exact recurrence forces every genuine globally relevant partial syndrome into the next mark table. Hence missing zero at root implies infeasibility. Completeness for every UNSAT instance with sufficiently large index/clock budgets: take H_v=M_v and the exact bases. This is a two-block verifier exists I forall j, with no extra alternations from depth and no independently chosen witnesses. It checks an explicitly finite inductive invariant, not the verifier's own soundness. Unlike exact SAT decision, overapproximation is safe only in this refutation direction.

Let B be the actual serialized index length, including all topology/bases/coefficient or decoder records and table bits. Let P bound the total explicit local record length needed for one check, including ambient vector length, local block coefficients, and coordinate/assignment lengths; let G be the charged source-binding and retrieval time per local check (including any additional checks). For an explicit tree checked by scan, with one fixed ordinary sequential verifier, a conservative per-branch time is soft-O(N+B+G+(P+1)^6). In particular scanning index at a constant number of selected addresses costs O(B) per lookup, and repeated local arithmetic uses copied local records charged in P^6. If a more complicated decoder is used, its total per-branch time must be added, not called free. Challenge length is O(P+log B+log K) for the explicit assignment or coordinate check, and included in the bound. Complete deterministic construction of tables uses Section 2 plus actual source conversion and all writes; if guessed, charge B, not the deterministic constructor.

Suppose auxiliary records have total length E=N^(e+o(1)), K=N^(eta+o(1)), d_v<=delta log N, and table serialization uses canonical fixed order, so B<=N^(max(e,eta+delta)+o(1)). Take P=N^(rho+o(1)), G=N^(g+o(1)). One ordinary verifier has a<=max(1,e,eta+delta,g,6rho), S<=T, CM<=T max(1,S), I_local=O(T), C_verifier=O(T^2). This is not the circuit size of the quantified admission function. For the explicit representation, E includes the serialized bases, coefficient data, tree and all required maps. If data are virtual, the displayed bound is conditional on actual small E and G; ambient coordinate expansion is charged in P. The inequality includes the per-branch read floor and applies to the full original input length N, not log horizon.

Under NP=coNP, use the fixed unary-clock coNP-to-NP simulation exponent gamma and retain the outer guess. PACD gives a fixed positive-density missed cylinder when

    gamma * max(1,e,eta+delta,g,6rho) < d-1.

If sound source-bound coverage of accepted inputs tends to one along any infinite length sequence for such a fixed d, this would contradict PACD. A sufficient retained condition is e(d)+eta(d)+delta(d)+g(d)+rho(d)=o(d), with d chosen AFTER gamma and all constants uniform for fixed d. Construction bounds for decision are distinct from admission bounds; local rank r_i may be large if an explicit local assignment fits P. For h shared separator bits, refuting an existential separator requires all 2^h values, either universal selection with a single committed table family (size charged) or a different sound proof. Do not infer free compression from independent good fibers.

## 4. Exact counterexample to universal low-interface or low-local-rank coverage

Let h>=3, complete graph on h vertices, ambient equation basis e_uv indexed by unordered edges. Give each vertex its own block with two independent bits a_{v,e}, b_{v,e} for each incident edge. Define

    f_v = sum_{e incident v} e * (a_{v,e} b_{v,e}),

where e denotes the corresponding basis vector. Each incident coordinate independently attainable, so U_v is exactly the coordinate span of incident edges. Across any bipartition A,B of vertices,

    dim(F_A intersection F_B) = |A| |B|.

The global collective mixed rank is h(h-1), and a coarsened block of g vertices has collective rank g(h-1) in the prescribed two-coordinate-region representation: each incidence contributes an independent unit row and column across the coefficient matrices. Consider ANY grouping of whole vertex blocks into leaves of ANY binary tree. If a group has size >=h/3, the maximum local rank is at least h(h-1)/3. Otherwise descend from the root to find a balanced vertex-weight cut of size between h/3 and 2h/3 (a deepest node of weight >2h/3 has children <=2h/3, one >h/3). Its interface dimension is at least 2h^2/9. Hence at least one local projection or interface table of the explicit deterministic algorithm has exponential 2^Omega(h^2) cost under this vertex-atomic format, even choosing the tree/coarsening optimally. All quantities concern an explicit polynomial-size coefficient system, no oracle or ETH/SETH. The same interface statement applies if a zero target leaf is appended, ignoring its zero weight. The problem is actually easy: for each edge choose endpoint products to realize the required bit, independently. Repartition into edge blocks and solve separately. To obtain an easy UNSAT instance add an independent inconsistent constant equation; the original edge-coordinate cut dimensions remain lower bounds, but a direct linear refutation immediately succeeds. Therefore this is a precise counterexample to mandatory low simultaneous local rank/interface for this supplied block geometry, NOT to semantic coverage by arbitrary refutations. In the admission variant, a high local rank alone does not even force a large index, since one can universally challenge whole assignments if they fit the charged time. A source-bound compiler permitted to regroup arbitrary individual variables or eliminate dead constraints is not ruled out.

At N-scale one may take h=N^alpha for a fixed alpha>0, so the forced rank or interface is Omega(N^(2alpha)), not O(log N). Explicit enumeration violates any fixed polynomial time cap in the specified representation when it is mandatory. This is the factor pushing that algorithm into its resource forbidden region; it is not a lower bound on the decision language. No actual canonical-source coverage theorem follows.

## 5. Executed finite controls

Python exact integer-bitmask GF(2) test, seed 20261211: 500 random systems with 2–6 independent bilinear blocks, two x and two z bits per block, 1–7 equation coordinates, random target and tree. Enumerated all 16 local assignments, verified coefficient span equals actual span, compared each pruned DP state with independent unpruned Minkowski sums, and compared root decision. 4,560 node-state comparisons; 2,030 junction cardinality checks (both legal-pair count and dimension formula); 4,557 single-true-mark deletions rejected by the one-sided closure verifier; 2,024 complete-graph cuts (h=3..10). Zero discrepancies. These test the recurrence and soundness controls, not a complete sequential implementation, rank-elimination runtime, source-to-block conversion, or collapsed admission.

## 6. Mandatory Williams audit

Buss–Williams original journal manuscript pp. 44,48,66 (PDF indices 43,47,65), Lemma 7.23 and Thm 9.18 checked as page images. In its stated random-access SAT inference framework (1<c, 0<epsilon<1, c+epsilon<2), start (mu,nu,l)=(1,c+epsilon-1,1). Set R_i=c(c+l_i epsilon)nu_i/(c+epsilon). The exact maximal composition is

    mu'=max(mu_1,R_1 mu_2)
    1/nu'=1/((c+epsilon)mu_1)+1/(R_1 nu_2)
    l'=l_2+1.

Include weakening/subsumption (operation E). ABE refutation exists iff an achievable triple has R=c(c+l epsilon)nu/(c+epsilon)<1 and c mu epsilon<1. This is exact for those rules, not all lower-bound methods. Williams's 2cos(pi/7)=1.8019377358 subpolynomial-space SAT bound excludes simultaneous deterministic random-access time n^(c+o(1)), space n^o(1), fixed c<2cos(pi/7), explicit SAT encoding length n. No such jointly bounded general SAT solver arises here; N, L, n and log horizon are not interchangeable.

Williams Improving Exhaustive Search Thm 1.1 (page 3 PDF index 2 checked) requires uniform deterministic or co-nondeterministic Circuit-SAT in 2^n poly(n^k)/s(n) time for every fixed polynomial gate exponent k, common superpolynomial s(n); yields NEXP not subset P/poly. Thm 1.2 requires fixed delta>0, time O(2^((1-delta)n)poly(m)) for arbitrary n-variable m-gate circuits; yields exponential circuit hardness in E^NP. These conclusions alone do not separate P,NP. ACC theorem is restricted to constant depth and fixed modulus, not arbitrary syndrome decoders. Attempt to translate general Circuit-SAT into the new low-interface model fails: no charged universal low-parameter decomposition, and padding/extra variables can destroy savings. No nonrelativizing transfer established.

Williams STOC 2025 TIME[t] subset SPACE[O(sqrt(t log t))] for ordinary multitape t>=n is separate, not time-preserving. Shalunov CCC 2026 explicit bounded-fan-in circuit evaluation O(sqrt(C log C)) space is separate. September 25 2026 one-writable-tape/head simulation O(T^(2/5)polylog T) assumes locally accessible initial symbols and unrestricted runtime; no free multitape conversion. October 2 Sibgatullin–Williams external-memory model allows arbitrary subset transfers and free input access; their unbounded-fan-in circuit evaluation space O(sqrt(C log C)) counts gates, not dense wire input time. December 9 fine-grained P-completeness paper makes RAM versus sequential reduction costs explicit. Li–Tell October 7/November revision supplies conditional average-case simulations, not unconditional exact source coverage. No separate time and space optima combined or fixed exponent extrapolated.

The contraction uses the actual GF(2) coefficient support and non-black-box source decomposition, but this fact alone does not prove a nonrelativizing/nonalgebrizing separation. Oracle gates need not admit the local polynomial representation and even an algebraic oracle may have high coefficient complexity. PACD/EPD diagonalization alone is relativizing; independent coverage is still the necessary new ingredient. No ETH/SETH or unproved lower bound used.

## 7. Next experiment

Use contextual batch rotations and paired-monomial identities to authenticate sparse syndrome generators and the change of ambient coordinates without writing a dense coefficient table. Specifically test whether a sparse row-basis change can eliminate the large private-coordinate contribution at each actual source cut while retaining exact source semantics and a compact shared mark table, and whether source-to-block conversion itself fits the original exponent. Compare against direct relational refutations, which bypass the vertex-atomic counterexample. Challenge to completing the proof: canonical-source coverage with the full charged exponent o(d); no genuine nonrelativizing/nonalgebrizing closure yet. The present result removes repeated alternation slowdowns for this structurally decomposed refutation, not the independent coverage requirement.

## Primary references

1. Kashyap, On Minimal Tree Realizations of Linear Codes, https://arxiv.org/abs/0711.1383
2. Kashyap, Matroid Pathwidth and Code Trellis Complexity, https://doi.org/10.1137/070691152
3. Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
4. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf
5. Williams, Nonuniform ACC Circuit Lower Bounds, https://doi.org/10.1145/2559903
6. Williams, Simulating Time With Square-Root Space, https://arxiv.org/abs/2502.17779
7. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html
8. OpenAI, Simulating One-Tape Time in Two-Fifths-Power Space, September 25 2026, https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026
9. Sibgatullin and Williams, Space-Efficient Simulations Beyond Multitape Turing Machines, https://eccc.weizmann.ac.il/report/2026/223/
10. Sibgatullin and Williams, Fine-Grained P-Completeness, https://eccc.weizmann.ac.il/report/2026/366/
11. Li and Tell, Trading Time, Space, and Alternations, https://eccc.weizmann.ac.il/report/2026/233/
12. Aaronson and Wigderson, Algebrization: A New Barrier in Complexity Theory, https://eccc.weizmann.ac.il/report/2008/005/

P versus NP remains open. Independent mathematical review and full sequential implementation pending.
