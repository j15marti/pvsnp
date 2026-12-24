# GCR-7 | Single-output compatibility and a half-clique restriction

24 December 2026. Unconditional circuit statements for exposed Boolean pins.
P versus NP remains open. [Finite controls](check_repair_split.py).
This extends the [adaptive product](adaptive_products.md) discussion to one
static decision and tests the [reversible guard](reversible_guard.md)
objection that high rank can live entirely on an easy restriction.

## What is charged

Use XOR, constants, and binary AND. MC counts AND gates with arbitrary
depth, fan-out, and cancellation. Values can be retained indefinitely.
Separately consider a two-bank interface. Each side can preprocess its own
pins arbitrarily, exposing at most q Boolean features per side (including
any raw pins crossing the interface). The joint circuit has free XOR and
binary AND depth h. Local preprocessing costs are omitted only from this
depth measure. All upper constructions below use polynomial preprocessing
for fixed exponents. A general DAG admits such a cut by putting the maximal
one-sided calculations on their own sides. Downstream gates are charged even
if a later cancellation removes their semantic dependence. No timing or
unpredictability assumption is needed.

For a GCR-7 realization of a local predicate J use the four same-witness
evaluations of T(u,v)=uvJ at the origin with unit directions. The mixed
bit is J. Registers can accumulate local violations. Equivalently the
predicate may be checked directly. This gives polynomial verifier templates.
Bounds below concern the displayed variable pins with all template wiring
fixed. Transfer to an encoded solver requires an affine pin layout or
charging the input translation. Prime labels identify charged occurrences
but are never mathematical witness constraints.

## 1. A two-sided degree cut for a single answer

Write r for the GF(2) rank of the matrix of one answer over the two banks.
For h at least one put t=2^(h-1) and B(q,t)=sum_{i=0}^t binom(q,i),
using zero outside the binomial range. Then

$$
r \\le B(q,t)+B(q,t-1).
$$

Indeed the output polynomial in the formal feature pins has degree at most
2t, by induction on AND depth. Multilinear reduction cannot increase it.
Group monomials with left degree at most t by their left monomial.
Each group contributes a rank-one matrix at most. In all remaining
monomials the right degree is at most t-1. Group those by the right monomial.
Substitution of arbitrary features preserves the decomposition. At depth
zero the rank is at most two. This proof does not assume that individual
residuals appear on wires.

## 2. Original overlapping repairs: tight depth scale

For n bits and d=ceil(log2 n)<n, let C_S(X) be the XOR of the full product
and the product excluding S, for every d-subset S. Ask for equality of
the two complete profiles C(X), C(Y) with just one output bit.

If the zero set Z is nonempty and has size at most d, the successful
repairs are exactly the d-sets containing Z. Their intersection recovers Z
since d<n. All other zero sets give the zero profile. Hence there are

$$
L=1+\\sum_{j=1}^d {n \\choose j}
$$

profiles. The equality matrix has rank exactly L over GF(2): one
representative per class gives an identity minor, and duplicate rows
cannot increase rank. This gives a *scalar* rank bound for simultaneous
compatibility, even when the solver never produces the correction vector.

For q at most n^k, fixed k>0, the cut gives
t >= (1-o(1)) log2(L)/(k log2 n) since r <= 2(q+1)^t.
Conversely encode the class by its ordinal among the L profiles. This
is polynomial-time by counting earlier subsets with binomial coefficients,
with one special class. Split the ceil(log2 L) bits into blocks of
b=floor(k log2 n - 2 log2 log2 n) bits for sufficiently large n.
Expose each block in one-hot form on both sides. There are
a=ceil(ceil(log2 L)/b) blocks and a*2^b <= n^k eventually.
A block equality is the XOR of matching indicator products. AND the
answers in a balanced tree, giving h <= 1+ceil(log2 a).
Thus the needed number of blocks matches the lower bound on t up to
1+o(1) before power-of-two rounding. In particular h=log2 log2 n+O(1).
The original single-answer aggregate cannot force superpolynomial size.

## 3. Build the hard problem and its competing circuit together

Take a graph F on 2l vertices, l>=2. Write B(F) for existence of an
l-clique. Set m=binom(l+2,2). With two independent m-bit banks use

$$
H(F,X,Y)=B(F)\\lor\\bigvee_{j=1}^m X_jY_j.
$$

This is a restriction of the NP-complete problem of half-clique in the
intersection of two graphs on 6l vertices. Add 2l universal clique vertices.
On the remainder take two components with no cross edges. One is F.
The other consists of an (l-2)-clique joined to l+2 leaves. For every
leaf pair j the two input graphs supply bits X_j and Y_j respectively.
Other edges are constants or copied, with F supplied on the first side
and ones on corresponding second-side pins. Deleting the universal
vertices reduces the question to an l-clique in one component. The second
component has one exactly when some leaf edge survives. This proves the
identity with only affine wiring. A single common clique witness suffices.
For a local overlap formulation require that every d-subset of the selected
3l vertices be a clique, 2<=d<=3l. Each pair extends to a d-subset, so
checking pairs verifies the entire requirement in polynomial time.

