# A second charge after eliminating the selectors

GCR-7 compact witness search. Unconditional, no separation or priority claim. Builds on [compiled slices](compiled_slices.md) and [the two restriction types](switching_budget.md).

## Statement

Write S(n,k) for minimum binary AND count with free affine maps, arbitrary sharing and cancellation. Return a membership vector for any clique of size at least k, or all zeros on NO. Put d=n-k, assume 1<=t<=d and d+2<k. Then

$$
S(n,k)\ \ge\ S(n-t,k)+Q+t,\qquad
Q=\binom{d+2}{2}-\binom{d+2-t}{2}.
$$

A deterministic polynomial-time transformation of a given correct circuit saves at least this many gates. It requires no minimization oracle. For a simultaneous block with t < 2^{d+2-t}, the last t directions survive all Q substitutions with degree at least binom(k-1,2) for every nonempty parity, before being erased together. For arbitrary t the size bound follows by successive single-vertex steps.

## First charge and the branch distribution

Choose a block B of d+2 vertices, with T inside B of size t. Write R=B minus T, m=|R|, U=V minus B, |U|=k-2. Select as b the Q internal edges of B touching T. All other pins are x.

For completeness, normalize operands as affine expressions in pins and preceding products. In the earliest product seeing a free selector in one operand, force that operand to a chosen bit by solving for a selector with nonzero coefficient. Replace the product by zero or the other operand, substituting globally. Earlier products do not depend on free selectors. After j steps the original b has the form Dv+h(x), D constant of rank Q-j. Fixing x, a prefix specifies an affine subspace of that dimension split in half by the next choice. Use any deterministic pivot rule. Thus uniform branch bits give a uniform original b at each fixed x, although b at different x may be correlated.

The process cannot stall. Otherwise the output slopes in the remaining v would be constant. At x=0 no clique is possible, so these slopes vanish. For any selected edge e, take x to be the nonselected edges of the complete graph on U and the endpoints of e, with all others absent. Every k-clique needs an exterior vertex whose closed neighborhood is exactly that set. Either endpoint's output is b_e. A nonzero row of D contradicts vanishing slopes.

## Keep the deleted vertices visible until the last step

For each u in T define a separate test point x(u). Make U complete, join all U to u and all U to R, leave R independent and all other nonselected edges absent. A k-clique must use U vertices since |B|<k. No other T vertex can then participate. At most one R vertex can participate. Consequently a witness consists of all U, u and one R neighbor of u. The u membership output is the OR of the m selectors from u to R. All other T outputs vanish.

Under uniform branch choices this test fails with probability 2^{-m}. A common branch passes at least t-floor(t/2^m) tests by averaging. No independence across tests is assumed.

Find such a branch deterministically. At each prefix and for each x(u), use the current affine fibre of b. Intersection with the m zero equations for the u-to-R edges is empty or has a dimension computed by elimination. Its relative size is the conditional failure probability. Choose the child with smaller total conditional expected failures. This requires only polynomially many evaluations and linear systems with polynomial bit lengths. It never enumerates all branch strings.

For a passed test vary every edge inside U union {u}, holding the other x pins fixed as in the test. Even though b now changes with x, a missing edge inside this set precludes a witness by the same counting argument. At the all-ones point the test passes. Hence the surviving u output restricts to AND of binom(k-1,2) independent pins, and every other T output is zero on that cube. Every nonempty parity of passed outputs has at least this degree. This argument does not require fixed selector values away from the test point.

## Second charge without functional rank computation

Now zero every nonselected edge touching T. Whatever the substituted selectors compute, a T vertex has degree at most d+1<k-1. Every T output vanishes. The outside graph is unrestricted and projecting away T gives a valid answer.

Before this final restriction, the passed outputs were independent modulo affine functions. Their affine expressions in remaining product wires therefore have independent product coefficient rows. After restriction these same expressions are certified zero identities. Row-reduce from the latest product column backwards. Each pivot product can be replaced by an affine combination of earlier wires and inputs. Substitute in topological order, retaining the product labels until the replacements are recorded. This removes one distinct surviving AND per passed test with no new products. The high-degree thresholds count these directions once.

For t=1 the test always can be passed. Repeating t times gives increments d-i+2 for i=0,...,t-1, summing to Q+t. The slack condition only improves. The simultaneous argument additionally exhibits a common branch with t independent high-degree outputs when t<2^m.

## Compatibility with earlier affine losses

If p independent equations on b with affine offsets in x are applied first, let L count gates actually pruned before the pivot phase. At x(u) let f_u be the fraction of that initial fibre with all u-to-R selectors zero. The same proof gives total savings at least

$$
L+Q-p+t-\left\lfloor\sum_{u\in T}f_u\right\rfloor .
$$

The coordinate groups are disjoint. If a_u is the deficiency from m of the dimension of the projection of the common direction space onto group u, then sum a_u <= p by subadditivity of dimension over disjoint coordinates including the leftover pins. Thus f_u <= 2^{a_u-m}. In particular p<m-log_2(t) suffices to keep all t outputs. Actual fibre checks may do better. Functional pruning is not presumed efficient. The unsliced result and the transformation after any explicitly supplied correct pruning are polynomial time.

## Scope

For n=3l, k=2l and even l>=4, take t=l/2 then project l universal vertices. Each universal removal lowers k by one and discarding its output is valid even when it was omitted. This yields S(3l,2l)>=S(3l/2,l)+3l²/8+5l/4. The new linear increment is real but the dyadic sum is still quadratic in l, linear in adjacency length. No divergence, unrestricted separation or oracle barrier escape follows.
