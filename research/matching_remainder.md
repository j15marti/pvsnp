# Half-clique after matching preprocessing

Unconditional. No separation. Extends [U3744](visible_squares.md#u3744-defeat-bounded-common-neighborhood-tests). Unlike [U3746](affine_padding.md) the objective is the structure remaining after preprocessing. Work in the complement H, so the target is an independent set of at least half the vertices. N(S) is the open neighborhood union, possibly meeting S.

## The algorithmic split

Use the standard double-cover version of vertex-cover preprocessing (background: [crown reductions](https://web.cs.dal.ca/~nzeh/Teaching/4113/book/kernelization/crown_reduction/intro.html), [Nemhauser-Trotter refinements](https://pure.port.ac.uk/ws/portalfiles/portal/15622011/Nemhauser_Trotter_Theorem_post_print.pdf)). Put

    d = max_S (|S|-|N(S)|).

In the bipartite double cover this is the number of unmatched left vertices of a maximum matching. Indeed each set has deficiency at most that number, and alternating reachability from unmatched left vertices attains equality because every reached right vertex is matched to a reached left vertex and all neighbors of reached left vertices are reached.

If d=0 a perfect matching gives a permutation of the vertices along edges. Any independent set of half size must select exactly one endpoint of every directed permutation edge by summing the inequalities. Impose these XOR conditions plus the usual pairwise exclusions for every edge. This is 2-SAT and every solution has half size.

If d>0 take a maximizing set S. The independent set I=S minus N(S) still maximizes deficiency since N(I) is contained in N(S) minus S. Write B=N(I). There is a matching saturating B into I. Otherwise some X in B has fewer neighbors in I than its size, and deleting those neighbors from I would increase deficiency. Hence any independent set uses at most |I| vertices of I union B. Taking all I extends every independent set of the remainder. Removing I union B therefore leaves the exact target

    (remaining order - d)/2.

This familiar split explains why excluding every independent set with positive deficiency at the original half threshold leaves a polynomial problem.

## A prime lift with a prescribed remainder

Start with ANY graph on 2k vertices, k>=4. Take its complement F. Set b=2k. Build a core C by joining F to a clique of size b+1, with every cross edge present. Then alpha(C)=max(alpha(F),1). Every nonempty subset U of C satisfies |N_C(U)|>|U| except that the full set has equality: subsets confined to F see the entire added clique, a singleton clique vertex sees all others, and any larger set meeting the clique sees all vertices.

Add b vertices B indexed modulo b and an independent set A of 2b+1 vertices. B is independent. Inside this bipartite guard the A neighborhoods are each singleton, each consecutive cyclic pair, and one extra pair {0,2}. No A vertex sees C. Give the b original vertices distinct singleton neighborhoods in B, the b clique vertices numbered 0 through b-1 the consecutive pairs, and the last clique vertex the triple {0,1,2}. These are all the edges of H. Return its complement. Only the original graph bits vary.

The new order is 5b+2 and the half target is |A|+k. Matching B to the singleton leaves shows every qualifying independent set uses at least k core vertices. Such vertices must all belong to F. Conversely any k independent vertices of F extend by A. Thus projection and extension preserve search, and any implementation restricts to an original solver at no additional AND cost.

**Unique maximum among independent sets.** For X contained in A, its deficiency within the guard is at most |A|-b, strictly less for proper X. Missing h>0 neighbors in B requires omitting their h leaves and at least one incident pair vertex. If h=0 strictness for proper X is immediate. For nonempty Z contained in B the guard neighborhood is strictly larger than Z by the same leaves and pairs. For an independent subset of C its internal deficiency is strictly negative unless empty. These three neighborhood contributions lie in disjoint sets B,A,C respectively. Adding cross edges can only enlarge their union. Thus A alone attains maximum independent deficiency b+1, also the global maximum by the conversion above. The algorithmic split recovers precisely C with target k. There is no further nonempty independent set of even zero deficiency in C. This statement concerns the specified matching rule. C itself has an obvious join decomposition.

**No modular decomposition at the top.** A module is a set seen uniformly by each outside vertex. The guard is connected bipartite and has distinct neighborhoods within each side, so it has no nontrivial proper module. A module meeting both sides would have no outside neighbors, and one confined to one side would require twins. Intersect a module of H with the guard. If the intersection is the whole guard, every core vertex sees some but not all of it, forcing the whole graph. If empty, distinct B codes separate core vertices. For a singleton guard intersection mixed with core vertices, a B vertex is distinguished from the core by its leaf. An A vertex has no core neighbor, forcing the core part to be all of connected C, impossible since a B vertex distinguishes core vertices. Complementation preserves modules. Thus both graphs are prime in the modular-decomposition sense.

**Neighborhood tests.** In the returned graph, intersecting the closed neighborhoods of fewer than b/3 vertices cannot yield a clique. Each center deletes its open H-neighbors, touching at most three of the b disjoint leaf-matching pairs. An untouched pair survives and is nonadjacent in the returned graph.

**Limit.** This blocks component, twin, module and short direct intersection tests simultaneously. Matching preprocessing still recovers the core uniformly without labels. In particular, the construction gives no positive charge for repeating such lifts. The core preserves the full original task at a target strictly below half and illustrates why a lower bound must survive preprocessing.