Setting Y=0 preserves arbitrary B. Half-clique is NP-complete by padding
CLIQUE (on v vertices, target k>=2): add v-2k universal clique vertices
when v>=2k, or 2k-v isolated vertices otherwise. Trivial invalid targets
can be handled separately. The special template H is itself NP-complete.

## 4. Eliminate gates and keep the unrestricted core

For every l>=2,

$$
\\boxed{\\mathrm{MC}(B)+m\\le \\mathrm{MC}(H)
\\le \\mathrm{MC}(B)+2m.}
$$

In any circuit computing H take the first AND gate with an operand
containing a remaining X variable in its affine expression in raw inputs
and preceding AND outputs. Solve that operand to zero for one such
variable and substitute globally, including the final affine readout.
The preceding products are independent of the remaining X pins.
This removes the gate without adding products. Repeat. After j eliminations
the original X equals Uu+v(F,Y) where u lists the m-j surviving coordinates,
U is a constant full-column-rank binary matrix, and v is independent of u.
Indeed each pivot variable is expressed as a constant linear combination
of surviving coordinates plus a function of F,Y computed from earlier
wires. The surviving original rows of U form an identity. Each substitution
is acyclic and the argument credits arbitrary cancellation and sharing.

If the procedure stops with u nonempty, the remaining circuit is affine
in u with constant linear coefficients. At Y=0 the result must be B(F),
so these coefficients all vanish. But take F empty and Y equal to a unit
vector selecting any surviving original coordinate. Then the output is
that very free bit, a contradiction. All m gates can therefore be removed.
Now set Y=0. The remaining circuit computes B on every F, proving the lower
bound. For the upper bound compute the m products and OR them together
with B using m more ANDs.

This is a residual-preserving gate charge for a single output, not a charge
for reporting m answers. Each removed binary product in the original
elementary ledger has three occurrence labels and four operand-role labels.
This does not imply an additive difference of minimum full-ledger costs:
the substitutions can expand XOR wiring.

## 5. Depth escape on exactly the same restriction

Fix F empty. The resulting matrix has rank 2^m-1 over GF(2). Its complement
is the m-fold tensor power of the invertible matrix with rows (1,1),(1,0).
Complementing adds an all-ones matrix of rank one, and the zero row for
X=0 yields the matching upper bound. The earlier cut with q<=m^k per side,
fixed k>1, forces

$$
t\\ge(1-o(1))\\frac{m}{(k-1)\\log_2 m}.
$$

Indeed if t>=m this is immediate. Otherwise enlarge q to floor(m^k)
and use r <= 2(eq/t)^t. Substitution at any fixed factor below the claimed
threshold yields log2 r <= (1-epsilon+o(1))m, impossible.

Conversely split the banks into blocks of floor((k-1)log2 m) bits.
For each block expose left indicators [X_block=u] and right indicators
[Y_block AND u = 0] for each local pattern u, where AND is bitwise.
The XOR of their pairwise products reports block disjointness in depth one.
Combine by balanced AND and complement. This uses at most m^k features per
side eventually, and the number of blocks matches the t lower bound before
rounding. The full H only needs one additional OR with B, whose own cost
must still be charged. Depth after separate preprocessing of the repair
banks is log2 m - log2 log2 m + O_k(1) on the empty-core restriction.

In fact any scalar function on two m-bit banks has this depth scale with
polynomial local features and **unlimited joint size**: reuse both sides'
block indicators to build each accepting input pair's indicator, then XOR
the results. This last bound may take exponential size. The disjointness
construction above uses polynomial joint size.

## 6. Why recursion stops

Parallel banks combined by OR flatten to one longer non-disjointness test.
The same elimination works for their total length M and the matching
upper bound is MC(B)+2M. In nested graph padding the vertex count grows
by a factor three per round, so the sum of the quadratic edge budgets is
quadratic in the final vertex count. In both cases the additive charge
cannot yield a superpolynomial bound. A successful recursive replacement
would have to reuse pins across levels while keeping a hard residual after
the pivots, and rule out a comparably cheap joint evaluator. Neither
rank nor the prime labels prove that. No nonrelativizing or nonalgebrizing
separation is claimed.

## Context

- [Karp, Reducibility Among Combinatorial Problems](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf)
- [Boyar, Peralta and Pochuev, multiplicative complexity](https://doi.org/10.1016/S0304-3975(99)00182-6)
- [Communication complexity notes on disjointness](https://people.seas.harvard.edu/~madhusudan/courses/Spring2016/scribe/lect10.pdf)
- [Aaronson and Wigderson, Algebrization](https://www.scottaaronson.com/papers/alg.pdf)

No priority claim for the underlying rank or degree methods.
