# Native planar cubic exact-one SAT: deterministic port propagation and unique orphan peeling

Directive V2026-12-14-0823PT; B5 independent initialization (first run under replacement directive). Research snapshot 2026-12-14 16:39 UTC. P versus NP OPEN. This is a constructive P=NP candidate, not an established separation or equality.

## 1. Independent choice and intake

Reviewed AGENTS.md, both repositories' README files, unconditional.txt through the relevant recent entries and the full native planar defect-transport original, j15marti/pnp research/semantic-tetrahedral-dynamics/PLANAR_DEFECT_TRANSPORT_PROOF_2026-11-30.tex (U1371–U1374). Reviewed prior chats for port uniqueness, affine charge, and D=3 examples. Reviewed portions of U2184/U2260 and the operative PIAC model; did not independently certify their complete originals or retrieve the entire PIAC Library manuscript in this run. This is the first reset, not a direction chosen by peer consensus.

Moore and Robson, Hard tiling problems with simple tiles, Discrete Comput Geom 26 (2001), arXiv:math/0003039, section 3.2, establish NP-completeness of cubic planar monotone one-in-three SAT. Their variable/clause incidence is planar and each variable has three occurrences. Our graph is the simple cubic bipartite incidence graph, distinct variables per clause; the paper's construction uses this ordinary native form. https://arxiv.org/pdf/math/0003039 (visually reviewed sections 3.1–3.2). All results below concern that native graph, not a generic signed residual or multigraph.

Work backward from an exact cover; the earlier fixed-port/rectangular flow terminal still branched on exceptional owners and orphan identities. Rather than attempt to compress the proof of UNSAT under collapse, look for an unconditional elimination of these choices using degree, topology and conservation. Directed disjoint paths with general switching would not preserve nonrectangular transitions; the native uniqueness property below avoids that issue. Polya-style simpler problem: fix only selected rainbow variables; try to solve all remaining choices exactly. Result: both old extra enumeration factors can be removed.

## 2. Native missing-port uniqueness (unconditional)

Let G=(X,C,E) be finite simple planar cubic bipartite, n=|X|=|C|. Each x represents its three adjacent clauses. Let P be any packing of disjoint triples, H uncovered clauses and D=|H|. Let R be the variables outside P that overlap no P triple in two clauses (rainbows). A variable overlapping a P triple in two clauses is an owned replacement; its third clause is external to its owner.

Lemma: two vertices in either side of G cannot share all three neighbors. If clauses c1,c2 share x1,x2,x3, delete these five vertices. Each x_i has one remaining edge to the remainder. For each connected remainder component K receiving t of those edges, degree counting gives 3(|K∩C|-|K∩X|)=t. Therefore t is a positive multiple of three and all three edges reach the same component. Contract that connected component: K_{3,3} is a minor, impossible in a planar graph. Swap sides for variable twins. This uses simplicity, cubicity and planarity together.

No variable outside P duplicates a P triple. An owned replacement has exactly one owner because its triple has size three and P triples are disjoint. For a specified owner p and missing port c in its triple there is at most one replacement a_{p,c}: if two existed, the other two clauses would have the same three neighbors (p and the two replacements), just excluded. Thus each possible missing-port delivery determines the replacement without guessing its external destination. This is false on general cubic bipartite graphs (K_{3,3}).

A packing owner omitted without a selected owned replacement is called orphan. If p has two or more owned candidates, their two covered pairs intersect. The common clause has precisely p and these two candidates as neighbors, so an orphan there is impossible. Write U for eligible owners with zero or one owned candidate. Every genuine orphan belongs to U.

## 3. Orphan peeling from a fixed rainbow selection (unconditional)

Fix only Z subset R, proposed exact rainbow selection, reject overlap. Put s_c=number of Z variables incident to c. Form a graph on clauses: each owned replacement a_{p,c} gives a directed edge c -> e(a), where e is its external clause. Outdegree <=1; holes have outdegree zero. Every weak component has a unique sink or a unique directed cycle: endpoints of any edge have the same eventual terminal sink/cycle.

Use binary a_c indicating selected owned replacement with missing port c (zero if absent), x_p indicating retained p, o_p indicating orphan. In an exact cover, 1=x_p+sum_{c in C(p)} a_c+o_p. At an owner port c the coverage equation becomes
  s_c + sum_{d: F(d)=c} a_d = a_c + o_p .
At a hole c the left side is 1. Sum over each weak component K; internal edges cancel:
  sum_{p in U} |C(p) intersect K| o_p = sum_{c in K} s_c - |H intersect K|.        (1)
This is necessary, not asserted sufficient.

