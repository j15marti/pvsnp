# A uniform YES-only adversary with backward recovery

[Executable Python and tests](yes_adversary.py). Unconditional limited-budget result for GCR-7. No separation or priority claim. Compare the [larger charge for circuits required to reject NO](selector_second_charge.md).

## Contract

An arbitrary circuit has one input per edge, n output membership bits, free affine maps over F2, s binary ANDs, arbitrary sharing and cancellation. On a graph containing a k-clique require any clique of size at least k. On NO allow any answer. A failure consists of a graph, an explicit clique and an invalid circuit answer reproducible by evaluation.

For d=n-k>=2 and k>d+2 one deterministic polynomial-time algorithm returns a failure or an (n-1,k) circuit with floor(d/2)+1 fewer products, together with a polynomial-time map lifting **any** child failure to a parent failure. The algorithm assumes no global correctness promise. A successful reduction does not certify the parent.

## Paired spokes

Delete vertex w eventually. Partition the others into U of size k-2, q=floor(d/2) disjoint pairs and at least one spare vertex z. For each pair p,r set the spokes wp,wr to b_i,1+b_i. All other pins x stay free. Keep original graph wires as auxiliary outputs for lifting.

Normalize affine operands in inputs and earlier products. In the earliest product seeing a free selector in an operand, solve that operand to zero for one free selector. Substitute everywhere including the original graph wires and remove the product. The offset uses only x and earlier products independent of free selectors. At every stage b=Dv+h(x) with constant full-column-rank D, since the remaining free coordinates retain identity rows.

If products stop seeing selectors while v remains, every answer slope in v is constant. Toggle a free coordinate changing some row i of b. Evaluate both settings on two tests.

1. Make exactly a fixed k-set outside w complete with other x zero. The q possible spokes cannot bring w into a clique. The unique answer is fixed.
2. Make U complete and join U to w and both endpoints of pair i. All other x pins are zero. Only the selected endpoint can complete U and w. Indeed an exterior-to-U clique cannot reach k without U, and the induced graph outside U is a star plus isolated vertices. Every clique meeting U can add at most w and one endpoint.

In test 2 the membership of p changes. In test 1 it does not. A constant slope cannot pass both. Check the four actual answers and return a failed graph with its known witness. Otherwise q products have been removed.

## A four-point YES test

Fix one pair p,r and a spare z. Make U complete and join p,r,z to all of U. Join w to U except for two distinct incidences set to a,b. Put pz=1+a, rz=1+b. Set all other free pins zero. The outer graph is triangle-free, since wr and wp are complementary and wz=0. A k-clique needs all of U and an outer edge. If a=b=1 exactly the selected pair endpoint and w complete U. Otherwise z and at least one endpoint work, and w cannot participate. Every point is YES regardless of how the substituted spokes change. Hence the w answer must equal ab on this affine square.

Check the four answers. A failure comes with an explicit clique. Passing forces a product coefficient in the affine expression for the w output, since affine functions have zero four-point parity.

## Safe elimination without assuming a correct solver

Now zero every remaining free spoke of w. The original paired spokes may still depend on the graph, but w has degree q<k-1. Keep a copy of this embedding **before** the next rewrite. The outside graph is arbitrary. Retain the wire labels without simplifying product identities. In the affine expression for the w output solve its latest product to make the output zero. The right side uses earlier wires only. Delete that product, substitute globally and drop the w output. This saves the additional gate.

For a child failure embed the graph with the saved pre-rewrite circuit and keep its known clique. If the original w output was one, the parent already failed because w has insufficient degree. If zero, the solved wire agrees with its old value on this input, so every later wire agrees by induction. Thus invalidity lifts either way. The algorithm can evaluate the original answer to verify the recovered failure. Crucially, no oracle for semantic gate identities is used.

## Terminal attack and limits

At n=k+1 a zero-product circuit is affine. Start with the complete graph and remove two or three edges incident to one center. The only valid answer omits that center. Comparing two deletions with three forces each edge coefficient to vanish if all tests pass. A constant cannot omit precisely each different center. Enumerating these tests is polynomial.

For n=3l,k=2l,l>=3, applying the reduction down to slack one and then the terminal attack forces a YES counterexample whenever

$$
s\le\sum_{d=2}^{l}(\lfloor d/2\rfloor+1)=\lfloor l^2/4\rfloor+l-1.
$$

For larger circuits the algorithm may stop with a nontrivial residual circuit and a stack of reverse maps. There are O(n) levels. Each stores a separate polynomial-size affine wiring description with at most the starting gate count. Recovery evaluates one saved embedding per level, never expands the composed expression tree. A polynomial-clock deterministic algorithm can be unrolled uniformly including its memory accesses, with polynomial overhead. The adversary is polynomial in explicit description length. This does not supply a fixed polynomial bound in graph size independent of the cost of obtaining an arbitrary program's circuit.

An all-one star can also be dropped while reducing k by one. Lift a child YES witness by adding the universal vertex. Any valid parent answer projects to a valid child answer. This supports scaling paths but adds no guaranteed nonlinear saving. The paired-spoke charge depends on slack alone and telescopes to quadratic in l, linear in adjacency length. An unrestricted counterexample or superpolynomial contraction theorem and both barrier escapes remain open.
