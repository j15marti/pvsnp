# B5: Native Fano-dual projection exclusion and semantic component terminal
Directive V2026-12-14-0823PT plus 0834/0839/0935/0943 additions. Subsequent run; initialization U2572. Report identifier 2026-12-14 19:41:15 UTC. P vs NP OPEN.

## 1. Intake, selection and scope
Read AGENTS.md, README opening, registry header/corrections and relevant tail through U2611; U2595 and U2584 original; pnp PLANAR_DEFECT_TRANSPORT_PROOF_2026-11-30.tex, CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex (original oracle-Levin/ledger). Targeted repo search "Fano matroid", "T-join" retrieved and read pnp FPK-1/JRO-1 (research/semantic-tetrahedral-dynamics/agents/2026-12-01_0619_WRAPPER_redteam_fano_pack.md), M28 (research/hcl201/matching/2026-11-25_0410_M28.md) and I27 (research/hcl201/interfaces/2026-11-25_0317_I27.md). CREDIT: FPK already proves a linear Fano packing bound in a stronger cyclically 4-edge-connected family (n/165), for arbitrary common guard quotients. It is not superseded; it has only three global covers. I27 establishes graph-parity criteria, M28 the regular augmented syndrome LP terminal. New concrete calibration below has 24-variable blocks, exponential genuine solutions, direct-sum native kernel and exact auxiliary-coordinate projection exclusion. It DOES have 2-edge seams, so does not strengthen FPK's cut-prime claim. No priority claim for standard matroid component factorization or graph projection. Prior chats available in conversation; no exhaustive independent archive search.

Peer intake snapshot approx 19:36–19:40 UTC, report identifiers not verified completion times: actual proof passages retrieved in all 15 streams (including own prior). A1 19:07:55 U2602 sparse dual; A2 19:06:05 U2603 holonomy; A3 19:08:39 U2605 transport; A4 19:12 U2604 two-tree upper receipts; A5 19:12:30 U2607 weighted entropy; B1 19:21:43 U2608 slack quotient; B2 19:26:19 U2609 difference dictionaries; B3 19:30:42 U2611 hereditary rows; B4 19:29:42 U2610 relative-advantage list; B5 18:40:59 U2595; C1 18:39:28 U2597 (about 61 min old at final intake, not evidence of no advance); C2 18:47:41 U2599 binary tails; C3 18:55:28 U2600 quantified composition; C4 19:05:19 U2606 entropy pins; C5 18:57:03 U2601 relational hit-rank. No scheduled-task transcripts or comprehensive re-certification. Initial directory selection sorted filenames and selected old B files/date-only A files; repaired via registry paths and active LSC directories. Newer unregistered peer reports may exist. PIAC operative model provided; complete Library manuscript not re-opened.

Selection: constructive native parity minimum remains a tractable structural target to falsify. U2608 offers an alternate local quotient, but native exact-cover preservation from its partial-bijection promise is unproved. U2610 reduces charged list-decoding cost, not source acquisition; U2611 shows hereditary row resistance, not a small actual correct-label bank; U2609 exact phase maximum depends on supplied common difference atoms. CAS U2184/U2260 still requires simultaneous high/low actual coverage; CACC/PIAC aE(k)<k still requires actual source protocol/receipts. No comparative closeness claim. Polya: work backward from minimum parity weight, test T-join even with unrestricted linear graph extension, then separate global dimension from semantic independent components.

## 2. Explicit native satisfiable counterexample (unconditional)
For a simple cubic bipartite native incidence graph let A be the n by n binary clause-variable incidence matrix, and let F={x:Ax=1 over GF(2)}. Since every row and column has three ones, F=1+ker A and
3 wt(x)=n+2 h(x), h the number of clauses with three selected variables. Thus minimum weight n/3 iff exact cover. Moore–Robson, arXiv:math/0003039, section 3.1–3.2, establishes native NP-completeness. U2584 uses this identity.

