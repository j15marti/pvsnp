# GCR-7 | How many overlapping repairs survive gate elimination?

24 December 2026. Unconditional results for the Boolean interfaces below.
[Finite checks](check_repair_span.py) and [earlier two-bank proof](repair_split.md).
P versus NP remains open. No claim of priority for rank or elimination methods.

## 1. A reset and a family of tests

All arithmetic is over GF(2). MC counts binary AND gates with free affine
operations, arbitrary fan-out, cancellation, and unrestricted depth. Let
H(F,z,X) be one decision bit, with an N-bit repair bank X. Require

* H(F,0,X) = B(F) for all F,X.
* On some fixed pairs (F,z), the function of X is affine. Write R for
  the span of the linear parts of any collection of these tests, r = dim R.

All pairs are ordinary legal inputs. There is no restriction on the other
active slices. In particular they can be nonlinear existential searches.

**Residual charge.**

$$
    MC(H) \\ge MC(B)+r.
$$

Take any XOR-AND circuit. At the earliest product whose affine operands
use remaining X variables, solve one such operand to zero for a pivot bit.
Substitute everywhere and delete that product. Earlier products do not use
the remaining free bits, so no cycles or new products arise. After j pivots
the original X is Uu + v(F,z), where u consists of the N-j surviving bits,
U is constant and contains an identity on their original rows, and v may
be nonlinear. This follows inductively because a pivot is a constant
linear combination of the remaining free bits plus a function of F,z.

Stop when no product uses u. The residual output is affine in u with
constant linear part. Reset forces this part to vanish. Each test with
linear part a then gives aU=0, independently of the translation v.
Thus im U lies in the annihilator of R, so j >= r. Resetting z now gives
a circuit for the entire B. No gate has been billed twice.

**Adversarial form.** If elimination stalls with j < r, either the linear
part is nonzero and reset gives a distinguishing pair, or some test has
aU nonzero. In either case two settings of u differing in one coordinate
force an error on at least one lifted input. This is a mathematical error
witness for an under-budget circuit. It need not be a false NO or an
efficient method of finding a bad input for every uniform program.

The proof uses a single output. It does not require simultaneous recovery
of the test vector. A binary product in the original GCR ledger has three
occurrence primes and four operand-role primes. These identify the eliminated
products. The argument does not subtract seven times r from minimum total
ledger cost, since substitution can enlarge XOR wiring.

## 2. One common witness, many overlapping checks

Let n=2k, k=2 mod 4, k>=2, and m=binom(n,2). B(F) asks for a k-clique
in a graph F on n vertices. This size subsequence remains NP-complete:
pad an ordinary half-clique instance to the next admissible half size
by adding the same number of universal clique vertices and isolated
vertices (isolates have no neighbors). Any new qualifying clique contains
enough old vertices. For the standard CLIQUE-to-half reduction see
[the previous note](repair_split.md).

Use t banks of m bits, columns indexed by the edges. Let G be any fixed
explicit binary matrix with t columns and L rows. A public bit z_i enables
row i. A single witness W must be a k-clique and, simultaneously, every
enabled row must pass

$$
  J_i(W,X)=\\sum_{b=1}^t G_{ib}\\sum_{e\\subset W}X_{be}=1,
$$

where e always denotes an unordered vertex pair. The test uses only public
bank bits and the common witness. A GCR-7 four-point implementation uses
T_i(u,v)=uv J_i at the origin and unit directions. Its mixed bit is J_i.
Accumulate enabled failures by OR in a register and require zero at the end.
The verifier can check all explicit rows in polynomial time. The gate theorem
concerns exposed pins with fixed wiring. A transfer to another encoding must
preserve affine input pins or account for translation. No witness wires are
given to the decision circuit.

**Overlapping bank theorem.** With rho the binary rank of G,

$$
     MC(H_G) \\ge MC(B)+m\\rho.
$$

Indeed z=0 restores B. For each W use the graph with exactly the edges
internal to W. Its unique k-clique is W. Enable a single row i. The test
has linear part G_i tensor w_W, where w_W is the m-bit edge incidence
vector of W. The tests span a space of dimension rho times the dimension
of the clique incidence span (take products of basis rows).

