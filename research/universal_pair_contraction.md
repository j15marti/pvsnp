# Universal contraction for ternary pairwise witness search

Compare [two anchors](two_anchor.md) and [dense clauses](dense_variable.md). The result here uses a different input family. No separation or priority claim.

Use m named positions with domain {0,1,2}, arbitrary forbidden-pair bits on each pair of positions, and optional unary bans. A solver must return one complete assignment on every YES input, with a fixed injective encoding per position. It may return anything on NO inputs. Count binary AND gates with free affine operations over GF(2), sharing and cancellation. Let W(m) be minimum size. For m at least two,

$$
W(m+1)\ge W(m)+3m.
$$

More precisely, an explicit candidate of size s yields either a satisfiable failure or one circuit of size at most s−3m solving all smaller inputs if the parent is correct. The transformation uses polynomial time in m and explicit circuit size. It only needs arbitrary smaller tables, not symmetry of graph coloring.

## Universal embedding and two tests

Keep every old pin x free. Call the new position z. The 6m free bits b are the bans between z in {1,2} and each old position/value. Normally allow z=0 unconditionally, with no other change. Hence for every b, even if b depends on x, every old witness extends and every extended witness projects to an old one.

For testing introduce two selector bits e,c. At (0,0) use the normal embedding. At (1,0) and (0,1) evaluate at x=0 with independently chosen fixed old tables, chosen bans for z=0, and b XOR a test-specific fixed offset on the 6m pins. Supply all shifts by affine combinations of e,c. No condition at (1,1) is needed. Test tables are chosen after the pivot rows are computed.

## Pivot schedule independent of test values

Process products in topological order. Maintain each processed product independent of the remaining free b coordinates, though it may depend on x,e,c and earlier processed products. For the next two affine operands take a basis of their rows on the remaining b coordinates. For each basis operand U impose

$$
U=U(0,0,0,0)+(U_1+U(0,0,0,0))e+(U_2+U(0,0,0,0))c,
$$

where the first evaluation uses the all-zero normal input and $U_i$ is its value on test i with original b=0. Solve jointly for one pivot coordinate per basis row. Earlier products use no remaining b. Both operands now have zero free row, and a positive-rank step makes at least one operand constant on the normal branch. Save one product there. Zero-rank steps may be retained. All substitutions are triangular and affine in available wires, so on the normal branch no new product is charged.

The pivot rows depend only on the original b coefficients and prior row operations. Their homogeneous parts are independent of both test tables and the offset. Equivalently compute the common nullspace L of all direct b rows of product operands when earlier gates are formal wires. Its codimension is the total pivot count. On either test the possible original b vectors after substitutions are exactly L, since b=0 was preserved and all earlier products are constant in the free coordinates. The output slopes on L coincide at both tests. One can therefore choose the second test after computing L. No exponentially large advice table is required.

## Incompatible completions

At the first test force a single old assignment by old pair tables and always allow z=0. This forces all old output slopes to vanish on L, since the input is satisfiable throughout L. Suppose at most 3m−1 products were saved. At most 6m−2 pivots occurred, so dim L is at least two.

First suppose some v in L has two nonzero pins (h,j,a) and (g,k,b') with distinct old position/value pairs. Choose old assignments A,B differing at every position with $A_j=a$ and $B_k=b'$. This is possible also when j=k because then the prescribed values differ. Force precisely these two old assignments by allowing only their two pair patterns on each old pair. Since m is at least two and the strings differ everywhere, these tables enforce a common choice throughout.

Forbid z=0 throughout the second test by banning all its pairs to the first position. The four channels (helper label, old string) in $\{1,2\}\times\{A,B\}$ use disjoint banks of m pins. At the second test assign the offset zero on channel (h,A), and equal to v on channel (g,B). On each remaining channel set its first pin to one and its second to one XOR the corresponding bit of v. Thus at original b=0 the unique witness is (h,A), and at b=v it is (g,B). Their old assignments differ, contradicting the common zero old slope.

Otherwise all vectors of L are supported on the two helper pins of a single old position/value pair. Indeed if two different pairs appeared separately their sum would have both. Dimension at least two implies L is that entire two-bit plane. Choose the first test's forced old assignment to avoid this position/value pair. Use all ones for the first offset. Both helper values 1 and 2 are then impossible throughout L, so the helper output slope vanishes too. At the second test force an old assignment using the pair, forbid z=0 and set the offset zero. Toggling just the first or just the second of the two pins forces opposite helper labels. This contradicts the zero helper slope.

All test inputs used for the contradictions are satisfiable. Evaluating the candidate on the first and second tests at the compared points yields a concrete error if the saving fails. The needed v is a basis vector or a sum of two basis vectors. Otherwise wire the normal branch, setting the remaining free coordinates to zero and dropping z. The very same wiring handles every smaller instance. Iterating gives W(n) at least 3 times (binom(n,2)−1) plus W(2). The 9 binom(n,2) pair pins already grow quadratically. The increment does not force superpolynomial growth or establish a barrier crossing.

Finite check: for m=2 the offset rule was tested for all 4,083 vectors of weight at least two, using a singleton old assignment when both selected pins refer to the same old position/value. This checks the channel construction only.
