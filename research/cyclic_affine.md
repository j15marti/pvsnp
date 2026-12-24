# Cyclic YES graphs under adaptive affine restrictions

Unconditional restricted theorem for the [clocked population](population.md). No separation claim.

## Graph

Take b >= 2 with 3 not dividing b. Work over GF(2). Use b independent sets of 16 vertices each labeled (s,x,y), with s a two-bit state and x,y bits. Add a clique of 29b core vertices. Thus the threshold on 45b vertices is 30b. Two distinct designated core vertices test x and y respectively, by adjacency exactly for agreement with the corresponding bits of the input pair (X_i,Y_i) at position i. Other core edges to groups are present. Between groups allow all edges subject to every applicable cyclic successor condition

$$s_{i+1}=A s_i+ (x_i y_i,0),\qquad A(a,c)=(c,a+c).$$

For b=2 impose both directions. Graph pins are affine in the 2b input bits. Every threshold clique must take the whole core and one vertex per group. The cycle closes uniquely since A has order three and I+A^b is invertible. The first coordinate of each state difference gives the product X_i Y_i. Read state bits by XOR of membership indicators with the corresponding label bit set. This defines b decoded predictions even on malformed membership strings. Charge any conversion to membership. Validity implies all predictions correct.

## Sharp bound for decoded predictions

Use uniform input bits. For any candidate on any nonempty affine restriction H of codimension q, let r be the dimension of the span of its b decoded functions modulo affine functions on H. Arbitrary sharing and cancellations are allowed. Then

$$\Pr[\text{valid}\mid H]\le (3/4)^{\max(0,b-q-r)}.$$

Solve the q independent equations for q pivot bits. At least b-q pairs have both bits free. On these intact indices the coefficient vectors whose prediction parity is affine form a space C of dimension d at least b-q-r, by rank-nullity. Correctness requires every parity in C to match the corresponding product parity. Average the equality characters over C. For a coefficient vector of weight w the absolute expectation is at most 2 to the power minus w. Indeed the free bits are independent and a two-bit product plus any affine form has bias of magnitude 1/2. Remaining free variables contribute at most one. Project C bijectively to d information coordinates by choosing independent columns of a generator matrix. Weight cannot increase under projection, so the average is bounded by

$$2^{-d}\sum_{j=0}^d {d\choose j}2^{-j}=(3/4)^d.$$

For decoded prediction alone equality is possible for q+r <= b. Fix q first factors to zero, compute r other products and predict zero elsewhere. This example makes no assertion about encoding the entire clique at that cost.

## Adaptive populations and persistence

Each solver may use its own adaptive parity decision tree with arbitrary leaf computations. For leaf H use the bound above weighted by its probability 2 to the power minus q. Sum over leaves and candidates. If the sum is below one there is a common failure. In particular fewer than 2n candidates at graph bit length n all fail together with probability above one half if each leaf has b-q-r at least ceil(log base 4/3 of 4n).

More strongly, for any further common affine restriction of codimension t, every surviving leaf has intersection of ambient codimension at most q+t and its semantic rank cannot increase. Thus subtracting t from the uniform deficit still suffices inside every such restriction. This preserves existence, not individual failures. For a variable deficit use conditional leaf weights. No efficient method to compute semantic ranks is assumed.

## Limitation and checks

A fixed program reads the pins, computes b products, solves the two-bit closure equation and propagates states. Its decoded rank is b since any nonempty parity of independent products is nonaffine. It can also reveal b first factors, leaving affine decoded outputs. Hence the bound cannot exclude the unrestricted population. A common failure on this labeled slice is impossible for sufficiently large polynomial clocks.

Finite check of unique closure for 17,680 inputs (b = 2,4,5,7), reproducible with Python 3.

```python
from itertools import product
for b in (2,4,5,7):
    for u in product(range(2), repeat=2*b):
        count = 0
        for start in product(range(2), repeat=2):
            a,c = start
            for i in range(b):
                a,c = c ^ (u[2*i] & u[2*i+1]), a ^ c
            count += (a,c) == start
        assert count == 1
```