Here is an elementary full-span proof for these sizes. If an edge labeling
a sums to zero on every k-clique, fix vertices i,j. Replacing i by j in
a clique shows that the values a_iu + a_ju on the remaining vertices sum
to zero on every (k-1)-subset. Exchanging one member makes these values
all equal since 1 <= k-1 < n-2. Their common value is zero since k-1 is
odd. Thus every star is constant, and symmetry makes all edge labels
equal. Since binom(k,2) is odd, that common label vanishes. This is also
a special case of [Wilson's inclusion matrix theorem](https://www.sciencedirect.com/science/article/pii/S0195669813800467).

For fixed t and polynomially many rows the construction uses polynomial
space in n. For variable t,L charge all mt data pins, L enables and any
explicit G description. For a uniform NP-hard family use, for example,
the cyclic G below, or take G as input and restrict its pins to constants.

## 3. What can be restored and what saturates?

After any list of row requests, an additional row outside their span
increases the lower bound relative to B by m. A dependent row adds zero
to this particular bound. This is a statement about certified lower
bounds relative to the same core, not an inequality between two unknown
circuit minima. Repeated gates cannot be counted by summing certificates
from separate runs.

For cyclic differences G_i=e_i+e_(i+1) on t>=2 banks, including wraparound,
the kernel is exactly the constant vectors. Thus the certified increment
is (t-1)m. Every bank appears twice. The last row adds no dimension.
In fact any odd cycle of simultaneously enabled differences is inconsistent:
summing the tests gives 0=1. In general write c_b=sum_{e subset W} X_be.
For each enable pattern reduce G_active c = 1 by Gaussian elimination.
Contradictory rows reject and consistent dependent rows may be dropped.
This takes polynomial time even for changing enables. It does not solve
the remaining clique search.

A backward construction gives a stronger limitation. If D is a basis
matrix of the rows of G, write G=AD. Precompute the rho transformed banks
DX by free XOR. All tests depend on X only through DX, even for different
witnesses. This compression is exact. No new coordinates outside that
quotient can be forced by more linear combinations of the same rows.
Even exponentially many labelled paths through repeated dependent rows
do not increase this rank. It does not upper-bound the cost of processing
the surviving nonlinear decision.

## 4. Sharpness on a related NP-complete selector

Keep the same B and take any r independent linear forms on X. A balanced
binary tree selects one of their values. Its internal controls may be
affine functions of F and address bits a, provided all leaves are reachable
over F,a. For example use one independent address bit per depth XORed
with a graph bit specific to the node. This permits different questions
along different paths. At z=0 output B, at z=1 output the selected form.

The theorem gives MC >= MC(B)+r. A two-way switch from p to q controlled
by c costs one product p+c(p+q). The tree has r-1 internal nodes and the
reset switch costs one further product. Hence

$$
     MC(Selector)=MC(B)+r.
$$

Only ceil(log2 r) address bits and one reset bit are needed. For even r
on r pins take the r forms that omit one pin each and XOR all the others.
They are independent: a vector in their kernel must be constant, and r-1
is odd. Every two forms use r-2 common pins. With r=m one can instead
select an independent basis of the clique tests in Section 2. This
selector is a sharpness example, not an upper bound for the common-witness
problem. In particular it does not improve the factor-two upper bound
for the earlier non-disjointness gadget.

## 5. Toward reuse beyond rank

A stronger necessary condition on a stalled pivot space is that for
every F,z some translate of im U is contained in a constant fiber of
H(F,z, . ). This follows by taking the actual computed v(F,z). Affine
tests enforce this only through their kernels. On the clique family the
kernel of the bank projection DX already supplies such a space for every
translation. To go further one must bound the complexity of computing
the translations or preserving nonlinear residuals after restriction.
Even eliminating all N free bits costs at most N pivots by this procedure.

The proof is unconditional and scoped. It gives neither a superpolynomial
bound nor a nonrelativizing or nonalgebrizing separation. For background
see [Boyar and Find](https://arxiv.org/abs/1407.6169) and
[Aaronson and Wigderson](https://www.scottaaronson.com/papers/algstoc.pdf).
Run python3 research/check_repair_span.py for finite checks of clique
spans, singleton witnesses, simultaneous constraints, cyclic ranks and
selector values. These checks do not enumerate optimal circuits.
