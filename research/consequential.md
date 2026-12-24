# GCR-7: consequential affine branches with exact additive cost

24 December 2026. Unconditional results for the exposed Boolean template. All products and sums of bits are over F2. MC counts binary ANDs with free affine operations, fan-out and global circuit redesign. No priority claim.

## Forward circuit and backward elimination

Let f be any Boolean function on n bits sensitive somewhere to each of q designated coordinates. Write E for the injection onto those coordinates. Use fresh q-bit inputs b,y. Then
$$
 F(x,b,y)=f(x+E(b\odot y)),\qquad MC(F)=MC(f)+q
$$
where the product is componentwise. The upper bound forms the q switches and evaluates f once.

For the reverse direction keep x,y free and pivot on b. After j eliminations the original selector equals Dv+o(x,y), with D a constant matrix of full column rank q-j. In the earliest product with a free v coefficient in an operand, that operand has form v_i+L(other v)+h(x,y), since all earlier products are independent of v. Set it to zero by solving for v_i. The solved value uses only affine operations and earlier wires. Substitute everywhere and remove the product. The untouched selector coordinates still contain an identity matrix. If an operand has zero net v coefficients its affine expression can be simplified before testing.

A stall with free v leaves constant output slopes in v. At y=0 the slopes must vanish. Choose a nonzero row i of D and set y to unit vector i. For some x the two settings of designated bit i give opposite f values. At that x the offset can only exchange the two outcomes, and varying v toggles the bit. This contradicts zero slopes. Hence q products are removed. Set y=0 to recover f on every x, proving the lower bound. The same proof applies to multiple switch banks XORed into x, even reusing coordinates, by activating just one y pin among all banks. The sensitivity test need only hold for the addressed coordinate. All added selectors and control pins are charged.

## Hard, independent and cheap to select

Take f to be the [active half-clique problem](affine_core.md) on 3l active vertices, threshold 2l. Let q=l and mark the matching (i,l+i) for 0<=i<l. Every edge is sensitive by isolating a clique containing it and toggling the edge. Each fixed b branch has MC exactly MC(f) by the affine substitution above and y=0. Every uniformly specified branch family retains NP-completeness. Each two distinct branches disagree on some input.

Even more, set all y to one and fix the unmarked edges to a clique on the first 2l vertices with the matching removed, leaving the last l vertices isolated. The branch table on the matching bits is a permutation matrix: b accepts precisely the matching string 1+b. Thus all 2^l branch functions are independent. Producing them simultaneously costs at least 2^l-l-1 ANDs by dimension modulo affine functions on this slice. Yet producing one selected answer costs exactly MC(f)+l. This is a bound on the **increment** over the unknown base cost. It does not prove the base cheap. The full vector is exponentially long.

## Realizing switches by affine graph pins

There is no need to hide a product in an input pin. Replace each first endpoint i by four independent clones labelled (a,c) in {0,1}². This gives 6l candidate vertices. Between distinct original vertices copy x except that the marked edge from clone (a,c) uses x_e+ac, which is x_e or its complement.

Add two anchor groups each of size l+1, making their union a clique. All anchors see all uncloned vertices. A first-group anchor sees clone (a,c) of i iff a=b_i. A second-group anchor sees it iff c=y_i. These edges are literals. Use threshold 4l+2. Omitting an entire group permits at most 3l+l+1 vertices, too few. Touching both permits just the selected clone at each position, so at least 2l compatible originals are necessary. Conversely those originals plus all anchors suffice.

Add 4l-2 universal vertices. This gives 12l active vertices and threshold 8l, with 4l inactive vertices in the three-quarter-active convention. Every exposed input edge is constant, a literal or a copy. The selectors can be read from distinct anchor edges. The graph size increases by a factor four in vertices, preserving the power-of-four subsequence. In particular MC(H_4l) >= MC(H_l)+l. The [full-degree bound](half_clique_parity.md) is stronger numerically on that subsequence. This construction instead isolates the exact cost of consequential branching. The selectors are designed, not arbitrary affine operands chosen by a hostile solver.

## Scope and provenance

The dynamic path may compose many banks but each added unit pays with two fresh control bits. Repeating an identical switch twice cancels. Counting all counterfactual branches would overcharge a shared implementation. A gate label or provenance record cannot require all replies. No unrestricted superpolynomial bound or oracle-barrier crossing follows.

[Checks](check_consequential.py) compare independent clique searches on the small original and expanded active graphs. Related: [repair split](repair_split.md), [multiplicative complexity](https://arxiv.org/abs/1407.6169), [algebrization](https://arxiv.org/abs/2511.14038).
