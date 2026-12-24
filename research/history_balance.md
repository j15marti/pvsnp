# GCR-7 | Recovering the last coordinate and counting biased parities

24 December 2026. Scoped unconditional results. [Checks](check_history_balance.py).
P versus NP remains open. Compare the symbolic elimination in
[U3706](overwrite_cube.md) and the [half-clique restriction](repair_split.md).
We prove the needed elimination facts directly. For the background connection
between parity trees, granularity and multiplicative complexity see
[Chistopolskaya and Podolskii](https://arxiv.org/abs/1810.08668).

## Model

Use three m-bit registers F,w,u with m at least two. All vector arithmetic
is over the two-element field. Let A be a permutation, J=A(F) dot w, and
Q(F,w) any m-bit function. Consider the exposed Boolean answer

    H(F,w,u) = J(F,w) AND [u = Q(F,w)].

On J=1 there is exactly one completion. There are
N=(2^m-1)2^(m-1) eligible pairs. This is the complete shared-query case:
for A(F) nonzero, multiply it by the m elements of a fixed field basis
in GF(2^m). The resulting vectors form a basis, so testing that all their
dot products with u+Q vanish implements equality. J removes the zero case.
For polynomial-size A,Q this can be encoded by simultaneous Boolean gate
constraints with a forced output in GCR-7. The mixed query gadget g p q
at zero with the two unit shifts returns g in its mixed bit. All bounds
here concern exposed pins, with no cost-preserving transfer asserted for
a serialized instance. No efficient Q is needed for the circuit lemmas.

Count s binary ANDs in a fixed DAG with free affine operations, arbitrary
sharing, cancellation and retention. No precomputed advice functions of
the pins are free.

## 1. Two completions for one residual evaluation

For each fixed string p of m-1 bits one can compile a predictor with
at most s-m ANDs. For every eligible pair at least one p succeeds.
Thus a uniform random p gives pointwise success at least 2^(1-m). This is a
distribution over compiled circuits. An interpreter can compile a sampled
path in polynomial time in circuit description length. We do not charge
that interpreter as an s-m gate circuit with random input pins.

Proof. Keep free coordinates z of u. At each step write the original u as
Bz+d with B a constant full-column-rank matrix and d affine in preserved
pins and retained earlier wires independent of z. Take the earliest AND
having an operand syntactically involving z after affine simplification.
Such an operand is a nonzero linear form in z plus an affine combination
of preserved pins and earlier wires. Set it to the next history bit and
solve for one coordinate. Replace the AND everywhere by zero or its other
operand. This maintains the stated representation by affine substitution
and saves one gate even with unbounded fan-out. Keep all earlier wires
needed for reconstruction. Use fixed syntactic choices depending only on
the path. If no AND touches z the output is affine in z with constant
linear part. That part vanishes by taking A(F)=0. With any free coordinate
left, injectivity and unique completion then force the output identically
zero. Pad such branches by arbitrary coordinate splits and return a dummy
answer. At least one accepting path exists, hence s is at least m.

After p, the last split gives original candidates U0 and U1=U0+v,
where v is a fixed nonzero vector, since the last coordinate has coefficient
one in the splitting operand. Compile only child zero, retaining the earlier
wires for U0. Its output G0 is exactly H(F,w,U0). Return

    U0 + (1 + G0) v.

This costs no further AND since v is constant. On unpadded prefixes it is correct exactly when
the unique eligible completion lies in this prefix. For fixed F,w the splits
partition all u bijectively, proving the claim. Dummy answers on padded prefixes can only improve the lower bound.

In particular, if every predictor of this size has average success at most
(1+epsilon) times 2^(1-m) under uniform eligible inputs, every prefix
count is at most (1+epsilon) N / 2^(m-1). This follows because each
prefix is covered by its own predictor. The total variation distance
of the prefix law from uniform is at most epsilon by summing positive
excesses. The next split up need not have constant difference between
its two recovered answers. Even for a constant candidate difference one
needs to know whether a whole child contains a solution. The selected
answer alone does not supply that flag.

## 2. A basis-independent count

For a Boolean circuit on n bits with a ANDs its accepting count is
divisible by 2^max(0,n-a-1). Indeed branch on a nonconstant affine
operand of the first remaining AND, simplifying constant gates directly.
At depth at most a the affine output accepts zero, half or all of an
affine space of dimension at least n-a. Applying this to H gives s >= 2m.

Write s=2m+c with 0 <= c < m. Let N_b count eligible pairs whose correct
completion has history b. Every full child has 2m inputs and at most s-m
ANDs or is empty. Thus each N_b is a multiple of D=2^(m-1-c).
The same divisor holds at every prefix by summation. In particular
N/D=2^c(2^m-1).

For a nonzero mask v call it biased if the sum of N_b times
(-1)^(v dot b) is nonzero. Every (c+1)-dimensional mask subspace
contains a biased mask. Otherwise its basis measurements are jointly
uniform by Fourier inversion, requiring 2^(c+1) to divide N/D.
Take a maximal linear subspace avoiding biased masks, of dimension
d <= c. Every other coset contains a biased mask since adjoining a
coset representative adds precisely that coset. Consequently

    number of biased masks >= 2^(m-c)-1.

This holds in every invertible linear basis, with no claim that rebasing
permits gate elimination in the new order. In any chosen c+1 independent
measurements every cell count is a multiple of D and the mean in units
of D is (2^m-1)/2. Some cell therefore exceeds the mean by at least D/2.
This is an existence guarantee and gives no efficient search for that cell.

## 3. Sharpness for the supplied DAG and elimination order

For 0 <= c <= floor(m/2) use A=Q=identity on F. Split F,u,w into low
blocks of m-c bits and high blocks of c bits. Let r be the first c low
bits of w. Implement equality by m affine tests conjoined into the
output with m ANDs. The other factor is

    u_low dot w_low + u_high dot r + u_high dot (w_high + r).

This uses m+c ANDs and equals u dot w. Take low products first, splitting
on u_low. Next take the r products, splitting on u_high if the low history
is nonzero and on u_high+r otherwise. The latter is a valid operand
rewrite since ab=(a+b)b+b on bits. Keep the indicated syntactic order.
The two high products per coordinate can be merged in an optimized
implementation. We measure the supplied DAG, and do not assert minimum
complexity 2m+c for this example.

For nonzero low history, F is fixed and there are 2^(m-1) choices of w.
For zero low history, each nonzero high F allows 2^(c-1) high w choices
when c>0, fixes r given the history, and leaves m-2c low bits free.
Hence

    N_b = 2^(m-1) - D [b_low = 0].

For c=0 the zero history is empty, giving the same formula. The nonzero
biased masks are exactly those supported in the low block. Each has
absolute normalized bias 1/(2^m-1). Thus exponentially many biased
masks can coexist with exponentially small bias and a trivial perfect
predictor F. This also gives a sharp count for c=0 on an optimal DAG.

## 4. Limit of recursive charging

At depth k with nonzero accepting count W the weight argument yields
s >= k + (3m-k-1-v2(W)) = 3m-1-v2(W), where v2 is the exponent of two.
Taking the strongest such inequality cannot exceed 3m-1. Adding the
inequalities would repeatedly count shared gates. A recursive extension
needs a jointly cheap acceptance flag or a separate lower bound on the
cost of producing those flags with all previous intermediates available.
No superpolynomial, nonrelativizing or nonalgebrizing separation follows.
