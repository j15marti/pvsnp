# GCR-7 | Exact upward-closure costs and the limit of Boolean pair selectors

24 December 2026. Unconditional scoped results. P versus NP remains open.

Use the exposed edge bits of half-clique on 2k vertices, k at least 3. Put $m=\binom{k}{2}$. A sound Boolean circuit rejects every graph without a k-clique. It covers A if it accepts every graph containing all edges of the k-set A. Count binary ANDs with affine operations and arbitrary fan-out free. No monotonicity, depth, or timing condition is imposed. See [previous rigidity result](clique_rigidity.md).

## Two witnesses, exact cost and constructive falsification

For distinct A and B with intersection size j the minimum cost of a sound circuit covering both is
$$
D-1,\qquad D=2m-\binom j2.
$$
Zero the edges outside the union of their edge sets. No third k-clique fits, because it cannot mix the two exclusive parts and all outside vertices are isolated. The answer on this entire D-cube is forced. It is the common edge product times the OR of the two exclusive edge products. Its polynomial over GF(2) has the full monomial with coefficient one. Degree D costs at least D-1 products, by replacing the first product by a formal input and inducting on the number of products (multilinear substitution raises degree by at most one). A read-once tree of AND and OR on the D inputs attains D-1 globally, omitting the common factor when empty. OR uses one AND.

Thus at slack d above m-1, the upward coverage maximum is exactly one for $0\le d<k-1$. Two become attainable at d=k-1. This concerns entire upward closures. Acceptance at bare minimal graphs alone is weaker.

**Algorithm.** Given a smaller circuit, find a wrong graph deterministically in polynomial time. Maintain an affine subspace of the union cube with odd required-answer parity. Initially the parity is odd by full degree. On any such flat the parity is computable by three binary linear solves: XOR the counts modulo two for containing A, containing B, and containing both. Each conjunction pins coordinates, so exactly a consistent system of nullity zero contributes one.

In topological order take the first remaining product with a nonconstant affine operand on the flat. All earlier constant products can be folded. Bisect by that operand and keep the odd child. Substitute the affine equation and remove the product at all uses. Stop once the output is affine. At most D-2 dimension losses occurred. Bisect further along free coordinates preserving odd target parity until dimension two. The affine output has even parity there. Evaluate the original circuit on those four graphs to expose an error. An accepted negative is a soundness failure. A rejected positive violates requested coverage and is a genuine decision error for a purported exact solver. The algorithm uses the circuit code and promises no preferred error sign.

**Many petals.** For L distinct k-sets with a common c-vertex core and pairwise disjoint nonempty petals, the exact cost is
$$
\binom c2 + L\left(m-\binom c2\right)-1.
$$
The same union restriction forces the common product times the OR of L disjoint nonempty products, again of full degree with a matching tree. The three-solve algorithm only claims polynomial time for pairs (inclusion-exclusion costs up to $2^L-1$ solves in general). In particular a star with common k-1 vertices costs m-1+(L-1)(k-1).

**Coverage bound.** At slack d<m, covered witnesses form a j-intersecting family where j is the smallest integer with $\binom j2\ge m-d$. The [complete intersection theorem](https://mathworld.wolfram.com/CompleteIntersectionTheorem.html) therefore bounds their count by the maximum over $0\le i\le k-j$ of the number of k-sets meeting a fixed $(j+2i)$-set in at least j+i points. At d at least m this pair test gives no constraint. For full decision disjoint witnesses already force $2m-1$.

Small check: using explicit edge bitsets for every unordered pair at k=3,4,5, scanning all k-sets found exactly two in every union (34,231 pairs total).

## Reverse direction: exponential upward coverage is cheap

Pair the 2k vertices by a fixed perfect matching. Ask if a clique can be formed by choosing one endpoint per pair. Introduce a Boolean choice per pair. Each missing edge between different pairs forbids one simultaneous choice, a 2-CNF clause. By the [2-SAT implication graph algorithm](https://www.imada.sdu.dk/u/jbj/DM209/2012lecnotes.pdf) this is polynomial time, also realizable by polynomial-size Boolean circuits using transitive closure. It is sound and covers exactly the $2^k$ transversals: any other minimal graph has no transversal clique. The family has no common edge, and each choice affects constraints against every other pair. Thus even exponential upward coverage does not force exponential size.

## Exact limit of a larger selector class

Consider any fixed 2-CNF with 2k membership bits and any auxiliary Boolean variables. Suppose all projected models have weight k. A module accepts if some such model selects a clique. It remains polynomial time since missing edges append binary clauses. Its covered sets are exactly the projected models, by minimal graphs.

**Claim.** Every such nonempty family is contained in the transversals of one fixed perfect matching. Thus the matching construction is optimal even with arbitrary auxiliary variables.

Proof. Coordinatewise majority of three satisfying assignments satisfies each binary clause: if both literals were false in the majority, some assignment would falsify both. Projection preserves majority closure. Fix one projected model A and represent each other model by its difference set from A. Every difference removes as many members of A as it adds outside A. The differences are closed under intersection by taking majority with A. Thus every intersection of difference sets has equal cardinality inside and outside A, including the empty intersection (the whole universe). By inclusion-exclusion the same holds for each exact membership pattern across the differences. Pair each vertex of A with an outside vertex of the same pattern. Each model flips both members of every changed pair, preserving transversality. QED.

**Restricted exponential lower bound.** An OR of such sound modules deciding half-clique needs at least $\binom{2k}k/2^k$ modules by minimal graphs. This is tight within a factor $1+\ln\binom{2k}k$ up to rounding. A uniform random matching covers each fixed k-set with probability $2^k/\binom{2k}k$ by symmetry. Take the ceiling of the reciprocal times that logarithmic factor and union bound the missed sets. This counts modules, not gates in a shared DAG. The matching lemma is an existence result, without an efficient conversion claim.

## Why the unrestricted proof stops

The pair restriction gives a direct single-output lower bound linear in edge count. The sunflower charge counts distinct edges and cannot grow beyond the input. The module bound only applies to a fixed union of projected weight-k 2-CNF witness families with graph-dependent edge tests. An arbitrary solver need not export those families. Even a different representation of the witness can violate the closure condition. For example, all k-sets are not majority closed: fix k-1 common vertices and take three different last vertices. Their majority has weight k-1. A further argument must constrain implicit witness computation or find a different invariant. Neither nonrelativization nor nonalgebrization has been established. No literature priority claim.
