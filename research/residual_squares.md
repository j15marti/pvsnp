# GCR-7 | Four-point rank on overlapping clique residuals

Unconditional structural results. No separation. Use the [anchored spokes model](anchored_spokes.md) and [U3655, Theorem 1](../latex/HC69/HC69.tex). Work over F2 with free affine maps, arbitrary fan-out and cancellation. On n=2k vertices, k>=4, the solver marks any clique of size at least k on YES graphs. Nothing is required on NO graphs. N=binom(n,2), m=binom(k,2).

## Exact coverage by hard residuals

Write G for the vector of all AND values in one fixed circuit. For a domain D let R(D) be the span of the sums of G over unit coordinate squares contained in D. All ranks below use the original gate labels. Let Y be the YES domain and Y_T the part where all edges within a t-set T are present, 2<=t<=k. For t<k this contains unrestricted (n-t+1,k) YES search by isolating T from the outside except for one vertex of T (delete all edges from the other t-1 vertices to the outside). No k-clique can use those other vertices. Thus the residuals retain a smaller search task. For t proportional to k and bounded away from k by a constant fraction this is still a dense threshold family.

In missing-edge coordinates each domain is downward closed. On any such domain a scalar function annihilating every square agrees with an affine function. Fit its values at zero and allowed singletons, then induct on support size using a square deleting two members of the support. Hence dim R is exactly the rank of gate functions modulo affine inputs by taking annihilators. In particular the minimum joint rank on Y is the minimum AND count. Indeed every dependent gate in topological order can be replaced on the promise by an affine expression in inputs and earlier retained gates. This is the U3655 argument. Thus [anchored spokes](anchored_spokes.md) gives dim R(Y) >= k^2-2.

For a family F of t-sets the equality

    sum_{T in F} R(Y_T) = R(Y)

holds for every correct circuit iff every k-set contains a member of F. Sufficiency follows since the graph with fewest edges in a square has some k-clique persisting throughout. For necessity take an uncovered K. Append the exact indicator of the graph with just the K edges to any correct solver, canceling its contribution to the answer. This gate vanishes on every listed residual but has discrepancy one on a square adding two outside edges to that graph. Necessity is for coverage uniform over implementations, including redundant gates.

## Forced internal rank on almost every residual

Call a k-set B good if on the graph of two disjoint complete halves B and A its complement A is selected. Exactly one of each complementary pair is good. Hold B complete and cross edges absent, and delete any subset of the m edges of A. One A membership bit equals the indicator of no deletions. It has degree m, hence requires m-1 products even after rank pruning. For completeness, a circuit with s products has degree at most s+1. Expand a single output monomial backwards in the formal gate variables, replacing one latest product at a time by two affine factors and reducing Boolean powers. Each step increases degree by at most one.

Omit the no-deletion graph. Quotient rank falls by at most one since restriction deletes one truth-table row and maps the affine space onto the restricted affine space. The remaining cube is downward closed in PRESENT edges of A. Thus at least m-2 independent unit-square discrepancies occur with the identical unique answer B on every corner. These are actual rows, with zero output discrepancy individually. They belong simultaneously to every residual indexed by a subset of B.

The t-sets having no good extension are intersecting. Two disjoint ones could be extended to complementary halves. Their fraction is at most t/n. Here is the circle argument. In a random cyclic ordering at most t length-t intervals belong to an intersecting family. Given one such interval starting at zero, remaining possible starts are ±1 through ±(t-1), paired as i and i-t for 1<=i<t. Each pair gives disjoint intervals. Average over orderings. Consequently at least a 1-t/n fraction of all t-residuals have silent rank >= m-2. For t<k these residuals also retain the unrestricted smaller search task above. The two lower bounds inside one residual cannot simply be added.

## Sharp obstruction to counting residuals

There are even optimal vector computations with the same entire discrepancy space on every Y_T, including t=k. Choose d=N-m-n-1 linear forms in the edge bits whose restrictions to every planted k-clique cube are independent modulo constants. Independent random rows work with positive probability. For any fixed K and nonzero row combination, vanishing on the N-m free columns has probability 2^(-(N-m)). Union bound over fewer than 2^n sets and 2^d combinations gives failure probability at most 1/2.

Output the prefix products of these forms of lengths 2 through d. This takes d-1 products. On each planted cube the forms are independent coordinates after an affine change, so the products have distinct degrees and rank d-1 modulo affine inputs. Square rank is therefore the full ambient space on every residual. This example is optimal even locally, with high degree and no unused products. It is an auxiliary output task, not a clique selector.

## Cost of overlap

For any covering order let V_i be the i-th residual space and P_i the sum of preceding spaces. The exact charge is dim V_i minus dim(V_i intersect P_i). Pairwise intersections alone do not suffice. For t=floor(k/2) every cover needs at least binom(n,t)/binom(k,t) >= 2^t members by double counting. Even exponentially many forced large local ranks do not bound the total charge beyond their maximum without further control. A sufficient new ingredient would be a selector-specific bound on the average increment over a covering order, for example >= 2^(-t/2). No such estimate is proved. Minimum joint rank already equals selector complexity, so merely restating a superpolynomial joint rank target offers no shortcut. No oracle or algebraic-oracle separation follows.
