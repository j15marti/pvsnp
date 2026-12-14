# CAS-C1: Quadratic semantic scope and automatic bijunctive PCP contraction

UTC run identifier 2026-12-14 10:40:05. P versus NP OPEN. Scoped unconditional finite theorem and compiler implication, not literature-priority or a new unrestricted algorithm claim.

## 1. Intake and exact target

Read current AGENTS.md, relevant unconditional.txt entries/corrections and newest tail through U2479, targeted portions of originals U2184/U2260/U2268/U2271/U2275/U2276, original U2412/U2455/U2464, recent U2471/U2473/U2479/U2469 and historical pnp U1063. Read shared PIAC library note (retrieved first 250 lines including sampling and semantic cover; operative additional statements supplied in directive). Review targeted, not archive-wide certification. U2455 requires a physical cap on the union of ALL adaptive paths. U2464 requires common marginals. Neither is necessary on the bijunctive slice: bound the essential variables instead. This acquires the scope cap and exact local graph automatically, but not the mass of majority-closed seeds on literal V.

Original sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2455 https://github.com/j15marti/pvsnp/blob/d6ad6c7c6912331aa677a13fc14a32ca52632af8/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_090013Z_semantic_bijunctive_scope_contraction.md
- U2464 https://github.com/j15marti/pvsnp/blob/6f0861120922ee9f078b8086603f7f7d9273c1dc/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-14_093535Z_pcp_sublattice_marginal_quantile_contraction.md
- U2473 https://github.com/j15marti/pvsnp/blob/be9e7773ab00a21f1438167f94e1094d1881a128/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_100419Z_entailment_signed_quotient_pcp_high.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Primary literature: Schaefer, The Complexity of Satisfiability Problems (1978), DOI 10.1145/800133.804350, original text (definition of bijunctive and Lemma 3.1B) retrieved from https://www.khoury.northeastern.edu/home/lieber/courses/csg260/f06/materials/papers/max-sat/p216-schaefer.pdf (page-image retrieval failed). Allender et al., Refining Schaefer's Theorem https://people.cs.umass.edu/~immerman/pub/csp05.pdf, pp1-2 text and p2 image verified. Classical majority-closure characterization and sensitivity/certificate inequalities credited. U2455's bounded-radius decoder reused with original proof inspected, not a claim that ordinary 2-SAT on a succinct description is in P.

## 2. Essential-variable theorem (unconditional)

Let f be any finite Boolean function whose nonempty accepting relation R is bijunctive (equivalently majority-closed). Let c be the minimum size of ANY accepting certificate and s1 the maximum sensitivity at an accepting assignment. Let E(f) be the set of essential coordinates, those for which two total assignments differing only there have opposite f values. Then

    |E(f)| <= c(1+s1).

In particular, if f has an ordinary adaptive exact decision tree of maximum depth h, then |E(f)| <= h(h+1). Constant functions have empty essential set. The bound depends on semantic depth, not the union of all path queries.

Proof. Fix a certificate C of size c and a satisfying assignment extending it. Complement coordinates so the certificate literals are NOT x_i for i in C (this preserves 2-CNF and all complexity measures). Use an equivalent 2-CNF without tautologies or auxiliary coordinates; classical majority closure gives the exact unary/binary projection hull, by the induction matching any three overlapping (k-1)-subsets. Every clause must contain a literal fixed true by C, since otherwise there exists an extension falsifying it. For each i in C let J_i be the distinct j outside C occurring in clauses with NOT x_i, provided x_i=1 occurs in some satisfying assignment; otherwise set J_i empty. In any satisfying assignment with x_i=1, all those clauses force their respective j bits. Flipping any one such j violates a clause. Thus |J_i|<=s1. Every essential j outside C must occur in some clause violated by flipping j from a satisfying assignment, and this clause has its certificate literal NOT x_i false at that assignment, so j belongs to J_i. Summing gives |E|<=c+sum_i |J_i|<=c(1+s1). Both c and s1 <=h: accepting paths are certificates and any sensitive coordinate must be read on its actual path. QED.

Quadratic order necessary: r selectors a_i are constrained by pairwise at-most-one, and each a_i=1 implies t private bits b_ij=1. All r+rt coordinates essential (choose all zero selectors and make a private bit zero to witness selector relevance; choose its selector active and all private bits one to witness private relevance). Query r selectors then at most t private bits; h<=r+t. Take r=t to obtain |E|=h_declared^2/4+h_declared/2, hence no general o(h^2) upper bound. This is a scope example, not a lower bound on unrestricted SAT.

