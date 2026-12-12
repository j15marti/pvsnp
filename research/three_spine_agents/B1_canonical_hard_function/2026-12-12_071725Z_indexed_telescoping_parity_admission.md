# B1: Indexed telescoping parity admission (ITPA-1)
2026-12-12 07:17:25 UTC (iteration identifier). Scoped unconditional compiler and explicit limitation, conditional separation criterion only. No priority claim for telescoping sums, indexed certificates or quantified verification.

## 1. Intake and fixed canonical source
Read AGENTS.md (256265ff), targeted opening of current README, relevant unconditional.txt entries and tail through U1685; latest commit log through U1686. Retrieved all four requested Library titles and their defining quantitative excerpts: Complete logstar compact verification, indexed access construction, logstar circuit lower bound, shortest circuit proof attempt (2026-12-11). Read relevant introductory/canonical material of latex/williams_resource_transfer_2026-12-09.tex (U0539–40), original U1603–04, U1637, U1639, U1672–76, pnp U1150. Targeted inspection, not exhaustive recertification. Source links below.

Retain g=log*_2 m, s=m^g, r=2 ceil(log2(s+2)), X={0,1}^r, M=2^r=Theta(s^2). f_m is exactly the function of the gate-count-first, then lex-first eligible ordinary circuit (fan-in-two AND/OR/NOT, free constants/projections, unrestricted fanout). There are at most (s+1)(r+s+2)[3(r+s+2)^2]^s legal topological encodings of circuits with at most s gates. Log count O(s log s)=o(M); hence some missing table exists. Traverse from zero to a missing table by flipping single bits. First threshold crossing costs <=2r+3 extra gates via equality minterm and XOR, giving s<CC(f_m)<=s+2r+3. r=o(m), padding preserves complexity. Explicit unary-s prefix search has fixed Sigma2 feasibility by evaluating each universally selected competitor on all M assignments in polynomial(s) time; actual queries and output construction are polynomial(s), not subpower. No change of canonical source.

## 2. Indexed telescoping parity theorem (unconditional)
This extends U1675's explicitly listed L-step parity derivation to potentially exponentially many steps, with only the binary index width charged in the outer query. Keep the same ONE fixed sound Sigma2 judge J(theta,1^h,E,b) of U1673: on actual canonical source, each accepted explicit distinct nonempty support E satisfies XOR_{y in E} f_m(y)=b. h is unary and all proof accessors and local clocks are charged. General fixed Sigma_k with k>=1 also works.

Fix an authentic nonuniform anchor list B of q distinct coordinates and their true labels. For fresh x outside B, a certificate consists of:
- binary L>=1 and index width w=ceil(log2(L+1)), with w<=H;
- ordinary explicit circuits P(t,y) for prefix-support membership at 0<=t<=L, b(t) for prefix parity bit, and E(t) for the explicit sorted nonempty support list at step t<L (at most D coordinates, with a count and padded unused slots);
- subset U of B encoded as a q-bit mask.
All three circuits, their ports, wires, constants, gate-list bit lengths, parsing, w, and output interfaces have total cap H, supplied unary. D and h are also unary. The circuits may be guessed separately for each input x, but the same committed circuits are used for ALL checks of that input. No external table is read. Require:
(i) P(0,y)=0 for every y and b(0)=0;
(ii) P(L,y)=1[y=x] XOR 1[y in U] for every y;
(iii) for every t<L and y in X, P(t,y) XOR P(t+1,y)=1[y in E(t)];
(iv) for every t<L, J(theta,1^h,E(t), b(t) XOR b(t+1)).
Reject malformed indices, lists, encodings and inconsistent lengths. Boundary checks use actual w-bit arithmetic with no wraparound. The entire support set of a prefix is NOT explicitly written; only membership evaluations and the local E(t) list are checked.

Proof: define p_t=XOR_{y:P(t,y)=1} f_m(y) mathematically, not computationally. By (i), p_0=0=b(0). From (iii) and soundness of (iv), p_t XOR p_{t+1}=b(t) XOR b(t+1). By finite induction p_t=b(t) for every t. Hence (ii) gives f_m(x)=b(L) XOR XOR_{y in U} f_m(y). No probabilistic hashing, free parity summation, or unrestricted truth-table gate. The induction can be long, but the quantified checker does not execute it sequentially.

