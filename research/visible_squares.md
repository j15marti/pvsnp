# GCR-7 | Silent and visible discrepancies on every planted residual

Extends [U3741](residual_squares.md) in the same arbitrary-sharing XOR-AND YES model. Compare [U3731](rank_budget.md) for fixed-slot SAT. This is an unconditional local theorem and an obstruction, not a separation.

Let n=2k, k>=4, 2<=t<=k-2. Fix ANY t-set T and require its edges present. On the YES domain Y_T a solver may return the membership vector W of any clique of size at least k. Write G for its AND vector, so W is affine in inputs plus M G over F2 for one fixed matrix M. Use unit-square rows as in U3741. Set

    D = binom(k,2) - binom(ceil(t/2),2).

Then some single unique answer supports at least D-2 independent internal square rows with zero output discrepancy. In addition the image of the square space under M contains the entire even-weight space of dimension n-1. Thus even on the test family below the joint internal square rank is at least D+n-3. For every nonconstant coefficient vector (neither all zero nor all one), the corresponding parity of W has degree at least D on some full cube in the family.

## Build the tests

Take any unordered pair with at least one endpoint outside T. Name an outside endpoint i and the other j. Partition the other n-2 vertices into two groups of size k-1, splitting the remaining members of T as evenly as possible. Add i to both groups to get A and B. Leave j out of both. Put in exactly the edges of the three cliques A, B, T.

Only A and B qualify. A clique using j lies inside T if it has size at least two. A clique meeting both exclusive parts can use only T vertices there, plus possibly i, hence has size at most t+1. Every other qualifying clique equals A or B.

Allow either side X to lose arbitrary edges outside the protected T edges, one side at a time. Each side has at least D such edges because i is outside T. On the intact graph observe which side the solver chooses. Vary that side. Every nonempty deletion leaves the opposite side as unique witness. Thus W on this cube is a constant vector plus the indicator of no deletions times

    v_ij = 1 + e_i + e_j

where 1 denotes the all-ones vector. The cube uses original adjacency coordinates.

## Charge the rows once

The indicator has degree equal to the number of deletable edges. By the degree and rank-pruning argument of U3741 the internal square rank on this cube is at least D-1. Removing the intact graph costs at most one rank and leaves a downset in present free edges. Thus D-2 independent actual squares with a single common unique answer lie in ker M.

A square at the intact corner maps to v_ij. The sum of three such vectors on a triangle outside T equals 1. Hence the image contains e_i+e_j on every allowed pair. These pairs form a connected graph, so their span contains every even vector. All v_ij are even. Rank-nullity now adds n-1 visible dimensions to the silent bound without counting any direction twice. Every parity mask other than a constant vector detects some v_ij, giving the degree assertion. The kernel bound only uses one cube. No addition across silent cubes is assumed.

## A single uniform solver passes the entire family

For every vertex form its closed neighborhood, check size k and verify every pair inside is adjacent. Return the first passing set. At least one side is intact, and it has a vertex outside T and distinct from i. Its closed neighborhood equals that side even after arbitrary allowed deletions on the other side. This works simultaneously for all choices of T, partitions and deletions with no labels supplied. Boolean pair checks, binary counting and first-success selection give polynomial time and O(n^3) fan-in-two gates. Unrolling gives one circuit satisfying every gate equation on all tests. This applies to the constructed family only.

A stronger limitation holds. Given ANY correct general solver, run this neighborhood procedure first and use the general solver only if it fails. This preserves correctness and costs polynomial overhead. Even the fallback circuit can receive a fixed graph on success by multiplexing its inputs. Hence its internal gates can have zero discrepancy throughout all tests. Hardness must involve graphs beyond this family or a cost argument exploiting how the algorithm handles those graphs. The local lower bound is linear in adjacency length and does not improve the global anchored-spokes size bound.

## U3744. Defeat bounded common-neighborhood tests

For any r>=1, add r nonadjacent pairs, joining all vertices of different pairs and joining each new vertex to every old vertex. The graph now has 2(k+r) vertices. The maximum clique size rises by exactly r since a clique uses at most one from each pair and any old clique extends by one from each. Restriction to old vertices therefore recovers a valid witness from every valid answer. The added adjacency bits are constants. Projecting a circuit back to old outputs and fixing these pins costs no ANDs.

Every intersection of fewer than r closed neighborhoods contains both endpoints of an untouched pair, so cannot be a clique. With r=2 this defeats every single closed-neighborhood candidate. With r=k even intersections of fewer than half the new target size fail. The argument concerns using the intersection itself as the candidate, not further processing it.

The same silent and visible bounds hold for the projected old output on lifted U3743 tests because substitution gives an ordinary old solver. New output bits may vary, so silence here is only after projection. These bounds still admit a cheap joint implementation. On labeled lifted tests strip the known pairs, run the old neighborhood solver and extend the answer. Even without labels one can remove r disjoint isolated edges of the complement. If the old graph also contains such components they are interchangeable with the added pairs by a graph isomorphism. The residual graph is isomorphic to the old graph and the neighborhood test is invariant in success under relabeling. Thus the full problem survives the exclusion but so does a polynomial shortcut on the lifted test family.