For the sublattice case of U2464 (R closed under both AND and OR), stronger |E|<=2h. The global coordinatewise minimum and maximum are in R. Fixed coordinates are sensitive at both. Restrict fixed coordinates; free coordinates have full unary projections and their pair projections contain 00 and 11. Thus the exact bijunctive representation has only implications between free coordinates. Every essential free coordinate occurs in a nontrivial implication, so flipping it from the all-zero free minimum (if source) or all-one free maximum (if target) violates an implication. Therefore E is exactly the union of the two extreme sensitivity sets, each of size <=h. This uses both closures, not just meet closure.

Raw scope countercontrol: read l selector bits, query the selected one of 2^l distinct dummy addresses, ignore that answer and accept iff a separate bit is 1. All-path scope >=2^l with depth l+2, but |E|=1. An ordinary replay can genuinely contain these reads; semantic elimination does not alter V or grant free replay. This exhibits the exact distinction from U2455's raw scope cap.

## 3. Exact source extraction without a raw scope bound

Fix literal U2412 V on binary m, actual U2184 Q1, M=m^(A+o(1)), maximum actual query count h=poly(log M), address width L0=poly(log M). Optional one common physical pin circuit P(j) with values 0,1,*; P all-free is permitted. All statements concern the exact accepting relation of V on all unpinned padded addresses, not just its honest paths. No assumption of constant queries. Actual replays respecting pins, clocks, repeated addresses and aliases take polynomial time in the full input (m,P,s).

Retain seeds exactly when their accepting relation is nonempty and majority-closed. Nonemptiness is NP; failure of majority closure has the U2455 four-path witness: three accepting paths, one rejecting path, supply three consistent partial assignments on the union of their actual addresses, and ensure the rejecting path uses their pointwise majority. All four paths then extend to total static proofs. This is an NP witness, even if all-path scope is exponential.

ESS(m,P,s,j) is NP: guess one accepting path and one rejecting path, with values consistent with two total assignments identical off j and opposite at j. On shared addresses other than j the bits agree; at j they are opposite when both paths read it, otherwise extend the unread value appropriately. Respect pins on both; if j is pinned reject. Replay all actual adaptive reads. Necessity follows from an actual sensitive pair; sufficiency follows by extending the compatible finite partial assignments. An unqueried address is never silently accepted as essential.

For a retained seed, the theorem gives K=h(h+1) essential addresses, without enumerating or capping the raw all-path scope. Values on these alone determine acceptance: change every other coordinate one at a time in the finite domain, preserving acceptance by definition of inessentiality. Exact forbidden unary/binary tuples are detected by absence of a genuine accepting path compatible with the corresponding one or two pins. Restrict endpoints to ESS, so unused variables are not introduced as scope vertices. For each retained seed these clauses exactly describe acceptance; majority closure implies the projection hull theorem. Empty essential scope with nonempty relation is automatic acceptance.

One fixed PH predicate defines the full actual skew-symmetric implication graph by existential seed receipts and the exact retention, ESS and forbidden projection tests. No raw scope list, truth table, exponentially large graph, global joint distribution, or source YES/NO test on short descriptor is required. A physical unary cap 1^D makes existence of a path of length <=4D a fixed PH predicate: guess all vertices and verify the fixed PH edge receipts using a fixed PH oracle level; NP^Sigma_k remains fixed PH. Negative forced status, priority-prefix minimum and all validity checks are fixed finite PH combinations, independent of D. Invalid paths cannot create an edge. This is a new automatic semantic-scope reduction into U2455, not a new arbitrary graph splitter.

## 4. Coverage bound and fully charged same-high transfer

Apply the inspected U2455 decoder to the actual implication graph. For arbitrary integer D>=1, use one common force radius F uniform in [2D,4D), reach radius R uniform in [0,D), and shared five-wise-independent priority hash on signed literal IDs. For a good seed (no scope variable with both complementary paths of length <=4D), the original proof bounds failure by

    epsilon_D = min(1, 2K(1+9 L ln 2)/D),

where L is full signed-literal width. Briefly: forced-edge failures require a force-radius threshold event of width two; unforced-edge failures require one of two forward-reach-set minima to change on extending R by one. U2455's five-wise hash gives min-change probability <=9 times the relative set increment (including ties); summing over R telescopes logarithms to <=9 L ln2/D. Union over at most 2K scope literals, not all graph edges. Exact implication satisfaction implies exact V acceptance because only essential coordinates were removed. One common R,F,hash has actual static score >=lambda_good*(1-epsilon_D). For a genuine FALSE source with a perfectly accepting reference extending P, all retained constraints are simultaneously satisfiable and all retained seeds good; then lambda_good equals the exact retained mass lambda. No convergence or diameter hypothesis. In particular D=4096 K(L+1) gives score >=11 lambda/12. For any fixed positive slack over 2/3, a sufficiently large polynomial-in-log-M D suffices.

