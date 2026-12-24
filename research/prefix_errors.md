# GCR-7 | Minimum forced errors for a failed repair budget

[Exhaustive checker](check_prefix_errors.py) · [Related circuit result](repair_split.md)

Unconditional finite-tree results. No separation or claim of priority for tree rank.
We count distinct live prefixes, even when a circuit uses the same gates at all of them.

## Model

Fix a satisfiable explicit descriptor X. Take W to be its nonempty set of accepted
m-bit compound witnesses in a specified order. A projected witness order is also
valid when the remaining fields are deterministically completed and checked in
polynomial time. At each proper live prefix p a deterministic predictor A labels
the next edge 0 or 1. A genuine error means that the labelled child has no
completion. A discrepancy means taking the other edge, even at a fork with two
live children. Let E count genuine errors over all live prefixes and D be the
minimum discrepancies on any accepting path. A fixed initial state and arbitrary
retention along a path are allowed if they induce a fixed label per prefix.
Different histories across retries require a reset or an explicit history index.

For fixed A, forcing the opposite edge at each position of a subset S produces
one word. This is a bijection from subsets to words by sequential inversion.
Thus D >= d exactly when every run with fewer than d overrides fails.
For fixed positive d and polynomial-time A, this can be certified externally by
one accepted witness and deterministic replay of sum_{i<d} binom(m,i) runs,
charging up to m predictor calls and one verification per run. This uses
[limited discrepancy search](https://ijcai.org/proceedings/1995/80).
The certificate need not identify a dead branch. Its verifier exponent depends
on A and d. The certificate does not implement replay inside X.

## Backward calculation on any live tree

Let C_T(d) be the minimum E among all labellings with D >= d, infinity if
impossible. Take C_T(d)=0 for d<=0. At a leaf every positive demand costs
infinity. At a unary node with live child U,

$$
C_T(d)=\min\{C_U(d),1+C_U(d-1)\}.
$$

At a fork with live children U,V,

$$
C_T(d)=\min\{C_U(d)+C_V(d-1),C_V(d)+C_U(d-1)\}.
$$

Proof. At a unary node a wrong label costs one genuine error and removes one
unit of demand from every continuing path. At a fork neither label is a genuine
error. The preferred subtree inherits full demand and the other gets one less.
Subtrees have disjoint prefix sets, so independently minimizing labels attain
each finite sum. This proves the recurrence in both directions. The addition
counts errors only. No gate disjointness is assumed.

For height h with all leaves at the same depth, the largest feasible demand is
h minus the Strahler rank of the live tree. Use rank zero at a leaf, inherit
rank at unary nodes and take the larger child rank plus one if tied at forks,
or the larger rank alone otherwise. Indeed maximum demand increases by one
at unary nodes and at forks with child maxima a,b equals
max(min(a,b+1),min(b,a+1)). Substitution proves the identity. This is the
complementary guessing interpretation of classical tree rank, see
[Dahiya and Mahajan](https://arxiv.org/abs/2209.12877). Rank determines
feasibility but loses the error cost profile.

## Exact composition through overlapping residual computations

Prepend t fully live bits. Below every tag put a copy of a tree U, allowing
arbitrary tag-dependent rooted tree isomorphisms, including child swaps.
Then

$$
C_T(d)=\sum_{j=0}^{\min(t,d-1)} {t\choose j} C_U(d-j)
\quad(d>0).
$$

Proof. At every fork of the free layer both child profiles agree, so the
backward update is Pascal addition. Forward, exactly binom(t,j) tags cost j
discrepancies regardless of the predictor, by the override bijection. Each
such tag must meet the residual demand. Independent optimal labels attain
the sum. For unequal subtrees the general fork recurrence still applies.

Every finite positive C_U(r) is at least r. Follow the labelled edge when live
and otherwise take the unique live edge. Every discrepancy on this path is a
genuine error. Consequently, even for unrelated nonempty suffix trees,

$$
D\ge d\ \Longrightarrow\ E\ge
\sum_{j=0}^{\min(t,d-1)} {t\choose j}(d-j).
$$

For each tag of cost j<d the first d-j forced errors on this path have
explicit candidate lists. Before the i-th such error there are i-1 suffix
overrides. Enumerate their positions and the prefix length. Lists for distinct
tags or different discrepancy counts within a tag are disjoint. For fixed d
all lists together are polynomial sized, with no efficient marking claimed.

## Sharp control and a failure of amplification into work

Use t free bits followed by s forced zeros, s>=d. Predict zero on the tags.
At a tag of weight j predict one on precisely the first max(0,d-j) suffix
positions and zero elsewhere. Then D=d and equality holds. This is an
ordinary Boolean witness restriction with free fields and constant pins.
In a GCR-7 Boolean embedding take these as the ordered projected fields and
complete any definitional gates deterministically. A witness-dependent version
replaces zero by a public parity of the tag at each suffix position and
flips that value on the same positions. The live tree is unchanged up to
child swaps. A single counter, comparator and parity suffice for random access
to labels. The all-zero tag and its public completion solve the instance.

With s=t=d, the bound is t times 2^(t-1) for positive t by summing t-j over
all tags. This exponential count is attained by a polynomial-size predictor on
an easy family. Put the same forced pins first and free bits last and the
minimum drops to exactly d, attained by d initial wrong predictions. Both
trees have rank t and the same number of witnesses. Even the sharp exponential
count cannot imply exponential work from prefix multiplicity alone.

## Same-scale exclusion test

Suppose the descriptor offers a public polynomial-time map taking a tag to
a valid completion whenever the tag is live. If every tag is live, a uniform
predictor fixes the zero tag and computes that completion, giving D=0.
More generally, if a polynomial-time generator lists polynomially many full
candidates and hits one witness on each satisfiable member, verify them and
follow the first success. This defeats any diagonal construction confined to
that family, even with arbitrary public tag permutations when the generator
still works. A single known completion for an external prover need not be
publicly recoverable from X.

For a SAT-search-complete relation, requiring a satisfiable failure for every
polynomial predictor and every fixed d>=1 is equivalent to P != NP. A bounded
discrepancy predictor gives polynomial enumeration and verification. Conversely
P=NP gives polynomial prefix extendibility and zero discrepancy. Already d=1
suffices when quantified over all predictors. The missing step is forcing
failure at the original descriptor size. The tree recurrence can require the
entire live tree. It is combinatorial and supplies no nonrelativizing or
nonalgebrizing lower bound.
