# RIDC-7 / SAGA-1: signed affine-Gram authentication and the cost of arithmetizing one affine flat

December 10, 2026 Pacific (December 11, 00:28 UTC). **Status:** proved scoped exact deterministic history authentication; conditional one-slowdown fixed-clock criterion; unconditional counterexample to nonnegative/subpolynomial-weight coverage; uniform counting-hardness transfer for canonical field extension. P versus NP remains open. No claim of priority or independent mathematical certification.

## 1. Intake

Fetched the current root README, blob 34cc6a5fe4163e88aaf26ed83796e42d34008f7f, [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842, [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f, and [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f. Re-read the exact fixed-prefix construction and source-binding clauses. The fetched pnp IHD source is identical in blob hash.

Actual current agent sources consulted: [RFS-1](../07_fixed_clock/2026-12-10_2311Z_ROLLING_FRONTIER_SPARSE_SUMMARY.md), blob 696e47e4933d482093f17a767f9791b223af1340; [ITRA-1](../12_synthesis_audit/2026-12-10_2300Z_INTEGER_TENSOR_RANK_ADMISSION.md), cf87d17c6a786296108fdffcea520d2a858c8756; [RWB-1](../../time_indexing_agents/06_proof_integration/2026-12-10_reverse_weight_bridge_pairing.md), bef6d869bc4075c25b8732a087d596d912e5b456; [MSG-1](../../time_indexing_agents/02_epsilon_contraction/2026-12-10_2316Z_matrix_span_grammar_and_branch_rank.md), c795a088da72900bacafb13f3042e0bff298d21f; [RIDC-5](2026-12-10_2225Z_RIDC_REVERSIBLE_PEBBLE_TOKEN_INDEX.md), 7b76928d4af852d0745a9c73465cb2541d677d63; and [RIDC-6](2026-12-10_2322Z_RIDC_HADAMARD_SOFT_CURVE_CORRECTION.md), including its charged correction and exact source authentication. Reviewed relevant sections, not an independent full audit of all earlier proofs. ITRA uses integer second moments and joint tensor width; here Gaussian elimination replaces joint-width contraction for a specific new address representation. MSG's span composition and RFS's projection coverage do not imply this representation's coverage. RWB's extension rules address virtual algebraic proof length, not our new history-description requirement.

Cross-read actual [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex) (common source, charged witnesses), [DOUBLE-WRAPPER pivot](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md) (scoped exact shrinking edge and non-affine counterexample), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md) (charged explicit padding), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). AXIOM-LOCAL is used solely as the source-binding idea in the IHD manuscript; no separate universal contraction theorem is assumed. No change to earlier documents or other tracks.

## 2. SAGA-1A: exact deterministic checking of signed affine sums

All address variables are Boolean; linear equations are over GF(2), but all function weights and evaluations are over the **integers**, not GF(2) or a prime field. An affine indicator on m bits is chi_A(x)=[Ax=b], including empty or full sets. An index field is a signed sum f(x)=sum_i w_i chi_(A_i)(x), with explicitly encoded signed binary integers w_i. Each system has at most m rows; inconsistent systems are allowed and contribute zero. There is no common variable ordering or sparsity requirement on its matrix entries. S is the total bit length of the index including every list, matrix, weight, delimiter and metadata. For fixed d, m=O_d(log N). The variant with individual weight bit length <= (log(N+2))^K uses one fixed K, specified in the verifier. Otherwise unrestricted signed binary weights are permitted and charged.

**Lemma (affine Gram identity).** For any such list f and any affine domain E,

    sum_(x in E) f(x)^2
      = sum_(i,j) w_i w_j |E intersect A_i intersect A_j|.

Every intersection cardinality is either zero (inconsistent equations) or 2^(m-rank) by Gaussian elimination. Hence zero of this integer is exactly f=0 everywhere on E. The equality is obtained by finite distributivity; the converse uses nonnegativity of integer squares. A finite-field sum of squares would not provide the converse. Negative weights do not create a false zero of the true norm.

Products of indicators are indicators of intersections; substitution of an affine GF(2) map in the address preserves the class (replace A by A L and b by b-A v for map Lx+v). A product of two lists of size at most S is a list of at most S^2 terms. A residual that is a fixed linear combination of degree <=2 expressions in a constant number of such fields can be represented as at most O((S+1)^2) terms. Its square norm on E thus requires at most O((S+1)^4) intersections involving at most four input terms and the domain. The constants depend on the fixed machine, not N. There is no requirement to materialize the expanded lists.

For bounded individual weight bit length as above, all Gaussian computations, multiplications and accumulator additions take polylog(N+2) time and bits per tuple: the magnitude of the accumulator is at most O((S+1)^4) times the maximum product magnitude times 2^m. Here and below S<=N^b for a fixed b, so log(S+1)=O(log N). Nested sequential scans on a fixed number of copies of the certificate implement four-way enumeration in soft-O((S+1)^4) bit time and soft-O(S+1) work space, where the soft factors are polynomial in log N, with fixed d,b,K. This does not grant random access: at each nesting level retain its current record on a tape and scan/reset the deeper list. Malformed long records, metadata, clocks or weight bounds are rejected. For unrestricted weights, each product and accumulator uses O(S+log N) bits; schoolbook arithmetic per tuple gives the conservative time soft-O((S+1)^6) and space soft-O(S+1). A single field query is soft-O(S+1) for the bounded-bit variant and at most soft-O((S+1)^2) for arbitrary weights.

**Carry partitions.** Binary increment modulo 2^m can be written as at most m+1 disjoint affine-domain cases: a specified trailing run of ones and the first zero (or all ones). On each case it XORs one fixed bit mask. Decrement uses trailing zeros. These domains are affine and the maps are affine over GF(2). For a constant number of simultaneous successor/predecessor substitutions, refine the partitions; their product count remains polylogarithmic. Restricting to a numeric interval is also a disjoint union of O(m) prefix cubes, using its binary prefix decomposition. Thus time successor, adjacent cells, compact source intervals, and endpoint restrictions can be checked by the same Gram identity, piece by piece. No all-address enumeration is necessary.

## 3. SAGA-1B: complete source binding on ordinary multitape computation

Fix the actual deterministic D_d and its finite tape alphabets and transition function. Use a padded absorbing halting convention. Select a power-of-two time domain with final index H >= its guaranteed running time, H=O(N^d) (or pad to the next power of two minus one). For each tape use a binary-addressed ring of power-of-two size with a margin greater than H around the initially relevant cells. The genuine run never reaches the artificial wrap. For a semi-infinite model include its boundary symbol and actual boundary movement rule; if necessary split the equations by the known boundary cell. A fixed boundary flag in the scanned alphabet is handled by the same constraints and an authenticated initial marker. This is a representation of the ordinary tape machine, not a RAM simulation.

Guess explicit signed affine sums for the following Boolean indicator fields:

* A_(l,a)(t,j): symbol a at cell j of tape l.
* H_l(t,j): head at cell j of tape l.
* Q_s(t): control state s.
* R_(l,a)(t): scanned symbol a of tape l.
* E_delta(t): native transition delta chosen at time t (including absorbing rules).

All ranges have O_d(log N) address bits and there are a fixed number of lists for fixed D_d. For every indicated domain, enforce the following integer residuals identically zero using Section 2.

(i) Every field is Boolean: f(f-1)=0. At each relevant time or cell enforce one-hot sums of Q, R, E (E only for t<H), and each symbol family A, equal to 1. Do not require a global head summation for soundness: enforce exactly the authenticated single head at time zero and the update below.

(ii) At t=0 enforce the genuine initial state, heads, all blank work cells and actual input tape. For x_(i,N)=1^i0^(N-i), the initial symbols and end markers are fixed intervals and singleton cells, expressible by polylogarithmically many affine prefix cubes. The trusted verifier derives these from (N,i), never from guessed data. Charge one preliminary scan to check the actual explicit source, including its format and i bound. In the compact subproblem the scan's output has O(log N) bits.

(iii) At every t<H, delta's old control and scanned-symbol tuple must match the corresponding flags: E_delta*(1-Q_old)=0 and E_delta*(1-R_(l,oldsymbol))=0. At each cell H_l*(A_(l,a)-R_(l,a))=0. Check the fixed native transition table, including boundary/halting conventions. The unique E flag selects a legal transition; it is forced by the actual deterministic state and scanned symbols.

(iv) With all functions on the right at time t, enforce

    Q_s(t+1) = sum_(delta:newstate=s) E_delta(t)
    A_(l,a)(t+1,j) = (1-H_l(t,j))*A_(l,a)(t,j)
                       + H_l(t,j)*sum_(delta:writes a on l) E_delta(t)
    H_l(t+1,j) = sum_delta E_delta(t)*H_l(t,j-move_l(delta)).

For a read-only tape use A(t+1,j)=A(t,j), or the equivalent preservation rule. All native moves are fixed offsets -1,0,1 after incorporating the boundary convention. If the original convention has special position-dependent clamping, the head update can equivalently be written as the sum of the stay and shifted incoming indicators with corresponding affine domain masks. These residuals have degree at most two in the guessed fields. The time/cell shift partition in Section 2 is exact.

(v) Require Q_accept(H)=1. Check all metadata and every residual on its entire stated domain, not merely on random or allegedly correct addresses.

**Soundness.** Induct from (ii). Assuming the actual row, the head is unique on each tape, so (iii) forces the actual scanned symbols and transition; (iv) gives precisely the actual next row and preserves unique heads. The actual run never wraps in the padded ring. Thus any guessed lists passing every identity encode the genuine padded accepting computation. Arbitrary signed weights, inconsistent flats, malformed or dishonest candidate histories cannot create false acceptance. Conversely every finite genuine history admits an explicit list of singleton affine indicators, without any claim of short size. QED.

This proves a uniform deterministic verifier for the actual compact-source accepting-history representation in soft-O((S+1)^4) time for polylog-bit weights, or soft-O((S+1)^6) for unrestricted weights. Add the explicit source scan only once. All representation bits and work are charged. The fixed machine and fixed constants are part of verifier code. There is no free table of local transition values.

A valid certificate also gives a fully charged IHD history index. The requested symbol/control flag is evaluated directly. For a head coordinate bit, restrict to the queried t and the affine condition that the relevant position bit equals 1. Sum H_l over that subdomain by the intersection-cardinality rule (without squaring). The exact one-hot invariant makes the sum precisely the requested bit. If the physical coordinate uses a fixed offset, recover its O(log N) ring address bits and subtract the offset with charged binary arithmetic. Thus converting unary head indicators back to binary head coordinates requires only polylogarithmically many evaluations of the affine-count formula; no sweep of all cells. Query cost remains soft-O(S+1) for the bounded-bit variant and soft-O((S+1)^2) conservatively for arbitrary weights.

## 4. Conditional fixed-clock and retained-contraction consequences

Assume P=NP and fix one model-matched exponent c>=1 for nondeterminism elimination through quasilinear Cook-Levin and SAT on ordinary multitape machines, as in IHD. Fix d>=3, a positive rational b and, in the bounded-bit variant, a positive integer K. Define a fixed admission machine: scan and encode x_(i,N), guess at most floor(N^b) certificate bits, reject malformed data, run SAGA-1B within a fixed clock. The compact deterministic check costs N^(4b+o(1)) in the bounded-bit variant. Hence one nondeterminism elimination, not two, gives an ordinary deterministic sound decider in

    N^(max(1,4 c b)+o(1)).

For unrestricted weights replace 4 by 6. This is an outer existential guess followed by a genuinely deterministic exact verifier. In the bounded-bit case the ordinary IHD alternative with local query cost N^(b+o(1)) gives N^(max(1,c^2 b)+o(1)), so the best of these TWO complete machines has exponent max(1,min(4c,c^2)*b); no mixing separate resource optima. The direct method improves the generic exponent when c>4, and the unrestricted-weight conservative bound is useful independently.

**Conditional factor pushing the specified admission into its forbidden region:** if 4 c b < d-1 (or 6 c b < d-1), with d>=3, the explicit source scan and quasilinear common-machine simulation are absorbed by the strict gap. IHD's diagonal picks a fixed eventually accepting prefix missed by that machine at every sufficiently large N. Thus the class of valid affine certificates on that prefix has no description of size <=N^b in the stipulated representation. This is a lower bound on the certificate size under P=NP, not an unconditional SAT time lower bound.

**SAGA-FCIC (sufficient, open for arbitrary signed weights):** every eventually accepting fixed-prefix family of the actual D_3 has such integer signed affine certificates of total encoded length N^o(1) on infinitely many lengths. Under P=NP first fix c, then choose rational b>0 with 6cb<2. The unrestricted-weight checker admits the stipulated subsequence but the diagonal gives a fixed missed prefix, contradiction. No uniform rate of the subpolynomial bound is assumed. The weaker per-prefix subsequence is sufficient. An analogous sufficient IDC contract uses an unbounded set of fixed d with descriptions N^(g(d)+o(1)), g(d)=o(d). For retained-epsilon contraction, if a fixed finite sequence of source-preserving transformations gives b_J<=kappa d prod_(j<=J)(1-epsilon_j)+K_J, with K_J independent of d and sum epsilon_j divergent, choose J after c and then d large. The inequality 6c b_J<d-1 follows for sufficiently large d. This is arithmetic only: no universal affine contraction or preserved coverage is proved. The compact certificate's existence, not efficient construction, is required.

Polarity audit: this checker authenticates the single deterministic D_d trajectory. One rejecting branch of a nondeterministic source cannot certify PACD C_d. If a separately sound universal refutation such as ITRA/RWB were represented by suitable affine sums, its exact residual checker could exploit the Gram rule, but its own completeness and source accessor must be proved. An existential deterministic checker for C_d that is subcritical in nondeterministic time is already subject to the unconditional PACD diagonal, so it is not a new NP=coNP-dependent closing step. This run does not assert that transfer.

## 5. Hostile controls: affine sums can be much better than read-once width, but not always

(A) Equality of two r-bit address halves is the indicator of one affine flat (r equations). It has rank 2^r across the corresponding bipartition over any field, yet both evaluation and intersection counting take polynomial time in r. This shows why the previous rank-cut pressure on read-once networks does not automatically transfer to SAGA. Dense constraints and arbitrary crossings are allowed.

(B) Let m=2r and q(u,v)=sum_i u_i v_i mod 2, h=[q=1], g=(-1)^q. The symplectic polar form B is nondegenerate. If U is an r'-dimensional linear subspace and A=a+U, expand the square of the phase sum by substituting y=x+w:

    |sum_(x in A) g(x)|^2
       <= 2^r' * |rad(B restricted to U)|
       <= 2^(2r).

Indeed the inner sum over U vanishes unless w is in U intersect U-perp, whose dimension is at most 2r-r'. Thus |E_x g(x)chi_A(x)|<=2^-r for every affine flat. Also E g=2^-r by direct summation over u,v. If h=sum_i w_i chi_(A_i), then g=1-2h and

    1 = E g^2 <= 2^-r (1+2 sum_i |w_i|),
    sum_i |w_i| >= (2^r-1)/2.

This is an **unconditional coefficient-mass bound**, not a bound on bit-encoded size with arbitrary huge signed weights. For nonnegative weights, every positively weighted flat lies in h^-1(1). The polar form vanishes on its direction space, so its dimension is <=r. Since |h^-1(1)|=(2^(2r)-2^r)/2, at least 2^(r-1) flats are necessary for r>=1. The same count lower bound up to a power applies to signed sums with each weight bounded by N^o(1) in magnitude (not merely bit length).

To embed this in the output-preserving IHD D_3, set 2r=2 floor(floor(log_2 N)/2). A fixed program generates h's entire table in natural binary address order on the designated output tape and rejects, using N^(1+o(1)) time. The IHD output-preserving implementation retains it in the designated final tape field. Use the conventional aligned output start; an implementation with a fixed coordinate offset can translate by the corresponding piecewise-affine carry partition at polylog cost (binary addition of an arbitrary constant can have many cases, so the aligned output convention is used for the claimed exponent). Padding the tape to an aligned power-of-two region is permitted when choosing this output-preserving diagonal implementation. Restrict time and high address bits to this slice. Its subpolynomial-weight or nonnegative affine representation would contradict the bound N^(1/2-o(1)) on mass or number of nonnegative terms. Therefore universal coverage of those restricted subclasses is false for the aligned output-preserving D_3, even though the output predicate has O(log N) Boolean circuit size. This is a challenge to those proof approaches, not a lower bound on arbitrary SAT algorithms or arbitrary signed affine indices. The actual self-prefix under P=NP may need large signed descriptions, but no unconditional general count bound for this family was proved.

## 6. Counting challenge: even a single affine indicator may be expensive to arithmetize

Let a bipartite graph have two parts of n vertices and m edges. Introduce one bit per edge and let A be the affine system over GF(2) imposing odd degree at every vertex. Checking A at a Boolean address costs poly(m+n), using one indicator. A solution of weight exactly n has 2n total incidences distributed among 2n odd positive degrees, so all degrees are 1. Conversely each perfect matching satisfies the equations and has weight n. Hence if A_w counts solutions of weight w, A_n is the permanent of the graph's 0/1 bipartite adjacency matrix.

The canonical multilinear extension of chi_A over a prime field is

    P_A(x) = sum_(z in A) prod_(i:z_i=1) x_i prod_(i:z_i=0)(1-x_i).

Specialize all x_i=t:

    F(t) = sum_(w=0)^m A_w t^w (1-t)^(m-w).

For any prime p>m+1, evaluate at m+1 distinct field elements, interpolate the degree <=m univariate polynomial, and solve for its coefficients in the Bernstein-type basis t^w(1-t)^(m-w). This basis is triangular with leading-at-zero term t^w coefficient 1, hence invertible in every field. Recover A_n mod p (if n>m the count is zero). Use polynomially many primes of polynomial magnitude exceeding m+1 with product >2^m, found by trial division in polynomial time (e.g. the elementary quantitative density of primes, or the prime number theorem, ensures sufficiently many up to O((m+2)^3) for large m); small cases hardcode. Chinese remaindering recovers the integer count. Valiant's theorem [1] gives #P-completeness of the 0/1 permanent.

**Theorem SAGA-1C.** A uniform deterministic polynomial-time algorithm evaluating the canonical Boolean-grid multilinear extension of arbitrary affine indicators over variable primes p of polynomial magnitude, on a supplied affine system and field point, implies FP=#P (meaning every #P function is polynomial-time computable). The proof is the explicit reduction above; related weight-enumerator complexity was studied by Vyalyi [2]. A uniform compiler and evaluator with the same total polynomial cost would also suffice. No such uniform algorithm is known; P=NP alone is not known to imply FP=#P. This is not a nonuniform lower bound, nor a statement that an individual affine indicator lacks a small extension circuit.

The result is especially relevant to RIDC: a cheap Boolean representation may admit a cheap exact source-authentication procedure using intersections, even when uniformly constructing/evaluating its canonical field extension is counting-hard. Thus insisting on a particular low-degree extension can add computational work unrelated to native acceptance. The reduction uses address dimension m as its own input scale; it is not an automatic polynomial-in-N lower bound when m=O(log N). Enumerating all 2^m Boolean addresses would be polynomial in N, but not subpolynomial in N.

## 7. Recheck the robust correction transfer

For a Boolean history with m=O_d(log N) address bits, split into blocks of ell=ceil(log_2(m+1)), grid size r0=2^ell, k=ceil(m/ell), padded addresses fixed. The canonical tensor extension has total degree D<=k(r0-1)=polylog N. Choose a prime p with p-1>=8(D+1), p=O(D+1). Suppose a charged evaluator G agrees on >=31/32 of the p^k points. For target a draw a uniform direction v; at each nonzero t the point a+t v is uniform. The expected erroneous samples among n0=p-1 points is <=n0/32. Markov bounds the probability of more than n0/4 errors by 1/8. A degree <=D polynomial on the line is uniquely decodable there since n0-2 floor(n0/4)>D. Deterministically solve the usual Reed-Solomon error-locator linear equations (Berlekamp-Welch), divide, and validate or abstain; its cost is polynomial in p,k,log p and per-query charged work. Repetition with O(k log p+1) directions and majority, followed by a union bound over p^k target points, gives one fixed direction list valid everywhere. Its bit length is O((k log p+1)^2). Include it in the guessed description, not as free advice. Corrected decoding has soft-O(B+Q+1) cost for fixed d when G's description B and lookup Q are both charged. On invalid guesses, reject nonbits, timeouts and every initial/transition/final violation; exact local verification is independent of predictor accuracy. This rederives RIDC-1's basic correction. STV [3] and RIDC-4/6 provide stronger list/weak-prediction transfers, not assumed to supply honest predictors. This iteration does not independently implement the HSC multiplicity decoder.

Importantly, the corrected index need not be a signed affine sum. There is no proved cheap conversion from the corrected evaluator into SAGA's lists. Conversely SAGA does not automatically give a cheap evaluator of its canonical field extension, as Section 6 illustrates. Hence the exact Boolean route and robust algebraic route remain separate sufficient conditions, not freely composable. No short anchor-discovery or universal circuit-easiness hypothesis has been established.

## 8. Mandatory Williams audit and same-machine resource ledger

* Alternation trading: for every fixed c0<2cos(pi/7) on the compatible explicit-SAT random-access model, simultaneous n^(c0+o(1)) time and n^o(1) space is excluded. Buss-Williams [4], Thm 5.5, proves the exact ceiling for its zero-space-exponent inference rules. For fixed 1<c0, 0<s<1, c0+s<2, Def 7.11, Lemma 7.13 and Thm 9.18 give the exact method test: an ABE-achievable triple (mu,nu,l), seeded at (1,c0+s-1,1), must satisfy c0*mu*s<1 and rho=c0*(c0+l*s)*nu/(c0+s)<1. Both strict conditions are required; the test is not an iff for actual algorithm existence. The current result gives no new achievable triple. SAGA works on a compact deterministic source with explicit certificate bits, not a simultaneous all-input SAT algorithm at formula length n. Expanding its native tableau changes scale to N^O(d). No model-matched SAT upper bound with time and space in the forbidden region follows.
* Algorithm-to-lower-bounds: Williams [5], Thm 1.1, needs a single superpolynomial savings function over exhaustive search for uniform general Circuit-SAT on n inputs and n^k gates for every fixed k (deterministic or appropriate co-nondeterministic algorithm); it gives NEXP not subset P/poly. P=NP would supply polynomial Circuit-SAT but does not imply NEXP subset P/poly. The ACC result [6] gives NEXP not subset ACC of polynomial size (indeed stronger size regimes with fixed depth/modulus). It uses fast restricted-class SAT plus the required witness/circuit hypotheses. An affine-sum history verifier is neither a fast all-general Circuit-SAT solver nor a guarantee of small ACC circuits for NEXP. The counting reduction concerns exact extension evaluation, not a fast SAT routine. Ren-Williams [7], revised July 12, 2026, gives near-maximum circuit lower bounds for E^(promise-MA)/1; the promise oracle and advice cannot be deleted.
* Williams [8], STOC 2025 Thm 1.1: for every t(n)>=n, ordinary multitape TIME(t) subset SPACE(O(sqrt(t log t))). It bounds space of a simulator, not time of indexed access. Shalunov [9], CCC 2026, provides O(sqrt(C log C)) space for explicit bounded-fan-in circuit evaluation. Neither supplies a short affine list or the simultaneous native runtime of that smaller-space implementation. The newer December 9, 2026 Sibgatullin-Williams preprint [10] addresses fine-grained RAM completeness and model-sensitive reductions, not free random access for this verifier.
* Same-run charges: with certificate bits S=N^(b+o(1)) the bounded-weight deterministic checker has time N^(4b+o(1)), space N^(b+o(1)) (up to log N) and hence cumulative memory at most N^(5b+o(1)) on the compact subproblem, including stored copies. The unrestricted-weight conservative pair is 6b,b and CM <= N^(7b+o(1)). Explicit source parsing adds O(N polylog N) time with polylog scratch before certificate acquisition, not an N-bit resident buffer. Time-to-circuit simulation of this fixed deterministic checker has size soft-O(time) on its explicitly supplied compact input/certificate (or use a conservative polynomial overhead); this is not a circuit upper bound for existential admission. Gaussian elimination transfers a known finite system's rank and consistency; it does not multiply the independent source information by the native clock. No input-bit probe lower bound for arbitrary systematic sources is assigned to these fixed-prefix computations. The collapse-to-SAT algorithm has its own time/space/CM, not the checker's separately optimized space bound. No further simultaneous forbidden-region crossing proved.
* Nonrelativization/algebrization: this construction exploits ordinary local Boolean transition rules and explicit GF(2) equations. It cannot authenticate an arbitrary oracle reply without a separately charged source; this fact alone is not proof of a nonrelativizing or nonalgebrizing separation. Coverage of signed affine histories or a sound semantic-refutation alternative for the actual source remains the challenge. No ETH/SETH, cryptographic assumptions or hidden advice.

## 9. Executed finite checks

The following JavaScript (Node.js or standard JS runtime, no dependencies) was executed. Results: 800 signed Gram identities, 12,604 intersection counts, 16,380 successor/decrement cases, 512 bipartite graphs on 3+3 vertices, 2,816 field evaluation comparisons over F_101, zero discrepancies. The graph test verifies the weight coefficient against direct matching enumeration and the Bernstein evaluation identity, not a full implementation of interpolation/CRT. The tests do not certify the asymptotic proof, a full machine verifier, or its coverage.

    let seed=13579; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
    const parity=x=>{let p=0;while(x){p^=1;x&=x-1}return p};
    const holds=(rows,x)=>rows.every(([a,b])=>parity(a&x)===b);
    function count(rows,m){const piv=new Map();for(let [a,b] of rows){while(a){let j=31-Math.clz32(a);if(!piv.has(j)){piv.set(j,[a,b]);break}const [v,w]=piv.get(j);a^=v;b^=w}if(!a&&b)return 0}return 2**(m-piv.size)}
    let norms=0, intersections=0, shifts=0, graphs=0, fieldChecks=0;
    for(let m=1;m<=8;m++)for(let it=0;it<100;it++){
      const terms=Array.from({length:1+rnd(6)},()=>({c:rnd(7)-3,rows:Array.from({length:rnd(m+2)},()=>[rnd(1<<m),rnd(2)])}));
      let v=0;for(let x=0;x<(1<<m);x++){let f=terms.reduce((s,t)=>s+(holds(t.rows,x)?t.c:0),0);v+=f*f}
      let u=0;for(const t of terms)for(const w of terms){let n=count([...t.rows,...w.rows],m);let z=0;for(let x=0;x<(1<<m);x++)z+=holds([...t.rows,...w.rows],x);if(n!==z)throw Error("intersection");intersections++;u+=t.c*w.c*n}
      if(u!==v)throw Error("norm");norms++;
    }
    for(let m=1;m<=12;m++)for(let x=0;x<(1<<m);x++)for(const dir of [-1,1]){let l=0;while(l<m&&((x>>l)&1)===(dir===1?1:0))l++;const mask=(1<<Math.min(l+1,m))-1;if((x^mask)!==((x+dir+(1<<m))%(1<<m)))throw Error("shift");shifts++}
    const pop=x=>{let n=0;while(x){n++;x&=x-1}return n};
    const perm=(mask,n)=>{function f(i,used){if(i===n)return 1;let z=0;for(let j=0;j<n;j++)if(!(used>>j&1)&&(mask>>(i*n+j)&1))z+=f(i+1,used|1<<j);return z}return f(0,0)};
    const mod=(x,p)=>((x%p)+p)%p;
    const pow=(a,b,p)=>{let r=1;for(let i=0;i<b;i++)r=r*a%p;return r};
    for(let mask=0;mask<512;mask++){const edges=[];for(let j=0;j<9;j++)if(mask>>j&1)edges.push([Math.floor(j/3),3+j%3]);const m=edges.length;const rows=Array.from({length:6},(_,i)=>[edges.reduce((s,e,j)=>s|(e.includes(i)?1<<j:0),0),1]);const hist=Array(m+1).fill(0);for(let x=0;x<(1<<m);x++)if(holds(rows,x))hist[pop(x)]++;
      if((hist[3]??0)!==perm(mask,3))throw Error("matching");graphs++;
      for(let z=0;z<=m;z++){const p=101;let a=0,b=0;for(let x=0;x<(1<<m);x++)if(holds(rows,x))a=mod(a+pow(z,pop(x),p)*pow(1-z,m-pop(x),p),p);for(let w=0;w<=m;w++)b=mod(b+hist[w]*pow(z,w,p)*pow(1-z,m-w,p),p);if(a!==b)throw Error("Bernstein");fieldChecks++}
    }
    console.log({norms,intersections,shifts,graphs,fieldChecks,discrepancies:0});

## 10. Next experiment

Try replacing whole histories by integer signed-affine support indicators for *semantic rank proofs*, allowing dense linear constraints but enforcing exact rank descent and genuine source clauses. ITRA's residual second-moment method can then use intersection rank rather than joint tensor width where its support expressions actually have this form. First derive the correct degree and scan exponent for those expressions, then seek source-bound coverage from a specific native computation decomposition rather than universal small affine representations of arbitrary output predicates. Use the bent phase mass test and a counting-hard extension test as hostile controls. Do not claim that the new certificate checker proves a compression theorem for arbitrary histories. The remaining closing lemma is the independently justified short signed representation (or partial semantic acceptance coverage) on the relevant diagonal family. No unrestricted separation established.

## References

1. L. G. Valiant, [The Complexity of Computing the Permanent](https://www.math.cmu.edu/users/af1p/Teaching/MCC17/Papers/permanent.pdf), Theor. Comput. Sci. 8 (1979), 189-201.
2. M. N. Vyalyi, [Hardness of approximating the weight enumerator of a binary linear code](https://arxiv.org/abs/cs/0304044), 2003.
3. M. Sudan, L. Trevisan, S. Vadhan, [Pseudorandom generators without the XOR lemma](https://eccc.weizmann.ac.il/eccc-reports/1998/TR98-074/index.html), JCSS 2001.
4. S. R. Buss, R. Williams, [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/), Comput. Complexity 24 (2015), 533-600; full manuscript Thms 5.5, 9.18.
5. R. Williams, [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf), STOC 2010/SIAM J. Comput. 2013.
6. R. Williams, [Non-uniform ACC circuit lower bounds](https://people.csail.mit.edu/rrw/acc-lbs-ccc.pdf), CCC 2011/JACM 2014.
7. H. Ren, R. Williams, [Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries](https://eccc.weizmann.ac.il/report/2026/118/), revision July 12, 2026.
8. R. R. Williams, [Simulating Time with Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025.
9. Y. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2026.3), CCC 2026.
10. D. Sibgatullin, R. Williams, [Fine-Grained P-Completeness](https://eccc.weizmann.ac.il/report/2026/366/), December 9, 2026.
