# GCR-7 | Charge the prefix before a complete pivot can erase the tail

24 December 2026. Unconditional on the Boolean pins below, with no priority
claim or P versus NP separation. [Finite controls](check_prefix_chain.py).
This strengthens the original [translation chain](translation_chain.md)
and the [first-address bound](address_first.md) by changing the order
of elimination. Two variants below change the wiring and are marked separately.

## 1. A single output and the original chain

Use the original chain with d positive widths m_i. B(F) is half-clique with
clique target at least two. The same witness w must be a clique and pass
z f_1=0, where
$$
Q_i=X_i^T Y_i,\quad W_i=(X_i,Y_i),\quad
L_i=(a_i+M_i(w))^T W_i,\quad
f_i=Q_i+L_i f_{i+1},\quad f_d=Q_d .
$$
The recurrence applies for i<d. Banks X_i,Y_i each have m_i bits, all
public and disjoint here. Masks are efficiently computed from w. The only
output of H is existence. At z=0 it is B on every graph. At z=1 on a graph
consisting precisely of the internal edges of one qualifying clique, that
unique witness makes H=1+f_1. All masks on this slice are known constants.
We use the same mixed test as in the original note (the XOR of first and
mixed differences is the updated bit). Explicit circuits for the verifier
are polynomial and reset gives NP-hardness. Count all banks and wiring.
Results use exposed pins, requiring affine pin layout or separate translation
accounting for other encodings.

MC counts binary ANDs with free affine maps, arbitrary depth, sharing,
fan-out and cancellations. Write S_j for the sum of widths through j.

**Theorem.**
$$
 MC(H)\ \ge\ MC(B)+\max\big(\{S_d\}\cup
 \{S_j+2m_j:1\le j<d\}\big).
$$
For d>=2 equal widths m this is (d+1)m above the unrestricted core.
For d=2 it recovers 3m. For d>=3 it improves both earlier lower bounds.
Different j give alternative proofs on the same circuit, never additive
charges across different runs.

### Elimination tool

Suppose reset returns B independently of bank Z and on legal settings
of all other pins the output is affine in Z with slope rows of rank r.
Eliminate the earliest product having a free Z bit in an affine operand,
solving that operand to zero for the bit and substituting everywhere.
Prior products are independent of surviving bank pins. Each step deletes
a product without adding products. At termination Z=Uu+v, with U constant
and containing an identity on the surviving coordinates, v independent of
u and possibly nonlinear in the rest. The residual output has constant
slope in u, necessarily zero by reset. Therefore all test rows annihilate
U, costing at least r pivots. The reset is still valid on every graph.
This is the [repair span lemma](repair_span.md). It also gives a
two-point discrepancy if a claimed correct circuit stalls too early:
test reset if the slope is nonzero, else pick a nonannihilating row
and flip one free bit. This local contradiction need not yield a false
NO on a general SAT instance.

### Joint charge for a prefix

First consider a chain ending at j. Fix the earlier effective addresses on
the unique-witness slice so that L_i is the first bit of X_i. The
corresponding public constants can be fixed globally because reset
ignores them. The answer on the slice is affine in the concatenated Y,
with slope
$$
  (X_1,\ X_{11}X_2,\ \dots,\ (\prod_{i<j}X_{i1})X_j).
$$
These S_j coefficient functions are distinct squarefree monomials.
Indeed each one has a distinct last bank and coordinate, and all earlier
factors come from earlier banks. They are independent as functions by
uniqueness of multilinear representation. Equivalently activate the first
coordinates before a desired bank, toggle the desired coordinate there,
and set later X to zero. Subtracting the two slope rows isolates that
coordinate. Thus the row rank is S_j. The elimination tool yields S_j
distinct deletions, regardless of any vanished directions in one layer.
Taking j=d proves the first term.

### Backward step followed by the forward charge

For j<d eliminate only a_j first, leaving all earlier banks untouched.
There are affine tests of every slope in the full 2m_j dimensional space:
make all earlier multipliers one, choose W_j freely and choose f_{j+1}=1
by setting Q_{j+1}=1 and, if necessary, its effective address zero.
Thus all 2m_j address bits are eliminated. The resulting translation of
a_j can depend on everything else. Now set all banks after j to zero.
Then f_{j+1}=0 on the active slice, killing the entire substituted term.
The remaining answer on that slice is precisely the chain ending at j.
Apply the preceding joint charge to this very circuit. Reset at the end
leaves B on all F. This proves the theorem. It avoids the exhaustion case
for the prefix without recovering a tail beyond the chosen cut.

