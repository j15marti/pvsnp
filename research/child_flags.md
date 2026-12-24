# GCR-7 | Exact cost of retaining child decisions

Scoped unconditional circuit results. [Finite controls](check_child_flags.py).
This continues [U3712, Sections 1–2](history_balance.md). See also
[Find and Boyar](https://arxiv.org/abs/1407.6169) for the general
vector-valued multiplicative complexity setting. All arguments about
the new output requirements are given below.

## Which outputs survive restoration?

Use U3712's exposed m-bit registers F,w,u, m >= 2, permutation A,
eligibility J=A(F) dot w over GF(2), and H=J AND [u=Q(F,w)].
Count binary ANDs with free affine operations and unrestricted DAG
sharing, cancellation and retention. No free functions of the pins.
Fix a prefix of m-k elimination bits. On the remaining fiber write
u=d+Bz with constant injective B and k free bits z as in U3712.
Let a be the occupancy flag (one iff some z accepts). On a=1 write
z* for the unique accepting coordinate. Distinguish:

1. Return a and any zhat agreeing with z* on a=1.
2. Return a and the k bits of a z*, defined as zero when empty.
3. Return all individual acceptance flags, one per z.

In (1) no output condition is imposed on zhat when empty. In (2) the
zero convention lets disjoint children merge by free XOR. In (3) any
fixed grouping can be answered by free XOR.

## Lower bound for any supported output space

Suppose r linearly independent Boolean outputs vanish outside J=1.
Their joint cost is at least m+r-1, for r positive.

First every affine flat in J=1 has dimension at most m-1.
Its projection on F has dimension d. The kernel of projection has
w-directions orthogonal to all 2^d distinct projected A(F) values.
None is zero. Their span has dimension at least d+1 since a d-space
has only 2^d-1 nonzero vectors. Rank-nullity gives the claim.
Every nonempty Boolean function supported there needs m ANDs:
follow an accepting input and successively fix one affine operand
of the earliest remaining AND to its value there. Each such restriction
costs at most one dimension and removes a gate. Finally impose acceptance
of the affine output. With t gates the accepting flat has dimension
at least 2m-t-1.

Now take a topological ordering of the s ANDs. Outputs are affine in
inputs and gate values. Some nonzero combination of r outputs cancels
the last r-1 gate coefficients by linear algebra (if s<r all gates
can be cancelled, impossible). It is still a nonempty supported function.
Thus s-r+1 >= m. This counts each gate only once.

Consequences for L nonempty leaves:

- Their disjoint indicators require at least m+L-1 gates together.
- The flag and zero-filled bits require at least m+d, where d is the
  affine dimension of the set of occupied labels across all inputs.
  Indeed the attained nonzero vectors (1,z*) span dimension d+1.
- Two nonempty sibling flags together require m+1. Equivalently this
  applies to a parent flag and either child flag, by free XOR.
- For s=2m+c, the U3712 residual budget s-m can retain at most c+1
  independent supported outputs. This applies even to internal signals
  available by affine readout. Keeping one nonempty leaf and its
  strictly larger parent already exceeds the budget when c=0.

## Exact family on the same inputs

Take A(F)=Q(F,w)=F. Use H=[u=F] AND (u dot w), costing 2m ANDs
and optimal by U3712. Split on u in the dot products. Fix the first
m-k bits of u to a nonzero p, with 1 <= k < m. Write F=(X,Y),
w=(V,W) in matching blocks. Every suffix label occurs, since (p,Y)
is nonzero and we can choose w to make its dot product one.
The parent flag is

    a = [X=p] AND (p dot V + Y dot W).

It costs k products for the suffix dot product and m-k products
to conjoin the equality literals. The unmasked answer Y is free.
The exact costs of the three interfaces are therefore

    arbitrary answer when empty plus flag     m
    zero-filled answer plus flag              m+k
    every leaf flag                           m+2^k-1.

For the second upper bound multiply each Y bit by a. For the third,
split each current flag b using one product b Y_i and XOR it with b
for its sibling. Any pruned binary tree with L terminal groups obtained
this way likewise costs exactly m+L-1. Lower bounds follow above.
For k=2 these costs are m, m+2 and m+3. Thus the original m-gate
residual budget suffices for both coordinates and the flag here, yet
even one retained proper child alongside the parent is impossible
at that budget. The exponential figure requires explicit simultaneous
outputs. A single indexed query is easy on this very family.

## General restoration upper bound and its gap

For any supplied s-gate circuit, fix a nonempty prefix as above.
The remaining circuit and d use at most t=s-m+k gates by U3712.
Evaluate at each constant z, sharing the z-independent prefix.
If h gates in that representation precede any z-dependent computation
and include the reconstruction of d, q copies cost at most h+q(t-h).
One may always use h=0 and include d in a copy. For a fixed default
label e the affine answer

    zhat = e + XOR over z != e of (z+e) H(F,w,d+Bz)

is correct whenever occupied. Thus q=2^k-1 suffices for prediction,
and q=2^k supplies a by XOR and the zero-filled bits by omitting the
default offset and summing z times each flag. The original u is
recovered on occupied inputs by d+B zhat. Empty prefixes can return
a zero flag and arbitrary answer. Uniform prefixes give pointwise
success at least 2^(k-m) for prediction. These are compiled circuits,
not a cost bound on the sampler. The fixed-z copies need not simplify
the same gates as adaptive elimination.

For k=2 this covers four candidates with three tests or gives a flag
with four. In a query model with only singleton tests these counts
are necessary: after all negative replies two untested positions
prevent a guaranteed choice, and even one untested position prevents
distinguishing emptiness. This argument does not apply to a DAG that
can inspect internal wires. The exact family demonstrates the gain
from doing so.

The open target is joint synthesis of the unmasked answer and flag
without preserving both child decisions. A flag for the current prefix
does not tell which child to take. No uniform search separation,
nonrelativizing step or nonalgebrizing step follows.
