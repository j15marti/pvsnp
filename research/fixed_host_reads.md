# A fixed graph before the updates: one read versus two

**Scope.** An unconditional restricted-model synthesis, continuing [one edge](one_edge_switch.md) and [attainable vectors](attainable_vector_overlap.md). The exponential graph-CNF bound is due to Bova, Capelli, Mengel and Slivovsky (BCMS), [arXiv:1411.1995](https://arxiv.org/abs/1411.1995). No priority claim or unrestricted separation.

## A uniform host and its update language

Let H be a simple cubic expander on m = 8n² vertices as specified below. The mask consists of a length-m vector x, two flags p,q, and the upper triangle z of a graph on n vertices. Its length M is Θ(m). Write I for “selected vertices are independent” and V for “selected vertices cover every edge” in H. Define

$$
A(x,p,q,z)=\mathrm{3Col}(z)\land(\neg p\lor I(x))\land(\neg q\lor\neg V(x)).
$$

Every bit is antimonotone in feasibility. The problem is NP-complete by fixing p=q=0 and x=0. The two additional conditions are controls, not claimed sources of NP-hardness.

There is one polynomial-time constructible host per n, independent of the mask, with Θ(M) vertices, maximum degree four even after updates, a common supplied proper 3-coloring and a matching of optional edges including one final trigger. Inserting any subset of data edges in any order preserves that same coloring. Inserting the trigger last gives a colorable graph exactly for A=1.

**Construction.** Use guessed Boolean variables b for the entire data mask. Each present input bit inserts an edge from its b variable to palette F, forcing it true. Absent edges impose nothing. Make a linear-size Boolean verifier on b and a guessed z-graph coloring: check legal colors, all conditional edge inequalities, and the two flags by fan-in-two gates. Tseitin encode with the output asserted and repeat literals on short clauses. Apply the gated NAE construction of the linked one-edge proof without distance padding. Before activation choose all b true and other Boolean inputs and gate variables arbitrarily, completing the disabled gadgets locally. After activation the graph expresses existence of b ≥ mask with A(b)=1, equivalent to A(mask)=1 by antimonotonicity. Equality trees supply distinct leaves for every occurrence including each endpoint of every possible insertion and trigger. Use at least two leaves per tree, leaving unused copies if necessary. Each leaf has two internal edges and at most one external edge. All optional edges thus form a matching. The size counts vertices and edges, not binary list bits. The mask is the input after host preprocessing. Explicit indexed lists cost O(M log M) bits.

For an explicit H use the eight directed ports of the [Margulis–Gabber–Galil graph](https://cseweb.ucsd.edu/classes/sp21/cse291-g/CSE_291_Expanders_and_HDX_Course_Notes.pdf), §5.1, on the n by n torus. Replace each vertex by an 8-cycle, labeling ports 0 through 3 by the four forward maps and 4 through 7 by their respective inverses. Match each forward port to its inverse port at its image. This is simple even for fixed points because paired ports in one cycle are opposite. To check expansion let a cut of size s ≤ m/2 contain f full clouds and touch t partial clouds. At least 2t cycle edges cross. The base edge expansion h>0 gives at least hf−8t matching edges across since f≤n²/2. If B edges cross, t≤B/2 and f≤5B/h. Hence s≤8(f+t)=O(B), also giving vertex expansion by cubic degree.

## Fixed controls and adaptive reads

Fix z empty. For (p,q)=(1,0) feasibility is I, the BCMS vertex-cover CNF with each input complemented. For (0,1) infeasibility is V. Thus both full decision polarities require DNNFs of size exp(Ω(M)) by restriction and literal substitution. The restrictions differ. By the same argument adaptive deterministic read-once branching programs require exponential size: prune unreachable nodes, then a query becomes a disjunction of two literal-guarded children whose subgraphs cannot query that variable. This gives a linear DNNF translation. Complementing the terminal labels is free of asymptotic cost. Precomputed host-dependent diagrams are included. The bound is on program size, not execution time or working bits.

**Two reads suffice on each control.** Adjoin a dummy vertex adjacent to every original vertex, making all degrees even. Follow an Euler tour starting at the dummy. Read a variable upon each visit to its vertex, remembering the previous bit and whether an edge test failed. Reset the previous bit at the dummy and ignore its edges. Each original vertex is visited twice because its augmented degree is four. Test forbidden 11 pairs for I or 00 pairs for V. This fixed schedule gives constant width, O(m) nodes and two reads per bit. A fan-in-two Boolean circuit also uses O(m) gates. With a stored mask, a dynamic solver maintains a count of violating edges, inspecting only three neighbors on a bit change. Charge O(m) initialization and storage, O(1) word operations with logarithmic words, and O(log m) bit arithmetic. None of these solvers decides arbitrary z.

## A circuit tradeoff that allows semantic merging

Consider any fan-in-two NNF circuit for either full polarity. Analyze its indicated hard restriction. General Boolean circuits can first carry both polarities with constant-factor overhead over a fixed AND/OR/NOT basis. At a gate g reached under a partial assignment, record the **residual Boolean function** on the original named variables. Merge equal residuals at the same gate, retaining any one realizing restriction. Let R be the number of reachable gate/function pairs in the following compilation.

At each pair pin every inessential free variable to zero. This preserves the output and limits both children's essential supports to the parent's. Stop at constants or literals. At OR recurse on both children. At AND let X be the intersection of the two current essential supports. Branch on all assignments to X and disjoin the conjunctions of the corresponding cube with the two child residuals. Recurse using the extended restrictions. The child supports are now disjoint and avoid X. Induction in circuit order produces a DNNF using only essential variables of each pair, so arbitrary representative choices and reuse are sound. Semantic equality and support tests are granted for free in this size argument. No efficient compiler is assumed.

If w is the maximum |X| encountered, the emitted size is O(R(w+1)2^w). Therefore

$$
\log_2 R+w+\log_2(w+1)\ge \Omega(M).
$$

In particular if S is circuit size and each gate sees at most K distinct residual functions then log₂ S + log₂ K + w + log₂(w+1) ≥ Ω(M). This charges distinct functions after merging rather than raw traversal paths. The bound concerns this decomposition process only. The two-read algorithm proves why it cannot imply a general time lower bound. In fact translate the two-read program on either control to literal-guarded ANDs and ORs. Every AND has w ≤ 1 even after restriction. With S = O(m), some single gate must therefore incur K = exp(Ω(m)) pairwise distinct residual functions in the compilation, for every allowed choice of representatives. The program itself still runs in linear time.

## Backward test

An M^100 cap on S contributes only 100 log₂ M. Small semantic overlap would then force exponentially many residuals under this compiler, not actual execution. A size-polynomial branching program may reread inputs and avoid that compilation. A uniform polynomial bound on preprocessing plus all insertions and the final answer would put 3-colorability in P. With free preprocessing there is no such conclusion. Neither an oracle barrier nor the algebraic-oracle barrier is crossed.

[Executable controls](fixed_host_reads_check.py) check the expander port construction, Euler visits, edge tests, and small-mask antimonotonicity. The checks do not enumerate host colorings or prove asymptotic lower bounds.
