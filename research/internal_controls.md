# GCR-7 half-clique with internal controls and a sharp cover bound

Unconditional structural result, 24 December 2026. No separation or novelty claim.

Write M(n,k) for binary AND complexity of ordinary k-clique with free affine operations over F2 and unlimited sharing. Use n=3l, k=2l, l>=3 on the active graph of the [guard](reversible_guard.md). For 1<=t<=l,

$$
 M(n,k)\ \ge\ M(n-t,k)+Q,\quad
 Q=\binom{l+2}{2}-\binom{l+2-t}{2}.
$$

No auxiliary input is used. The claim concerns the exposed active graph. The controls below are tests of the circuit's truth table, with no requirement that a solver execute audits or output a particular witness.

## Construction and elimination

Choose a block B of l+2 vertices and T inside B of size t. Select as b all Q edges inside B incident to T. Denote all other edge bits by x. Two kinds of x suffice.

1. Set every nonselected edge touching T to zero. Regardless of b, each vertex in T has degree at most l+1 < k-1. All edges outside T remain free. This restores the entire smaller problem simultaneously for every assignment of b, even functions of the surviving input.
2. For selected e, take S consisting of its endpoints and all k-2 vertices outside B. Set x to the nonselected edges of the clique on S, zero elsewhere. Any k-clique uses a vertex outside B since |B|<k. Its closed neighborhood is S. Thus the answer is exactly b_e for every b. The test embeds the candidate witness directly in the original graph.

Apply [selector elimination](consequential.md) before choosing any test. After j deletions write b=Dv+h(x) with D constant of column rank Q-j, initially the identity. Normalize affine wires as forms in primary pins and preceding products. In the first product with a nonzero v coefficient in an operand, solve that operand to zero for one remaining pin. Its offset uses only x and earlier products independent of v. Substitute globally, eliminating the product without duplication. The remaining original free rows still give an identity. If no such product exists the output has constant slopes in v. Test 1 forces zero slopes. Test 2 reads any nonzero row of D, contradicting this while any pin remains. After Q deletions apply test 1. This proves the inequality even with arbitrary retention and cancellation.

For t<=l/2 the residual family still contains ordinary half-clique at scale l-t by adjoining 2t universal vertices to 3(l-t) active vertices. In particular taking t=floor(l/2) preserves NP-hardness at linear scale. For t=l the residual is just AND on the surviving edges.

## Why this count is sharp for these tests

Consider any selected edge set E covered by t vertices and admitting a fixed assignment of the other edges for each e that makes the decision equal b_e on the whole selector cube. Setting only e high gives a k-clique S_e containing e and no other selected edge. Its complement C_e has size l and meets every other selected pair.

Here is a dimension refinement of the [Bollobás set-pairs argument](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Bollobas/Bollobas.pdf). Assign distinct real Vandermonde vectors (1,a,...,a^{l+1}) to vertices, so any l+2 are independent. The exterior products of the two endpoint vectors for selected edges are independent. Indeed wedging with the l vectors of C_e kills every other pair by repetition and leaves a nonzero determinant for e. Extend the t cover vectors to a basis. Each selected product lies in the span of basis pairs with at least one of the first t indices. There are exactly Q such pairs. The construction attains Q. The ceiling applies also to fixed tests that force a toggle in coordinate e for every offset, since monotonicity forces the output to equal b_e.

## Iteration and the remaining gap

Keeping k fixed, replace l in the block size by the current slack n-k. The same proof works whenever slack+2<k. The increments telescope as differences of binomial coefficients. Even changing the cover at every stage cannot exceed binom(l+2,2)-1 by this accounting through slack zero. This caps the guaranteed single-product charges, not actual circuit complexity. More generally the monotone chain of pin eliminations has at most the original number of free pins. Restoring a hard decision core does not restore the eliminated degrees of freedom. A stronger argument needs additional gate loss or a way to combine incomparable restrictions without double counting. Neither oracle barrier is resolved.
