# The same complete selector can have zero or quadratic common rank

A limitation on the [U3741 proposal](residual_squares.md). See also [U3743](visible_squares.md) and [finite checks](check_selector_bases.py). No separation claim.

## Result

Use n=2k vertices and planted size t=floor(k/2). From any correct half-clique YES selector C construct two implementations of one and the same selector, equal even on NO inputs, with the same number of binary AND gates and the same internal rank on every planted residual. The dimension of the intersection of their respective residual spaces, taken over T **within** each implementation, is zero for the first implementation and Ω(k²) for the second. The second even has Ω(k²) common directions spanned by squares with a single fixed unique answer.

Both are uniform polynomial-overhead transformations if C is uniform, and the AND overhead is O(size(C)+k²) in total. This statement does not assume a polynomial-time clique solver exists. Exhaustive search gives an unconditional fallback. The constructed full circuits are not claimed minimum.

For a domain D let R(D) be the span over the binary field of the vectors obtained by XORing the list of all AND wires around each unit input square contained in D. Let Y be the YES domain and Y_T its part with all edges of a t-set T present. On a Boolean downset, dim R is the dimension of the span of gate functions modulo affine inputs. Indeed a linear combination vanishing around all squares agrees with the affine interpolation on zero and singletons by induction on support. The same holds for an affine combination on a full cube. All ranks use original gate labels.

## One function and two bases

Fix two halves A and B. Return A if it is complete, else B if complete, else C. Write x for missing pins inside A and M=binom(k,2). Compute the A test by a prefix chain

$$Q_i=\prod_{l=1}^i(1+L_l(x)),\qquad Q=Q_M,$$

where the L's form any invertible binary basis. The first factor is affine and each later prefix is one AND. The final Q always tests x=0. This chain uses the minimum M−1 products for its output by the degree bound. With B complete and no cross edges, the wrapper's A membership function is exactly Q. The full task of selecting some witness need not enforce this tie rule.

For the remaining computation partition the internal edges of B into a constant number of groups E_j, each covered by a t-set T_j. Partition B into blocks of at most floor(t/2) vertices and group edges by unordered block pair, allowing equal blocks. Omit empty groups. Compute m_j as OR of the missing bits in E_j. Start with P_0=1 and set

$$d_j=m_j P_{j-1},\qquad P_j=P_{j-1}+d_j,\qquad a_j=d_j(1+Q).$$

All arithmetic is Boolean. Simulate a separate copy of C for group j with inputs multiplied by a_j, constants replaced by a_j times the constant, and XOR and AND gates unchanged. Its answer is a_j C by idempotence. With A and B also denoting their fixed membership vectors, return

$$B+(A+B)Q+\sum_j(a_j B+a_j C).$$

This is the stated selection rule. All ANDs outside the Q chain belong to some group j and vanish on Y_{T_j}. For the OR use successive u+v+uv, whose products vanish on all-zero missing pins. In the masked copies use constants as specified, including at NOT gates. Hence every common discrepancy vector has zero coordinates outside the chain.

## Direct basis

Take L_i=x_i. For each product i>=2 choose T containing its edge. On Y_T the factor equals one and Q_i=Q_{i-1}. Thus a common discrepancy vector has equal adjacent chain coordinates, starting with coordinate 1 equal to zero since Q_1 is affine. The common intersection is zero.

## Mixed basis

Here is a uniform construction of d=Ω(k²) linearly independent initial forms that remain independent after the pins internal to ANY T have been set to zero. Work for sufficiently large k. Set

$$a=\lceil\log_2 k\rceil,\quad w=\lfloor(k-1)/2\rfloor,\quad l=\lfloor w/a\rfloor,\quad d=a l(k-t).$$

Number A cyclically. At vertex i use its edges to i+1 through i+w modulo k. No such outgoing slots overlap. Encode d message bits as l polynomials of degree below k−t over the field with 2^a elements. At each vertex write the l evaluations at its distinct field point, in binary, into la outgoing slots. Leave other positions zero. This binary linear encoding is injective even after erasing internal T edges. At least k−t vertices of A lie outside T and all their outgoing slots remain, so a surviving zero word forces every polynomial to be zero by the root bound. The images of the d binary unit messages are the coefficient rows of L_1 through L_d. Complete them to a basis by elimination. The field may be constructed by testing binary monic polynomials and possible divisors of degree at most a/2 in polynomial time in k.

Fix T. Keep B complete and the cross edges exactly those internal to T. Vary the unprotected A edges freely. The entire cube is YES and all non-chain ANDs vanish. On this cube choose the affine slice L_d=1. The first d−1 linear forms can still vary freely. The chain coordinates 2 through d−1 have distinct degrees 2 through d−1 and later coordinates vanish. Thus their entire coordinate space of dimension d−2 is available as discrepancies on that slice, using affine parallelograms.

For clarity about ordinary unit squares, the slice lies inside the domain where A is incomplete. On this domain B is the unique answer, since every mixed clique lies inside T. In free PRESENT A bits the domain is the cube without its top point, hence a downset. Any linear combination of the gate coordinates vanishing around every unit square on that domain is affine there, and so vanishes around every parallelogram of the slice. Taking annihilators proves the same d−2 directions are spanned by actual unit squares with the unique answer B, for every T.

## Equal ranks one residual at a time

For either basis, fixing the T edges leaves h=M−binom(|A intersect T|,2) free internal A pins. Scan L_i in order after restriction. A dependent form leaves the current product unchanged since the preceding forms all vanish wherever that product is one. An independent form increases its degree by one, as seen in independent linear coordinates. Thus the chain rank modulo affine functions is exactly h−1 for large k. The cube with B complete realizes this entire rank with every non-chain coordinate zero. On Y_T the projected non-chain gate functions are identical in the two implementations since they use only Q, never intermediate Q_i. Rank-nullity gives equal total ranks, also for Y by taking the empty planted set.

Thus the global correctness requirement does not determine the geometry of common internal rank, even with the same input-output map, cost and individual ranks. This does not rule out proving a lower bound on the span of all residual spaces, or a theorem about optimal implementations. Large intersection and large total span can coexist.
