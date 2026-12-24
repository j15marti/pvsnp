# GCR-7 | A common switch, parity trees and a constructive search reduction

[Checker](check_common_switch.py) · [Independent switches](consequential.md) · [Point pivots](point_extension.md) · [Vector control](adaptive_errors.md)

Unconditional statements on exposed Boolean inputs and projected answers.
No P versus NP separation or priority claim. We use the earlier operand
elimination method. The change is branching on both values to recover a parity
tree from a single common switch, and preserving an arbitrary search relation
with only one forced answer bit.

## Model and bound

Let R(x) be a set of legal answers for n-bit x, with no obligation when empty.
MC(R) is the least binary AND count of a deterministic circuit choosing one
legal answer on every promised x. Affine operations over F2 and fan-out are
free. Let D(R) be minimum worst-case parity decision tree depth on promised
inputs, leaves giving constant legal answers. Assume some x0 has a unique
answer. For a fresh bit z and n-bit w set S(x,z,w)=R(x+zw). Then

$$
MC(R)+D(R)\le MC(S)\le MC(R)+n.
$$

The upper bound forms the argument once. For the lower bound start with any
correct s-gate circuit. In the earliest AND with a free w variable in either
operand, select such an operand and branch on its two Boolean values. Solve
for one variable with coefficient one. Replace the gate by zero or the other
operand, respectively. Substitute throughout, retaining all other gates.
Earlier products are independent of the remaining bank variables, so the
solved variable is affine in the remaining variables plus an offset evaluated
using x,z and earlier gates. Every step deletes one AND. Flatten the affine
combinations in topological order, simplifying zero coefficients. Redundant
gates may be retained.

After j pivots the original bank is Bv+h(x,z), with constant full-column-rank
B (the untouched rows give an identity). Every (x,z) fiber survives. A leaf
occurs when no AND operand has a free bank coefficient. The answer there is
Av+b(x,z) with constant A. At x=x0,z=0 every v must give the unique answer,
so A=0. At x=0,z=1 the path constraints are sequential affine parity queries
on w, since earlier products at each pivot are fixed on that path. Thus the
tree solves R(w), with no constraint at unpromised w. Each leaf at depth j
also gives a circuit for R(x) by z=0,v=0, with at most s-j ANDs. Take a
deepest promised path. This proves the bound without enumerating all paths
in the circuit. For general R the tree need not be efficiently constructible
as a whole. Without any rigid input the same argument gives affine answer
leaves, a weaker measure.

For a total scalar f of odd truth-table weight, D(f)=n: if every leaf had
depth less than n, every nonempty accepting affine cell would have even size.
Hence MC(f(x+zw))=MC(f)+n. A total scalar arbitrary f can be embedded by
using f(x) when a=0 and the point test [x=0] when a=1, with one additional
free dummy bit on the f branch only in the sense that the branch ignores it:
on the point branch also require the dummy bit to be zero. This gives odd
weight. The equality concerns the padded function, with no claim of free
padding. The next construction needs no such dummy.

## One forced marker, unrestricted witness choice

Take any search relation R on m bits. Form T on n=m+1 bits u=(a,x).
At a=0 require a legal R(x) answer and marker zero (same promise as R).
At a=1 require a fixed zero answer string and marker [x=0]. Then D(T)=n
when R is total, since the marker has exactly one positive input. For a
partial R this parity inference need not hold. Instead use a **total marker
promise** by allowing a marker-only obligation on empty base fibers:
at a=0 always require marker zero, with arbitrary data when R(x) is empty.
This total selector task may lack an efficient verifier for empty fibers.
It is not used to assert an NP search reduction.

For an ordinary partial NP search relation the following alternative keeps
the verifier and supplies the full width charge. On m-bit x and a separate
mode a, use the same partial T, and switch **only x**, forming

$$
U(a,x,z,w)=T(a,x+zw).
$$

Then MC(U)=MC(T)+m. Indeed at mode one the complete point-test slice forces
m parity queries and a unique answer on the frozen branch. The residual at
z=0 retains both modes and every original x. This argument needs no
information about the domain of R. It works for any fixed-length answer,
including arbitrary satisfying assignments. T has an ordinary polynomial
verifier whenever R does. Embedding the verification in GCR-7 uses exposed
Boolean pins, with auxiliary gate values completed separately. Compiling
pins into descriptor strings and projecting any solver answers must be
charged when applying the bound to a solver.

## Constructive failure or deletion, without a parity oracle

For any candidate circuit for U follow just the pivot path at a=1,x=0,z=1,
w=0. Each pivot value is read from the simulation, keeping the point in the
fiber. If m pivots finish, set z=0 and retain the residual circuit for T.
Any witnessed failure of this residual lifts by reconstructing w from the
pivot equations at the failing input, since the retained output agrees with
the original circuit there. Correctness of the candidate was not assumed.

If the process stalls early, inspect the marker's constant slope in v.
If nonzero, take a=1,x=0,z=0. Choose v to make the marker zero, though the
required marker is one. If zero, take a=1,x=0,z=1. Compare the preserved
point w=0 with a second point obtained by flipping a free coordinate. The
marker is constant and the required answers differ. Evaluate to select the
failure. Both cases give an explicit promised input with known full answer.
The identity minor guarantees distinct points. Flattened affine coefficients
over input and gate wires, substitutions and simulations take polynomial time
in circuit description length and input width. There is no search over
exponentially many leaves. This says nothing about the correctness of a
residual that has not been tested.

## Iteration and a competing circuit

With L banks replace x by x plus the XOR of all z_i w_i. The exact cost is
MC(T)+Lm. For the next bank in the proof keep all others at zero on the
point path, then restore them by setting only the eliminated control to zero.
A later error lifts through every prior substitution. For correct circuits
the upper bound uses the shifted argument once. Thus the algorithm either
exhibits a failure or removes Lm gates while preserving the residual task.
If a baseline lower bound rules out the residual budget this yields a lower
bound, not automatically an efficient witness of failure in the core.

The Lm bank bits already appear as inputs. In the other direction, compress
all w_i to affine maps B_i v of one shared m-bit v with B_i=I. All banks
then collapse to one control (the XOR of the z_i), costing exactly m
additional ANDs for L>=1 by the one-bank restriction. Multiplicity of audit
labels alone cannot pay for independent bank variables. The proof does not
establish a large kernel of the original circuit under z=0. It redesigns
through operand pivots. It gives neither a same-size diagonal challenge
against arbitrary polynomial solvers nor a nonrelativizing or nonalgebrizing
separation.

Background: [parity decision trees](https://arxiv.org/abs/1810.08668)
and [earlier forced pivots](../latex/F27_collective_replacement_2026-12-21/F27.tex).
