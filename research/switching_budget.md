# Switching coordinates and a cumulative budget for compact GCR-7 search

Unconditional structural results. No separation or priority claim. See [vertex rank](vertex_rank.md). All ranks are over F2 with free affine operations, arbitrary reuse and binary ANDs. A minimum circuit has independent products modulo affines by removing the earliest dependence. On a restriction one can prune to its remaining nonlinear rank in topological order.

## 1. One redundant vertex hides all single-star losses

This uses the standard [Seidel switching](https://mathworld.wolfram.com/SwitchingClass.html) invariance of triangle parities. On a graph x with vertices 0,...,n decode an n-vertex graph by

$$
y_{ij}=x_{ij}+x_{0i}+x_{0j},\quad 1\le i<j\le n.
$$

The kernel consists of cuts x_ij=a_i+a_j (take a_0=0). Fix every edge incident to any one vertex to arbitrary constants. The remaining map to y is an affine bijection. Indeed the free dimension is right and any cut vanishing on a star vanishes everywhere. This even works for any spanning tree in place of a star by connectivity.

Lift any compact selector problem on y to x, asking for the same answer on the decoded graph. Its minimum size is identical by composition in both directions. **Every** minimum lifted circuit loses zero nonlinear rank on **every** fixed spanning-tree assignment. Otherwise pruning and composing with the affine inverse would beat the minimum. For the specific circuit obtained by composing a minimum original circuit with the decoder, every degree-filtered rank is preserved too, since affine maps with affine sections preserve degree. The decoder takes no ANDs and O(n²) XORs.

For half-clique this retains NP-completeness of the decoded decision task. It uses n extra bits and is not ordinary clique on x. It rules out a representation-independent cost of resilience beyond solving the underlying task. It does not give a cheap algorithm for clique.

For an explicit cheap comparison use AND of all decoded bits. It has degree D=binom(n,2) and a minimum D-1 product chain. The degree bound follows by eliminating the last product using a fresh variable in the remaining output expression, then working backwards. Substituting an affine-by-affine product for a bit raises multilinear degree by at most one. Thus maximum decoded degree and zero loss coexist at linear cost. Even raw AND of all edges admits a minimum circuit with bounded normalized aggregate loss. Test y=all ones and then x_0i=1 for all i by one product chain (these are invertible coordinates and raw all ones maps to all ones). After any star fixing the first D-1 products stay independent. At most n of D+n-1 directions are lost per star, giving normalized sum at most n(n+1)/(D+n-1).

## 2. An exact native test after a second deletion

In the lift fix star 0 to zero. Then x_ij=y_ij. Fixing star v to zero as well is now precisely native deletion of v. In the composed circuit the second marginal loss is exactly the original loss for v, although either star alone loses nothing. No subadditivity bound by the two individual losses is possible even for compact selection (a membership coordinate is nonlinear by isolating a k-set through v and vanishes on deletion).

On an ordinary n-vertex graph write V for the span of gates modulo affine functions. Let I be its intersection with classes having a switching-invariant representative, i.e. a function of the triangle coordinates. The restriction kernel K_v for each star fixing intersects I trivially by the affine bijection. Therefore every loss is at most dim V - dim I. The reverse implication fails for general spaces. For example a single product of two disjoint edge bits has no invariant representative modulo affine (switch one endpoint to obtain a nonconstant difference), yet survives deletion away from the four endpoints.

For the native compact selector, at least n-1 dimensions lie outside I in the quotient sense for 3<=k<=n-2 with even k. Every nonconstant coefficient vector on the membership outputs gives a parity taking value one on some isolated k-set by exchanging one element. Switch a single vertex of this set against the rest of the graph. The vertex loses every edge to the other clique vertices and gains edges only to the independent exterior, so no k-clique remains. The parity changes. Its switching difference is zero on the empty graph since a star is also NO. Thus that difference is nonconstant, excluding even an invariant plus affine representation. The all-ones parity vanishes. These n-1 directions alone only guarantee one lost output dimension per deleted vertex.

## 3. Charge all scales with zero conversion cost

Use compact search returning **any clique of size at least k**, all zeros on NO. This variant is polynomially equivalent to exact-k search by truncation, and directly suffices for decision. Define S(n,k) as its minimum AND count. A zero star sends (n,k) to (n-1,k). An all-one star sends it to (n-1,k-1). Dropping the vertex's output is always sufficient, even if the solver omitted the universal vertex. The latter reduction could require truncation for exact-k output. Both maps preserve NO and need no ANDs.

At each state and minimum circuit let L_b be the sum of nonlinear rank losses over vertices for star value b, divided by S. Choose the best vertex of the requested type. For the resulting next state,

$$
S_{\rm next}\le S(1-L_b/n),\qquad
\log(S/S_{\rm next})\ge L_b/n.
$$

Logs are natural and states have positive complexity. Start at (3l,2l), l a power of two. Take l/2 zero steps and l one steps in any order to reach (3l/2,l). At each step one may re-minimize and choose the circuit maximizing the requested score. These are finite choices since the function space is finite. Repeat to fixed base l=4.

For each block let B_l be the maximum sum of L_b/n over paths with those quotas. Then

$$
\sum_{j=3}^r B_{2^j}\le \log S(3\cdot 2^r,2\cdot 2^r)-\log S(12,8).
$$

A polynomial upper bound forces the left side to be O(r). Unbounded prefix averages along a subsequence suffice for a superpolynomial lower bound. Pointwise divergence at every state or even every block is unnecessary. Conversely, under polynomial size, for any fixed threshold T the fraction of blocks through r with score above T is O(1/T). This controls every admissible path on low-score blocks. The budget is necessary, not a proof that the scores grow.

An exact accounting refinement uses the best actual vertex loss D at each step. The difference S-D-S_next is nonnegative. It measures the saving still possible by redesign after pruning. A small restriction loss gives no upper bound on this saving. Any attempt to deduce expensive resilience must control the native witness relation or this redesign term. The lifted example alone cannot settle either.
