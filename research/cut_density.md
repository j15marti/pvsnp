# A two-sided witness density bound for one-pin GCR-7

24 December 2026. Unconditional for the reversible [U3710](one_pin.md) problem. No separation. [Finite control](cut_density_check.py).

Use odd width w at least three, fixed public reversible NOT, CNOT and Toffoli rows as specified in U3710, a single initial pin p=0 and odd terminal parity h. Let k count product rows and N charge the full explicit encoding. U3710 gives NP-completeness and a deterministic branching upper bound of $2^k$ times polynomial overhead. We bound the actual fraction of satisfying initializations, even if implementations share arbitrary computations.

## Cut identity

Write the permutation as $U=V\circ W$. On a uniform state z at this cut let $a=p\circ W^{-1}$ and $b=h\circ V$. Both bits are balanced by bijectivity. Hence the counts of mismatches 01 and 10 are identical. A 01 mismatch maps bijectively by $W^{-1}$ to an allowed witness. Therefore
$$
\Pr_{x:p(x)=0}[h(U(x))=1]=\Pr_z[a(z)+b(z)=1],
$$
with addition over the binary field. This equality holds at every cut, without any independence of the bits. Sampling on the left is sufficient.

## Structural bound

For any chosen ordinary XOR-AND circuits realizing a and b with respectively r and s binary ANDs, their algebraic degrees are at most r+1 and s+1. Indeed replace the last AND output by a free input. The final output is affine in the gate outputs and inputs, so for a direct proof of the general bound use the following stronger induction. A product of j affine combinations of inputs and gate outputs has Boolean degree at most j+r. Expanding in the last gate output and using its idempotence leaves terms without that gate or terms containing one copy and at most j-1 other factors. Substitution of its two affine operands gives at most j+1 factors over r-1 gates. The base r=0 is immediate. This accounts for fan-out and cancellations.

A nonzero multilinear Boolean polynomial of degree D is one on a fraction at least $2^{-D}$ of the cube. Fix all coordinates outside a highest-degree monomial arbitrarily. Its coefficient persists, so the remaining cube has at least one nonzero point. This is the standard Reed-Muller minimum-distance argument.

On YES the discrepancy is nonzero. Consequently for **every** cut with these circuits the witness density is at least $2^{-1-\max(r,s)}$. In particular split after $\lfloor k/2\rfloor$ products. Each row costs at most one AND in either direction, so
$$
\Pr[\text{witness}\mid p=0]\ \ge\ 2^{-1-\lceil k/2\rceil}.
$$
The exponent can be capped by w-1 using integrality. More generally actual discrepancy degree suffices. Minimizing the maximum over implementations is a semantic bound, without an algorithm to discover optimal circuits.

## Consequences and limits

For $d=\min(w-1,1+\lceil k/2\rceil)$ independent uniform trials on the allowed inputs give miss probability at most $\exp(-t/2^d)$ after t draws on any YES. Each trial samples w-1 bits and evaluates the original rows in polynomial(N) time. Thus $O(2^d\log(1/\epsilon))$ trials suffice for error at most epsilon (round up). NO never produces a false witness. A failed finite batch is inconclusive. Exhaustive enumeration remains available. This is a randomized upper bound and does not improve the deterministic exact count.

Conversely a YES density $2^{-L}$ forces each reversible realization of the same acceptance predicate with the stated pin and parity to use at least $2\lceil L-1\rceil-1$ product rows, by integer rounding (also at least zero). This concerns implementations preserving density, not arbitrary decision procedures or reductions changing witness multiplicity. A single Toffoli on three lanes followed by two CNOTs adding the other lanes to the target gives terminal parity equal to the original target XOR the product. Pin the target to zero. Density 1/4 attains the displayed bound at k=1. No general tightness claim.

The two-sided maximum can be replaced by a smaller degree when common terms cancel, as in [U3711](quadratic_cut.md). Any reversible permutation gate preserves the probability identity. A free oracle toggle by an arbitrary function of the other lanes defeats the product-count estimate: choose their conjunction and cancel their parity with CNOTs. This permits density $2^{-(w-1)}$ with zero charged ordinary products. This model distinction does not show a nonalgebrizing separation.

The three-lane control enumerates every word of length zero through five over nine gates, checking both mismatch counts and the lower bound. It gives 65,337 YES and 1,093 NO words. No priority claim for degree or distance inequalities.
