# Projected parity-forest frontier (PPFF-1)
2026-12-12 09:48:55 UTC. C4. Scoped deterministic extension of U1710 and U1697, not a general SAT contraction or a separation. No priority claim for signed graph balance, union-find, or existential affine elimination.

## 1. Intake
Read AGENTS.md, relevant sections of current README and registry through U1722, original [U1710](2026-12-12_085633Z_bucket_dual_syndrome_frontier.md), [U1697](2026-12-12_075544Z_anchored_run_split_semantic_frontier.md), [U1680](2026-12-12_065449Z_walsh_overlap_gram_frontier.md), [U1605](../C2_williams_time_space/2026-12-12_024747Z_monotone_exception_frontier_ABE.md), peer [U1721](../C1_resource_contraction/2026-12-12_094149Z_root_flat_virtual_escrow.md), registry U1708/U1709, [PURC U0426](../../time_indexing_agents/04_resource_barriers/2026-12-10_2339Z_pointwise_unsat_resource_cascade.md), targeted [CLOCK_R](../../../latex/resource_clock_adversarial_model.tex), [indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), [Williams transfer](../../../latex/williams_resource_transfer_2026-12-09.tex), [four kernels](../../../documents/four_kernel_framework_2026-12-02/README.md); pnp [LSPV pointwise infimum](https://github.com/j15marti/pnp/blob/main/research/agents/lspv-1/2026-10-12_1013_LSPV-1_POINTINF1.tex) and [charged semantic acquisition](https://github.com/j15marti/pnp/blob/main/research/review/spines/2026-10-21_CONTRACTION_ACQUISITION1.md). Historical review targeted, not exhaustive. U1710's smallest target was charge-dependent dual discovery without parent-scale merge queries. Here an exact projected signed forest discovers contradictions, with no predetermined bank of parity selectors and no global dense matrix.

## 2. Projected parity-forest theorem (unconditional)
Use U1710's exact ordinary deterministic bounded-word RAM: original read-only N-bit explicit legal 3-CNF, O(log N)-bit words, polynomial addresses, compact allocation, charged bit operations, core ID cap K=max(1,floor(N^.8)). Full format validation and ID checks first; malformed/over-cap acquisition gives UNKNOWN, not UNSAT. A genuine empty clause gives UNSAT after format validation. Normalize clauses, remove tautologies. From genuine normalized supports of width one or two, extract every affine row XOR_{u in U} x_u=b whose opposite parity class is entirely covered by falsifying assignments of actual clauses on that support, exactly as U1710. Ignore width-three supports for this mode. Two fully covered parity classes give two rows. Duplicate clauses do not alter the masks. Every emitted row is entailed by the root. Denote the entire mathematical extracted system by A2; no dense system is constructed.

Write a unary row x_u=b as x_0 XOR x_u=b with permanently fixed x_0=0. All binary rows are signed edges (u,v,b). Process consecutive ID buckets of B=max(1,floor(N^.53)) IDs. For bucket [l,h], scan the actual original input, retain exact distinct masks with minimum real ID in that bucket, hard cap 12B masks. For unary rows minimum real ID is u, not 0. Every support is assigned to precisely one bucket and fully authenticated by its actual clauses. A cap failure aborts UNKNOWN. Derive its genuine rows and release the dictionary after processing. The special vertex 0 remains uneliminated.

At a boundary maintain an explicit signed star forest F_h encoding the projection of ALL already emitted equations onto {0} union the future IDs >h, or an inconsistency flag. The invariant is exact existential projection, not a parity fingerprint. Initially F_0 is empty. To process bucket [l,h], build a fresh weighted disjoint-set forest on endpoints of F_{l-1} and genuine bucket rows plus 0. Each edge x_u XOR x_v=b is checked by representative potentials; if roots agree, compare the XOR of path potentials with b; otherwise link the smaller tree to the larger with root-relative potential equal to the XOR of both old potentials and b. A discrepancy proves UNSAT. Fixing x_0=0 never creates a further discrepancy in a consistent signed component, since its common offset can be chosen accordingly.

For each consistent component, retain only its IDs >h and 0 if present. If none survive, discard it. If exactly one survives, discard its equations (the surviving coordinate is unrestricted, except the globally fixed 0). If two or more survive, choose a surviving representative r and emit star equations x_r XOR x_v equal to their computed relative potentials. For an anchored component take 0 or any surviving representative, keeping 0 among its endpoints. Then drop all old state. Enforce cap F=max(1,floor(N^.54)) on distinct NONZERO endpoints of the resulting star forest, not on all touched future vertices. On violation abort UNKNOWN. No arbitrary oracle, cryptographic authentication, witness or guessed routing. No decision SAT is returned by this mode.

Proof: in a consistent signed connected component all solutions are exactly a common free offset plus a fixed vector of relative potentials, with offset fixed if 0 belongs to the component. Projection onto any subset of vertices is exactly the star equations on that subset, with 0 retained if present. A singleton in an unanchored component imposes no restriction and requires no storage. No future bucket can use an eliminated positive ID, because a row is assigned by its minimum real ID. Thus existential projection commutes with conjunction of future rows. The inductive forest invariant follows. A detected inconsistency is an inconsistency of a necessary condition of the original formula; on completed acquisition, rejection occurs iff A2 is inconsistent. A consistent relaxation gives UNKNOWN even when the root is UNSAT. If a root is itself exactly the conjunction of these extracted unary/binary parity equations, completion gives exact decision on that restricted root class, not on general SAT.

Cost: at most ceil(K/B)+1 actual scans, each soft-O(N). Per bucket the weighted union-find without path compression has depth O(log(F+B+2)) by union by size. Exact dictionary operations, rebuilding all stars, endpoint caps and freeing memory take soft-O(F+B) time and space per bucket (the temporary forest contains at most F+O(B) endpoints, even on a failed cap). Use contiguous arrays of actual allocated records, not a K-sized address table. Thus on ONE uniform implementation
T=soft-O(N(1+K/B)+(1+K/B)(F+B)),
S=soft-O(F+B),
CM_work<=T*S.
At B=N^.53, F=N^.54, K=N^.8, these are N^(1.27+o(1)), N^(.54+o(1)), N^(1.81+o(1)). Input validation, scans, routing, allocation, integer counters, failed work, cleanup and all represented bits charged. No child materialization or invocation of a hypothetical SAT solver occurs. Integer power floors for rational exponents can be implemented by exact O(polylog N) integer arithmetic. This meets U1605's local time 1.284 and workspace .545, with strict slack. Work CM is cumulative live-workspace accounting, not geometric head movement.

## 3. Strict gain, refined cap and counterexamples
U1710 gives completeness for every charge vector b of a fixed incidence matrix only if ker(A^T) is contained in rowspace(W), so an arbitrary fixed charge-independent q-row bank with q<g misses some inconsistent signing of g disjoint cycles. Choose g consecutive-label disjoint triangles with g growing as N^.7 (by redundant clause padding at original encoded length N, with all actual core IDs <=K). There are O(B) distinct supports in any bucket; at any boundary at most two nonzero future vertices of a straddling triangle need retention. Therefore the new method detects EVERY inconsistent signing even with g much larger than q<=N^.01. Its charge-dependent consistency comparison discovers the contradiction without materializing a full row-selector vector. This does not refute a charge-dependent U1710 bank or general alternative algorithms. A control for the all-ones bank consists of two odd-charge triangles: total charge parity is zero, yet each component is inconsistent.

A raw touched-future-ID cap is unnecessarily strong. For k disjoint edges (i,k+i,b_i) with i=1..k, at the middle cut k distinct future IDs have been touched. Their projection is wholly unrestricted, so the effective forest has ZERO edges at every bucket boundary, even when the middle cut is a bucket boundary and k>>F. This justifies discarding singleton components and demonstrates a polynomial separation from mandatory raw crossing-ID retention. It is a representation comparison, not an SAT lower bound. These crossing edges can coexist with disjoint odd cycles.

Explicit failure: take k disjoint triangles on (i,k+i,2k+i), k>>F, with the early two edges incident to i, the late edge joining k+i and 2k+i. At the middle early cut (or the last full bucket before it), the projection contains one genuine relation per fully processed triangle on two distinct future IDs, forcing 2(k-O(B)) active nonzero endpoints for this explicit star interface. Choose an odd late signing; no early inconsistency exists. The method aborts before that late contradiction. With two odd triangles the all-ones bank also misses; a general fixed q<k bank has some inconsistent signing in its kernel by U1710, and all such signings remain consistent on the early forest of disjoint paths. A better ordering, another representation, or a charge-dependent bank may solve these instances. No general unrestricted lower bound follows. Also the formula encoding x XOR y XOR z=0 and x XOR y XOR z=1 with eight width-three clauses is UNSAT while this binary extraction emits nothing; it is a direct counterexample to completeness for unrestricted 3-CNF, even with unlimited forest cap.

## 4. Resource transfer and next target
Rechecked the primary [Buss–Williams journal manuscript](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), printed pp.40,41,44 (page images), Lemmas 7.12,7.13,7.23. At c=129/100,e=55/100,d=c+e, let A=(1,d-1,1) and B((m,v,l),(a,b,k))=(max(m,za/d),d*m*z*b/(d*d*m+z*b),k+1), z=c(c+l e)v. Exact Fraction evaluation of B(A,B(B(A,A),A)) gives c*mu*e=10413588339/12500000000 and rho=1892131238454663213/1912152285723755000, both <1. The complete SAT profile (1.29,.55) is excluded in the same U1605 locally complete model. The general product threshold is phi, not 2cos(pi/7). Adding the present sound mode to U1605's fixed serial portfolio retains (1.286,.545,1.831), with cleanup and failures charged. The mode alone is not a complete SAT decider. Any fixed sound default-SAT hybrid within this contract misses arbitrarily large UNSAT roots; finitely many exceptions could otherwise be hardwired by ONE fixed machine.

MARKED CONTRADICTION: Assume P=NP. Fix an actual exact ordinary SAT solver A and a true joint finite integer exponent p before choosing the U1605 terminal cutoff N^(.001/p). If a uniform paid source-sound compiler completes a recursively covered zero frontier on all sufficiently large remaining UNSAT roots within U1605's local clocks and child moments, U1605 produces an exact forbidden-profile algorithm. Neither the present theorem nor the collapse assumption proves that coverage. END MARKED CONTRADICTION.

The next smallest target is to extend projected parity stars to bounded-arity affine factors with a paid, exact rank-compressed elimination interface; in particular, either avoid the large explicit projected matching on the separated-triangle control or derive source-authenticated low-cost reordering that handles it. A bank of arbitrary linear selectors without a discovery budget cannot be used. For general 3-CNF, the exact semantic projection step itself is still missing. The pnp merge-hardness note prevents replacing this with free equivalence calls, and PURC only transfers its stated resource promises; pointwise infima are not uniform algorithms.

Primary context: Harary–Kabell [A simple algorithm to detect balance in signed graphs](https://doi.org/10.1016/0165-4896(80)90007-4) (primary abstract retrieved; see also [Counting balanced signed graphs](https://doi.org/10.1017/S0013091500006398)); Tarjan [Efficiency of a good but not linear set union algorithm](https://doi.org/10.1145/321879.321884). The elementary weighted-tree depth bound is proved directly by doubling, not dependent on amortized inverse-Ackermann analysis. Williams [STOC 2024](https://people.csail.mit.edu/rrw/stoc-self-improvement.pdf), Theorems 1.1/1.4, p.1375 visually inspected: variable-count exponential-scale speedups with appropriate circuit simulation do not give arbitrary-p same-model polynomial exponent contraction. The algebraic identities relativize for already supplied rows; arbitrary oracle gates need not have a known small explicit local semantics. No bypass of relativization, natural proofs or algebrization established. No ETH/SETH or cryptographic assumption. No combinations of minima, changing exponents or free queries.

## 5. Exact tests
Executed Python exact brute-force comparison for all 3^6=729 simple signed four-vertex graphs, all four bucket widths: 2916 comparisons. Tested 2000 seeded random signed graphs including unary rows, repeated and conflicting edges, n=1..8: 8902 full-cap comparisons and 8902 randomly capped comparisons (every non-UNKNOWN result matched exhaustive assignments), zero discrepancies. Tested three disjoint crossing matching controls k=10,100,1000 with cap zero and B=7: no retained edges. Exact ABE fractions above reproduced. These tests exercise graph-level forest semantics, NOT raw CNF parser implementation, native RAM performance or all-input coverage.

Reproduction (Python exact arithmetic):
```python
from itertools import product,combinations
import random
def forest(n,edges,B,cap=10**9):
    f=[];peak=0
    for l in range(1,n+1,B):
        hi=min(n,l+B-1)
        batch=[(u,v,b) for u,v,b in edges if l<=(v if u==0 else min(u,v))<=hi]
        p={0:0};z={0:0};size={0:1}
        def add(u):
            if u not in p:p[u]=u;z[u]=0;size[u]=1
        def find(u):
            k=0
            while p[u]!=u:k^=z[u];u=p[u]
            return u,k
        for u,v,b in f+batch:
            add(u);add(v)
            a,s=find(u);c,t=find(v)
            if a==c:
                if s^t!=b:return False,peak
            else:
                if size[a]<size[c]:a,c=c,a
                p[c]=a;z[c]=s^t^b;size[a]+=size[c]
        keep=[u for u in p if u==0 or u>hi];rep={};f=[]
        for u in keep:
            r,s=find(u)
            if r in rep:
                v,t=rep[r];f.append((v,u,s^t))
            else:rep[r]=(u,s)
        peak=max(peak,len({u for a,b,_ in f for u in (a,b)}-{0}))
        if peak>cap:return None,peak
    return True,peak
def brute(n,edges):
    return any(all(((x>>(u-1)&1) if u else 0)^((x>>(v-1)&1) if v else 0)==b for u,v,b in edges) for x in range(1<<n))
pairs=list(combinations(range(1,5),2))
for s in product(range(3),repeat=6):
    es=[(u,v,b-1) for (u,v),b in zip(pairs,s) if b]
    for B in range(1,5):assert forest(4,es,B)[0]==brute(4,es)
rng=random.Random(44)
for _ in range(2000):
    n=rng.randint(1,8);pairs=list(combinations(range(n+1),2))
    es=[(*rng.choice(pairs),rng.randrange(2)) for _ in range(rng.randrange(20))]
    truth=brute(n,es)
    for B in range(1,n+1):
        assert forest(n,es,B)[0]==truth
        res,_=forest(n,es,B,rng.randrange(n+1))
        assert res is None or res==truth
for k in [10,100,1000]:
    assert forest(2*k,[(i,k+i,i%2) for i in range(1,k+1)],7,0)==(True,0)
```
Decision: specialize to source-authenticated unary/binary parity rows to obtain exact deterministic projection without costly arbitrary semantic merging. The effective forest cap is weaker than raw crossing-vertex retention, but arbitrary signed graphs and ternary relations are not covered. P versus NP remains open.
