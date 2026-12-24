# A unique-witness adversary in every multi-pin direction

Unconditional for the unpinned ternary pairwise GCR-7 template. See [universal contraction](universal_pair_contraction.md) and [finite checks](check_pair_direction.py). No separation or priority claim.

There are $N=9\binom n2$ independent ban bits, one per old pair and value pair. Take $n\ge5$. A correct deterministic solver emits one valid assignment on every YES input, in separate fixed injective label encodings. The result applies to its function irrespective of representation. Write $\Delta_v C(x)=C(x)+C(x+v)$ over the binary field.

**Claim.** For every direction v of weight at least two there are n−1 explicitly computable pairs $(x,x+v)$, both ends uniquely satisfiable, on which the required output differences have affine dimension n−2. Thus if a proposed solver's differences on these tests have smaller affine dimension, one can return a single YES counterexample with its unique witness by running it on the endpoints. For a constant difference the first two pairs suffice.

Choose two distinct flipped pins p,q. Fix A to match p, B to match q. Elsewhere fill in their values so that they differ at every position where equality is not already prescribed by p and q. They can agree at most once since the pins are distinct. Keep A fixed and form the n−1 choices of B consisting of the initial one and a separate change at each position outside q to the third label differing from both current labels. Each variant still matches q and has the same set of disagreements with A.

For each variant choose four disagreement positions u,w,y,z. Use two edge-disjoint spanning trees. On those four vertices take paths u-w-y-z and y-u-z-w. Attach each other vertex to u in the first and w in the second. On the first tree require x to allow exactly the two pair patterns induced by A and B. On the second require x+v to do the same. These requirements target different edges. Each tree forces the entire string to equal A or B because its four path vertices distinguish the two choices and every other vertex attaches to a distinguishing vertex.

Additionally on every edge allow A in x and B in x+v. Their two patterns are distinct on every edge. In specifying the tree tables above, **only the bans on patterns outside A and B need to be retained**. Override the two distinguished pins as just specified, which can only shrink the tree's allowed set. In detail, set the A pin of x to zero and its B pin to the corresponding v bit. All remaining unconstrained bits may be zero. The flip q kills B in x and p kills A in x+v. Thus these witnesses are unique. The changes of the required differences from the initial pair are nonzero on disjoint output blocks, proving the claim.

## Circuit consequences

Use a topologically ordered XOR-AND DAG with s binary products, affine operations free. Write outputs as $C(x)=a+Bx+Mg(x)$, where g is the product vector. On the constructed tests for every multi-pin direction the columns of M for products whose differences vary must span dimension at least n−2. This counts shared gates once, and allows cancellation.

Stack the direct raw input coefficients in the two affine operands of each product into a matrix R with 2s rows, treating earlier gate values as formal wires. For $v\in\ker R$ induction gives $g(x+v)=g(x)$ everywhere, so the output difference is the constant Bv. Any kernel of dimension at least two contains a multi-pin vector (take a basis vector or the sum of two). Thus
$$
\operatorname{rank}R\ge N-1,\qquad s\ge\lceil(N-1)/2\rceil.
$$
The four-input attack also works above this size if the kernel contains a multi-pin vector. A single pin alone cannot exchange two distinct unique witnesses since toggling it nests the two witness sets.

A slightly stronger count uses the first $s-n+3$ products when $s\ge n-3$. If twice that prefix length is at most N−2, find a multi-pin vector invisible to its operands. The remaining n−3 products cannot span the required n−2 differences. Equivalently the first $s-n+3$ products must have direct rank at least N−1, so
$$
s\ge\lceil(N-1)/2\rceil+n-3.
$$
Smaller s below n−3 already fails by the output dimension. This gives polynomial-time extraction below the displayed bound. It is a constructive bound, with no claim that it exceeds all nonconstructive degree bounds.

## Limits

The exact same tests apply to a clocked program by running it on the endpoints. A low-rank direction need not exist for a general candidate. Even the whole promise family of uniquely satisfiable instances built by the construction is not shown hard. The direction count cannot simply be summed, since a gate can vary in many directions. Large direct rank alone is cheap, for example by pairing raw inputs in products. The threshold is linear in the number of pins. A proof against every polynomial clock remains open.