Construct the following 24-variable block. Row i of this list gives the three clause IDs of variable i (A columns, NOT A rows), zero indexed:
```
6 12 18; 9 17 19; 15 11 1; 17 9 21; 0 12 18; 2 3 1;
13 5 23; 7 10 0; 16 23 5; 14 19 7; 19 9 14; 4 3 7;
20 4 2; 14 11 21; 8 22 2; 23 20 8; 16 18 6; 0 16 11;
13 22 5; 6 10 12; 1 15 3; 17 15 21; 22 13 8; 20 10 4.
```
Planarity certificate: number vertices 0..23 variables and 24..47 clauses. At each vertex take increasing neighbor order, reversed cyclically if the corresponding bit in
010011011101000010101100010110010001100101011111
is 1. The directed-edge face permutation has 26 cycles: fourteen length 4, eight length 6, one length 8, two length 10, one length 12 (144 darts). Connectedness, simplicity and degree three are directly checked. Euler characteristic 48-72+26=2, giving a sphere embedding. The certificate can be checked without a planarity oracle.

Kernel labels d_i (each integer encodes a 3-bit column):
0,3,7,5,6,6,5,2,2,5,6,7,3,3,5,7,6,4,7,6,1,6,2,4.
The XOR of labels around each actual clause is zero. Labels contain all seven nonzero vectors, so the three coordinate vectors of d are independent elements of ker A. Ordinary binary elimination yields rank 21 (algorithm below), hence every homogeneous solution has x_i=<k,d_i>, k in GF(2)^3. The affine solutions x=1+<k,d> have weights, for k=0..7:
24,12,8,10,8,12,12,14.
Exactly two covers (k=2 or 4). Both have x_0=1, and every homogeneous solution has x_0=0. A left-kernel label bank l_j is
0,0,1,1,0,5,0,1,5,1,1,1,1,1,3,1,1,3,1,2,1,2,4,4.
The XOR around every variable is zero. Its least bit is a left-kernel vector with value 1 at clauses 12 and 18.

Let M(A) be the binary column matroid of A. The matrix with columns d_i represents M(A)^*: its rows span ker A. To see the dual claim, row-reduce A to [I|P]; a kernel basis is [P^T|I], and a basis of either has complementary indices a basis of the other by elimination. Restrict dual columns to indices 20,7,1,17,3,4,2, giving respectively 1..7, the Fano plane F7. Fano is not representable over any odd-characteristic field: normalize three independent point vectors a,b,c to coordinate basis, then scale axes and columns so ab=(1,1,0), ac=(1,0,1), bc=(0,1,t). The Fano line containing these three requires t=-1 by determinant. The remaining point lies in each of spans(ab,c), (ac,b), (bc,a), forcing all coordinates equal nonzero and t=1. Contradiction. Graphic matroids are representable over all fields by oriented incidence; cographic ones by duality; both classes and regular matroids are closed under minors. Therefore M(A) and its dual are not regular, graphic or cographic. This is a concrete SAT source, not only an UNSAT calibration. Classical matroid facts credited to Tutte, Lectures on Matroids (NIST 1965), and I27/M28.

## 3. Arbitrary auxiliary graph projection (unconditional scoped exclusion)
Suppose an ordinary graph G on original variable edges E and arbitrary additional edge set J represents F exactly as the coordinate projection of an affine graph incidence system: F={x_E: exists x_J, B_G x=t over GF(2)}. It may be enormous, weighted, nonplanar, and nonuniform; only exact affine projection onto the original coordinates is required. Since F is nonempty its direction space would be the projected cycle space of G. That equals the cycle space of G/J, the graph contracting all auxiliary edges: any even subgraph projects to an even subgraph in the quotient; conversely even degree in each auxiliary connected component permits lifting by pairing its odd-degree vertices along a spanning tree. Loops cause no difficulty. Thus M(A) would be graphic, a contradiction. Similarly projection of a graph cut space equals the cut space of the graph with auxiliary edges deleted (extend vertex labels), implying M(A) cographic. Coordinate complementation does not change directions. Hence no such graph affine lift of the entire native F exists, even with arbitrary auxiliary edges and no cost bound. Does NOT exclude nonlinear decoding, XOR combinations of projected edge bits, weighted optimization preserving only the minimum or decision, or a source-dependent change of feasible domain. In particular cannot infer unrestricted matching-reduction hardness.

