# One circuit for all star-forest layouts, and a two-grid boundary

[Previous construction](forest_switches.md) · [Local checks](overlap_checks.py) · [Ledger](overlap_index.csv)

These are unconditional promise and reduction results. No claim of priority or of an unrestricted lower bound.

## 1. A graph-only circuit for the entire union

Take the HALF-CLIQUE restrictions in the previous construction, with any star forests, permutations, and any permitted number of completely joined blocks. Block i has c_i centers and an s_i by s_i grid of leaves. A leaf is adjacent to all centers except possibly its own, whose adjacency is its activation bit. Leaves are adjacent iff they differ in row and column. Use p universal padding vertices on the active part and isolated vertices outside, with K = r/2 = p + sum(c_i+s_i). Assume K≥2. The input is just the labeled graph on r vertices. Layouts can reuse positions arbitrarily across restrictions.

**Theorem.** One uniform polynomial-time test accepts every graph containing a K-clique and rejects every subgraph of every NO layout on that vertex set. Thus even the union of all these restrictions with arbitrary relabelings has polynomial-size Boolean circuits. The layout is neither advice nor input.

Use T(G) = Lovász theta of the complement, in its orthogonal representation formulation. Choose a unit handle u and unit vectors v_i for vertices, orthogonal for every nonedge. Maximize the sum of weights w_i = (u·v_i)². See [Knuth, The sandwich theorem](https://arxiv.org/abs/math/9312214). A clique gives that many units of objective by assigning its vectors to u and all others mutually orthogonal vectors perpendicular to u. Every independent set has weight at most one by Bessel's inequality. Adding edges relaxes constraints.

First ignore isolated vertices. Each center and padding vertex contributes at most one. Each row contributes at most one. Hence T ≤ K. In a failing block of order s let δ be K minus the achieved total. Every center has weight at least 1−δ, so every blocked leaf has weight at most δ by its nonedge to its own center. The enabled cells have no perfect matching. By Hall's theorem there is a row set R whose enabled neighbors occupy at most |R|−1 columns. Its enabled weight is at most |R|−1 by column independence. Its total weight is at least |R|−δ because all row deficits together are at most δ. Thus

$$1-\delta \le \text{blocked weight in }R \le s^2\delta.$$

In fact 1/(s²+1) is enough as a gap. Isolates do not spoil it. Their vectors are orthonormal and orthogonal to the active span. Project the handle onto these orthogonal spaces and normalize on each nonzero projection. The full objective is at most the maximum of one and the active optimum. Hence every NO layout has T ≤ K−1/(r+1). The same holds after arbitrary edge deletions.

**Bit cost.** Equivalently optimize sum x_i over PSD matrices with top row (1,x), diagonal (1,x) and zero vertex entries on nonedges. Gram vectors of length squared x_i with handle inner product x_i normalize to the representation above, with fresh directions for zeros. Conversely rescale v_i by u·v_i. Entries are bounded by one. Taking x_i=1/(2r) and diagonal lower block gives an interior point relative to the displayed equations. Its least eigenvalue is at least 1/(8r) by the two-dimensional block on the handle and all-ones direction (determinant 1/(4r), trace ≤2). Thus standard weak SDP optimization applies with polynomial bit cost, including an inverse-polynomial inner radius. For background see [Grötschel, Lovász and Schrijver, Geometric Algorithms and Combinatorial Optimization](https://doi.org/10.1007/978-3-642-78240-4). Approximate to 1/(4(r+1)) and compare with K−1/(2(r+1)). This is a total polynomial-time test, with correctness asserted on the promise. Unroll the bounded bit computation. Dualize for the switch encoding of matrix COVER.

**Consequence for the prior lower bounds.** Every adversarial matching restriction used to force near-full global negative support, and every product restriction used to force simultaneous negative labels, is in this promise. Their proofs therefore apply to this same polynomial-size circuit, including after the adversary inspects it to pick a layout. A size lower bound using only correctness on those tests is impossible. No claim about the circuit's answers elsewhere follows.

## 2. Two grids on the same leaves

Change the predicate within a block. Use one center, n² leaves, and two bijective grid placements (i,j) and (i,k), sharing row i. The second coordinate map j ↦ k is a permutation separately for each i. Join leaves only when i,j,k all differ. The single center's edges select available leaves. Target n+1. With p=n²−2n−1 universal padding vertices and no isolates this becomes HALF-CLIQUE for n≥3. One grid by itself is matching. Requiring a common selection for both grids is NP-complete, even with the placements supplied.

**Proof.** Start with 3DM on three parts of size d and m triples. Make it linear (no two triples share two vertices) using the seven-edge switch of [the earlier trace construction](transversal_traces/README.md). For a triple (a,b,c) use fresh local 0,1,2 in each part. The four on triples are (0,0,0), (a,1,1), (1,b,2), (2,2,c). The three off triples are (0,1,2), (1,2,0), (2,0,1). Covering all private vertices exactly once forces one list. Without the central triple the zero vertices force all off triples. With it the off triples are excluded and all three links are forced. Distinct switches share only original vertices, at most one per local triple. This preserves perfect matchings in both directions, and n=d+3m.

Each new triple (i,j,k) specifies an enabled cell (i,j) mapped to (i,k). Linearity gives a partial injection in each row, extendible to a permutation by pairing unused positions. Disable all added cells. A clique reaches n+1 exactly with the center and n enabled leaves distinct in all three coordinates. Membership follows by checking those leaves. Each individual grid even has a perfect matching whenever the corresponding two-part projection does. The hardness proof makes no extra promise on those projections.

## 3. Paired instances where the common relaxation loses the answer

Let n=4^a, a≥1. Enable every leaf and take k=L(i,j) from a Latin square. Both grids are complete. For cyclic addition modulo n, a transversal would sum the symbols to S=n(n−1)/2 and also to 2S modulo n. This is impossible since S ≡ n/2. For bitwise XOR on 2a bits, take j to apply the table (0,2,3,1) to each two-bit chunk of i. Both j and i XOR j are permutations, giving a transversal.

Both leaf graphs have T exactly n. Let B be the n² by 3n incidence matrix of cells against row, column and symbol. Their compatibility adjacency is A=J+2I−BBᵀ. On the complement of the all-ones direction, BBᵀ has eigenvalues n or 0, because BᵀB has nI on the diagonal blocks and J off diagonal. A has row sum (n−1)(n−2). Thus I+A/(n−2) is PSD with unit diagonal, zeros on nonedges and row sum n. Its Gram vectors with normalized sum as handle give weight 1/n per cell. The row bound matches. Adding center and padding raises both values to K. The two graphs even have identical adjacency spectra since their regular leaf graphs are cospectral and the universal join acts identically on the all-ones directions.

The cyclic NO family has a short modular proof when presented in that form. Defeating theta and the spectrum does not imply general hardness. Neither the projection nor this promise separation establishes a nonrelativizing or nonalgebrizing lower bound.