MARKED CONTRADICTION: assume P=NP. First fix actual explicit QBF2 decision algorithm and actual source PCP V from U2412 (E descriptor via full explicit construction, then efficient PCP; do not infer PH on binary m). Fix actual ordinary algorithms for the finite fixed PH languages above, including their complete-input time exponent p, and a sufficient fixed full circuitization exponent a_* (includes p and overhead) for the complete decoder. Only then choose fractional input cap d, radius exponent tau and root cap rho with a_* max(d,tau)<rho and A rho<delta<beta<1. Original A,beta,delta and V stay fixed. Take |P|<=M^(d+o(1)), D<=M^(tau+o(1)); all fixed small exponent slack explicit. Complete pinned bounded-path queries have physical length U=O((|P|+D+1)poly(log M)). Unary D, all pins/ports, literal IDs, source descriptor, hash field data and actual replay work count. No oracle gate or pointer standing for a long query.

Ordinary ProofBit(j): evaluate P(j) if pinned; otherwise decide both forced statuses by exact bounded path (if both, fixed default); if neither forced, recover minimum priority among unforced reachable literals for each sign via exact prefix-existence calls; output the sign prescribed by U2455. Each prefix uses the full query with unary D and complete P, and all searches have poly(log M) iterations. For serial index i, T_(i+1)<=T_i+U^(p+o(1))+soft-O(U), with fixed polynomial clock, including every failed call. Same realization T,S<=M^(p max(d,tau)+o(1)), retained query buffers and output charged; circuitization yields one deterministic B of physical encoding <=M^(a_* max(d,tau)+o(1)) with actual common P,R,F,hash,D,m hardwired. It may generate unary D internally, fully paid. No bound on finding favorable P or parameters is asserted; they are existential common physical data, existence by averaging only. No P needed on no-pin slice; for polylog D the full B is polylog.

Keep literal U2412 H at its declared root cap rho, not a surrogate:
  validate actual B and shift data; universally receive base seed and actual shifted hypothetical transcripts plus all claimed-one receipts; replay V on each shifted seed with actual addresses; accept immediately for any accepting replay or invalid claimed-one receipt; otherwise existential z selects a reached claimed-zero and a genuine positive B receipt. Mandatory errors reject, exact U2412 totalization retained.
Its first-difference proof gives family soundness against EVERY legal B (not just our deterministic construction). Coverage follows when the deterministic B score>=2/3. Every branch, root including shifts, and universal receipt tapes cost M^(rho+o(1)); f=kappa=alpha=rho. For low use literal same R_H and actual root, replay mandatory checks and immediate cases, else try canonical zero witness at every actual reached claimed-zero. This is sound for arbitrary B (acceptance exhibits actual z), exact on constructed deterministic B ignoring witness. Extra common c empty. q=rho, a direct row under U2260 (also singleton positive envelope U2268), no unpaid SAT or new high root. e=max(delta,A rho); max(1,e)<A. All caps and codes fixed before m and actual progression.

Thus sufficient joint contract on the required sources is lambda_good*(1-epsilon_D)>=2/3 and a_* max(d,tau)<rho, A rho<delta. On the actual fixed (L,complement H) progression, U2260 gives D'<=H<=1-D', D'=0 and Q1 genuinely FALSE. A qualifying proof circuit would force D'=1, impossible. This proves failure of the contract on that progression, NOT its acquisition from collapse.

Sharper no-pin consequence on this SAME progression: let P all-free and lambda(m) be actual mass of nonempty majority-closed seed relations. Under marked collapse V has a perfect reference on all sufficiently large progression members. Fix any positive rational tau with a_* tau<rho and D=ceil(m^(A*tau)). The decoder's exact input/physical costs satisfy the strict cap. Hence necessarily lambda(m)<(2/3)/(1-epsilon_D) eventually (epsilon_D<1); otherwise coverage contradicts the fixed pair. In particular

    lambda(m) <= 2/3 + M^(-tau+o(1)),

