# GCR-7 half-clique: masking the residuals on a full-rank slice

24 December 2026. Unconditional obstruction to local recovery. No separation or polynomial algorithm for unrestricted half-clique is claimed.

## Template and comparison class

For even n at least four, k=n/2, let H(G,X) ask whether the active vertices X of a simple graph G contain a k-clique. The exposed inputs are adjacency and activation bits. A GCR-7 witness chooses k distinct active vertices and checks every pair. Use Boolean menus and Boolean constraint gadgets with each exposed parameter copied or affinely pinned. No extra encoding pins supply nonlinear advice. The full problem is NP-complete. For a CLIQUE threshold t on m vertices, add m-2t universal vertices forming a clique if 2t<m, or 2t-m isolated vertices if 2t>m. Set all vertices active. The resulting half threshold gives the original test (handle trivial thresholds separately).

Let C be **any** exact circuit on this template. Use fan-in two AND, XOR, constants and fan-out. A recovery circuit for a fixed mask can use the original pins and every wire on the baseline run as free features, with XOR free. It must work as a function of X. Additional ANDs count. Recomputations on changed graphs are charged. The mask-specific circuit may be chosen for free.

## Guard construction

There is an equivalent C' obtained by adding O(n²) gates, with the following property simultaneously for every fixed baseline graph G. Put U={X: |X|=k} and b=[X in U]. Compute b by counting. Feed C the pins (1+b)G and (1+b)X over F2. If b=0 return that answer. If b=1 return
$$
 \prod_{i<j}(1+X_i X_j(1+G_{ij})).
$$
On U the only possible witness set is X itself. Thus the construction is exact. On U all internal wires in the copy of C are constant functions of X, however large C may be. Only O(n²) potentially nonconstant features remain, including the input and the guard. The same argument works if the baseline graph is computed from X by an O(n²)-gate circuit, including those wires in the count. The wrapper has O(n²) extra canonical ledger cost under bounded fan-in. No unused wire is required.

## Exponentially many corrections remain expensive

Write R=binom(n,k). For each k-set A let G_A have exactly the edges of the clique on A. On U, H(G_A,X) is the unit vector e_A. For a fixed baseline let v be its answer vector on U. The correction rows are e_A+v. Their rank is R for even weight v and R-1 for odd weight v. Indeed a dependence with coefficient vector c requires c=(sum c_i)v. This also shows that any subcollection of h rows has rank at least h-1.

For t new AND gates the dimension of available outputs on U is at most
$$
 B(M,t+1)=\sum_{j=0}^{t+1}\binom Mj,\qquad M=O(n^2).
$$
Treat the features as formal bits. Eliminating the first product by a new variable and substituting back raises multilinear degree by at most one, so the degree is at most t+1. Substitution of the actual features is linear on this polynomial space. See [the adaptive note](adaptive_products.md) for details. Consequently at most B+1 of the **individual** mask corrections can be recovered at this cost, even if the required recovery domain is only U. The bound applies a fortiori to full-domain recovery. The original mask answers have the same bound without the +1.

Fix 0<epsilon<1 and t=floor((1-epsilon)n/log₂ n). The binomial bound with an O(n²) padded feature list gives
$$
 \log_2 B \le (t+1)\log_2(eM/(t+1))\le(1-\epsilon+o(1))n.
$$
Since R is at least 2^n/(n+1), all but an exponentially small fraction of the masks cost more than t. In particular the dimension of corrections recoverable with o(n/log n) ANDs is at most 2^o(n) **regardless of the original solver size**. Uniformly random A exposes an expensive correction with high probability for each fixed wrapped solver and baseline. This is not a prediction error.

The leading constant is sharp for this wrapper class. Add a block table of all products within blocks of floor(log₂ n) bits, costing O(n²/log n) ANDs. These products can be used in the guard by testing that each block's active set equals one of its listed patterns (derive exact pattern indicators by a binary decision tree or the subset transform), and computing weight from the matched patterns. More explicitly, replace each X_i supplied to the weight counter by the XOR of the exact pattern indicators having bit i set, using the superset XOR transform of the product table. This takes O(n²) total gates and makes the products available without dangling outputs. For each A multiply its local products in at most ceil(n/floor(log₂ n))-1 ANDs, then XOR the retained baseline answer. This works on all X. This is an existence statement for a representation, not a claim of optimality of the guard among all possible ledger sizes.

## Consequence for the proposed dichotomy

The claim that **every** correct solver admits cheap recovery of exponentially many of these masks is false, even for very large solvers. The disjunction 'superpolynomial size or cheap recovery' survives logically. Applying it to wrapped circuits would already prove the superpolynomial lower bound because the wrapper excludes cheap recovery at any size. Conversely a superpolynomial lower bound implies the disjunction. Thus the disjunction alone has not simplified the nonuniform lower-bound obligation. A result only about exactly minimum circuits would require a separate argument. The obstruction also survives any polynomial number of baseline executions with fixed graphs, with the leading constant adjusted for the larger polynomial feature count.

The slice extends to |X| at most k+c log₂ n for fixed positive c. Below k reject. Otherwise choose any missing edge in the active graph and branch on deleting one endpoint, to depth |X|-k. Accept when the remaining graph is complete with at least k vertices. Any clique must omit one endpoint, so this is exact and has polynomial circuit size by unrolling. Guarding this larger domain still leaves U available for the lower bound, now with a polynomial feature count. The hard general case can be confined to larger excess. This does not show hardness for any particular excess.

Background on the measure: [Find and Boyar, Multiplicative Complexity of Vector Valued Boolean Functions](https://arxiv.org/abs/1407.6169). No priority claim.