One fixed Sigma4 language A receives theta, B with labels, x, unary H,D,h, and asks if there exists a certificate obeying (i)–(iv) and having recovered output 1. For anchor x return its supplied value. Since J=exists W forall z V, the combined quantifier order is exists(P,b,E,L,U) forall(t,y) exists W forall z. Independent per-step proof witnesses W are allowed after t is fixed, but each authenticates the SAME canonical f, and cannot alter the committed prefix circuits, E(t) or b(t). All quantified strings have length polynomial in the actual query; the deterministic matrix checks local source, rule, clock, support and arithmetic in fixed polynomial time. For general Sigma_k the resulting fixed level is Sigma_{k+2}. If one ordinary indexed proof-accessor generator for all steps is supplied within H instead, merge that common generator into the first block and use universal t,y,z checks, retaining Sigma2; existence of individual short proofs does not imply existence of that shared generator.

A never accepts an actual zero given authentic B. If every unanchored positive has such a bounded derivation, A computes f exactly, even if zeros have no derivation. Complete circuit charge poly(m+|theta|+qr+H+D+h+r), including all wires/ports and unary clocks, independent of numerical L; L<=2^H-1 is permitted. The fixed alternating verifier charges every branch including invalid guesses; same-branch work space <=O(T+query length) and live cumulative memory <=O((T+1)(T+query length+1)), not a deterministic Williams crossing. Nonuniform B and cap selection are existential. Uniform discovery of actual certificates or anchors, expansion of L, or elimination of alternation by brute force is NOT bounded by the theorem.

## 3. Strict interface improvement and circularity counterexample
For X the ordered M-point path, take the easy control f(j)=j mod 2. Use an artificial sound judge accepting ONLY adjacent pairs with parity one; this is not the actual U1673 canonical QBF judge. Any explicit derivation from a target x to anchor set B using <=L adjacent edges must contain a path from x to some anchor: in the subgraph of selected edges the component containing x has even boundary cardinality and the remaining odd endpoints are anchors. Thus recoverable targets lie within distance L of B, at most q(2L+1) points. For q,L=s^o(1), and even weighted fractional mass <=s^(1-delta), the aggregate coverage cannot reach M/2-O(s) positives: summing weighted cardinalities gives <=s^(1-delta+o(1)) vs Theta(s^2). In contrast one anchor 0 suffices with indexed L=x, P(t,y)=1[y=0] XOR 1[y=t], b(t)=t mod2, E(t)={t,t+1}. All descriptions and clocks poly(r) for this artificial judge. This proves strict relaxation of the bounded explicit support-list interface, not canonical hardness.

IMPORTANT failure of the naive canonical ordered sweep: suppose P(t,y)=1[y=a] XOR 1[y=pi(t)] on a traversal pi of all X with a compact ordinary inverse circuit I(x), with a single compact ordinary prefix-bit circuit b(t) authenticating the traversal. The induction then forces f_m(x)=b(I(x)) XOR f_m(a) for every x, so CC(f_m)<=CC(I)+CC(b)+O(1). Even arbitrary true labels stored at q compact anchors do not help if their selected parity is cheaply computable: its actual ordinary circuit must be added. Thus any full ordered sweep with efficient inverse and subpower ordinary label accessor is unconditionally impossible for the canonical source. Merely indexing all adjacent parity proofs does not solve the prefix parity computation. Likewise a compact balanced aggregation tree for all path-edge labels gives ordinary prefix parity by XOR of O(r) dyadic interval labels; if those labels and inverse are subpower, it also violates hardness. This is a scoped representation exclusion, not an unrestricted circuit or SAT lower bound. Query-specific derivations with nontrivial cancellations need not reveal a globally accessible singleton family; that is the remaining candidate.

U1637 shell saturation still invalidates any nonempty small-support parity authenticated solely from s<CC<=s+2r+3, even when it would later be combined by telescoping. Dense support variants require a separate valid judge. The fixed canonical master QBF of U1639/U1673 retains every first-block Z_x, competitor and lex condition. Do not replace the source by a promise of correct parity. Noncanonical alternative: a nonempty all-hard family with all admitted relations true of ONE common member suffices, not independent per-step existential hard completions.