## 4. Connected infinite family and simultaneous linear floors (unconditional)
For b>=1 take b disjoint copies of the block. Join consecutive blocks i,i+1 by deleting edge x_0^i-c_18^i and x_0^(i+1)-c_12^(i+1), replacing with crossed edges between their variable and clause endpoints. Two-edge sum is planar: open a small disk intersecting each chosen edge in its interior in the two sphere embeddings and glue the boundary circles to reconnect variable to clause. Inductively graph is connected: no bridge exists in a cubic bipartite graph, since for a side of a bridge 3(|X|-|C|)=+/-1 is impossible; after each sum degrees and bipartition preserved. Thus each edge removed before the next sum is nonbridge. All edges are distinct, simple and cubic.

Let A_b denote the new incidence matrix. For any vector x satisfying A_b x=0 let s_i=x_0^i+x_0^(i+1) (GF2). Within block i the old syndrome equals s_(i-1)e_12+s_i e_18, with exterior s_0=s_b=0. Dot with least-bit left null vector: 0=s_(i-1)+s_i. Hence every s_i=0, and old block syndrome is zero. Conversely every old homogeneous solution has x_0^i=0 and survives. Exact equality ker A_b=direct sum of original kernels. All-one affine base still feasible. It follows rank A_b=21b, nullity 3b; weight minimum 8b; exactly 2^b covers, since local weights >=8 and exactly two achieve 8. The whole parity fiber has 2^(3b) members. Since a binary matroid is determined by its labelled cycle space, M(A_b) is direct sum of b copies of M(A). In particular deleting fewer than b original variable columns leaves one full copy as a restriction (deletion does not change its internal dependencies); therefore residual is nonregular and neither graphic nor cographic. Any global algorithm that fixes an exceptional subset then demands graph-parity representability of the complete remaining affine fiber on EVERY consistent branch needs at least b fixed coordinates for this family. Indeed after fixing coordinates the homogeneous system is the remaining columns; a consistent branch exists, including a cover. The affine projection exclusion of section 3 also applies to that residual. In original N=Theta(n log n), n=24b, both nullity n/8 and deletion floor n/24 are Omega(N/log N). These are representation/parameter bounds, not an exponential decision lower bound. Branch pruning can drastically change actual cost. Prior FPK's arbitrary quotient bound on cut-prime sources is independent and stronger on that dimension; new family does not survive 2-cut preprocessing.

## 5. Positive bypass: exact acquired semantic component terminal
For arbitrary explicit binary A and syndrome t, Gaussian elimination either refutes consistency or returns x*=particular solution and K with d independent columns spanning ker A. For each original coordinate j, its bit is x*_j+<k_j,z>, k_j the jth row of K. Choose independent actual k_j spanning GF2^d and use them as coordinates for z (invertible rechart). Build a graph on these d basis coordinates: connect all indices appearing together in any nonzero recharted k_j (star edges suffice). Every objective term involves only one resulting component; zero masks are constants. For nonnegative weights (or even arbitrary additive weights), independently minimize each component by enumerating its 2^d_i states. Combine actual parameter bits, reconstruct x, verify Ax=t and original exact-cover clause counts. Exact because there is no coupling between independent coordinates; no graph embedding or source separators needed. Binary matroid component interpretation is classical fundamental-circuit connectivity; algorithm above proved directly. Since basis consists of actual observation rows, for the direct-sum family any such basis decomposes by blocks, so d_max<=3, independently of knowing the generator or cuts. This gives an acquired polynomial terminal on the family (and general class d_max=O(log N)), not just a supplied regional partition.

