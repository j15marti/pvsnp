# Adding a variable to the complete clause-presence encoding

Scoped unconditional results. Use all N=8 binom(n,3) distinct proper three-literal clause bits for n>=3. A bit names a triple and its unique falsifying pattern. Assignment y is available exactly when every matching bit is zero. All subsets of clauses are legal. Over F2 count binary ANDs with affine maps and fan-out free. D is minimum decision cost, W minimum assignment cost (arbitrary on NO), J minimum joint cost, H minimum cost to emit all 2^n availability bits. Each minimum permits complete redesign. This is a dense SAT encoding, distinct from the fixed-slot and reversible encodings.

## 1. Full-domain bounds

Write t=binom(n,3). Variable sign flips permute formulas in orbits of power-of-two sizes. A fixed formula contains all eight patterns or none per triple. Only the empty fixed formula is SAT. Thus the number of SAT inputs is odd. The XOR over the cube extracts the full monomial, so decision degree is N. Hence D,J>=N-1.

Given an s-product witness circuit with output w, decision equals the sum over y of

    [w=y] times product over triples T of (1+x_{T,y restricted to T}).

On NO every summand vanishes. On YES precisely one is one. Each summand is a product of n+t affine expressions in inputs and gate values. By the [U3713 degree proof](cut_density.md) it has degree at most s+n+t. Indeed eliminating the last AND by idempotence increases the number of factors by at most one. Thus W>=7t-n. No assumption on NO answers is needed.

For n>=4 each availability bit has a distinct degree-t top monomial, giving 2^n independent outputs modulo degree below t. The first t-2 products have degree below t, hence H>=2^n+t-2. For n=3 the outputs are affine and H=0.

A shared construction of cost A(n,k) for all availability bits of proper k-clauses uses A(n,0)=A(k,k)=0 and

    A(n,k)=A(n-1,k)+2 A(n-1,k-1)+2^n   (0<k<n).

Compute old availability once, compute the two banks of (k-1)-clause availability for the new variable values, and intersect per assignment. For k=0 use the one empty clause. This gives H upper bounds 0,48,192,544 at n=3,4,5,6. For four variables, in the narrower model using only ANDs of complemented presence bits, 48 is exact. Every two distinct target monomials share at most one factor, so no product of two distinct factors can feed both. Each needs three products. This argument does not exclude XOR cancellation.

Prefix OR of the 2^n availabilities costs 2^n-1 further products. Consecutive prefix differences give the first available assignment in one-hot form, with a free affine conversion to binary. This also returns decision. Search alone can default to the last assignment, saving one product. Thus J<=A(n,3)+2^n-1 and W<=A(n,3)+2^n-2.

## 2. Growth under arbitrary redesign

Put r=binom(n,2). Then

    D(n+1)>=D(n)+2r-1,   J(n+1)>=J(n)+2r-1,
    W(n+1)>=W(n)+r.

Use the two-anchor pivot of [U3729](two_anchor.md), Section 2. The following gives the full application. Let z be the new variable. Retain all old inputs x. In the bank forbidding z=1 keep 2r free bits b=(u,v), one for each old pair at pattern 00 and one at 11. Set other bits in that bank to zero. In the bank forbidding z=0 use controls as specified below. All controls zero let every old witness extend with z=0 regardless of b. Dropping z then recovers the old search task and decision is unchanged.

Use two reference settings with b=0 and a control c taking 0 and 1 respectively, which becomes zero on the old residual. At each step take the earliest product whose operands involve a free b coordinate in affine normal form. If an operand or their XOR has nonzero free row and equal anchor values, fix that form to its anchor value by solving for a free coordinate. The gate simplifies, including when operands become equal or complementary. Otherwise choose an operand with nonzero free row. Its values differ between anchors. The other row is zero or identical, since otherwise the XOR would work when both rows are nonzero. Set the chosen operand to its first anchor value XOR c, solving for a free coordinate. This makes both operands independent of remaining free bits. Keep the product until controls are zero, when it simplifies. Earlier products are independent of remaining free coordinates. Thus all substitutions are triangular and preserve both anchors. After j steps the original b at both anchors ranges over the same linear space L of dimension 2r-j, with an identity minor in untouched coordinates. Stop when no product has a free operand row. Outputs are now affine in free bits with identical slopes at both anchors.

For decision and joint search take old formulas forcing respectively all zeros and all ones by forbidding every other pattern per triple. In the z=0 bank set the 00 pattern for each pair to control e, and the 11 pattern to c. Use (e,c)=(1,0),(1,1) at the anchors. Both force z=1 whenever satisfiable. The decisions on L are respectively [u=0] and [v=0]. Both equal one at zero and have common affine slope. Their simultaneous one-set on L is just zero, yet has codimension at most one. Hence dim L<=1.

For witness search set both 00 and 11 patterns of the z=0 bank to c. At c=0 use the old formula forcing all zeros. The old witness bits are constant for every b since z=0 remains possible. At c=1 use the old formula allowing exactly the two constant strings by forbidding every nonconstant triple. The old output bits must still have zero slope. If dim L>r, L contains both a nonzero (u,0) and a nonzero (0,v) by dimension. These are satisfiable and force opposite old assignments, impossible for constant old outputs. Therefore dim L<=r.

Finally set all controls to zero and fix remaining free coordinates to zero. The original x is still arbitrary, and the substituted b can depend on x without affecting old feasibility. At least j products disappear including all postponed pivots. This proves the inequalities for any parent implementation, including one unrelated to an optimal smaller circuit.

## 3. Limits

The ratios D(4)/D(3)>=31/7, J(4)/J(3)>=31/7, W(4)/W(3)>=24/6 and W(5)/W(4)>=65/62 follow from Section 1. At six variables the increments above five are at least 19,19,10 respectively. The additive increments are quadratic and telescope to cubic growth in n, linear in N. Even a hypothetical cost profile N for all three tasks satisfies the asymptotic lower inequalities. An eventual multiplier bounded away from one would suffice for a superpolynomial lower bound but is unproved. H has exponential output dimension and is not compulsory for a single witness. No oracle barrier escape or class separation follows.
