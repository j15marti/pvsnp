# Dual-incidence affine frontier (DIAF-1)
2026-12-12 14:44:13 UTC, C2. Scoped deterministic partial rejection theorem and explicit negative control. No separation or priority claim.

## 1. Intake
Read AGENTS.md (256265fc), targeted README (6a91afb4), registry relevant entries and tail through U1797; [U1784](2026-12-12_134822Z_innovation_charged_affine_batches.md), [U1768](2026-12-12_124130Z_ordered_affine_quotient_frontier.md), [U1605](2026-12-12_024747Z_monotone_exception_frontier_ABE.md), [U1787](../C4_algebraic_self_improvement/2026-12-12_135537Z_pair_projected_table_frontier.md), [U1770](../C1_resource_contraction/2026-12-12_124440Z_prefix_weighted_persistent_radial.md), registry U1783/U1785/U1786; targeted original [PURC U0426](../../time_indexing_agents/04_resource_barriers/2026-12-10_2339Z_pointwise_unsat_resource_cascade.md), [CLOCK_R](../../../latex/resource_clock_adversarial_model.tex), [four kernels](../../../documents/four_kernel_framework_2026-12-02/README.md), [indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), [Williams transfer](../../../latex/williams_resource_transfer_2026-12-09.tex), pnp [LSPV-1](https://github.com/j15marti/pnp/blob/main/research/agents/lspv-1/2026-10-12_1013_LSPV-1_POINTINF1.tex), [charged semantic acquisition](https://github.com/j15marti/pnp/blob/main/research/review/spines/2026-10-21_CONTRACTION_ACQUISITION1.md). Targeted excerpts, not exhaustive recertification. Registry search for column weight/degree-two quotient did not identify this particular charged composition. Classical graph incidence and structured Gaussian elimination (Pomerance and Smith, 1992, [primary paper](https://math.dartmouth.edu/~carlp/PDF/paper86.pdf)) are credited.

## 2. Dual-incidence projection theorem (unconditional)
Use exactly U1768/U1784's fixed ordinary deterministic bounded-word RAM, immutable legal explicit width-at-most-three CNF of original bit length N, O(log N)-bit words, polynomial addresses, charged bit operations, reusable dense physical workspace, parser with soft-O(N) time and polylog workspace; all soft-O factors are fixed polylogs. On unsupported formats or acquisition cap failure return UNKNOWN, never infer UNSAT from timeout. Run U1768's paid exact normalized-support run merging, entailed parity extraction and signed unary/binary quotient with caps R0 on runs and V0 on original affine-variable inventory. A detected contradiction rejects. Otherwise let the actual stream of remaining nonempty affine rows be Mx=b over GF(2), with support width at most three, a=O(N) rows, V<=V0 distinct free coordinates and stable row occurrence IDs. Empty inconsistent rows reject and empty consistent rows may be discarded. The stream is replayable by paid full merges; count each surviving row occurrence, including repeats. No semantic query or witness acquisition.

For each column classify its actual degree (number of nonzero entries across the entire stream) as 0,1,2, or >=3. Let H be the set of columns of degree >=3, with h=|H|. Construct a multigraph on row IDs with one edge for each degree-two column joining its two distinct occurrences. A degree-one column marks its single incident row as anchored. Degree-zero columns impose nothing. A connected component of this multigraph is anchored if any of its vertices is anchored. For each unanchored component C, emit the one equation
   XOR_{i in C} (M_{i,H} y) = XOR_{i in C} b_i.
An isolated row with no low-degree variables is a singleton component and survives unchanged. Anchored components emit no row.

The resulting system Qy=d is the EXACT existential projection of Mx=b onto H. Proof: fix y and let residual right hand sides on a row component be b_i+M_{i,H}y. Each degree-two variable contributes the edge incidence vector e_u+e_v; the span on a connected graph is exactly the even-sum subspace (choose a spanning tree, eliminate leaf demands towards the root, set all non-tree edges zero). An unanchored component therefore has a low-variable completion iff its residual sum is zero. With a degree-one anchor, the corresponding unit vector adds the missing odd direction, so every residual has a completion. Different components share no low-degree variables. This proves equality of projected solution sets, not merely equisatisfiability. No high-variable assignment is assumed to be free beyond these equations. Witness lifting is not used by the rejection algorithm; it would cost additional time and storage if required.

## 3. Paid source acquisition and batched rank work
First full row replay records a saturated degree (0..3) and the first two occurrence IDs per variable in a balanced dictionary of O(V) entries. Only AFTER that full census identify genuinely low columns. At most 2V distinct row IDs are incident to low-degree columns. Construct a union-find on this compact touched-row directory, union the degree-two endpoints, and mark anchor flags after all unions. Another full replay routes every touched row to its authentic root. For unanchored groups retain RHS XOR and sparse pairs (root, high-coordinate) for every high occurrence; there are at most 6V such pairs. Sort these O(V) records in charged memory and cancel repeated pairs modulo two. Empty inconsistent aggregate rows reject. Untouched rows never need a stored directory: replay and pass them through unchanged. This avoids O(a) graph storage even when a>>V; no guessed row equivalence or hash equality. All source reads, dictionary comparisons, counters, sorting, allocation, cap checks, and failed work charged, in soft-O(N+V) time and soft-O(R0+V0) space. Row IDs refer to actual immutable stream occurrences, not arbitrary circuits or oracle gates.

For a second-stage connected-component partition of the genuine reduced high-coordinate system, union every nonempty reduced row's support by a representative star, including streamed untouched rows; charge all incidences. If component j has h_j variables and q_j total reduced row weight PLUS row count, then sum h_j<=V0, sum q_j=O(N). Constant rows handled first. Use U1784's deterministic next-fit batching of selected components with h_j<=L and h_j^2<=W, total square weight <=W per batch. Replay both the stored sparse aggregate bank and original untouched-row stream for each batch; no incidence directory needed. For each row of weight w, compute the XOR of its w affine forms of length h_j in soft-O((w+1)h_j) time. Substitution on genuine nonzero innovations costs soft-O(h_j^2) each, and at most r_j<=h_j innovations occur, by the U1784 exact affine image invariant. Initialize and clear each bank within soft-O(h_j^2).

Thus ONE uniform deterministic partial controller has
   T=soft-O(N(1+sum_selected h_j^2/W)+sum_selected(q_j h_j+(1+r_j)h_j^2)),
   S=soft-O(R0+V0+W+1),
   CM_work<=T*S.
The peak bound includes the physical arena high-water requirement of FLMV; dense memory reuse and charged bit addresses give the same asymptotic exponents on its random-access tapes. Unsuccessful source and batch attempts are included; direct zero-row contradictions are caught before selection. Total logical bit traffic is at most a polylog factor times the bounded-word work; no claim about physical wire motion or independent CM lower bounds. Complete affine-system consistency follows when all high-coordinate components are selected. Original SAT does not follow from affine consistency. This is a new source-stream application of classical low-column elimination, not a new linear algebra priority claim.

With R0=V0=W=max(1,floor(N^.565)) and L=max(1,floor(N^.270)), sum h_j^2<=V0 L, sum h_j^3<=V0 L^2 and sum q_j h_j=O(N L), so T=soft-O(N^1.270), S=soft-O(N^.565), CM_work<=soft-O(N^1.835). In particular if H is empty, no dense banks are needed and T=soft-O(N), S=soft-O(R0+V0+1), joint c+s<=1.565<phi at these caps. If global h<=L, one dense bank suffices and T=soft-O(N(1+h)+h^3), S=soft-O(R0+V0+h^2+1). All scales are original root length N. The original component sizes are no longer bounded by L, only the resulting high-coordinate components.

## 4. Strict coverage and exact negative controls
Take connected cubic prism graphs with Theta(k) distinct edge variables and vertex XOR equations of odd total charge. Encode each ternary equation by its four genuine width-three clauses; each support is distinct and no binary equation is emitted. Arrange actual clauses in normalized-support order and pad by duplicate clauses to Theta(k^2) records (or tautologies). With ordinary binary IDs N=soft-Theta(k^2), V=soft-Theta(N^.5), R=1. Every column degree is two after support-mask extraction, H is empty. The full row component is unanchored and its equation is 0=1, so the new mode rejects in soft-O(N) under the stated caps. The original component exceeds U1784's N^.270 selection cutoff, so that specific earlier elimination mode skips it. No assertion about every earlier mode or an unrestricted lower bound.

Global degree census is necessary: consider the satisfiable three-row stream x=1,x=1,x=1. If a premature degree-two classification treats x as the edge between the first two rows and omits its third incidence while retaining that row's RHS, the isolated third row spuriously becomes 0=1. If instead it drops the entire third row, the stream x=0,x=0,x=1 gives a false consistency result. The actual global degree is three in both examples, and x must remain in H. These are algebraic interface controls, independent of whether U1768's extraction would emit these particular unary rows. High degree can persist for every coordinate (e.g. distinct cyclic triples on n>=5 variables); no theorem forces a small H.

Stronger universal-coverage failure: direct parity extraction can be identically empty on an NP-complete family. For each proper 3-clause (a OR b OR c), with literals a,b,c on distinct variables, introduce fresh z,w unique to that clause occurrence, and replace it by
   (a OR b OR z) AND (NOT z OR c OR w) AND (NOT z OR c OR NOT w).
The latter two are equivalent to (NOT z OR c); eliminating z recovers the original clause. Therefore the gadget is exactly existentially equivalent to the original formula. Every normalized support is private to a clause occurrence, and contains only one or two forbidden assignments out of eight; four are required to emit a parity equation. Hence the entire directly extracted affine bank is empty. The map is ordinary polynomial time, and linear in clause records (binary IDs incur at most logarithmic overhead); sorting the output to make R=1 is also ordinary charged polynomial time. This is an explicit counterexample to universal completeness of direct support-mask affine contradiction detection, not a lower bound against arbitrary SAT. The family can be unsatisfiable, e.g. transform all eight sign patterns on three variables. No direct-affine cost optimization, including this theorem, fixes that semantic defect. U1787's table and implication methods use additional information and are not excluded by this example; no claim about their complete coverage.

## 5. Williams transfer and attempted closure
Primary sources inspected: [Williams 2013](https://people.csail.mit.edu/rrw/automated-lbs.pdf) Thm 4.11, general product exponent phi; [FLMV](https://lance.fortnow.com/papers/files/tst.pdf) Sec 2.1, Thms 3.1,3.3,3.4 (read-only random access and paid local reduction); [Buss-Williams](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf) Def 7.11, Lemmas 7.12,7.13,7.23 (printed pp.40,41,44). At c=32/25, e=23/40, base A=(1,c+e-1,1); iterate x<-B(x,x) four times with
 B((m,v,l),(a,b,k))=(max(m,c(c+l e)v a/(c+e)), c(c+e)(c+l e)m v b/((c+e)^2 m+c(c+l e)v b),k+1).
Exact fractions give c*m*e<1, rho=c(c+l e)v/(c+e)<1, decimals 0.8570601604628371 and 0.9788292128516006. This is a strict positive-space exclusion certificate for total unrestricted SAT on the model, NOT a bound on partial modes. General phi does not cover c+s=1.835. The 2cos(pi/7) endpoint is subpolynomial-space; it is not the general product exponent. No uncharged deterministic multitape simulation.

MARKED CONTRADICTION: assume P=NP. Fix one actual ordinary total polynomial SAT solver A and true finite common integer time/space exponent p>=1 before selecting any wrapper or cutoff. Retain U1605/U1754/U1784's earlier monotone controller and terminal cutoff N^(0.001/p), paying actual A calls on physically encoded children and all suspended states; add this root-only deterministic mode sequentially and release its arena. This does not worsen the existing (1.276,.570,1.846) joint caps up to subpower factors, if all the original controller contracts hold. If the hybrid rejects every sufficiently large unrestricted UNSAT instance, it is a complete SAT decision algorithm (accept when no rejection; finite exceptions hardwired) and contradicts the verified exclusion at (1.28,.575), after the local width-three reduction with polylog overhead and strict slack. END MARKED CONTRADICTION. Neither the all-input coverage implication from arbitrary A,p nor a uniform positive improvement at the admissible infimum has been proved. LSPV-1's pointwise hardwiring counterexample remains relevant; U1770's common hard sequence is not automatically captured by this source-specific projection. A family of affine-free hard instances shows why even total affine consistency cannot supply that missing edge. No free oracle access, no ETH/SETH or cryptographic hardness.

## 6. Executed exact tests (finite only)
Ran the following Python 3 audit: 27,000 exhaustive three-row systems on four coordinates with row weight<=3 (including zeros), 5,635 inconsistent; 4,000 seeded random systems up to eight variables and sixteen rows. Compared complete projected assignment sets, not merely satisfiability. Zero discrepancies. Also ran all 64 combinations of sign patterns and original assignments for the private-support gadget, enumerating all four auxiliary assignments; exact existential equivalence in every case. Recomputed the four exact ABE iterations above using Fraction; only iteration four crossed both inequalities. No runtime benchmark of the CNF parser, charged RAM or arbitrary SAT. Reproduction:
```python
import itertools as it, random
from fractions import Fraction as F
def quotient(rows,rhs,n):
    m=len(rows)
    occ=[[i for i,r in enumerate(rows) if r>>j&1] for j in range(n)]
    hi=sum(1<<j for j,o in enumerate(occ) if len(o)>=3)
    p=list(range(m))
    def root(i):
        while p[i]!=i: i=p[i]
        return i
    for o in occ:
        if len(o)==2:
            a,b=map(root,o); p[a]=b
    anchors={root(o[0]) for o in occ if len(o)==1}
    accum={}
    for i,(r,b) in enumerate(zip(rows,rhs)):
        a=root(i)
        if a in anchors: continue
        u,v=accum.get(a,(0,0)); accum[a]=(u^(r&hi),v^b)
    return hi,list(accum.values())
def check(rows,rhs,n):
    hi,qr=quotient(rows,rhs,n)
    lhs={x&hi for x in range(1<<n) if all((r&x).bit_count()%2==b for r,b in zip(rows,rhs))}
    rhs2={x for x in range(1<<n) if x&~hi==0 and all((r&x).bit_count()%2==b for r,b in qr)}
    assert lhs==rhs2
    return len(lhs)
count=unsat=0
for rows in it.product(range(16),repeat=3):
    if any(r.bit_count()>3 for r in rows): continue
    for rhs in it.product(range(2),repeat=3):
        unsat+=check(rows,rhs,4)==0; count+=1
assert (count,unsat)==(27000,5635)
rng=random.Random(1798)
for _ in range(4000):
    n=rng.randrange(1,9); m=rng.randrange(0,17)
    rows=[sum(1<<j for j in rng.sample(range(n),rng.randrange(min(3,n)+1))) for _ in range(m)]
    rhs=[rng.randrange(2) for _ in range(m)]
    check(rows,rhs,n)
for signs in it.product([0,1],repeat=3):
    for bits in it.product([0,1],repeat=3):
        a,b,c=[x^s for x,s in zip(bits,signs)]
        ext=any((a or b or z) and ((not z) or c or w) and ((not z) or c or (not w)) for z,w in it.product([0,1],repeat=2))
        assert bool(ext)==bool(a or b or c)
c,e=F(32,25),F(23,40)
def B(x,y):
    m,v,l=x; a,b,k=y
    return max(m,c*(c+l*e)*v*a/(c+e)), c*(c+e)*(c+l*e)*m*v*b/((c+e)**2*m+c*(c+l*e)*v*b),k+1
x=(F(1),c+e-1,1)
for i in range(4): x=B(x,x)
assert c*x[0]*e<1 and c*(c+x[2]*e)*x[1]/(c+e)<1
```

## 7. Audit and next smallest target
The algebraic proof uses actual ordinary GF(2) incidence structure; relative to an already explicit matrix it is purely combinatorial and can be carried out with an extra oracle available but unused. It gives no relativization bypass for arbitrary SAT or oracle circuits. It is not a large useful truth-table property separating general circuits, and supplies no natural-proofs bypass. No low-degree oracle extension analysis establishes nonalgebrization. No independent CM lower bound. Choice: first global degree census (rather than iterative elimination), deterministic group sorting and batched affine banks. The most useful next target is a paid source-entailment rule that generates nontrivial rows or strictly contracts the residual on the private-clause-support gadget family, while retaining the same joint caps and authentic universal UNSAT coverage. The simple gadget can be locally reversed if its fresh-variable structure is identified; arbitrary formulas do not come with such a promise. Optimize the cost of actual implication-derived acquisition (U1772/U1787) rather than treating low-column contraction as a solver-independent progress guarantee. P versus NP remains open.
