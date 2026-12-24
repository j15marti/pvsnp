# Routing required for success on paired YES graphs

Unconditional structural lemma. No general time lower bound. [Finite checks](check_population_flow.py) · [Graph, character estimate and clock equivalence](population.md).

Use the same b independent six-way pair defects, b core vertices and unique clique of size 2b as in the population proof. Use b first-endpoint membership outputs, with a fixed convention for malformed results. Include decoding costs when needed. Compile any clocked candidate to an acyclic affine and binary AND circuit. Substitute constants and write every product operand and final output as an affine form in raw pins and earlier products. Cancel duplicate terms over GF(2).

## A two-sided cut

Make one input node and one output node per pair. Draw arcs from each input block to products reading its pins in either normalized operand, from products to later products using them, and from products to outputs using them. Omit direct raw-to-output terms. Give each product vertex capacity 4 by splitting it into an in and out node. Feed each input from the source with capacity 1 and connect each output to the sink with capacity 1. Other arcs have capacity b+1. Write F for the maximum integral flow.

**Claim.** The probability of a valid answer is at most $(5/6)^{b-F}$. For any list of circuits the probability of a simultaneous failure is at least
$$1-\sum_i(5/6)^{b-F_i}.$$
The b−F loss measures missing routes even for circuits with arbitrarily many products. Routes need not connect matching indices.

**Proof.** A minimum cut costs at most b. Let S be inputs on the source side and T outputs on the sink side. Let Z be product vertices cut in the forward direction. Then
$$F=(b-|S|)+(b-|T|)+4|Z|.$$
Every nonlinear path from S to T meets Z. Freeze all defects outside D = S intersect T. Guess the product values at Z. By topological induction all products still feeding T after severing Z have fixed values independent of D, since any surviving raw dependence from D would give a path. Direct affine terms remain unrestricted. Thus the outputs on D are covered by at most $2^{|Z|}$ affine maps on D. Each succeeds with probability at most $(5/6)^{|D|}$ by the character estimate in the linked proof. Specifically each selected block contributes at most 2/3 in absolute correlation, since a nonempty two-pin parity averages −1/3 on the three possible nonempty masks and the empty parity averages 1. Expanding the equality indicator gives $2^{-|D|}(1+2/3)^{|D|}$. There is no conditioning on the guessed values. Since $|D|\ge b-F+4|Z|$ and $2(5/6)^4<1$, averaging over frozen blocks proves the claim. Apply the union bound on the same graph for every circuit.

By integral max-flow min-cut, success at least p>0 requires at least $b-\log_{6/5}(1/p)$ paths with distinct starts and distinct ends, with each product on at most four paths. In particular coverage by L candidates forces one candidate with at least $b-\log_{6/5}L$ routes. A sharper certificate uses the actual intersection and actual cut size in the preceding proof.

For n=binom(3b,2), fewer than 2n short programs and fixed exponent k, if every deficiency is at least ceil(log base 6/5 of 4n), independent graph trials with full verification take at most two trials in expectation to find a common failure. Flow is polynomial to compute on explicit circuits. Only the verification needs to run during sampling.

## Scope and obstruction

An arbitrary large nonlinear computation restricted to half the pairs with direct affine answers elsewhere has F at most half b even if the product count swamps the older budget. The vulnerable half can differ for every candidate. Conversely a fixed program tests both designated edges of the first endpoint for each pair by one AND, returning the core and the indicated clean endpoints. It routes b paths and always wins for sufficiently large clocks. Thus this distribution cannot defeat the unrestricted population. Even redundant products can inflate syntactic flow. A lower bound would need to rule out efficient *correct* simultaneous use of routes on a richer family. No nonrelativizing or nonalgebrizing separation follows.