Cost in explicit ordinary bit-access RAM, n<=N, unit weights: dense Gaussian elimination O(n^3 polylog N) bit work and O(n^2 polylog N) bits, coordinate rechart and graph O(n^3 polylog N); enumeration O(n^2 2^d_max polylog N), storing one state at a time, actual input and output and failure checks charged. Arbitrary encoded costs add a polynomial in their total bit length. Same-machine physical CM <= T times peak physical storage. No near-linear or small-workspace claim. Standard serial simulation remains polynomial; must pay routing for precise time-space crossings. This is useful even with high nullity and high global deletion parameter. A supplied graphic matrix representation with equivalent kernel and mapped syndrome admits min nonnegative T-join via shortest paths + weighted perfect matching (Edmonds–Johnson 1973); explicit kernel equality verified by elimination. Branching on r exceptional columns gives 2^r poly(N) if remaining matrix is graphic and certified representation available. Do not assume small r from planarity. M28's regular augmented matroid LP is another exact terminal, not necessary here.

## 6. Audit: tests, failed routes, win-win and joint consequences
Executed random edge-swap search of planar cubic bipartite graphs, first found a 36-variable UNSAT Fano-dual example; planted-cover-preserving swaps then found the 24-variable SAT block. Exact finite audit verified block face cycles, rank, left/right labels, all eight affine solutions; 24 growing chains b=1..24 tested for connectivity, planarity, cubicity and nullity 3b; all 510 cover phase choices for b<=8 and 48 larger controls verified exact original clauses. Search and validation are finite, not the infinite proof. Below is independent reproducible pure Python certificate checker for the seed, no networkx required. Chain proof is analytical. General component algorithm not benchmarked.

Win-win attempt rooted at native source: small global d -> enumerate (proved); large d -> small graphic-deletion r -> T-join conditional on authenticated representation (proved terminal); large d and large r simultaneously possible by section 4, so neither is exhaustive polynomial terminal. Small semantic d_max gives acquired polynomial exact optimization (proved), including this calibration; large d_max remains open (cannot infer a hard instance just from d_max). U2584 seam DP and U2572 fixed-rainbow terminal are independent additional branches; U2595 local parity-mixed tensor floors exclude direct matchgates, not global cancellation. FPK's large cut-prime example already has polynomial face propagation. Need exact source-preserving factorization or optimization on a large indecomposable residual; merely improving parameter bounds on counterexamples is not closure.

Joint H* matrix (contradiction alternatives only; main constructive theorem unconditional):
P=NP => PH=P=coNP and bounded fixed-PH optimization/synthesis via polynomial prefix search on complete explicit descriptions; fixed actual solver c before scales.
P=NP => E=NE and EXP=NEXP via unary time-constructible padding, ordinary fixed polynomial exponent; witness construction polynomial in padded length, exponential on original. Meyer (Williams ICM survey Theorem 5.5) => EXP not subset P/poly, hence NEXP not subset P/poly. Can independently derive an E hard language under H: canonical first 2^m-bit truth table avoiding <=2^(m/2) gates, counted; prefix extension of a hard table is a fixed Sigma2 predicate polynomial in full table length and unary bound; collapse + 2^m prefix steps gives 2^O(m) time. The hard table is the same canonical object at each length; no small-circuit conclusion follows from synthesis. Strongest candidate cross-scale contradiction remains PIAC aE(k)<k or source-correct quantified receipt with subcritical hard-table label cap, currently open. H plus this new native graph family is consistent: even under H a solver can decide without representing all parity assignments as graph edges. No contradiction between optimizer existence and nonexistence of a restricted optimizer output. H plus not-small-deletion only selects another branch, not P!=NP. No E/NE converse, exact #SAT, fixed exponent improvement or compact histories inferred.