Each p in U has >=2 dead ports (no outgoing edge), each in its own distinct sink component. These designated components are distinct across ALL eligible owners. Every p in U has <=1 live port contributing to any other row. For any nonempty remaining set S of columns, at least 2|S| distinct rows contain designated dead ports; at most |S| of those rows receive any live-port contribution from S. Some designated row therefore contains exactly one remaining variable with coefficient 1. Peel it. Update its at most three row occurrences; continue until all variables fixed; reject nonbinary value or nonzero residual row. This proves full column rank over any field, and unique integer orphan vector if (1) has a binary solution. Sparse queue implementation O(n) word operations and O(n) words; a fixed peeling order can be precomputed independently of Z. No orphan enumeration. This is an exact necessity filter even on hostile inputs Z.

Intermediate attempted alternative: follow each of the 3|Z| source tokens along its deterministic clause path to its sink or cycle, ignoring stopping at orphans. Every genuine orphan must have >=2 distinct dead ports reachable as endpoints of these source paths. In a genuine cover the activated-owner chains all originate at Z or are cycles; a path reaching an orphan dead port has no earlier orphan. Hence at most floor(3|Z|/2) eligible owners enter this endpoint pool. This would permit an FPT-sized orphan enumeration, but (1) removes it completely.

## 4. Exact fixed-Z algorithm and costs (unconditional)

Once (1) fixes O, initialize deliveries at the clauses covered by Z. Process each delivery at c:
* Reject duplicate delivery to c.
* If c is a hole or belongs to O, consume it.
* Otherwise its owner p must be replaced by the unique a_{p,c}. Reject if missing or if p was already activated. Select that replacement, enqueue its external clause.
At exhaustion retain all nonactivated p not in O; omit O. Check exact original coverage of the selected Z, replacements and retained owners, including every original clause. Reject if any fails.

Soundness is immediate from final source verification. Completeness: assume exact cover Q with rainbow selection Z. Necessity of (1) and unique peeling imply the genuine O is recovered. Every delivery generated by the algorithm is present in Q: incoming external coverage forces the unique owned replacement at a nonorphan owner. Induction therefore precludes duplicate delivery and inconsistent activation. In Q, activated nonorphan owners have exactly one incoming delivery (from Z or another activated owner) and one outgoing external delivery. Any activated owner not reached by the algorithm has an incoming predecessor among unreached activated owners. By counting their one outgoing edge each, all such edges are internal, hence form disjoint cycles. Replace each such cycle's selected owned replacements by its original P owners: all clause coverage is preserved and Z,O unchanged. The algorithm produces this cycle-erased exact cover. This argument also proves no hidden dependence on processing order.

Classify P and candidates from degree-three adjacency, build port graph and weak components, and precompute sparse peeling order in O(n) logarithmic-word operations and O(n) words. Each Z uses O(n) word operations for RHS, peeling, at most O(n) deliveries, and verification/reconstruction. In physical bit accounting on an indexed logarithmic-word RAM this is soft-O(N) per branch for N original encoded length; on ordinary tape machines a conservative O(N^2 polylog N) bound per branch suffices by scanning explicit storage. No free addresses or queries, no enumeration hidden in an oracle. Greedy maximal P acquisition is linear-word. If promise validity must be checked, use ordinary polynomial planarity and incidence checks. All invalid branches and output charged.

Therefore an exact solver for the original NP-complete class runs in
  O(2^r poly(N)), r=|R|,
with no enumeration of orphan identities or exceptional ports. Earlier U1371–U1374 manuscript upper bound contained 4^e sum_q binom(r,q) binom(|P|,q-D/3). Fixed q cap Q on genuine YES coverage gives poly(N) sum_{q=D/3}^Q binom(r,q), using balance q-|O|=D/3. This is exact only if the promised YES coverage actually holds, or when enumerating all Z. For r=O(log N) this is a polynomial algorithm on that subclass.

Further exact projection: use (1) over GF(2) with the r rainbow selection bits as variables. Symbolically peel O, leave residual linear equations on Z. If inconsistent reject; otherwise enumerate the projected affine solution set of dimension nu and run the full integer + physical terminal for each. Polynomial explicit elimination, including dense intermediate storage and coefficient bits, yields O(2^nu poly(N)). This is an upper bound, not a lower bound; parity projection alone is not exact feasibility.

## 5. Adversarial tests (unconditional counterexamples)

