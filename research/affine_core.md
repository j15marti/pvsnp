# GCR-7: a sharp affine threshold and a common surviving clique problem

24 December 2026. Scoped unconditional results. No separation or priority claim.

Use the [three-quarter-active template](reversible_guard.md) with l at least two, 3l active vertices, target k=2l and N=binom(3l,2) free adjacency bits. The inactive vertices are ignored. Set m=binom(k,2). Size statements below use exposed pins, binary AND and free affine gates. Restricting l to powers of four preserves NP-completeness and gives [odd global parity](half_clique_parity.md).

## Forward: all branches survive

For every consistent system of q independent affine edge equations over F2, q at most l, the restricted decision contains CLIQUE on 3l-q vertices with target k by affine substitution. For fixed left sides the same surviving vertex set and free edge coordinates work for *all* right sides.

Choose q pivot columns and solve for their edges affinely in the remaining pins. Select one endpoint of each pivot edge and enlarge this cover to exactly q vertices. Put zero on all nonpivot edges touching the cover. The other 3l-q vertices retain all their independent edges. Fill the pivots by the solved formulas, which may depend on the entire free graph. Each cover vertex has degree at most q, strictly below k-1. It cannot belong to any k-clique, regardless of the pivot values. Hence the restricted answer is exactly the stated smaller problem. Row reduction and the embedding take polynomial time. No extra edge information is supplied to a solver.

Consequences:

1. Every such cell contains the AND of m independent bits by isolating all but k surviving vertices. Its degree is at least m, and every correct circuit retains nonlinear rank at least m-1 modulo affine functions there. Eliminate dependent products in topological order to see this. Both YES and NO survive on **every** consistent adaptive path of rank at most l.
2. The minimum codimension of a nonempty monochromatic affine cell is exactly l+1. Force a matching of l+1 edges to be absent. This fits since 2(l+1) is at most 3l. A clique can take at most 3l-(l+1)=k-1 vertices. This is a minimum certificate anywhere, not worst-case decision depth.
3. Write s=l-q. For positive s, the surviving graph on k+s vertices contains ordinary half-clique on 2s vertices by adjoining k-s universal vertices. Thus at q at most (1-epsilon)l, for fixed positive epsilon, a linear vertex scale remains. For example the uniform language with the consistent equations supplied and a graph in their cell is NP-hard even for any fixed polynomial-time generated sequence of such cells on powers of four: choose l large enough that epsilon l covers the source half-size, pad the source to half-size s, and apply the embedding. This does not assert NP-hardness for a single finite cell.
4. In the earliest-product adversary, any independent affine operand choice down to depth l preserves this restriction on *both* children. If a simplified gate is constant in an operand it can already be removed. For odd global parity the odd path additionally preserves full remaining degree. There is no need to compute odd-child parity to obtain the both-branch result.

## Backward: exact sharing on the embedded subfamily

Fix the left sides and allow the q syndrome bits to vary. On the union of the embedded inputs the decision is independent of the syndrome. Its multiplicative complexity in the free graph and syndrome bits equals that of the one surviving clique problem: ignore the syndrome for the upper bound and fix it for the lower bound. The same is true using the embedded graph pins, since the free pins are present and all restored pins are affine. Thus there can be exponentially many disjoint cells each containing an NP-hard family at scale, yet these particular embeddings charge exactly once. If early eliminations save q gates, the direct lower bound is q plus the surviving cost, not that cost times the number of syndromes.

## A competing small circuit with robust affine branches

Even near-full degree on every small-codimension cell does not by itself force a superlinear gate count. On the same N bits let F accept strings of weight at most l. If this count is even, also accept one specified string of weight l+1. This gives odd weight W, full degree N and full XOR translation rank by the earlier parity note. The minimum monochromatic codimension is l+1 for sufficiently large l. Every codimension q at most l cell has a point of weight at most q by setting nonpivots to zero. It also has a rejected point since W is smaller than 2^(N-l). At l+1 force ones on a support different from the optional exceptional string.

On every such cell of dimension D=N-q, the restriction has degree at least D-floor(log2 W). Indeed a nonzero degree-d Boolean polynomial has support at least 2^(D-d): split on a variable occurring in a top monomial and apply induction to its nonzero difference. Since W is at most 1+(l+1)N^l, the degree floor is N-O(l log N), exceeding m for large l. Still F has O(N) gates. Sum the bits in a balanced binary tree, spending O(j) gates per j-bit addition and O(N/2^j) additions at level j, then compare and test the exceptional point. This control matches the rank and parity tests, not the NP-hard embeddings.

[Finite checks](check_affine_core.py) cover sample affine substitutions, the matching certificate and small sparse-control bounds. General claims follow from the proofs. Context: [GCR-7 repair split](repair_split.md), [Chen, Hu and Ren on algebrization](https://arxiv.org/abs/2511.14038).
