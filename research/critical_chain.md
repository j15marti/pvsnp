# One deletion from a critical graph, followed by edge insertions

**Unconditional scope.** We quantify a limitation of storing complete witnesses and exhibit a small generator on the forcing inputs. We do not separate P from NP. This is a construction using classical critical graphs and unique colorings. No historical priority claim is intended.

## Fixed base, variable edges

Choose fixed q ≥ 4, put r = q−1, and take n ≥ r. Make terminals t0 through tn. For each i from 1 through n add a private r-clique joined to both consecutive terminals t(i−1), ti. Designate one private vertex pi in each clique. Add the closing edge t0 tn. This chain of complete graphs minus one edge is related to the [Hajós construction](https://kostochk.web.illinois.edu/math581/581Lec22-F23.pdf). It has qn+1 vertices and n times (binom(q+1,2)−1) plus one edges.

**Criticality.** Each intact block forces equal terminal colors, contradicting the closing edge. Removing the closing edge allows all terminals equal. Removing any other edge permits different terminal colors across its block: assign distinct colors to the two sides of the break, and in the broken block identify the endpoints of the removed edge and assign distinct colors to the resulting q classes. Match the terminal colors by a permutation. All other blocks extend independently. Thus every edge is indispensable.

Now always delete the closing edge. Allow arbitrary new edges solely among the n designated vertices, described by the upper triangular adjacency bits of G in lexicographic order. No extra vertices can be added.

**Exact projection.** The resulting graph is q-colorable iff G is r-colorable. All terminals use one common color, leaving r colors for G. Conversely extend any r-coloring by giving the terminals color q and filling each private clique with the remaining colors in increasing order. The transformations of witnesses in both directions use O(n) gates at fixed q, including relabeling according to the terminal color. Decision on the adjacency mask is literally the r-colorability function. For q=4 this is [3-colorability](https://www.cs.cmu.edu/~ckingsf/class/02-713-s14/lectures/lec28-morenphard.pdf). Larger r follow by adjoining a universal clique of size r−3. Hence the problem is NP-complete. On a full adjacency encoding the map to the chain uses only input wires and constants. In the [guarded construction](guarded_coloring_deletions.md) replicate the resulting graph in every selector slice for each desired width. The single deletion is at graph level before replication.

## Exact number of precomputed repairs

A menu is a fixed list of complete base-minus-closing-edge colorings. On an input the solver may choose any listed coloring but may not edit it. Require coverage of every colorable extension. The exact minimum is the Stirling number S(n,r) of partitions into r nonempty unlabeled blocks, even restricting to at most

$$
m_*=(r-1)n-\binom r2
$$

insertions.

**Upper bound.** Refine a proper coloring's independent classes by splitting them until exactly r are nonempty. One canonical extension per partition suffices.

**Lower bound.** For each partition P choose the least numbered representative of every class. Make these representatives a clique. Join each nonrepresentative to every representative outside its class. There are exactly m* edges. The representatives take all r colors and every remaining vertex has exactly one possible class. A menu entry induces just one partition, hence covers at most one such challenge. This proves equality. The adversary can insert those edges one at a time with every prefix still colorable. The lower bound counts distinct complete entries, not storage bits for compressed generators.

**Sharp edge count for forcing such a partition.** In a uniquely r-colorable graph using all r colors, each pair of classes induces a connected graph. Otherwise swap the two colors in one component to get a different coloring up to permutation (possibly using fewer colors, also excluded). Summing the pairwise tree bounds gives m*. This does not assert a minimum insertion count for NP-hardness.

## Backward budget and a circuit that evades it

For fixed r, counting surjections gives

$$
(r^n-r(r-1)^n)/r!\ \le S(n,r)\le r^n/r!.
$$

For N = binom(n,2) mask bits this exceeds N^100 eventually. Yet all forcing inputs above admit a uniform O(n²) gate witness generator even when representatives are not supplied. Scan vertices in order, retaining the first representative for each class discovered. A new vertex is adjacent to all earlier representatives exactly when its class is new. Otherwise assign the class of its unique nonneighbor among earlier representatives. This follows because the first vertex in every class was used as its representative. At step i store r one-hot representative indicators over earlier positions and compute adjacency to each by masked ORs at cost O(ri). Updating all indicators also costs O(ri). Sum over i and apply the linear extension. A failed check on an arbitrary mask means unknown. The generator is guaranteed only on the forcing family. All forcing examples are YES, so their promised decision function is constant.

For a dynamic control, insert the representative clique first, then edges for the remaining vertices in vertex order. Once representatives are known, maintain a color outside the currently forbidden set for each other vertex. Only that vertex and its private clique need updating on a new incident edge in this phase. Charge storing the representative identities, forbidden sets and assignment. This stream promise does not hold for arbitrary masks.

Thus even the exact exponential menu bound gives no unrestricted size bound. A stronger claim must confront adaptive computation on general masks. The construction transfers all of ordinary r-coloring and supplies no independent nonrelativizing or nonalgebrizing step.

## Finite controls

Run [the Python check](critical_chain_check.py) with Python 3 and assertions enabled. The script independently checks base criticality, compares full graph coloring by frontier search with partition coverage for every mask, and checks the forcing edge counts. At n=5, the rows (q, n, base edges, masks, minimum menu entries) are (4,5,46,1024,25), (5,5,71,1024,10), (6,5,101,1024,1). The n=5,r=5 mask decision is trivial. The asymptotic theorem uses growing n.
