# ADRA-1: Affine dual rank admission and the compact-source complexity of linear compilation

December 11, 2026, 00:02 UTC (December 10 Pacific). Status: scoped exact admission, unconditional diagonal resource exclusion, and exact complexity characterization of a strong affine-compilation contract. P versus NP remains open. Standard linear algebra and succinct complexity are used with explicit original-scale accounting; no priority claim or independent formal certification.

## 1. Intake

Retrieved the root [README](../../../README.md), observed blob 62b37582af16b10b83dd38540a8797029419c663; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), 83d9ab875edd908e57046cff034268d967fc4842 (identical to the retrieved [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)); [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), 9adda406d3e199c095258ccfcbb69630498dfd5f; and the actual [PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [TCR](2026-12-10_2206Z_TRANSCRIPT_CONSISTENCY_RANDOMNESS_FRONTIER.md), [SCR](2026-12-10_2303Z_SAMPLED_CORE_REFUTATION.md), [ITRA](2026-12-10_2300Z_INTEGER_TENSOR_RANK_ADMISSION.md), [ASL](../../time_indexing_agents/06_proof_integration/2026-12-10_2301Z_auxiliary_state_lifting_and_quantified_cut.md) and [RWB](../../time_indexing_agents/06_proof_integration/2026-12-10_reverse_weight_bridge_pairing.md) reports. RWB adds conservative nonlinear extension gates and reduces virtual record count, not the existence of a small decoder. ASL's local lifting exposes a projected cut predicate; ITRA charges joint width.

The latest actual source excerpts from the other tracks were also consulted: [RFS](../07_fixed_clock/2026-12-10_2311Z_ROLLING_FRONTIER_SPARSE_SUMMARY.md) (restricted directional workspace and sparse macro summaries); [RIDC-6](../08_robust_algebraic/2026-12-10_2322Z_RIDC_HADAMARD_SOFT_CURVE_CORRECTION.md) (weak binary prediction to exact correction, with inverse advantage charged); [HAT](../09_dependency_fast_forward/2026-12-10_2338Z_INDEXED_HYBRID_AFFINE_CLAUSE_TUBES.md) (hybrid affine/clause state-local certificates, coefficient access); [MPRC](../10_circuit_hardness/2026-12-10_2345Z_MATROID_PACKED_RELATIONAL_COVERAGE.md) (matroid independence instead of raw query multiplicity); [SSSA](../11_admission_shortcut/2026-12-10_235031Z_SEPARABLE_SUPPORT_SPAN_ADMISSION.md) (exact span checking of separable matrix chains); [CRF-4](../../time_indexing_agents/01_diagonal_reflection/2026-12-10_2213Z_polarity_certified_selector_reflection.md), [SRI](../../time_indexing_agents/02_epsilon_contraction/2026-12-10_2215Z_synchronized_relational_index_and_interpolation_gap.md), [SPI](../../time_indexing_agents/03_algebraic_certificates/2026-12-10_2226Z_support_projected_inductive_invariants.md), [RCA](../../time_indexing_agents/04_resource_barriers/2026-12-10_2244Z_retained_checkpoint_amplification.md) and [FDR](../../time_indexing_agents/05_magnification_witnesses/2026-12-10_2252Z_first_dead_prefix_refutation.md). These source passages guide this targeted synthesis; the entire historical corpus is not independently certified. The new proofs below do not assume any claimed general contraction in those reports.

Cross-read actual pnp [UWI](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex) passages. They distinguish the common-input quantifier, hereditary coverage, and actual acquisition. AXIOM-LOCAL source binding is used only as it occurs in IHD; targeted path search did not recover an independent verified contraction theorem. No uncharged reflection is invoked.

## 2. Exact rank-sensitive affine admission (ADRA-1A)

Fix integer d>=3. U_d is the bounded ordinary nondeterministic simulator of PACD: on a valid code prefix p and input x of total length N, it accepts iff one branch of the encoded machine on x accepts within N^(d-1) native simulated steps. C_d is its complement on valid inputs. The fixed simulator fits coNTIME(O(N^d)) for C_d using the specified common-tape overhead. Restrict to compact x=p followed by zeros if stated, using z=(p,binary N). Obtain z by a real initial scan in soft-O(N); invalid inputs reject. Prefix metadata and source access are charged. All fixed self-codes eventually fit.

Let a fixed uniform authenticated generator give a finite GF(2) affine system A_z v=h_z. Row identifiers have length at most r(N), variable identifiers have a charged explicit length, and a complete sparse row is returned in worst-case ordinary tape time Q(N), including RHS, all output bits, ranges, repeated-label normalization if needed, source access and generator state reset. Charge metadata setup separately; assume polylog N for the compact case. Row counts need not be polynomial: even exponentially many virtual rows are allowed if the address and actual retrieval costs are charged. A bound Q is a real bound for every legal row and malformed calls are rejected. Assume positive-source completeness: if U_d(x)=1, the affine system is consistent. This is the soundness requirement for using inconsistency as admission of C_d; it is not derived from a statistical gap. It must hold for all valid positive inputs, including the self-selected source. No equivalence on negative inputs is assumed.

Write rho_z=rank_GF2(A_z). If the affine system is inconsistent then there exists a set S of at most min(number of rows,rho_z+1) distinct rows such that

    XOR_(i in S) A_z[i,*] = 0,
    XOR_(i in S) h_z[i] = 1.                            (1)

Proof. Inconsistency means the augmented matrix has rank rho_z+1; equivalently (0,...,0,1) belongs to the span of the augmented rows. Expand that vector in a row basis of the augmented matrix. Over GF(2) each basis coefficient is zero or one, giving (1). Conversely XORing equations in (1) gives 0=1. No basis construction or rank certificate is needed for verification.

Guess an explicit list of at most K row addresses. Retrieve the actual rows, emit all variable labels with their nonzero coefficients, sort the emitted labels on ordinary multitape tapes and test even multiplicity of every label; check odd total RHS. Duplicated selected rows may be allowed because their contributions cancel. For total generated bit length L=O(K(Q+r+1)), variable-length merge sorting and scans take soft-O(L) time (as in TCR). Check correct clock, address domains and all actual-source bindings. Every accepted list is a sound inconsistency witness, even for arbitrary guesses. There is no requirement to discover one efficiently.

Hence for K=N^(kappa+o(1)), Q=N^(q+o(1)), r+1=N^(tau+o(1)), all fixed nonnegative exponents, the exact one-block admission takes

    T = soft-O(N + K(Q+r+1)),
    u = max(1, kappa+max(q,tau)).                        (2)

For the compact source the inner verifier with its descriptor has exponent a=kappa+max(q,tau); the initial scan is outside this inner computation. For the explicit-source version, Q must also pay all actual input access. The N term cannot be removed. Fixed positive rational caps and strict slack make every clock constructible.

## 3. Diagonal consequence and what it does not imply

**Factor pushing an algorithm into a forbidden region (proved, scoped):** fix any such uniform positive-complete generator for U_d. If kappa+max(q,tau)<d-1, then (2) defines a sound nondeterministic admission for C_d whose every branch is faster than its simulated deadline on its own prefix. PACD makes that entire compact zero-suffix family eventually accepting in C_d, while the admission rejects for all sufficiently large N. Every inconsistent system on this same family must have minimum dual support >K and rank >=K (for integer K>=1). Alternatively the generator fails negative-source coverage and gives a consistent system there. The explicit-input domain gives a fixed positive-density cylinder with the same alternative. No collapse assumption is needed. The excluded resource is ordinary nondeterministic admission time, not time for an arbitrary SAT algorithm.

One may fix the generator and implement a clocked admission guessing row lists of arbitrary length and rejecting on timeout. When row and address operations have polynomial bounds, a sufficiently large fixed polylog slack absorbs sorting, counters and clock overhead. For the resulting single self-prefix, every inconsistency witness whose explicit retrieval/verification ledger fits N^(d-1)/polylog N would be accepted, which is impossible eventually. Thus this same prefix has either failure of coverage or a genuinely large explicit dual-verification ledger. In particular, if a uniform complete-row clock Q and address cap r are known, the upper bound by rank in (1) gives a necessary inequality of the form

    (rank(A_z)+1)(Q+r+1) > N^(d-1)/polylog N

on the inconsistent members of that prefix. Interpret this only with the stated clock/setup hypotheses, not as a lower bound on a different representation or an arbitrary implementation. Rank can be much larger than minimum dual support, so the converse is false.

For D_d instead, assume the generator is consistent on every negative D_d instance and inconsistent on covered positive instances. The compact one-block predicate uses one SAT slowdown under P=NP, with model-matched quasilinear Cook-Levin reduction: max(1,c*a)<d-1 excludes its coverage on its own prefix. Otherwise use the fixed unary-clock slowdown gamma instead of c. No small-space premise is needed.

Compared to SCR, affine checks remove the complement slowdown for explicit dual witnesses. For a perfectly complete PCP with a common immutable assignment proof and each seed testing a conjunction of authentic affine equations, every U_d-positive has a satisfying assignment to all rows. On a statistically sound U_d-negative, the system of all rows is inconsistent (if consistent, that assignment wins every seed). Thus (1) applies to the entire seed-indexed system without enumerating seeds. This is conditional on the actual verifier being affine; perfect completeness and statistical soundness do not make a general PCP affine. If r or Q is large, (2) pays it. For example d=3 and polylog row time and addresses require kappa<2 on the co-source, not kappa<2/gamma.

**Challenge to completing the proof:** produce such an original-source affine scheme with subcritical rank/retrieval on every eventual accepting prefix from NP=coNP itself. The unconditional diagonal theorem means a universal subcritical one-block scheme cannot simply be asserted as an unconditional conjecture. No construction from the collapse has been found.

## 4. Dense coefficient-wise dual indices (ADRA-1B)

A large-rank or large-width system may still have a compact virtual dual index. Suppose the genuine source instead provides a coefficient accessor G(z,row,variable) and RHS accessor with charged time G, with row and column labels explicitly bounded. Guess B bits containing an index for a finite list of selected row IDs and a mate map. A virtual active occurrence is (list slot, variable coordinate) whose authentic coefficient is one. Include an additional constant column for the authentic RHS. Use the same decoder on every challenge. Require one designated active constant occurrence unpaired. Universally check one slot and one column: inactive occurrences are ignored, the designated constant is checked directly, and every other active occurrence has a distinct, in-range, active mate in the same column, with mate-of-mate equal to itself and with neither member equal to the designated occurrence. Header/range/clock syntax checked independently. All selected row identifiers valid (check even if row zero). Since the finite occurrences in each ordinary column partition into two-element sets and the constant column has exactly one leftover, (1) follows. No matrix rank computation, PIT or whole-row scan is used.

For virtual list length K and variable/row counts not necessarily polynomial, charge every address bit. If complete decoder calls cost Q, all addresses and count headers have total length H_addr, and the genuine accessor costs G, the two-block branch time is soft-O(M+B+Q+G+H_addr), where M is the actual source-handling cost in that branch. On compact z let these nontrivial costs have respective exponents b,q,g,h (b for the complete certificate, h for all address lengths); a=max(b,q,g,h). Under NP=coNP, use the single fixed unary-clock complement conversion inside the outer guess and require gamma*a<d-1, plus initial scan. On explicit input replace a with max(1,a). On D_d under P=NP use the two slowdown threshold with c^2 (or gamma^2). This is the affine specialization of paired-occurrence admission, now emphasizing coefficient-wise retrieval and the different rank-versus-index frontiers.

Example (exact control). For L>=3, rows x_i+x_(i+1 mod L)=0 except row L-1 has RHS 1. The coefficient rank is L-1: a subset of rows with zero XOR must choose every cycle edge or none, since each vertex has degree two; the full cycle is the unique nonempty support of contradiction, of size L. Yet the mate index is just neighboring row arithmetic and the unique RHS occurrence, with O(log L) metadata and polylog L lookup on a genuine locally generated source. Even if L=N^s for large fixed s, explicit dual support and index costs differ. This is consistent with PMR/IPR/RWB. It shows rank pressure on explicit certificates does not automatically push compressed certificates across their own time/description threshold.

## 5. The compact-source affine-compilation challenge is itself a major class equality (ADRA-2)

### 5.1 Succinct affine inconsistency is PSPACE-complete

Use input length m of a descriptor that specifies row and column dimensions R,V in binary, with bit lengths polynomial in m, and an ordinary polynomial-size Boolean circuit (or uniform poly(m)-space halting coefficient generator) for A[i,j] and h[i]. There are at most 2^poly(m) rows/columns. The problem is whether A x=h is inconsistent over GF(2). The result below is standard in spirit from succinct representations and parallel rank algorithms [1-3]. We give an explicit proof to avoid relying on an unverified deterministic finite-field rank claim.

For any R-by-V binary matrix A, set K=(R+V+1)^2, D_R(X)=diag(X^1,...,X^R), D_V(X)=diag(X^1,...,X^V), and

    F_A(X)=det(I_R+X^K D_R(X) A D_V(X) A^T) in GF(2)[X].
    rank(A)=floor(deg F_A / K).                         (3)

Proof. Principal-minor expansion and Cauchy-Binet give, in characteristic two,

    F_A = sum_(S subset [R], T subset [V], |S|=|T|)
           det(A[S,T])^2 X^(K |S| + sum S + sum T).

All weight sums are <K. Terms with cardinality larger than r0=rank(A) vanish. For cardinality r0, nonzero minors are exactly pairs of full row and column bases: factor A=P Q with P full column rank r0 and Q full row rank r0, so det(A[S,T])=det(P[S,*]) det(Q[*,T]). Each of the two matroids has a unique minimum-weight basis with these distinct increasing index weights. Indeed the greedy basis maximizes cardinality in each prefix, so its jth selected index is no larger than that of any other basis, with strict inequality somewhere for any different basis. Thus the least-weight pair contributes a unique lowest term in the cardinality-r0 band and cannot cancel. Consequently the highest nonempty degree band is r0. Rank zero gives F_A=1. QED.

Compute any coefficient of F_A in deterministic poly(m) space using Berkowitz's logspace-uniform division-free arithmetic determinant circuit of polynomial size and depth O(log^2 R) [2], over the truncated polynomial ring GF(2)[X]/(X^(D+1)), where D=K*min(R,V)+(R+V+1)^2 is an adequate final degree bound. Log D and log dimensions are poly(m). Recursively evaluate one coefficient of a gate; addition adds two coefficients, multiplication sums products of coefficient pairs by enumerating all splits of the target degree. Store only the recursion stack (polylog dimensions depth with polynomial-length counters and a constant number of field bits per frame), not the whole polynomial or circuit. Retrieve gate labels/predecessors by the uniform generator, simulating its virtual unary dimension parameter with counters. At a matrix-entry leaf, the exponent K+i+j determines j uniquely for i fixed; calculate the corresponding genuine coefficient of A and the identity contribution. A polynomial-space coefficient generator is executed sequentially at each leaf. Reduction modulo X^(D+1) is exact for all retained coefficients because all exponents are nonnegative and the circuit is division-free. Enumerate candidate degrees or bands using binary counters; compute rank(A) and rank([A|h]) via (3). Inconsistency iff the latter is larger. Time may be large; this is a deterministic polynomial-space result on the descriptor scale, not a subcritical time algorithm on the N scale.

Hardness already holds for two-variable equations with two unit pins. Given any deterministic polynomial-space decider on its input, represent its configurations by polynomial-bit strings. Use one variable x_c per configuration, a locally circuit-computable total successor f (malformed configurations go to reject sink), and distinct canonical absorbing accept and reject sinks. Add x_c+x_f(c)=0 for each c; add pins x_start=0 and x_accept=1. Consistency iff start and accept belong to different weak components of the functional graph: every edge preserves the common eventual cycle/sink, and each weak component has exactly one eventual cycle (finite out-degree-one graph). Since accept is an absorbing sink, start lies in that component iff its forward orbit reaches accept. Thus inconsistency iff the decider accepts. A polynomial-time reduction outputs an ordinary polynomial-size circuit for these coefficients and dimensions, with no expanded graph. This proves PSPACE-hardness under polynomial-time many-one reductions; PSPACE is complement closed. No graph connectivity search with unit-cost unbounded addresses is assumed.

### 5.2 An exact implication for C_d, even if an index is guessed

For fixed d>=3, compact U_d on descriptors z=(p,binary N), with x=p0...0, is NEXP-complete under polynomial-time many-one reductions (in fact its simulation fits NE in the descriptor length with ordinary common-tape overhead). Membership: construct or simulate the length-N input within exponential time in |z|, and use the fixed clocked simulator. Hardness: for any L in NEXP decided by a fixed nondeterministic machine in 2^poly(n) time, take a fixed code p that counts its padded input length, decodes a self-delimiting copy of y from binary N and simulates the decider on y. On reduction input y, output (p,binary N), where binary N has a leading 1, a self-delimiting encoding of y and sufficient polynomial-length zero padding that the simulated decider's time, including fixed simulation overhead, is O(N) or smaller. Counting and decoding cost soft-O(N) on actual input x. Thus everything fits the N^(d-1) native clock for d>=3; finitely many small inputs can be covered by fixed padding. Every accepting branch corresponds to an actual accepting branch of the original decider, and every YES has such a branch. The reduction itself writes only poly(|y|) bits. C_d on these descriptors is coNEXP-complete, with invalid encodings handled canonically. The simulation is not a reduction that constructs the explicit N-bit x in polynomial time in |y|.

Consider a strong source-bound affine compilation contract: one fixed uniform poly(|z|)-time coefficient generator G(z,I,i,j), with poly(|z|)-bit addresses and dimensions, and existential I of poly(|z|) bits. For every valid U_d-positive descriptor, every legal I must give a consistent system. For every C_d-positive descriptor, some I must give an inconsistent system. Include polynomial-time syntax/clock metadata checks. This is all-input exact soundness and coverage, not infinitely-often fixed-prefix coverage. No efficient discovery of I is required.

Under this contract, guess I and run the polynomial-space inconsistency test above. NPSPACE=PSPACE (or simply enumerate I serially in polynomial space). Hence coNEXP is contained in PSPACE; complementation gives NEXP contained in PSPACE. As PSPACE is contained in EXP contained in NEXP,

    PSPACE = EXP = NEXP.                                (4)

Conversely if PSPACE=NEXP, the compact co-source belongs to PSPACE. By the PSPACE-completeness just proved, a polynomial-time reduction yields a succinct affine system inconsistent exactly on C_d. Take no guessed I; its circuit can be regenerated in polynomial descriptor time on demand. Thus for the contract allowing poly(|z|)-bit addresses, (4) is equivalent to the existence of a globally sound, all-input complete affine compilation. If the number of virtual rows and columns is required to be polynomial in N, with O(log N) address bits, only the forward implication is established: the generic PSPACE reduction may have polynomial degree >1 in log N. If only infinitely-often coverage on every eventual accepting prefix is required, (4) is not derived. If B=N^o(1) but not poly(log N), (4) is not derived either.

**Challenge to completing the proof:** NP=coNP yields complement closure in NEXP by ordinary exponential padding, not a proof of (4). Even P=NP gives EXP=NEXP by padding, without a known PSPACE=EXP implication. Neither equality in (4) is contradicted by a known hierarchy theorem. Thus the strong globally complete compact affine compiler would require a separate major result, rather than following automatically from Gaussian elimination or NP=coNP. This implication is not an ordinary SAT lower bound. It narrows the target to partial prefix-specific, nonlinear, or truly mixed relational coverage, with independent authentication.

A separate unconditional counterexample to a local construction: the projection of a solution set of affine equations over GF(2), after adding arbitrary existential auxiliary variables, is affine or empty. Universal quantification of variables in a conjunction of affine equations is also affine or empty: if a quantified variable has a nonzero coefficient in any row, universal satisfaction is impossible; otherwise delete its zero columns. Repeating this with existential projections proves the same for any finite prefix of such quantifiers. The graph z=x AND y contains 000,010,100 but not their XOR 110. It is not affine; no such pure affine local gate gadget represents it. Nonlinear gates, disjunctions, or a global source-dependent compilation must be genuinely implemented. RWB's conservative AND extensions are nonlinear and not ruled out by this fact. One cannot reinterpret HAT's conditional affine branches as a single affine conjunction for free.

## 6. Mandatory resource audit and relation to the other tracks

1. Buss-Williams [4], Theorem 1.1: for every fixed c<2 cos(pi/7), explicit SAT (with the stated random-access model and completeness reduction) cannot simultaneously have time n^(c+o(1)) and n^o(1) space. The R0-R2 proof rules cannot reach c>=2 cos(pi/7); this is a ceiling for those rules, not an upper bound on SAT complexity. In their positive-space regime 1<c<2, 0<s<1, c+s<2, Theorem 9.18 gives a refutation iff an ABE-achievable triple (mu,nu,ell) has c*mu*s<1 and rho=c(c+ell*s)nu/(c+s)<1; initial triple (1,c+s-1,1). The exact master test was rechecked in the primary manuscript. ADRA gives partial nondeterministic admission of a specific co-source, or a deterministic partial admission under P=NP, not complete deterministic SAT at explicit formula length n. Thus neither the rank result nor (4) establishes a new achievable triple or crossing. The two scales (compact |z| and original N) cannot be interchanged in this test.

2. Williams general algorithms-to-lower-bounds [5]: a deterministic CIRCUIT SAT algorithm improving 2^v by a superpolynomial factor for all polynomial gate-count exponents (v circuit inputs, bounded fan-in ordinary circuits) suffices for NEXP not subset P/poly. Under P=NP this would apply after actually encoding the polynomial-size circuit; the resulting lower bound does not contradict P=NP itself. NP=coNP alone supplies no such deterministic algorithm. Williams [6] proves NEXP not subset polynomial-size ACC (constant depth and fixed modular gate modulus), with stronger E^NP bounds against fixed depth/modulus. These restricted classes cannot be substituted for the general Boolean source generator. The equality (4) would put NEXP in PSPACE, not in P/poly or ACC. No contradictory upper bound follows.

3. Williams 2025 [7] gives DTIME(t) subset DSPACE(O(sqrt(t log t))) for t>=input length on ordinary multitape machines, not a simultaneous fast-time algorithm. Apply only to a deterministic full-input checker or actual deterministic simulation, never to the guessed witness without supplying it. Our explicit dual checker has time nearly linear in its true transcript bit length, so its deterministic space can be reduced by that theorem, but the altered run has no promised same-time/CM bound. The succinct rank algorithm in section 5 is polyspace on the much smaller descriptor, obtained by separate circuit recursion; it supplies no subcritical time guarantee. Shalunov CCC 2026 [8] gives O(sqrt(s log s)) evaluation space for explicit s-gate bounded-fan-in circuits; it does not guarantee that a large indexed source has a small circuit or that finding it is fast. Sibgatullin-Williams TR26-366, December 9 [9] studies quasilinear RAM completeness and does not remove source generation or turn the partial admission into a full deterministic SAT solver. All model conversions must be recharged.

4. The explicit dual certificate emits K row identifiers and all their nonzero variable labels, length O(K(Q+r+1)); sorting pays real information transfer and memory movement. Its same-run working memory is at most its charged time, with a conservative squared-time occupancy/CM upper bound; no unrestricted cumulative-memory lower bound is inferred. For the indexed pairing test, all B description bits and every independent access are charged in the branch time. Retaining B bits across R steps costs at least BR in the repository's residency convention, but that does not show every algorithm retains them. The ordinary deterministic checker with explicitly supplied certificate/input has time-to-circuit size O(t log t) by standard fixed-multitape simulation, not a small solver circuit. MPRC's matroid packing, HAT's hybrid nonlinear branching and SSSA's separable span identities could help construct compact dual indices, but none gives the needed all-prefix coverage or a mandatory ordinary circuit-move lower bound. RCA's time-CM tradeoff has its own compatible RAM hypotheses; do not combine independently optimized implementations.

5. IHD/IDC-1 and FCIC-1 demand exact fast history access (for the output-preserving versions, strong E-wide circuit easiness). RIDC-1 and the newer weak-prediction correction supply exact indices only from a correctly correlated predictor; no such predictor for this diagonal source is constructed here. ADRA only certifies universal rejection (or actual deterministic acceptance by the correct polarity), avoiding hard irrelevant outputs but not producing coverage. If a retained-epsilon process constructs a fixed two-block indexed dual with a_J <= kappa0*d*product(1-epsilon_j)+K_J, sum epsilon_j divergent, and K_J independent of d for fixed J, then under NP=coNP choose J after gamma and d sufficiently large so gamma*a_J<d-1, with fixed positive rational slack. All stages must refer to the same source and final witness and coverage lengths. This remains a sufficient conditional target, not a proved contraction. The diagonal and explicit algebraic dual reasoning themselves do not bypass relativization. The authentic ordinary coefficient generator, determinant and nonlinear gate distinction are specific arithmetic constructions, not a proof of nonalgebrization. No natural-proof property against general circuits is constructed. No ETH/SETH or circuit hardness assumption is used.

## 7. Reproducible finite check

Executed exhaustive Python check: 682 binary matrices of dimensions 1..3 by 1..3; 5,036 augmented systems; 1,905 inconsistent systems. Zero discrepancies between the weighted-determinant rank, ordinary elimination, and the explicit minimum-support bound. This tests only the finite identities, not general coverage, space/time asymptotics or a full sequential decoder.

~~~python
from itertools import product, permutations
def rank(rows):
    b={}
    for x in rows:
        while x:
            p=x.bit_length()-1
            if p in b: x ^= b[p]
            else: b[p]=x; break
    return len(b)
def pmul(a,b):
    r=0
    while b:
        j=(b&-b).bit_length()-1
        r ^= a<<j
        b ^= 1<<j
    return r
def det_rank(A,n):
    m=len(A); K=(m+n+1)**2
    B=[[int(i==h) for h in range(m)] for i in range(m)]
    for i in range(m):
        for h in range(m):
            for j in range(n):
                if (A[i]>>j)&1 and (A[h]>>j)&1:
                    B[i][h] ^= 1<<(K+i+1+j+1)
    det=0
    for p in permutations(range(m)):
        x=1
        for i,j in enumerate(p): x=pmul(x,B[i][j])
        det ^= x
    return (det.bit_length()-1)//K
matrices=systems=inconsistent=0
for m in range(1,4):
    for n in range(1,4):
        for A in product(range(1<<n), repeat=m):
            rr=rank(A)
            assert det_rank(A,n)==rr
            matrices+=1
            for rhs in range(1<<m):
                aug=[a|(((rhs>>i)&1)<<n) for i,a in enumerate(A)]
                bad=rank(aug)>rr
                sizes=[]
                for mask in range(1,1<<m):
                    v=0
                    for i,a in enumerate(aug):
                        if mask>>i&1: v^=a
                    if v==1<<n: sizes.append(mask.bit_count())
                assert bad==bool(sizes)
                if sizes:
                    assert min(sizes)<=rr+1
                    inconsistent+=1
                systems+=1
print(matrices,systems,inconsistent) # 682 5036 1905
~~~

## 8. Next proof experiment

Do not attempt to prove (4) merely as an auxiliary lemma. Instead seek an exact mixed refutation of the actual complementary local tableau in which a nonlinear branch-choice selector is authenticated by a rank-indexed affine module and a separate compact derivation of the selector's semantic coverage. Test whether SSSA's span witnesses can certify the selector-independent cancellation without requiring a hard clean-cut membership function (ASL/HAT), and whether RWB's nonlinear extensions permit global compression of the *mate map* rather than row count. The first genuine contraction would need a bound on the final index and decoder on the actual self-prefix, not just a small rank in isolated examples. A successful two-block result with a=o(d) would give the PACD separation; that premise remains unproved.

## References

1. Galperin and Wigderson, Succinct representations of graphs, Information and Control 56 (1983), 183-198. https://doi.org/10.1016/S0019-9958(83)80004-7
2. Berkowitz, On computing the determinant in small parallel time using a small number of processors, Information Processing Letters 18 (1984), 147-150. https://cs.uwaterloo.ca/~r5olivei/courses/2021-winter-cs487/berkowitz-paper.pdf
3. Mulmuley, A fast parallel algorithm to compute the rank of a matrix over an arbitrary field, Combinatorica 7 (1987), 101-104. Background: https://www.cs.cornell.edu/courses/cs6820/2022fa/Handouts/MatrixRank.pdf
4. Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Computational Complexity (2015), Theorems 1.1, 9.18. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
5. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, SIAM Journal on Computing (2013). https://doi.org/10.1137/10080703X
6. Williams, Nonuniform ACC Circuit Lower Bounds, JACM (2014). https://doi.org/10.1145/2559903
7. Williams, Simulating Time With Square-Root Space, STOC 2025. https://arxiv.org/abs/2502.17779
8. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026. https://doi.org/10.4230/LIPIcs.CCC.2026.3
9. Sibgatullin and Williams, Fine-Grained P-Completeness, ECCC TR26-366, Dec 9, 2026. https://eccc.weizmann.ac.il/report/2026/366/

Independent mathematical review pending. No PDF requested or compiled. P versus NP remains open.