## 4. Marked contradiction and smallest open edge
MARKED CONTRADICTION: assume P=NP. Fix A first and its true ordinary polynomial simulation exponent p and constant. If q,H,D,h,|theta|=s^o(1) on infinitely many original-m lengths and the indexed derivations cover all positives, the complete A-gate query has subpower charge; ordinary substitution yields CC(f_m)=s^o(1)<s. Even all but floor(s/4) positives suffice by U1603's exact shared three-block OR patch with <=3e+O(s^(2/3)+log s) gates. Ordinary patch description and acquisition are not claimed subpower. Alternatively apply U1675's weighted fractional cover to multiple genuine anchor bundles using these new indexed derivations and actual query-width moments. END MARKED CONTRADICTION.
The independent coverage claim is OPEN. Next smallest target: for actual U1673 judge, construct ONE family of compact query-dependent telescoping derivations recovering positive bits with <=s/4 misses; intermediate prefix supports may be dense and need not expose any easy inverse singleton traversal. Need compact prefix membership and prefix parity accessors, not just local pair labels. Try first bounded-width signed-DAG cuts with genuine canonical wrong-parity QR+ refutations and two-sided cancellation. Neither local support existence nor cheap direct canonical bit access follows.

## 5. Exact tests
Executed Python exhaustive paths of n=2..8 vertices, every Boolean labelling and every nonanchor target. 3,076 authentic certificate/recovery cases; 120,840 one-bit corruptions of prefix membership or parity rejected; 291,272 explicit edge-subset boundary checks, zero discrepancies. Reproduction:
```python
from itertools import product
cases=checks=bad=0
for n in range(2,9):
 for f in product(range(2),repeat=n):
  for x in range(1,n):
   p=[1^(1<<t) for t in range(x+1)]
   b=[f[0]^f[t] for t in range(x+1)]
   def verify(p,b):
    return p[0]==0 and b[0]==0 and p[-1]==1^(1<<x) and all((p[t]^p[t+1])==((1<<t)^(1<<(t+1))) and b[t]^b[t+1]==f[t]^f[t+1] for t in range(x))
   assert verify(p,b) and b[-1]^f[0]==f[x]; cases+=1
   for t in range(x+1):
    q=b.copy();q[t]^=1;assert not verify(p,q);bad+=1
    for y in range(n):
     q=p.copy();q[t]^=1<<y;assert not verify(q,b);bad+=1
   for mask in range(1<<(n-1)):
    boundary=0
    for t in range(n-1):
     if mask>>t&1:boundary^=(1<<t)^(1<<(t+1))
    if boundary==1^(1<<x):assert mask==(1<<x)-1
    checks+=1
print(cases,bad,checks)
```
These verify finite path algebra and negative controls only, not canonical compact proof existence or PH implementation performance.

## 6. Literature and scope audit
Kannan original MIT report https://dspace.mit.edu/entities/publication/ad059c80-ec46-408e-918a-3f5cee2242d1 fixes k before L_k. Cai–Watanabe https://www.is.c.titech.ac.jp/report-c/C-256.pdf visually verified p.2 Theorems 1–2: constructive fixed-k Sigma2 time O(n^(k^2) log^(k+1)n), and oracle-relative circuit bound n^(cdk) for fixed alternating machine in stated reasonable-access model. Li revised ECCC manuscript https://eccc.weizmann.ac.il/report/2023/156/revision/1/download/ visually verified p.3 Theorem 1.2: almost-everywhere near-maximal S2E hardness, relativizing; explicit expanded-scale avoidance does not supply subpower decoder. pnp U1150 likewise different avoided hard table, polynomial(expanded table size) work. The parity/induction compiler relativizes with the appropriate source judge; ordinary canonical lower bound cannot simply be transferred to oracle circuits. No large constructive useful property for general circuit hardness has been established; no natural-proofs bypass. No extension-oracle analysis giving nonalgebrization. No ETH/SETH, cryptography, free oracle query or class-wide exponent. Ordinary query witness construction/discovery remains unbounded.

## Sources
- U1673 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_062338Z_parity_anchor_independence.md
- U1675 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_063216Z_fractional_parity_derivation_cover.md
- U1639 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_042854Z_shared_guarded_refutation_tree.md
- U1637 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_041559Z_local_admission_tree_rank.md
- U1603–04 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_023719Z_hardness_response_floor_and_weighted_patch.md
- U1672 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_062246Z_smooth_subset_entropy_patch.md
- U1676 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B4_compact_circuit_algebra/2026-12-12_063607Z_fiber_smooth_parity_patch.md
- U0539–40 https://github.com/j15marti/pvsnp/blob/main/latex/williams_resource_transfer_2026-12-09.tex
- pnp U1150 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md

Status: scoped compiler and exposed-prefix limitation proved, compact canonical bit access and P versus NP open.
