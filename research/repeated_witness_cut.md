# Repeated GCR-7 witnesses across a bounded state cut

Unconditional exact calculation. Related [continuations](continuations.md) and [live blocks](live_block_selector.md). No unrestricted separation or priority claim.

## Interface

Fix d,k >= 2. All d+k original bits u,x are freely available in every round. Put C=AND(u) and require all k outputs Y_i=C x_i. In the Boolean GCR template with bits shifted to 1,2 use a chain of binary ANDs for C and k final ANDs, each relation encoded by the standard three clauses. Pin the data. The complete assignment includes chain wires. For the exact repeated bound below only Y is requested. Equivalently use width d+2 clauses for each equivalence Y_i iff all u and x_i, with one long clause and d+1 binary implications, so that the entire witness follows affinely from the report and free inputs. This latter version uses growing width if d grows. An independent unconstrained Boolean menu can supply ties without affecting the result. Every input is satisfiable.

Require a fresh report in each of L scheduled rounds. Between rounds at most s data-dependent bits persist, including registers, accessible previous reports, control and all readable memory except raw inputs. Reports are write-only unless retained within this budget. Within rounds allow arbitrary state, fan-out, affine maps and redesign. Count the binary ANDs of the fixed-clock Boolean unrolling, including multiplexing and data-dependent routing. Round boundaries are fixed. Reuse of a physical gate in another cycle is another occurrence. A gate driving many consumers in one evaluation has one producer ID. No charge for data-independent code or constants.

## Exact total

The first report costs d+k-1. Every subsequent report costs at least f(s), where

- f(0)=d+k-1,
- f(s)=k-s+1 for 1 <= s < k,
- f(s)=0 for s >= k.

These bounds are simultaneously attainable, giving total d+k-1+(L-1)f(s).

**Cold start.** Work modulo the affine functions of u,x over GF(2). The k outputs are independent there, and every nonzero combination has degree d+1. The first d-1 AND outputs have degree at most d by the usual degree bound (eliminate the last product as a formal variable, multilinearize, then substitute its two affine factors, increasing degree by at most one per elimination). Hence at least k further ANDs are needed, even with arbitrary cancellation. Compute C once and multiply by each x_i for equality. Compare the vector degree argument in [Boyar and Find](https://arxiv.org/abs/1407.6169).

**Warm start.** Grant arbitrary Boolean functions for the s retained bits. With t fresh ANDs, s+t >= k by dimension modulo affine functions. Suppose equality and s<k. The cache and gate outputs then span exactly the target space modulo affine functions. Each cached bit is an affine function plus C times a linear form in x. Pick a nonzero v in the common kernel of those s linear forms. Restrict x=zv for a new scalar z. Every cache bit becomes affine. At least one requested output is Cz of degree d+1, so a first fresh gate exists. Its restricted degree is at most two. By equality of spans it is affine plus a scalar multiple of Cz. Since d+1>2 it must be affine on this restriction. Induct through every fresh gate in the same way. The final outputs would be affine, a contradiction. Thus s+t >= k+1. Retain C and s-1 reports for equality when 1 <= s < k. With s >= k retain all reports. The same cache can be copied at every boundary.

## Algorithm, hardware and limits

If the synchronous hardware has at most P binary AND sites per tick including its memory interface, a T-tick unrolling has at most PT instances. In particular PT is at least the exact total above. This is a work constraint and does not assert a matching tick bound. A unit-cost RAM lookup is not a single binary AND. Branch-dependent skipping can leave unused sites in a fixed unrolling, so this does not count only active instructions.

For k=2,s=1 the second report needs two gates, even though the naive rank deficit is one. With k retained bits every later charge vanishes. The task explicitly demands repeated reports. Ordinary search demands one and can hardwire the common-factor strategy. This example neither forces repeated reporting on a static solver nor exceeds linear cold cost. The prefix and suffix describe one execution and their hardware and software costs must not be added twice.