Example: for five widths 8, the earlier translation recurrence certifies
16 and the first-address result 24. The cut j=4 certifies 48, with 16
address and 32 data pivots. The original ledger identifies seven occurrence
and operand-role primes per removed binary product, with no double count.
The proof does not subtract this many primes from two minimum *total*
ledger costs, since dense XOR substitutions are free only in MC.

## 2. A different wiring: shared data and witness-selected stopping

Take one X of length m, one Y of length N, and fixed public binary
m-by-N matrices D_i. Let Q_i=X^T D_i Y. At layer i use L_i=[i<s(w)]
for a stop s in 1..d. A constant-one coordinate in the left register
paired with a zero on the right lets the witness mask supply L_i.
Other address coefficients can be zero. Thus all layers use the same
X,Y and the single output still asks for one common passing clique.
The tests are explicitly polynomial in the schedule and matrices.
This is a variant with programmable masks, not a claim about fixed
repeated-incidence masks.

Every stop can be encoded with ceil(log2 d) witness membership bits:
use a half-clique target k at least max(2,ceil(log2 d)), pair up the
2k vertices, and choose one per pair according to the desired code.
Make only those k vertices a clique, with every other vertex isolated.
Decode arbitrary unused codes to stop d. The graphs are used only as
tests. The original reset slice retains all graphs.

**Shared-bank theorem.** Put rho equal to the rank of the vertical stack
of all D_i. Then MC(H) >= MC(B)+rho. For a unique witness selecting s,
the slope in Y is X^T times the sum of matrices through s. Varying X
spans the rows of that prefix sum. Differences of consecutive sums recover
each D_i. The elimination tool proves the bound.

This rank is also the *exact minimum dimension of a fixed linear sketch
of Y* that suffices for every X, F and z. The kernel of any such sketch
must annihilate every test row. Conversely all D_i factor through a row
basis of the stack, so one sketch works simultaneously for all witnesses.
Even a fixed nonlinear message about Y needs rho bits: distinct cosets
are distinguished by a test. The latter is a one-way statement, not an
extra gate charge.

Example: let D_i extract windows of m bits shifted by delta positions per
layer, 0<=delta<=m. Then rho=m+(d-1)delta. At delta=1 two successive
windows share m-1 of m pins. At delta=0 equality of the windows makes
the answer depend on the stop only via its parity. More generally the
rank never exceeds N. Explicitly computing all Q_i takes at most md
products after linear wiring. That is verifier work, not an upper bound
on the unknown clique search. A decision competitor can OR over stops
the conjunction of each stop's pass bit with existence of a clique of
that code. The code-restricted clique decisions must still be charged.

## 3. How far can a small controller push the stop?

Consider instead r public control bits p. Suppose the continuation gates
L_i depend only on p and are Boolean polynomials of degree <=2. All d
first-stop outcomes must be reachable (stop at first zero, or fall
through to d). Then sharply
$$
                 d\le 1+r+\binom r2.
$$
Indeed, on representatives of the d outcomes, the functions 1+L_i for
i<d form a triangular evaluation table with unit diagonal on the first
d-1 representatives, vanishing on the last. Add the constant one.
These d functions are independent in the degree-two monomial space.

For equality test pair monomials p_j p_k one after another, then the
single bits p_j, stopping on the first one, and fall through on zero.
A vector supported on exactly the intended pair or singleton reaches
that stop. Each continuation is one plus its monomial. Realize it by
padding the common left register with (1,p), the right with zeros, and
using affine control wiring for the dot-product address: the constant
one plus the product of two selected bits, or one plus a selected bit.
Use zero masks here. The shared-bank proof applies by varying p on the
same unique-witness graph. For the public controller the full decision
cost is at most MC(B)+md+2(d-1)+2 by direct evaluation and reset.
The same dimension argument generalizes to higher degree, with all
nonempty monomials up to that degree in decreasing size order.

## Scope and sources

The proof uses ordinary circuit structure and finite-field rank. Its
new charge is bounded by the number of explicit repair pins. It does
not prove a superpolynomial bound or overcome relativization or
algebrization. Degree-space background: [Stanford Reed-Muller notes](https://web.stanford.edu/~marykw/classes/CS250_W19/lectureNotes/Lecture6-compressed.pdf).
See also [Boyar and Find](https://arxiv.org/abs/1407.6169) and
[Aaronson and Wigderson](https://www.scottaaronson.com/papers/alg.pdf).
No priority claim. Run python3 research/check_prefix_chain.py. Checks
exercise the constructions, ranks and controls, not minimum circuits.
