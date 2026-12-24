# GCR-7 | A late mask forces an additive cost above output rank

Unconditional symbolic two-stage result, 24 December 2026. Combines [bounded state cuts](repeated_witness_cut.md) with [adaptive products](adaptive_products.md). No separation or priority claim.

## Task

On free data u of n bits and x of k bits, retain s arbitrary Boolean functions of (u,x) before a mask A is given. A fixed mask then requests the vector

$$Y_{A,i}=Q_A(u)x_i,\qquad Q_A=\prod_{j\in A}u_j,\quad 1\le i\le k.$$

Use binary ANDs with arbitrary free affine maps and fan-out. Charge only fresh ANDs in the continuation, even granting free specialization of its entire circuit to A. It must work for all (u,x). A bad mask depends on the preprocessing functions, independent of the numerical data. No uncharged data-dependent choice of specialized code is allowed.

For fixed A, each output equivalence is a Boolean conjunction encoded by implications and one reverse clause on shifted GCR pins, with growing clause width. For one indexed bounded-width template, pin mask bits a and use gates for the factors (NOT a_j OR u_j), their product and the k outputs. The lower bound applies to requested outputs and hence complete gate witnesses. The matching upper bound concerns the vector alone or the direct fixed-mask encoding. It need not return intermediate wires of a prescribed indexed template.

## The bound

Set $R=\binom n{\lfloor n/2\rfloor}$ and $B(M,d)=\sum_{j=0}^d\binom Mj$. For any fixed preprocessing and integer d >= 1, at most

$$k B(n+s,d)$$

middle-layer masks admit a correct continuation with fewer than k+d-1 products.

**Backward test.** For each unit vector x=e_i, restrict the s retained functions to this slice. Degree at most d in these functions and the n raw u pins spans dimension at most B(n+s,d), by multilinearizing the formal generators and then substituting. At most that many distinct Q_A can belong to this span, by independence of square-free monomials. Discard the union of these exceptional masks over the k slices.

For every remaining A the k-dimensional target span intersects the degree-d space on the full generators (u,x,cache) only at zero. Indeed any nonzero target combination restricts on some unit slice to Q_A. Restriction substitutes constants for x and preserves the formal degree bound. The cache may mix both banks arbitrarily.

**Forward charge.** The first d-1 fresh ANDs and all free affine signals generated up to that point belong to the degree-d space. With j products the formal degree is at most j+1 by eliminating the last product as a fresh bit, multilinearizing, and substituting its two affine operands. Equivalently eliminate the first product, induct on the remaining j-1, and substitute back once. A circuit stopping before d products cannot succeed. In the quotient by the degree-d space the required outputs still have rank k. Each later AND contributes at most one dimension. This gives t >= k+d-1.

## Sharp scale with excess memory

Let s=floor(n^a) for fixed a>1 and k be positive and polynomially bounded. For any fixed epsilon in (0,1) take
$d=\lfloor(1-\epsilon)n/((a-1)\log_2 n)\rfloor$.
Then $\log_2 B(n+s,d)\le d\log_2(e(n+s)/d)\le(1-\epsilon+o(1))n$. Since $R\ge 2^n/(n+1)$, an exponentially small fraction of masks is exceptional.

Conversely partition u into blocks of $b=\lfloor\log_2(s/n)\rfloor$ bits, with a possibly shorter last block. Precompute all nonsingleton products inside each block, at most $\lceil n/b\rceil 2^b\le s$ for large n. Each mask takes at most $\lceil n/b\rceil-1$ fresh products to combine the block answers and k more for the outputs. Thus the minimum worst-case fresh cost is

$$ k+(1+o(1))\frac{n}{(a-1)\log_2 n}. $$

The asymptotic applies to the excess over k. The precomputation itself can use one AND per stored product. For n=k=1024 and s=n squared, d=65 gives $1024 B(n+s,65)\le R/1024$, hence at least 1088 fresh ANDs for at least 1023/1024 of masks. Blocks of size 13 use at most 79(8192-14) cache bits and give at most 1102 fresh ANDs.

## Algorithm and circuit implications

An indexed fixed-clock circuit with this data-only cut and a mask supplied later must have at least k+d-1 AND occurrences downstream whenever the exceptional bound is below R. Fixing a hard mask gives the continuation above. All bypass signals depending on data beyond raw pins must be included in s. At P AND sites per synchronous tick including routing and memory access, T downstream ticks satisfy PT >= k+d-1. A shared product gets one prime ID per occurrence. Do not add hardware cost to unrolled gate count.

For a fixed sequence of earlier masks, the same proof applies if the resulting retained state is a function of the raw data. A fresh uniform mask has the same conditional exceptional bound. This statement concerns symbolic continuations, without any claim about failure probability on random numerical inputs.

If the mask is known before preprocessing, k cached outputs suffice. If all pins arrive together the indexed template has a linear circuit using at most 2n+k-1 ANDs. Even arbitrary new masks can be answered by that circuit. Hence neither compulsory superpolynomial restoration nor a compact historical NO proof follows. See also [vector multiplicative complexity](https://arxiv.org/abs/1407.6169).