D=3 does not ensure one rainbow suffices even with greedy-size maximal packing. Connected simple planar cubic bipartite instance on 18 variables and 18 clauses, zero-based variable triples:
[[1,2,12],[0,1,3],[0,3,5],[1,2,3],[4,5,6],[4,5,7],[4,6,7],[2,6,7],[8,9,13],[9,10,14],[10,11,15],[0,11,16],[8,12,17],[8,13,17],[9,13,14],[10,14,15],[11,15,16],[12,16,17]].
P={1,4,8,10,17}, holes={2,7,14}, R={0,7,9,11}. Exact enumeration of all six-element variable subsets gives unique cover Q={0,2,6,9,13,16}, Z={0,9}, O={17}. Maximality and planarity checked. Reproduce by checking all binom(18,6) subsets and networkx.check_planarity; the graph is 3-regular. This refutes q<=D/3, not any constant bound at D=3.

Raw r cannot be universally logarithmic even on connected, divisibility-passing native UNSAT instances. Refine every triangular face of the octahedron into t^2 triangular-grid faces, gluing along old edges. The primal triangulation is Eulerian (six old vertices degree four, other vertices degree six). Its simple cubic dual L_t is bipartite, planar, has 8t^2 vertices and 4t^2 on each side. All but O(t) dual vertices have local neighborhoods interior to old faces, where the honeycomb has girth six. Thus O(t) variable vertices lie on 4-cycles. For t>=2, 3 not dividing t, take two independent copies of L_t and a central cube with even-parity vertices variable side. Delete central edges ((0,0,0),(0,0,1)) and ((1,1,0),(1,1,1)); for each, delete one edge (a,e) in one leaf (a variable,e clause), cross-connect central variable b to e and a to central clause d. Standard planar 2-edge sum preserves simplicity, cubicity, bipartition, connectivity (no single-edge bridge in a cubic bipartite graph by degree counting). Both central variables share the intact clause (1,0,0). The total n=4+8t^2 is divisible by three.

For a supposed exact cover, counting covered clauses in each leaf gives 3|Q∩X_L|-a_selected+b_selected=4t^2 ≡1 mod3. Necessarily b=1,a=0. Both central variables are therefore selected, covering the common intact clause twice, impossible. Edits create at most O(1) additional 4-cycle vertices because degree is bounded. Every double-overlap candidate lies on a 4-cycle; duplicates excluded in section 2. For EVERY packing P, r>=n-|P|-O(t)>=2n/3-O(sqrt(n)). This is not a runtime lower bound and does not exclude polynomial processing of 2-edge cuts (indeed the displayed conservation test rejects the example directly). It refutes only a universal raw-r cap. No lower bound for projected nu is asserted.

## 6. Executed finite audits

Python, exact cover reference enumeration and networkx planarity checking. Prism controls k=4,6,8,10,12: 65 maximal packings, 426 fixed-(Z,O) comparisons, 90 accepted. Random planar cubic bipartite 2-edge sums of prisms (seed 445; prism-length multisets (4,4,4),(6,6),(4,4,4,6),(4,4,10),(6,6,6)): 120 graphs, 6,233 D=3 maximal packings, 85,907 fixed-(Z,O) comparisons, 15,461 accepted. Separate endpoint-pool audit: 16,129 genuine orphan inclusion checks, 143,002 pool cap/fixed-Z decisions, 10,621 accepted. Final peeling experiment: 120 joined graphs, 6,490 D=3 maximal packings, 12,805 reference unique-orphan checks, 164,360 fixed-Z decisions, 17,602 accepted, 145,924 linear/overlap rejections, 834 passed preliminary equations but failed exact terminal. Zero assertion failures. Reference enumeration and trial branch choices vary by script. These are finite tests, not a runtime benchmark or proof of universal coverage; proof is analytical.

Connected UNSAT family t=2,4,5,7,8,10,13 tested for planarity, cubicity, bipartition, connectivity, divisibility. Tuples (n, variable vertices on 4-cycles, greedy |P|, r) respectively (36,24,10,19), (132,24,35,89), (204,24,51,145), (396,24,99,289), (516,24,131,377), (804,24,203,593), (1356,24,339,1009). UNSAT follows analytically, not from large-instance exhaustive search. The finite audit scripts were executed locally, not committed in this report.

## 7. Proof DAG and competing spines

Proved: native NP-completeness (Moore–Robson) -> native twin exclusion -> unique port selection + eligible-orphan restriction -> functional components -> singleton orphan elimination -> exact fixed-Z terminal -> all-Z exact exponential algorithm. Open edge: uniform polynomial acquisition of a genuine Z or certified infeasibility on ALL native instances, e.g. a proved polynomially bounded projected/decomposed search preserving all actual clauses. If proved, the endpoint is ordinary P=NP, no collapse premise. No such acquisition proved. D small and raw r small do not follow automatically.

