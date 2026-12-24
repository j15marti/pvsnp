# GCR-7 | Adaptive witness order and a shared nonlinear control

[Exhaustive checks](check_adaptive_errors.py) · [Fixed order](prefix_errors.md) · [Repair span](repair_span.md)

Unconditional structural statements for the projected Boolean witness coordinates.
No complexity-class separation or claim of priority for the underlying coding
or multiplicative-complexity techniques.

## Forward counting, backward construction

Use a nonempty fixed-length witness set. At each live history choose any
unqueried coordinate and predict a bit. Both choices may depend on the whole
history and descriptor. Each path queries all coordinates once. A fork has two
live answers. At a forced node the sole live answer may disagree with the
prediction, a genuine error. D is the minimum number of disagreements over
complete live paths, E counts genuine error nodes over the whole live tree.
Allow arbitrary sharing and deterministic retained state along a path.
Retries with changing initial states and arbitrary parity queries are outside
this tree model. These are projected coordinates, so auxiliary gate values
are completed separately, not selectable as extra queries.

Suppose before the r-th forced node on any path reaching it there have been
at least f_r forks. Write B(f,k) for the sum of binomial(f,j) over 0<=j<=k,
with out-of-range terms zero. Then

$$
D\ge d \quad\Longrightarrow\quad E\ge\sum_{r=1}^d B(f_r,d-r).
$$

Proof. Fix r. Choose a subset of at most d-r of the first f_r fork ordinals.
Take the nonpreferred live child exactly at those forks, otherwise prefer the
prediction at forks, and always follow the unique live edge at forced nodes.
Even if some designated forks were never reached, this path would have at
most d-r fork discrepancies. It must therefore have at least r genuine errors.
Its r-th error occurs after all f_r forks have been encountered. Distinct
subsets diverge before that error, even for adaptive coordinate choices.
Different r count disjoint nodes by error ordinal. Sum.

Conversely, if every path has at least d forced positions and exactly f_r
forks before forced position r for r<=d, the bound is sharp for unrestricted
labellings. Prefer zero at forks. At forced position r<=d predict wrongly
exactly when at most d-r fork discrepancies have accumulated. If all first d
are wrong, demand is met. At the first skipped position the prior r-1 errors
and at least d-r+1 fork discrepancies already suffice. Predict correctly at
all later forced positions after d. The r-th forced layer costs exactly
B(f_r,d-r) because the first f_r fork choices determine its node.

## Affine witnesses and generalized Hamming weights

For an affine translate of a binary linear code C, let h_r be the minimum
support size of an r-dimensional subspace of its dual. After querying a set
S, the number of forced steps equals |S| minus the rank of the projected
generator columns. Indeed each rank increment gives both answers on the
current affine fiber. By rank-nullity this deficit is the dimension of dual
checks supported in S. Hence f_r=h_r-r is valid even adaptively. If a nested
chain of optimal dual supports exists through d, query coordinates in that
chain order. Each r-th forced position is exactly h_r by minimality and
attainment. This proves equality. Here d cannot exceed the dual dimension.
For background on the chain condition see [coding literature](https://arxiv.org/abs/1203.1212).

In particular t pairs with y_i=x_i have h_r=2r. Query each pair consecutively.
Even minimizing over adaptive orders, the exact cost at demand d<=t is

$$
\sum_{r=1}^d B(r,d-r)=F_{d+3}-2,
$$

where F_0=0,F_1=1. The difference between demands d and d-1 is the sum of
binomial(r,d-r) for r=1 through d, counting compositions of d into ones and
twos, hence F_{d+1}. Sum from zero. For d=t this exponential count is
realized by a counter tracking mismatches and a copy or flip operation.
Copying x solves the residual generation problem with zero AND gates.

## Shared nonlinear control

Take free z and t pairs of bits x_i,w_i. Require y_i=x_i XOR (z AND w_i).
All coordinates, including z, can be queried in any adaptive order. For
1<=d<=t the optimal cost lies between the sums above with respective profiles

$$
f_r=\max(2,r),\qquad g_r=2r+1.
$$

For the lower bound, fix a live path and condition on its final z. Conditioning
can only add forced answers within triples. With z=1 each triple has one parity
constraint, with z=0 just x_i=y_i. Thus at most one query in any triple was
forced in the original history. Each forced triple query has at least one
earlier fork in that triple. If z itself is forced, at least one triple must
already rule out the opposite z since the fibers factor over triples. Before
z is fixed, the first two queries of that obstructing triple were forks:
up to the first moment z becomes determined both fibers are available,
and in the z=1 fiber every pair is free. Ruling out a fiber takes at least
two queries in one triple. This supplies an extra fork even if the triple
later contributes a forced answer. Hence at least r forks precede forced
position r. Every pair of coordinates projects onto all four values, giving
the additional lower bound two. For the upper bound query z, then x_i,w_i,y_i
in consecutive triples and use the backward construction.

## What survives as an actual gate charge?

Let MC count binary ANDs with free affine gates and unrestricted sharing.
For any vector H(x,w) independent of z, even one using every x and w,

$$
MC(H(x,w),x+zw)=MC(H)+t.
$$

Upper bound by direct computation. For the reverse, take the span of the
s AND outputs modulo all affine functions. Restriction z=0 induces a linear
map on this quotient. Its kernel on the span contains the t independent
classes of z w_i, since the reported y_i differ from them by affine terms.
The restricted span has dimension at most s-t. In topological order keep
each restricted AND only if independent modulo affine terms of earlier kept
outputs. Replace each dependent gate by its affine combination, valid on
every remaining input. This realizes H with at most s-t ANDs. No assumption
of disjoint gates is used. Compare [Boyar and Find](https://arxiv.org/abs/1407.6169).

Thus adding banks with fresh controls and explicit vector reports yields an
exact additive charge by iteration. The search solver may choose all zeros
on the bare family. Even the stronger task of answering every externally
pinned (x,w,z) costs just t ANDs for y. The count of distinct error histories
does not lower-bound that gate cost. Given a solver on restricted descriptors,
pinning and evaluating it can extract a generator only with the actual
compilation cost and solver calls charged. This does not force any failure
on its original self-input. The tree argument is combinatorial. The gate
identity uses a specific basis and does not establish oracle or algebrization
barrier escape.
