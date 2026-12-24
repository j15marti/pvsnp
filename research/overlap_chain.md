# Overlapping SAT residuals and small length increments

[Checks](check_overlap_chain.py) · [Common switch](common_switch.md) · [Address table](address_increment.md) · [Universal audits](audit_groups.md)

Unconditional for the interfaces specified. The additive measure for the later
tasks is parity query depth, not general AND complexity. No class separation.

## Triangular search composition

MC counts binary AND gates with free affine maps, unlimited sharing and
cancellation. A partial search task requires one legal output on promised
inputs. Start with R(x). At step i add a bit e and a private t-bit block u.
The previous task on all previous pins p must still be answered. At e=0
the new answer must be zero and all u are permitted on each promised p.
At e=1 require a solution of Q(p,u) on its promise. The combined promise
at e=1 is that p and Q(p,u) are promised. Earlier requirements are unchanged.
The new relation may depend on every earlier input, with arbitrary nonlinear
dependence. D means deterministic parity decision tree depth with constant
answer leaves, on the promised domain. Ignore empty slices.

For the joint task J after k steps,

$$
MC(J)\ \ge\ MC(R)+\sum_{i=1}^k \max_{p} D(Q_i(p,\cdot)).
$$

Here p ranges over promised earlier inputs. The maxima can occur on
incompatible histories. The proof never needs one history achieving them all.

Proof. Start from the last block and fix a maximizing context only for
analyzing the query tree. At the first AND with a nonzero free-u coefficient
in an operand, branch on the operand value. Earlier ANDs contain no free-u
dependence. Solve for a pivot bit in that operand, replace the AND by zero
or the other operand, and substitute everywhere. After j pivots the original
u is Bv+h(p,e) with an identity minor on the untouched bits. Each branch
preserves every p on the disabled slice. At a terminal node the new answer
is Av+b(p,e) with constant A. On e=0 it must vanish for every v at any
promised p, hence A=0. On the chosen context at e=1 each branch query is
an affine parity of u since earlier wires then have fixed values. Thus a
promised path has at least the required depth. On this path set e=0 and
v=0, preserving the whole earlier task with that many fewer ANDs.
Repeat backwards. This charges actual gates once even under global redesign.
The full tree need not be efficiently constructible. For general relations
the deterministic parity depth of a slice is at most its private bit count.

An extension with any publicly available earlier pins as side information
in the new answer check works identically when the required answer set is
specified by p,u alone. If the new answer can depend on the earlier witness
choice, project to the union of legal new answers over compatible earlier
witnesses and use its parity depth. All previous solutions need not extend
on the enabled slice. The disabled slice still has to retain the earlier
search task for every u. The union may destroy the charge.

## Hard overlapping SAT residuals, with constructive failure

Take R to be SAT search on a shared 3-CNF F encoded by x. Reserve t distinct
variables Z_j in its universe. Each active task asks for a complete assignment
to the same F with Z_j pinned to u_j, implemented by repeated literal units.
The pins may instead equal u XOR any specified mask of earlier pins, computable
in polynomial time for the uniform application. Disabled answers are zero.
Each active search problem contains arbitrary 3-SAT on the other variables
as a restriction, provided sufficiently many variables and slots remain.
There need not be any common assignment across the active tasks. This is a
joint search relation with separate assignments. It has an NP verifier.
It is not one ordinary fixed-slot instance at the same size.

At a tautological shared formula with earlier guards off, all u are legal,
and the new assignment recovers u up to a fixed translation. Consequently
every leaf is a singleton and the increment is at least t per task.
Instead of using an abstract deepest path, follow u=0 at that context, e=1.
If a pivot stalls early, a nonzero slope in any new output gives a wrong
disabled answer at one of two free settings. If all slopes vanish, flipping
a free coordinate at e=1 changes some required pin while the answer stays
constant. Fill the pins and set unpinned variables to zero to certify a
correct answer. Any later error lifts through all previous disabled sections
by reconstructing the eliminated coordinates. Thus for the explicit masks
and circuit one obtains a polynomial-time error-or-deletion procedure.
This does not detect arbitrary errors remaining in the old core.

With shared length n choose k=t=floor(n^(1/3)) and a universe large enough.
The public length is n+O(n^(2/3)) and all active tasks share the entire
original formula. This charge is tight as a method on the variant where
the core ignores the reserved variables and the requested new output
consists only of the pins, with identity mask: kt products e_i u_ij suffice.
For genuinely interacting formulas this upper bound is not asserted.

A stronger warning applies even with complete assignments. If all tasks
pin the same t variables, solve all 2^t restricted problems once, then select
the requested answers. With m output variables and fixed zero masks this
costs at most MC(R)+2^t MC(R)+O(k m 2^t) when each restriction is an affine
substitution into the same SAT template with reserved unit slots. Unpromised
entries may be junk. For t=1 only two restricted solvers serve arbitrarily
many tasks. This upper bound does not disprove a direct sum for distinct
large residuals. It rules out counting hard calls merely by their labels.

## Small shrinkage in a separate ordinary encoding

Use M slots, 4M variable IDs numbered from zero, width b(M)=ceil(log2(4M)),
and length N(M)=3M(b(M)+1). Require legal indices, with no search obligation
on invalid or unsatisfiable inputs. This is SAT search complete by renumbering.
Write c(M) for its selector MC. This modifies the old encoding's universe cap.
It makes the old and new IDs disjoint even when widths agree.

For D>=32 extra slots put h=floor(log2 D), r=h-ceil(log2(h+1)),
T=2^r, K=floor((D-T)/2). Then

$$
c(M+D)\ge c(M)+K(r-1).
$$

Copy M slots with zero extension. Place an aligned table of T IDs starting
at the next multiple of T at or above 4M, followed by K flag IDs. Fewer
than 2T+K extra IDs are needed, within 4D. Pin the table to one at address
zero and zero elsewhere using T units. For each flag use two clauses for
equivalence to its independently addressed table entry. Fill remaining
slots by tautologies. Every input bit is copied or constant. On the
all-zero addresses and a known tautology, eliminate address-dependent
ANDs as above. Without a guard the terminal outputs can be affine. If
fewer than K(r-1) gates were deleted the free direction rank exceeds K,
so one address projection has rank at least two. Its point flag has odd
XOR on a four-point plane through zero, impossible for an affine answer.
This gives the bound and a constructive failure or reduction, as in the
[address proof](address_increment.md).

Take D=floor(M/log2 M). The length ratio tends to one with relative
increase Theta(1/log M), even across a width boundary. The charge is
(1/2-o(1))M, hence Theta(N(M)/log N(M)). Within a width plateau it is
(1/6-o(1)) of the added length. At a width jump that coefficient need not
hold. For a universal audit for this capped encoding a selector on its
range must cost at least c(M+D) by the same self-challenge argument as
[audit groups](audit_groups.md). A valid implementation with one optimal
M-slot call therefore needs at least K(r-1) other ANDs. With several calls
one only gets the sum-of-call-costs upper bound for an implementation
correct for those calls. No automatic independent charge follows.

## Why the recurrence stops

Each pivot consumes one free direction. Even if both constructions are
combined, a chain paid only from disjoint new bits has total charge at most
the total added bits. Parity-tree extraction alone cannot turn this into a
fixed fraction of an unknown superlinear core cost. A proportional gain at
the small shrinkage above would suffice but remains unproved. The four-point
check and disabled slices are structural. No nonrelativizing or
nonalgebrizing separation follows. See also the distinct randomized model
in [Direct Sums for Parity Decision Trees](https://arxiv.org/abs/2412.06552).