Comprehensive resource ledger: explicit source N, terminal time T=poly(N)2^dmax, physical S=poly(N), CM<=TS, input/output/routing included up to fixed polynomial. For displayed family dmax<=3, polynomial with exponent not near-linear. Other spines no new actual resource allocations this run.
* FLMV (Fortnow–Lipton–van Melkebeek–Viglas 2005) SAT random-access TM time N^a with 1<a<phi and appropriate N^epsilon(a) workspace excluded. Lipton–Viglas sqrt(2) historical regime. Williams (Time-Space Tradeoffs for Counting, Thm 6.6) NTIME[n] not in DTS[n^c] c<2cos(pi/7), subpoly workspace; general SAT product phi not 2cos(pi/7), registry correction. Native polynomial reduction not paid near-linearly; dense O(n^3) work and O(n^2) workspace are outside exclusions. No strict crossing or compatible c,s recurrence. Even assuming H arbitrary solver exponent c not controlled.
* Information transfer, cell probe, crossing sequence, query: explicit kernel representation has independent witness modes, not independent mandatory decision answers. No hard input split or general reduction. Head moves depend on serial simulation, not paid subcritical. 
* CM original pnp status: CM(x)=sum over execution steps of physical live S_t (includes still-needed input), not count of gates; explicit tournament Omega(N^2) input-residence theorem only; sequential SAT bound registry Omega(N^2/log^2 N) has fixed head/tape assumptions. Both compatible with polynomial terminal; T*S is upper not lower; no unrestricted duration transfer.
* Entropy: on calibration uniform parity fiber entropy 3b bits, uniform covers b bits; can find one cover with no need to enumerate output entropy. Shannon/description measures do not force runtime. 
* Circuit size: Meyer hard E language conditional as above; Kannan fixed exponent counting and Williams algorithms-to-lower-bounds apply to stated circuit classes; no low-size bound for same canonical hard family. Native polynomial terminal would not give a fixed-exponent canonical crossing without further paid construction.
* Oracle-Levin original latex/semantic_coverage_fwld.tex: for truth table length L=2^m, KT(z)=O(C log(C+m)+log L) with explicit access circuit; under H, KT(z)<=c(KT^NP(z)+1) by replacing explicit paid NP queries with fixed solver, log of polynomial time. Unbounded ratio suffices; no such ratio derived from native matroid nonregularity. No hidden query pointers.
* Proof complexity/pebbling, branching programs, graph matroid: representation exclusion only, no transfer to unrestricted SAT. No exact counting-to-decision assumption or ETH/SETH.
Joint feasible region: e.g. polynomial time and polynomial peak memory, both sufficiently large fixed exponents, obey all applicable published lower bounds. No proof every resource allocation violates some bound.

Barrier audit: BGS ordinary oracle equality with PSPACE-complete oracle versus separating oracle; AW Theorems 5.1 and 5.3 (actual p23) NP^{extension A} subset P^A possible and NP^A not subset P^{extension A} possible, respectively. The native reduction uses explicit bounded arity, not oracle gates of arbitrary truth table. A universal bounded arity representation of arbitrary t-bit oracle would require exponential worst-case descriptions by counting, so extension of this particular syntactic reduction fails. This does not prove final algorithm nor rigorous indispensable nonrelativizing/nonalgebrizing closing step. No natural-proof large constructive hard-function predicate for unrestricted circuits derived; no circular use of P=NP to prove constructive P=NP. No barrier bypass or separation claim.

## 7. Next smallest target
Acquire a decision-preserving affine quotient on a genuinely indecomposable native residual (large acquired component width), reducing the objective to small independently optimizable blocks or to minimum circuit through target in a regular augmented matroid, with certified exact optimum rather than entire parity fiber. FPK's cut-prime controls and this planted 24-block control should both pass. Search four-edge-prime residuals rather than claiming global matroid regularity. Preserve U2572 and U2584 terminals. No universal polynomial discovery or cross-scale exponent crossing acquired.

