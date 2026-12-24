# Shared address tables give a linear SAT search increment

[Finite controls](check_address_increment.py) · [Universal audits and encoding](audit_groups.md) · [Common switch](common_switch.md)

Unconditional for the fixed-slot encoding below. P vs NP remains open.
The shared identifier table is inspired by the binary 3-SAT decision
[restriction, lines around the forbidden identifiers](https://arxiv.org/html/2611.30887v1).
Here a selector must output assignments. We use the table to force output
bits while preserving a second search task. No priority claim.

## Exact direct sum for a restricted partner

Let R(x) be any fixed-width partial Boolean search relation with at least
one known promised input x0 and one known answer there. Write MC for minimum
binary AND count with free affine operations over F2, arbitrary reuse, depth
and cancellation. Append k independent r-bit addresses a_i, r>=1. Require
one R answer and the k bits [a_i=0]. Then

$$
MC(R\ \text{with point flags})=MC(R)+k(r-1).
$$

An invertible affine mixing of all the address bits, even with an affine
offset in x, costs nothing in either direction. The upper bound multiplies
r complemented bits per flag. For the reverse, follow the circuit on x0 and
all addresses zero. At the earliest AND with a free address coefficient in
either operand, fix that operand to its observed bit. Solve for one free bit,
substitute throughout and delete the AND by replacing it with zero or its
other operand. Earlier products are independent of the remaining address bits.
After j steps the original addresses are Bv+h(x), where the untouched rows
form an identity and v has kr-j coordinates. All x survive. Offsets use only
earlier retained gates and affine operations. This is the distinguished path
of the common-switch method.

If the process stalls before k(r-1) deletions, each output is affine in v
at x0, but B has rank greater than k. Some address projection has rank at
least two by subadditivity. At the preserved origin choose two directions
independent in that projection. Across the resulting four points the required
flag is 1,0,0,0. Every affine answer has even XOR there. Evaluate the four
inputs and return a mismatch with its known valid answer. Otherwise stop at
k(r-1) deletions and set v=0 to obtain the residual R circuit. Any witnessed
residual failure lifts by the pivot substitutions. This is polynomial in
the explicit circuit and pin count with flattened affine wires. No enumeration
of the circuit's truth table or proof of residual correctness is required.
For a correct circuit this proves the lower bound. For k=0 the claim is trivial.

## From a fixed table to an ordinary SAT search input

Use the exact convention of audit_groups.md. At N bits let b=floor(log2 N),
M(N)=floor(N/(3(b+1))). Each of M(N) slots has three literals with a sign
and b-bit variable index. Ignore tail bits and allow repeated literals.
Let s(N) be MC of outputting one assignment bit per index on every satisfiable
input. For sufficiently large N and 2<=L<=floor(N/2), set

$$
r=b-2\lceil\log_2 b\rceil,\qquad
k=\left\lfloor\frac{M(N)-M(L)-2^r}{2}\right\rfloor .
$$

Then

$$
s(N)\ge s(L)+k(r-1)=s(L)+(N-L)/6-o(N)
$$

where the asymptotic error is uniform over this L range (equivalently use
a lower bound with a subtracted nonnegative o(N) error).

Copy the L slots, zero-extending their indices. They fit in the lower half
of the N variable universe. In the upper half reserve an aligned block of
2^r variables T_j starting at index 2^(b-1), followed by k distinct Z_i.
Pin T_0 to one and all other T_j to zero with repeated units. Use two slots
per i for

$$
(\neg T_{a_i}\lor Z_i\lor Z_i)
\land(T_{a_i}\lor\neg Z_i\lor\neg Z_i).
$$

Fill extra slots with tautologies. Each slot bit is constant or copied from
an old input or address bit. There is no lookup cost in the reduction:
addresses occupy the low index fields. The selector must itself report
Z_i=[a_i=0]. The old outputs are a valid old assignment on every old
satisfiable input. For the distinguished input take all old clauses
tautological and a known assignment. If the extractor detects an error,
the old assignment, pinned table and flags, with unused variables zero,
give a full satisfying assignment. If a residual failure lifts, use its old
witness and fill the new fields the same way.

Indeed 2^r<=N/b^2, k=O(N/b), and the upper half has more than N/4 indices.
Also M(L)=L/(3b)+o(N/b) uniformly: below N/b^2 use the trivial slot bound,
and above it the index width differs by O(log b). Hence k is positive for
large N and r=b-O(log b) gives the stated increment. In particular at L=N/4
the increment is at least N/8-o(N), and with fixed L we get N/6-o(N).
This is a lower bound for the full selector and an exact cost only for
the direct-sum partner, not an optimality claim for the encoding.

## Backward consequence for universal audit compression

For the universal auditor in audit_groups.md any selector correct on the
challenge range costs at least s(N), by applying the auditor to a description
of that selector if cheaper. A reduction on that range to one length-L
selector with h additional ANDs in the entire surrounding computation
therefore needs h>=k(r-1). The conclusion allows nonlinear preprocessing
and postprocessing and original input side wires. Count a concrete topological
composition using one optimal call, with arbitrary reuse of its wires when
the reduction is valid for that implementation. A black-box reduction must
work for an optimal selector. No conclusion follows merely from naming a
more costly implementation. Multiple calls give h+sum_i s(L_i)>=s(N) for
a valid composition, not an independent charge per call in a redesigned DAG.
The earlier square-root group obstruction now also survives o(N) extra ANDs
when the packed call has length at most N/4.

## Reuse and limits

Repeating an identical address k times permits one product chain and copies.
More generally for affine address banks of joint rank q at the distinguished
input, the same pivot argument charges at least max(0,q-k) gates when the
addresses are affine images of q independent parameters with all-zero
addresses attainable there and the base task stays available. Only q
directions can be removed this way. The full-rank example shares every
table entry and charges independent address bits once. It does not restore
those directions after deletion. Iterating the displayed asymptotic increment
over geometrically decreasing input lengths yields a linear scale. A recurrence
s(N)>=(1+epsilon)s(N/c) alone also gives only a fixed power for fixed c>1.
No nonrelativizing or nonalgebrizing separation follows. This is an ordinary
3-CNF companion to GCR-7. A native transfer must charge its encoding and
answer projection.
