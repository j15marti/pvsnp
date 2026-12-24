# GCR-7 | Sharp cost of adaptive overwrite corrections

Scoped unconditional result, 23 December 2026. P versus NP remains open.

## Problem and accounting

Fix n Boolean data pins x. A mask A requests the function
$q_A(x)=\prod_{i\in A}x_i$, with empty product one. These are the corrections from the zero mask of
$F(x,a)=(\bigvee_i a_i)\land\bigwedge_i(\neg a_i\lor x_i)$
for nonempty masks. GCR-7 can encode this as a forced bit by a Boolean gate template with shifted Boolean values and a constant number of constraints per gate. If the external comparison is used, set its four entries to 1, 2, 1, 1+F. This slice has a unique gate trace and is easy. Its uniform circuit uses at most $3n-1$ AND gates including the nonempty check.

A request is for a function valid on **all** x. Each new circuit may reuse any old wire. After seeing the whole current DAG an adversary chooses the next mask. Free operations are constants, XOR, fan-out and choosing a specialized circuit for a known mask. Cost counts every new binary AND, including preprocessing and repairs. Replacing the DAG does not refund earlier work. This measures cumulative construction, not minimum cost of a final redesign with advance knowledge. It is not a game on one fixed numerical x. Query descriptions, finding a challenge, affine operations and routing are outside this metric. It is not the full canonical ledger.

## Theorem

For fixed real $a>0$ and $L=\lfloor n^a\rfloor$, the minimum worst-case cumulative cost of L successive correct responses is
$$
 (1+o(1))\frac{Ln}{\log_2 L}.
$$
The lower bound holds even for distinct nonempty masks of size $\lfloor n/2\rfloor$. The upper bound handles all masks.

### Forward construction

Take blocks of $b=\lfloor\log_2 L\rfloor$ data pins, for sufficiently large n. Precompute all products within each block. Each nonsingleton product costs one new AND by extending a shorter product. With $h=\lceil n/b\rceil$ blocks the total is at most
$$ h2^b + L(h-1). $$
To make preprocessing lower order, instead take
$b=\lfloor\log_2 L-2\log_2\log_2 L\rfloor$.
Then $2^b=o(L)$ and $b\sim\log_2 L$. This gives the stated leading constant. Each requested product is an AND of at most h stored products.

### Backward adversary

With K cumulative ANDs, every retained function lies in the affine span of the n inputs and K AND outputs. Even deleted outputs can be granted back. Treat these $M=n+K$ generators as formal Boolean variables. With t extra ANDs, output degree in the generators is at most $t+1$. To see this, eliminate the first AND, replacing its output by a fresh variable. Induction gives degree at most t in the enlarged input list. Substitution of the first product increases degree by at most one because the polynomial is multilinear. The base case is affine.

Consequently the recoverable functions span dimension at most
$$ B(M,t+1)=\sum_{j=0}^{t+1}{M\choose j}. $$
Substitution of actual generator functions is linear on this space. Distinct subset products are independent by the triangular evaluation matrix $[A\subseteq X]$ ordered by cardinality. Only B of them can be recovered this cheaply. This is a dimension argument, independent of access order.

Stop charging as soon as $K\ge Ln/\log_2 L$. Until then use $M\le n+Ln/\log_2 L$. Fix any $0<\eta<1$ and set $k=\lfloor(1-\eta)n/\log_2 L\rfloor$. Using $B(M,k)\le(eM/k)^k$ (expand $(1+k/M)^M$), we get
$$
 \log_2 B(M,k)\le k(\log_2 L+O_\eta(1))\le (1-\eta/2)n
$$
for sufficiently large n. But there are at least $2^n/(n+1)$ middle-layer products. Even after excluding L old masks, one remains outside the span. Choose the first such mask in lexicographic order. It requires at least k new ANDs. If the stop threshold is never reached the total is at least Lk. Letting eta tend to zero proves the claim. Span testing by truth tables suffices for existence and is not claimed efficient.

### Repairs and a compact challenge distribution

The same count bounds the conditional probability that a fresh uniform middle-layer mask is cheap by
$$ 2^{(1-\eta/2)n}/(2^n/(n+1)-L) $$
before stopping. A union bound over L gives the same asymptotic lower bound with high probability for any fixed exact online strategy independent of future masks. This does not give a single sequence hard for all strategies. If an answer is incorrect some x witnesses it, and direct evaluation verifies the error. This does not force errors on one common x across rounds.

## Static obstruction

Even the middle layer has a cheap aggregate. OR over all size-k masks is exactly the predicate that x has weight at least k. A binary counter and comparison suffice. The mixed correction term in a product gate is therefore not independently chargeable for every counterfactual mask. A static solver can avoid all individual reports. A polynomial number of explicit requests also has the elementary O(Ln) AND upper bound. No nonrelativizing or nonalgebrizing separation follows.

Related project controls are [the coupled overwrite](gcr62_overwrite.md) and [the grid audit](grid7.md). For context compare [bit-probe membership](https://arxiv.org/abs/1504.02035), a different cost model. No priority claim.