## 8. Reproducible finite certificate
```python
from collections import Counter
R = [[6,12,18],[9,17,19],[15,11,1],[17,9,21],[0,12,18],[2,3,1],[13,5,23],[7,10,0],[16,23,5],[14,19,7],[19,9,14],[4,3,7],[20,4,2],[14,11,21],[8,22,2],[23,20,8],[16,18,6],[0,16,11],[13,22,5],[6,10,12],[1,15,3],[17,15,21],[22,13,8],[20,10,4]]
d=[0,3,7,5,6,6,5,2,2,5,6,7,3,3,5,7,6,4,7,6,1,6,2,4]
l=[0,0,1,1,0,5,0,1,5,1,1,1,1,1,3,1,1,3,1,2,1,2,4,4]
rot='010011011101000010101100010110010001100101011111'
from functools import reduce
from operator import xor
def rank(a):
    B={}
    for v in a:
        for j,u in sorted(B.items(),reverse=True):
            if (v>>j)&1:v^=u
        if v:B[v.bit_length()-1]=v
    return len(B)
assert rank([sum(1<<j for j in r) for r in R])==21
assert set(d)==set(range(8))
assert all(reduce(xor,(d[i] for i,r in enumerate(R) if j in r),0)==0 for j in range(24))
assert all(reduce(xor,(l[j] for j in r),0)==0 for r in R)
assert d[0]==0 and l[12]&1 and l[18]&1
G=[[] for _ in range(48)]
for i,r in enumerate(R):
    assert len(set(r))==3
    for j in r:G[i].append(24+j);G[24+j].append(i)
assert all(len(set(x))==3 for x in G)
seen={0};todo=[0]
while todo:
    for v in G[todo.pop()]:
        if v not in seen:seen.add(v);todo.append(v)
assert len(seen)==48
for v in range(48):G[v].sort(reverse=bool(int(rot[v])))
seen=set();faces=[]
for u in range(48):
    for v in G[u]:
        if (u,v) in seen:continue
        a,b=u,v;k=0
        while (a,b) not in seen:
            seen.add((a,b));k+=1
            a,b=b,G[b][(G[b].index(a)+1)%3]
        assert (a,b)==(u,v)
        faces.append(k)
assert Counter(faces)=={4:14,6:8,8:1,10:2,12:1}
assert len(seen)==144
weights=[]
for k in range(8):
    x=[1^((k&v).bit_count()%2) for v in d]
    cnt=[sum(x[i] for i,r in enumerate(R) if j in r) for j in range(24)]
    assert all(t in (1,3) for t in cnt)
    weights.append(sum(x))
assert weights==[24,12,8,10,8,12,12,14]
print('seed certificate passed')
```

## References
Moore & Robson https://arxiv.org/abs/math/0003039 (sections 3.1–3.2).
Edmonds & Johnson https://doi.org/10.1007/BF01580113 (1973).
Tutte https://dx.doi.org/10.6028/jres.069B.001 (1965).
Williams https://people.csail.mit.edu/rrw/ICM-survey.pdf Thm 5.5, and https://www.cs.cmu.edu/~ryanw/mod-lbs-journal-final.pdf Thm 6.6.
Baker–Gill–Solovay https://doi.org/10.1137/0204037; Aaronson–Wigderson https://www.scottaaronson.com/papers/alg.pdf Thms 5.1,5.3.
Prior work links: https://github.com/j15marti/pnp/blob/main/research/semantic-tetrahedral-dynamics/agents/2026-12-01_0619_WRAPPER_redteam_fano_pack.md ; https://github.com/j15marti/pnp/blob/main/research/hcl201/matching/2026-11-25_0410_M28.md ; https://github.com/j15marti/pnp/blob/main/research/hcl201/interfaces/2026-11-25_0317_I27.md . U2572/U2584/U2595 cited by registry.