for every such fixed tau (upper bound with subpower factors, not equality). The progression does not vary with tau: H,L accept all legal capped B and are fixed independently of decoder parameters. Thus nonbijunctive seed mass >=1/3-M^(-tau+o(1)) there. This is a conditional structural restriction on the literal V's actual FALSE progression. It does not assert that such a V cannot exist, or that its proof is hard in an unrestricted sense.

END MARKED CONTRADICTION.

## 5. Adversarial controls, PIAC, remaining edge

Automatic majority mass still fails. Append a mandatory independent OR3 on three fresh proof bits to each seed of any perfect-completeness source-correct V. Soundness does not increase and perfect completeness survives. For each old seed having nonempty accepting relation, fix one accepting old assignment and use the three dummy unit vectors: their majority has dummy 000 and rejects. Thus every nonempty new accepting relation fails majority closure and no-pin retained mass is zero. This is the U2455 source-preserving different-verifier countercontrol, not a counterexample about literal V's actual mass. A constant dummy pin circumvents that particular augmentation. It proves why PCP completeness/query depth and ordinary PH algorithms cannot alone justify the mass premise for arbitrary source-preserving designs. The sharp quadratic selector example above prevents replacing K by O(h) for general bijunctive relations.

PIAC separate conditional transfer: for each fixed k, assume an actual source-correct local PCP for the canonical f_(k,n) YES predicate (under collapse the explicit truth-table algorithm is n^O(k), hence such a PCP can be built on binary n and x via E and the efficient PCP theorem). If on EVERY YES x the actual majority-closed mass is >=2/3+fixed slack, using the no-pin construction and D=poly(log n) supplies a static B of size poly_k(log n). On NO x no B has score above soundness. One-round actual public-coin protocol commits B then evaluates V, full message/branch size poly_k(log n), hence audited PIAC E(k)=0 via shared lists. For any fixed k>0, aE(k)<k. But mass has not been acquired on the canonical family. If |P|+D<=n^(d(k)+o(1)), branch/message exponent <=a_* d(k) with polylog local replay and soft-linear universal circuit evaluation where applicable, giving conditional E<=2 a_* d(k) (or charge larger actual universal-evaluation exponent). No canonical-source crossing established, and no nonuniform SAT circuit used as a uniform CAS verifier.

This iteration has removed the raw path-scope cap from U2455 and the common-marginal premise from U2464 on the bijunctive slice. It does not supply a universal finite hereditary splitter. The ordinary U1063 recurrence cannot reduce a current-scale SAT call without genuine explicit fractional query lengths; here there are only paid bounded-path/prefix calls, and no parent-scale recursive call. Next smallest target: prove that some compact pin/layout circuit agreeing with a genuine reference makes enough literal U2412 seed relations majority-closed, with a charged exponent d below rho/a_*. Alternatively analyze the actual efficient PCP algebraic checks for a different exact polymorphism. Neither follows from the finite theorem. This proof uses finite decision-tree semantics, bounded explicit PH queries and source-authenticated replay; it relativizes under matched paid access interfaces. No bypass of relativization, natural proofs or algebrization, no deterministic FLMV/Williams crossing, no P versus NP separation.

## 6. Executed finite audit (not an asymptotic benchmark)

Python enumerated all 65,535 nonempty 4-bit relations by computing their unary/binary projection hull, 4,169 were bijunctive; verified the certificate/sensitivity inequality and exact optimal-depth bound for all. For 731 sublattices verified the equality of essential variables with the union of the two extreme sensitivity sets and the linear bound. Independently 1,000 random depth-five decision trees over five coordinates (repeated reads possible) checked 5,000 essential-address predicates by compatible accepting/rejecting paths against exact truth-table sensitivity. Zero discrepancies. See companion pseudocode below; the executed script additionally computed optimal decision-tree depth by memoized restrictions.

    for each nonempty R subset {0,1}^4:
        hull = intersection of all unary/binary clauses true on R
        if hull != R: continue
        E = {j: some x has R(x) != R(x xor e_j)}
        s1 = max_{x in R} count of j with x xor e_j not in R
        c = min_{x in R, S subset [4]} |S| such that every y matching x on S is in R
        assert |E| <= c*(1+s1)
        D = exact recursive decision tree depth by restrictions
        assert |E| <= D*(D+1)
        if closed under meet and join:
            lo = AND R; hi = OR R
            assert E == sensitive(lo) union sensitive(hi)
            assert |E| <= 2*D
    for 1000 random trees (seed 2479):
        enumerate all 32 total assignments and actual paths
        for each of 5 addresses:
            compare actual sensitivity with opposite-output path compatibility off that address

The mathematical proof is independent of these finite experiments.
