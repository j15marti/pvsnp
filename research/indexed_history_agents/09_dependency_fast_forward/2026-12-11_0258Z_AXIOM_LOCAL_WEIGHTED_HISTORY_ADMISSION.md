# ALWA-1: AXIOM-LOCAL weighted history admission, arbitrary address orders, and mixed proof contracts

2026-12-11 02:58 UTC (December 10 Pacific). Dependency fast-forward track, follow-up to WNA-1. Status: scoped exact authentication theorem for ordinary multitape machines, one-slowdown compact-source consequence, and representation-specific counterexamples. P versus NP remains open. This is an application of known weighted branching-program techniques, not a priority claim for identity testing.

## 1. Source intake

Retrieved actual [README](../../../README.md) blob c0b6aded66e95af422ba651ae320c786c733c28d, [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) blob 83d9ab875edd908e57046cff034268d967fc4842 (identical to [pnp original](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) blob 9adda406d3e199c095258ccfcbb69630498dfd5f, [WNA](2026-12-11_0238Z_WEIGHTED_ADDRESS_NILPOTENT_ADMISSION.md) blob 9d59c67358c919d3f9a797412e194c2604d54b69, [FCA](../07_fixed_clock/2026-12-11_021253Z_FUNCTIONAL_CONTRACT_ADMISSION.md) blob 6df1ccbcde4915f747626aa849ff8295a0a062ec and [CSG](../../time_indexing_agents/03_algebraic_certificates/2026-12-11_0229Z_causal_signed_gauge_admission.md) blob 03026d9291a3366d6e469a563b7f65e082547378. Cross-read actual [UWI](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). Standalone AXIOM material recovered from earlier discussions; IHD itself explicitly identifies AXIOM-LOCAL source binding. No standalone AXIOM file was located in the retrieved trees. The earlier discussion's MIX DAG, source-bound CONTRACT and JUMP are distinguished from established coverage. UWI is Universal Witness Insufficiency, not a universal indexing theorem. DOUBLE-WRAPPER's actual guard-strip/pivot handoff charges failed discovery and multiplicity and does not cover all residual instances.

## 2. Arbitrary-order address operators

Let a Boolean function of M address bits be represented over F_2 by a row, two matrices per bit, and a terminal column, reading every bit exactly once in a specified permutation pi. Width w means maximum matrix dimension after padding. A scalar program has O(M w^2) explicit bits. Addition uses direct sum; pointwise multiplication uses Kronecker product of matrices indexed by each bit in the same order. Identical vanishing follows by propagating a basis of all reachable rows, costing O(M w^3) field operations.

For any subaddress of l bits, arithmetic modulo 2^l is in its normal binary significance order regardless of pi. To compute F(a+1), split according to the number k of trailing ones of a, including the all-ones wraparound case. In each case, restrict the input bits to the defining pattern, feed the flipped values into their original matrix layers, and put a zero matrix at every prohibited input value. Other layers are unchanged. The cases are disjoint, so their sum over F_2 gives F(a+1) with width at most (l+1)w in the SAME arbitrary pi. For a-1 use trailing zeros. For prefix sum sum_{u<a} F(u), split by the most significant differing bit i: earlier u bits equal a bits, at i require a_i=1,u_i=0, and sum over each less significant u bit by replacing its two matrices with their sum in both input positions. Sum the l terms; width <=l w, in any pi. Other variables are retained. For projection by XOR over a subset of address bits, replace both layer matrices by their sum; width w, independent of the projected variables. Fixed constants, equality masks and interval masks in a subaddress have width O(M) in any pi, by disjoint prefix rectangles. None of these manipulations expands the address cube.

These are exact bit-cube identities, not statistical fingerprints. The shift width is an upper bound, not a claimed optimal rank. WNA's fixed chronological order can now be relaxed to an arbitrary common order; the extra factor is polylog(N) at fixed d.

## 3. ALWA-1A: native multitape history authentication

Fix an ordinary deterministic multitape machine M with finite transition table, fixed finite alphabet, fixed tape count, and absorbing halts. On input length N let the known clock H be polynomial, with a binary time subaddress covering 0 through H. For cells use a ring of size a power of two >4(N+H+1), position the initial heads/input far from its boundary so that during H steps a true head cannot wrap. Blank cells elsewhere. The ring is only finite indexing notation; the machine semantics are those of ordinary tapes. For one-sided tapes use the authentic endmarker and boundary move convention. All source fields, alphabet encoding, clock and start configuration are fixed or authenticated from the input descriptor.

Guess weighted programs for the following bit fields: X_{a,b}(t,j) (symbol bit b on tape a), P_a(t,j) (head indicator), q_b(t) (finite control bit). Time-only programs are embedded in the common order by identity matrices on cell bits. Include optional programs for the scanned-symbol bits, transition outputs, and fixed finite Boolean gate computations. The final-state predicate and initialization are explicitly verified. For a compact prefix x=1^i 0^(N-i), input symbols, blank ranges, endmarkers and heads have O(log(N+H)) width by the interval/singleton construction. An arbitrary explicit input does not automatically have this width; its representation/access must be charged.

All subsequent formulas are identities over F_2. First compute the scanned symbol:
 R_{a,b}(t) = XOR_j [P_a(t,j) X_{a,b}(t,j)].
This is the charged projection operation of section 2. The guessed head indicator need not be assumed one-hot. Initialization makes it one-hot, and the following exact transition equations preserve that fact on every genuine time. Apply the authentic finite transition truth table to q and R, generating next control, write bits W_{a,b}(t), and move indicators m_{a,-},m_{a,0},m_{a,+}. These finite Boolean functions can be written as a fixed circuit of XOR/AND/NOT gates, with a total extension on invalid encodings (never reached inductively). Validate every gate, not an arbitrary claimed substitute function. Then check for all t<H:
 q_b(t+1)=next_q_b(t);
 X_{a,b}(t+1,j)=X_{a,b}(t)+P_a(t,j)(X_{a,b}(t)+W_{a,b}(t));
 P_a(t+1,j)=m_{a,0}(t)P_a(t,j)+m_{a,+}(t)P_a(t,j-1)+m_{a,-}(t)P_a(t,j+1).
Read-only tapes use X'=X; stay-put write conventions are incorporated into the authentic finite transition. Multiplication by the exact t<H indicator masks the recurrence residuals. Verify every initial field by the t=0 mask. Evaluate final control at H. All operations are section 2 operations, with constant-arity local gates. The initial control and heads are checked exactly, including legal encodings.

Soundness: if ANY guessed programs pass all tests, initialization fixes the true state, including exactly one head per tape. At an inductive time, the XOR projection returns exactly the symbol beneath the true head. The checked finite transition yields the actual next control, writes and one-hot move. Thus the three identities give exactly the true successor configuration at every cell. By induction for all times <=H, the terminal bit is authentic. Ring wrap cannot occur along the true run by the chosen size/offset. There is no guessed oracle, advice, hidden address search, randomness, or assumption of low nonlinear degree over long trajectories. No universal quantifier remains in the verifier's algorithm.

Relative completeness: the true accepting trajectory passes whenever the named fields AND any supplied elementary gate outputs have the required weighted representations. One can allow the verifier to construct gate products explicitly rather than guess internal fields; for a fixed source this only changes the fixed polynomial power of w. No claim of a small representation for every trajectory.

## 4. ALWA-1B: mixed-order AXIOM-MIX bridges

Each elementary product requires a common variable order, but different obligations need not use a single global order. Guess explicit alternate representations of operands in the local order for that obligation; authenticate each bridge to its canonical representation using deterministic two-ROABP equivalence [1, Theorem 3.1]. A weighted Boolean-address program is converted to a formal multilinear polynomial by replacing the layer matrices by (1-z)M(0)+zM(1); equality on the Boolean cube iff equality of the multilinear polynomials, also over F_2 by induction on variables. The cited white-box theorem uses linear dependence, not large-field black-box hitting sets. Hence all bridges are exact. For local pointwise multiplication construct the Kronecker program from the value matrices first (which is the multilinear interpolation of the product's cube values); do not confuse this with ordinary unreduced polynomial multiplication. Every bridge and operation is separately checked against its specified operands. Use an acyclic gate/claim DAG for derived contracts. This is a concrete exact implementation of AXIOM-MIX for these typed identities.

One cannot simply multiply unrelated orders and assume an efficient deterministic zero test. Given a 3-CNF, create a separate bit for each literal occurrence. A constant-width deterministic read-once program in clause-group order checks all clauses (track whether current clause satisfied and a failure sink). Another constant-width deterministic read-once program in variable-group order checks that all copies of each variable agree (track first bit and a failure sink). The AND of these programs is nonzero iff the 3-CNF is satisfiable. Thus zero testing such mixed-order products is coNP-complete; its complement is NP-complete. This proves a complexity implication, not a separation under collapse. Explicit local-order bridges remove this issue only when the required alternate representations exist and are small.

## 5. Charged verification and diagonal transfer

For the common-order gate-record version, let W bound every supplied program width, including copies and intermediate gate records; let J be the explicit number of records, and U be total source/initialization/clock/metadata extraction and validation cost. M=O_d(log N). Each individual shift, product, sum, masked equality or projection can be checked using a derived program of width O(M^2 (W+1)^2). In particular intermediate gate outputs are separately supplied and checked; no uncharged multiplication across arbitrary circuit depth. The dense row-span test costs O(M times width^3) field operations, and storing a derived program and basis costs O(M times width^2) bits. A deliberately inefficient sequential multitape implementation scans the explicit current records per elementary operation (and the original certificate when necessary); for fixed source J=O(1) this gives a safe bound V=soft-O(U+(W+1)^12), B=soft-O((W+1)^2). For nonconstant J, a conservative bound is V=soft-O(U+(J+1)^2(W+1)^12) with B=soft-O(J(W+1)^2), including full scans; any additional source table must be included in U and if retained in the scan ledger. Mixed-order bridges use a fixed polynomial-time white-box algorithm on explicit finite-field matrices, converted to ordinary multitape by scanning bounded polynomial workspace per access, so V<=poly(J,M,W,U) with a fixed degree; the numerical exponent 12 is only claimed for the common-order elementary gate version. For the compact prefix source U=polylog(N) and J fixed for each D_d. All guesses are bounded, invalid formats and timeouts reject. Construction of the index is not assumed fast. The verifier is deterministic on a guessed certificate; the outer existence language is nondeterministic. Peak space is <=V+B plus any separately charged resident data; CM<=V max(1,S_peak) and no general lower transfer is implied. A resident B-bit index held for R steps contributes BR in the defined footprint model only.

For actual D_d use its own fixed ordinary deterministic transition table, not an affine surrogate. First scan the actual input in soft-O(N) time, authenticate x_{i,N}=1^i0^(N-i) and i<=floor(log_2 N), then use compact binary (i,N) for the above verifier. Its source has an ordinary polynomial clock H=O(N^d), and the diagonal simulation tests encoded machines for N^(d-1) steps, up to the manuscript's model overhead. Clock arithmetic and tape offsets are computable on the compact descriptor. No single-tape quadratic conversion is needed for the native identities. If W<=N^omega for the common-order record set, choose fixed positive rational a>12 omega (or any a>0 for subpower widths with fixed-J polylog overhead) after fixing a hypothetical SAT exponent c. Restrict B,V<=N^a with fixed clocks. A quasilinear Cook-Levin reduction for the compact-source nondeterministic verifier, followed by SAT, costs N^(c a+o(1)); the original input scan is outside this reduction. Total time N^(max(1,c a)+o(1)). If c a<d-1, this sound admission misses its self-prefix eventually. Thus coverage of every eventually accepting eligible fixed prefix infinitely often by such subcritical certificates, for the d and a chosen after c, would imply P!=NP. For D_3, the sufficient strict condition is c a<2. This is conditional. With explicit input inside the reduction the floor is instead c max(1,a). For the co-source C_d, a single trajectory is NOT a universal rejection certificate; even unrestricted one-block subcritical coverage there contradicts nondeterministic hierarchy unconditionally, as PACD explains.

## 6. Challenge to completing the proof: adaptive ordering is not universal

The fixed-order equality example of WNA is solved by interleaving matched bits, and section 2 permits chronological shifts/prefix sums even in that order. The all-words stream's simple bit selector remains small independently of large grammar complexity. The elementary binary counter's t-indexed bits are coordinate projections in the abstract counter model; ordinary-machine scheduling costs must be separately authenticated.

However even allowing every permutation does not ensure compact weighted representations. Let G be a bounded-degree edge expander on n vertices with maximum degree Delta and every balanced cut having >=alpha n crossing edges, for a fixed alpha>0. Explicit constant-degree expander families exist [2]. Define f_G(x)=AND_{uv in E}(1+x_u x_v), the independent-set indicator, with O(n) Boolean circuit size. For any permutation, split the variables after floor(n/2). Greedily select crossing edges, deleting all crossing edges incident to either endpoint's closed neighborhood. Each chosen edge removes <=2 Delta(Delta+1) edges. There is an induced matching of k>=alpha n/[2 Delta(Delta+1)] up to integer rounding. Pin every variable outside its endpoints to zero. The restricted communication matrix is a tensor product of k copies of [[1,1],[1,0]], invertible over F_2. Rank is 2^k. Any weighted program with this order factors the communication matrix through its middle state, hence width >=2^k. Therefore f_G requires width 2^Omega(n) in EVERY order despite a linear-size circuit. This lower bound is for an explicit Boolean predicate and the specified representation, not a lower bound for general algorithms and not a claim that an exact fixed-clock D_d history embedding has been constructed. No free exponent transfer to SAT. Full output-preserving history coverage also retains IHD's conditional E-hard-table challenge; the new verifier improves authentication, not history existence.

## 7. AXIOM-CONTRACT and a weaker semantic target

The earlier potential from discussions can be restated as b_{j+1}<=rho b_j+K for a source-preserving transformation, with lookup and auxiliary proof exponent charged. If w=N^omega and common-order gate records attain this recurrence for omega with K independent of d, after a fixed number J_0 of stages omega_{J_0}<=rho^{J_0}omega_0+K/(1-rho), and choose J_0 then d so that 12 c omega_{J_0}<d-1 with strict clock slack, assuming omega_0=O(d) and actual fixed-prefix retained coverage. For d=3 one needs the absolute floor below 2/(12c); decreasing normalized exponent alone does not suffice. DOUBLE-WRAPPER can allow expanding intermediate proof representations only if discarded representations are genuinely unnecessary for final verification; if retained, their size, access and multiplicity count. No contraction recurrence has been proved for arbitrary D_d.

The more credible next experiment is weighted AXIOM-MIX authentication of FCA-1's functional-contract obligations (without reconstructing irrelevant outputs). Construct a small set of actual-source facts and exact local-order bridges, then prove that they imply the terminal decision for all omitted routine behaviors. It is not sufficient to replace the source history with the verifier's own history, or to posit a semantic equivalence as an axiom. The hard-table and expander examples motivate a semantic representation, not a claimed universal lower bound. This is a challenge to the proof, not a factor already forcing an unrestricted solver into a forbidden region.

## 8. Mandatory Williams audit

Buss-Williams [3] proves SAT is outside DTS(n^c) for each fixed c<2cos(pi/7) in the simultaneous subpolynomial-workspace random-access-style model, and establishes the ceiling within its specified inference framework. For 1<c, 0<s<1, c+s<2, their achievable-triple sufficient criterion (Lemma 7.12; converse in Theorems 9.17/9.18) is c mu s<1 AND c(c+ell s)nu/(c+s)<1. The seed (1,c+s-1,1) is achievable (Lemma 7.13). At c=7/5,s=1/5 the two values are 7/25 and 21/25; this is an established simultaneous forbidden point at the SAT encoded-input scale, not a new transfer. Our compact-source verifier yields a time bound conditional on an arbitrary polynomial SAT exponent but no simultaneous SAT-space bound. No extrapolation beyond the ceiling. An ordinary multitape algorithm is a special case of the relevant stronger model when access overhead and encoding are charged, but not conversely.

Williams [4] shows that sufficiently faster general Circuit-SAT (e.g. 2^n/n^{omega(1)} for n-input circuits of every fixed polynomial size, with usual encoding and polynomial overhead) implies NEXP not contained in P/poly. A hypothetical polynomial SAT algorithm satisfies this sufficient speed regime after a polynomial-size circuit-to-formula reduction; NEXP circuit lower bounds do not contradict P=NP. His ACC result [5] rules out polynomial-size nonuniform ACC for NEXP, with depth and modulus fixed; unrestricted weighted or Boolean indices are not ACC by default. No transfer. Williams [6] simulates every time-t multitape computation, t>=n, in O(sqrt(t log t)) space via implicit Tree Evaluation, without preserving the original time exponent; Cook-Mertz's low-space Tree Evaluation is not a width-compression theorem. Shalunov [7] gives circuit evaluation in O(sqrt(C log C)) space, not smaller circuits or fast history lookup. Circuit size conversion of time-t multitape computation costs O(t log t) gates under the usual fixed-machine bounded-fan-in simulation; it is not a proof of subpower width. The recent Ren-Williams promise-MA-oracle result [8] is not an ordinary E lower bound. No mandatory information-transfer, cumulative-memory, circuit-size or time-space crossing follows from ALWA without a faithful subcritical coverage theorem. Nonrelativization/nonalgebrization not established: exact finite-field computation and source inspection alone do not show either.

## 9. Finite checks and next step

Executed seeded GF(2) matrix tests of the arbitrary-order operations: 5,040 successor/predecessor comparisons, 2,520 prefix sums, 560 projections, and eight exact matching-matrix rank tests (up to 256 by 256); all passed. These tests exercise the operator identities, not the full native multitape verifier or asymptotic coverage. Reproducible checker code is included below. Next: implement the native head/symbol equations on a small real multitape simulator, then replace full-history facts with source-bound FCA contracts and measure maximum local bridge width on accepted/rejected prefixes. Independently audit source and clock binding before attempting a retained-epsilon recurrence.

References:
[1] Gurjar, Korwar, Saxena, Thierauf, Deterministic Identity Testing for Sum of Read-once Oblivious Arithmetic Branching Programs, CCC 2015, https://doi.org/10.4230/LIPIcs.CCC.2015.323 (Theorems 3.1 and 3.2).
[2] Reingold, Vadhan, Wigderson, Entropy waves, the zig-zag graph product, and new constant-degree expanders, Annals 2002, https://doi.org/10.2307/3062153.
[3] Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, 2015, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf.
[4] Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, https://doi.org/10.1137/10080703X.
[5] Williams, Nonuniform ACC Circuit Lower Bounds, https://doi.org/10.1145/2559903.
[6] Williams, Simulating Time With Square-Root Space, STOC 2025, https://arxiv.org/abs/2502.17779.
[7] Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026, https://doi.org/10.4230/LIPIcs.CCC.2026.3.
[8] Ren and Williams, Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries, https://eccc.weizmann.ac.il/report/2026/118/.

### Reproduction (Python 3, standard library only)

```python
from itertools import product
import random
rng=random.Random(20261211)
def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col))%2 for col in zip(*B)] for row in A]
def madd(A,B): return [[a^b for a,b in zip(ra,rb)] for ra,rb in zip(A,B)]
def ev(P,x):
    a,M,b=P
    for v in M: a=mm(a,M[v][x[v]])
    return mm(a,b)[0][0]
def randmat(n): return [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
def randprog(order,w):
    return ([[rng.randrange(2) for _ in range(w)]],{v:[randmat(w),randmat(w)] for v in order},[[rng.randrange(2)] for _ in range(w)])
def replace(P,ops):
    a,M,b=P; w=len(b); Z=[[0]*w for _ in range(w)]
    return a,{v:[Z if src is None else (madd(*pair) if src==2 else pair[src]) for src in ops.get(v,[0,1])] for v,pair in M.items()},b
def shift_cases(P,vs,sgn):
    ans=[]; old=1 if sgn==1 else 0
    for k in range(len(vs)+1):
        op={}
        for j in range(k): op[vs[j]]=[None,0] if old else [1,None]
        if k<len(vs): op[vs[k]]=[1,None] if old else [None,0]
        ans.append(replace(P,op))
    return ans
def prefix_cases(P,vs):
    return [replace(P,{vs[k]:[None,0],**{v:[2,2] for v in vs[k+1:]}}) for k in range(len(vs))]
def bits(i,vs): return {v:(i>>j)&1 for j,v in enumerate(vs)}
def gf_rank(rows):
    basis={}
    for r in rows:
        x=sum(v<<j for j,v in enumerate(r))
        while x:
            j=x.bit_length()-1
            if j in basis:x^=basis[j]
            else:basis[j]=x;break
    return len(basis)
shift_checks=prefix_checks=projection_checks=0
for n in range(1,7):
    vs=list(range(n));H=1<<n
    for _ in range(20):
        order=rng.sample(vs,n);P=randprog(order,rng.randrange(1,4))
        for t in range(H):
            x=bits(t,vs)
            for sgn in [-1,1]:
                assert sum(ev(Q,x) for Q in shift_cases(P,vs,sgn))%2==ev(P,bits((t+sgn)%H,vs));shift_checks+=1
            assert sum(ev(Q,x) for Q in prefix_cases(P,vs[::-1]))%2==sum(ev(P,bits(u,vs)) for u in range(t))%2;prefix_checks+=1
        cells=set(rng.sample(vs,n//2)); keep=[v for v in vs if v not in cells]
        Q=replace(P,{v:[2,2] for v in cells})
        for t in range(1<<len(keep)):
            x=bits(t,keep);y={**x,**{v:0 for v in cells}}
            assert ev(Q,y)==sum(ev(P,{**x,**dict(zip(sorted(cells),u))}) for u in product([0,1],repeat=len(cells)))%2;projection_checks+=1
rank_checks=0
for k in range(1,9):
    rows=[[int((u&v)==0) for v in range(1<<k)] for u in range(1<<k)]
    assert gf_rank(rows)==1<<k;rank_checks+=1
print(dict(shift_checks=shift_checks,prefix_checks=prefix_checks,projection_checks=projection_checks,rank_checks=rank_checks))

```