Repository snapshot near 16:39 UTC: located all fourteen other agents and self, read original substantive proof excerpts and conclusions, not full independent audits of every report. Commit times UTC:
A1 U2563 16:05:27, two-sign separator receipt: actual compact boundary missing.
A2 U2564 16:06:36, exact residual-rank discovery: actual small-rank source missing; equality-cut counterexample.
A3 U2566 16:12:36, repair union: hazard coverage missing.
A4 U2565 16:11:30, parity-SAT encoded in fixed CNOT bank MLE: no generic compact exact policy acquisition.
A5 U2567 16:19:34, unambiguous receipts; generic partial-sum cap under collapse is equivalent to FP=#P.
B1 U2568 16:20:37, rank-gap spectral compiler: actual canonical low rank missing.
B2 U2569 16:23:00, KL envelope: source coverage missing, exponential KL floor.
B3 U2570 16:38:52, NO-only counterstrategy: actual compact adversary missing; a^2 b<k sufficient.
B4 U2571 16:39:08, one-sided Bellman envelopes: actual source and envelope cap missing.
C1 U2558 15:41:46, kernel tangent: actual low-variance representation missing.
C2 U2559 15:44:48, parity tree: exact offset acquisition entails counting in generic form.
C3 U2560 15:52:58, factored sum-check charts: actual source width missing.
C4 U2561 15:55:24, bundled Horn: actual structure missing.
C5 U2562 16:05:04, chart energy: actual low-energy source missing.
Self U2557 15:40:36: semantic patch barrier and paid overwrite; no structural acquisition. All report commit IDs in registry. By publication earliest reports may exceed 60 minutes; this is the intake snapshot. No scheduled-task results fetched. First reset did not require full rolling consensus; read actual sections for the independent comparison.

CAS remains conditional on both source-specific high and exact same-H low acquisition, not transferred here. PIAC requires the actual canonical source protocol and strict aE(k)<k, not merely fixed PH membership; U2567 shows a strong generic exact aggregation premise would entail FP=#P. Murray–Williams easy-witness theorem (https://eccc.weizmann.ac.il/report/2017/188/) has a common fixed exponent assumption not implied by qualitative P=NP. Neither competing route has a closed missing edge. Chose native constructive route this run because an actual exact terminal was derivable on every native source with a fixed Z, not a conjectural structural compiler. This is not proof that it will be easier to close overall.

## 8. Relativization and algebrization, exact scope

Baker–Gill–Solovay (1975), DOI 10.1137/0204037, construct oracles with opposite P vs NP outcomes. Aaronson–Wigderson, Algebrization: A New Barrier in Complexity Theory, https://www.scottaaronson.com/papers/alg.pdf, Def 2.3 and Theorems 5.1/5.3: equality inclusion NP subset P algebrizes only if NP^A subset P^{A~} for every oracle and extension; separation has the reversed extension placement (NP^{A~} not subset P^A). Their countermodels exclude a general algebrizing resolution. Reviewed definition and theorem pages visually. Our exact-cover terminal relies on ordinary explicit constant-arity incidence, not arbitrary oracle gates. The local structural proof still holds for explicit graphs in oracle worlds. It is not by itself an oracle separation.

Precise gate-local limit: for a t-bit oracle predicate, there are 2^(2^t) Boolean functions. Ordinary bounded-arity finite Boolean gadget encodings with t labeled external ports and S constraints/vertices, existential internal bits and fixed finite types number at most 2^{O((S+t)log(S+t))} (renumber variables, discard unused). Each defines at most one predicate, so some oracle tables require Omega(2^t/t) such constraints even nonuniformly. This applies to Boolean restrictions of multilinear extensions over any field, since every Boolean table has one. Thus a black-box gate-local conversion of unrestricted oracle gates, including the Boolean restriction of low-degree extensions, to cheap explicit native incidence is not justified. This does NOT exclude every nonlocal reduction with actual oracle access. It does not certify the missing universal rainbow algorithm as nonrelativizing or nonalgebrizing. Need rigorous end-to-end analysis if actual polynomial solver found. No natural-proofs lower-bound property is invoked; constructive route uses no hardness assumption. No Williams/FLMV crossing claimed.

## 9. Next action

Derive a paid polynomial decomposition or subcritical residual rainbow search using the actual functional-component projection and planar cuts, especially automatic conservation processing of small edge cuts. Test whether projected affine dimension nu or number of exact residual branch components can be bounded after safe cut absorption; construct native counterexamples if false. Need actual all-input termination and polynomial reconstruction, not only YES witness conditioned flow or finite tests. Preserve CAS/PIAC alternatives if a genuinely new acquisition theorem appears. P versus NP OPEN.
