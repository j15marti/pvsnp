# GCR-7 | Recovering partially specified witness bits after overwrites

Scoped unconditional result. [Finite checks](check_partial_bits.py).
This extends the degree and block arguments of [adaptive products](adaptive_products.md)
to partial answers. Compare [U3715](child_flags.md) on exact supported
outputs and [U3712](history_balance.md) on eligible completions.
The partial matrix viewpoint is related to [graph minrank](https://arxiv.org/abs/1607.04842).
No uniform search separation is claimed.

## A one-bit overwrite on the original pins

Use A(F)=Q(F,w)=F, J=F dot w, H=J AND [u=F], m=k+1.
Write F=(b,Y) with k-bit Y. Keep the prefix b=1 and consider
the original witness u on eligible inputs. For each k-bit address z,
choose a hole set E_z of at most h-1 other labels, 1 <= h <= 2^k.
On b=J=1 an overwrite requires a single answer bit:

- one if the suffix of u equals z,
- zero if the suffix lies outside E_z and differs from z,
- either bit on E_z.

Outside the prefix promise either bit is allowed. This can be implemented
on eligible instances by appending the two implications to the witness
constraints, using a gate description of the hole predicate when available.
Uniqueness of u leaves no way to change the tested label. A mixed GCR-7
query g p q at zero with unit shifts returns g as the mixed bit and
can read the forced test. No occupancy output or zero on empty inputs
is required. The lower bound allows arbitrary hole sets. The matching
example uses a short prefix comparison. No succinctness is asserted for
every possible set. We count circuits on the exposed pins.

## Capacity with arbitrary retention

After K charged binary ANDs retain all their values and the 2m inputs,
with affine operations free. For each public address permit a separate
specialization adding at most t ANDs. Let M=2m+K and
B(M,d)=sum of binom(M,j) for 0 <= j <= min(d,M).
The number of addresses admitting some correct such specialization is at most

    min(2^k, h B(M,t+1)).

Indeed, restrict to the representatives F=(1,Y), w=(1,0,...,0).
For each cheap address take any correct output row evaluated over these
representatives. It contains a one at its own column and at most h ones
in total. Choose a basis from these rows. Its union of supports must
cover every cheap address, since a zero column on the basis is zero on
the span. Thus r cheap addresses require rank at least ceil(r/h).
No compatibility between different choices on holes is assumed.

As in adaptive products, each row is a multilinear polynomial of degree
at most t+1 in the retained generators. Replace the first fresh product
by a formal input, apply induction and substitute back, increasing degree
by at most one by Boolean multilinearity. Evaluation on the representatives
is linear on that polynomial space, so rank is at most B. This proves
the bound. It remains true if the solver is allowed h-1 arbitrary false
positives per row on representatives instead of specified holes, provided
the diagonal stays correct.

For t=0, if one additionally requires every output to vanish off J,
[U3715](child_flags.md) strengthens the bound to
h max(0,K-m+1) by applying its supported-output lemma to the basis.
Without that condition the rank bound alone applies.

## Adaptive tradeoff and sharpness

Take h=2^(k-d), d >= delta k for some fixed delta>0, L=floor(k^a)
for fixed a>0. Logarithms are base two. For every fixed exact online
strategy the cumulative number of ANDs, including preprocessing, is at least

    (1-o(1)) L d / log L

with high probability for L uniform distinct addresses. It also holds
in the worst case. The leading constant is sharp for the easiest allowed
hole pattern. Circuits must answer over all promised pins at each round,
with arbitrary previous gates available. No knowledge of future addresses
is allowed. This is cumulative circuit construction, not a trace at one
numerical input.

Proof. Stop once K >= Ld/log L. Otherwise take
t=floor((1-eta)d/log L) with fixed 0<eta<1.
Then M/(t+1)=O_eta,delta(L), and the standard binomial sum estimate
B <= (e M/(t+1))^(t+1) gives log B <= (1-eta/2)d for large k.
Conditional probability of an affordable response is at most

    h B / (2^k-L) <= 2^(-eta d/2) / (1-L/2^k).

Union bound over L and then let eta decrease to zero. Equivalently one
can choose eta=1/sqrt(log L), since the error in log B is O(d/log L).
For any adaptive next-address law with largest atom at most 2^(-q)
given the retained state and past, the same one-step bound is h B 2^(-q).
A witness-determined address need not have such entropy.

For sharpness let E_z be the other labels sharing the first d bits of z.
Return equality of the first d bits. Partition those bits into blocks of
length floor(log L - 2 log log L), shortening the last block. Precompute
every block equality indicator using binary splits costing one AND per
internal node. Over all blocks this is o(Ld/log L). Conjoining selected
block indicators costs at most ceil(d/block length)-1 gates per address.
This matches the lower bound. On representatives the 2^d different
group indicators also attain the minimum possible rank 2^k/h.

## Why the interaction does not separate FP from FNP

For every hole pattern the full equality test Y=z answers correctly
using at most k-1 ANDs even with z supplied as input. On one concrete
witness the solver can simply retain Y and compare it with each request.
Even a sequence chosen from earlier witness answers can be unrolled
in polynomial size if its length and address-generation costs are
polynomial. Exponentially many public requests would change the task.
The proof charges constructing functions valid on many different inputs.
It does not force an ordinary search algorithm to construct them internally.
