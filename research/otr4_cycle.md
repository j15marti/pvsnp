# Cyclic permutation repair forces extra intermediate functions

[Checks](check_otr4_cycle.py) | [Preceding frame](otr4_perm.md)

## Family and scope

Let m=2^l-1 >=5, s=m-1, d=s^2 and h=d+1. Write permutation matrices as maps on column vectors. Three unknown permutations obey

    PQ=A, QR=B, RPQ=C.

Here A,B,C are independent permutation data (unrelated to the register names). The unique answer is R=C A^-1, Q=B R^-1, P=A Q^-1. Thus the family is easy uniformly. The point is to force internal functions beyond the affine dimension of these answers and to tolerate some incorrect inputs.

Use the zero reference, b, seed, row trees and column coverage tests of the linked OTR-4-v2 frame for each permutation, with one forbidden last leaf in every tree of size m+1. Index columns as the trees and rows as the possible images. Test that all forbidden leaves vanish. Encode every input matrix bit by a site with zero instruction output (01111 on zeros) routed to b for one and address zero for zero. Its value is b times that bit. Test the three displayed equalities by computing PQ, QR and R(PQ) from candidate leaves. For example for each product entry OR the m pairwise ANDs by a balanced tree. Use direct 00010 AND, 01110 majority with a one operand for OR, XOR via copying a bit and routing to the other, and the previous switched NAND construction for negations. All computed wires follow their dependencies, apart from the legal free choices and feedback. Conjoin all tests with b to get o and append u=NAND(o,o), z=NAND(z,u).

At b=0 every data site is zero regardless of its address, and all choices are forced inactive. Evaluate the prefix and set z=1. Exactly the final third-layer equation fails. The supplied starting triple is constant across the family. At b=1 each accepted permutation determines the trees and every auxiliary site uniquely. The frame bits are affine in the raw entries at common fixed-width encoding length N. There are O(m^3) sites, with O(m^2) active or changed including auxiliaries: in each matrix product exactly m pair products are active and at most O(m log m) OR sites on their paths, with O(m^2) comparison sites. The three copies change only constant factors. There is no claim that the bytes encoding the addresses are sparse.

## Theorem

Consider a fixed-format full witness generator, charging decoding, on the entire family. With random tape fixed count binary ANDs, with unrestricted affine maps, fanout, cancellations and retention. Put D=3d. For every nonnegative integer k with 4^k < s:

* Every exact generator has at least D+k ANDs. Modulo affine inputs the span of gate functions has at least k dimensions outside the span of the D independent answer functions.
* Every circuit with fewer than D+k ANDs fails on a uniform input triple with probability at least (s-4^k)/(2h^2).
* If a fraction gamma of tapes meet that budget, the identity map already gives defective tapes on that fraction. Some single promised input has failure probability at least gamma times the displayed bound. If gamma >= 2^-N this is sufficient for an amplification contradiction if forced universally. It is not forced here.

## Matrix facts

Over F2 split the natural m-space into the constant line and the even-sum subspace U of dimension s. Odd m makes the sum direct. In this basis every permutation acts as (1,X) with X invertible. Differences of permutations span all End(U): the four-corner rectangles from exchanging two columns of a permutation span the s^2-dimensional space of matrices with zero row and column sums. Thus the compressed matrices affinely span the full s by s space, as do their inverses. Below use compressed matrices and the same letters. They are affine readouts of the original entries and conversely on permutations.

Call a scalar target any nonzero linear functional of the formal entries of P,Q,R in these coordinates. A mixed difference matrix of a bivariate function f is obtained by XORing the four values at (x,y),(x0,y),(x,y0),(x0,y0). This kills additive functions of the two sides. Evaluate each side on any h permutations forming an affine basis, with the first as base point. If the second side is used inverted choose an affine basis in its inverted coordinates. For a nonzero linear form L the mixed matrix of L(XY) has rank at least s: after the basis changes this is the bilinear form on two matrix spaces. Writing L(Z)=trace(HZ), the rank is s rank(H), since X maps to HX and trace pairing is nondegenerate. An invertible fixed middle factor changes no rank.

For a target involving P or Q fix A. With Y=Q^-1=C A^-1 B^-1, P=A Y, Q is obtained from Y by the linear adjoint relative to the nondegenerate dot product on U, since permutations preserve it. Thus the P,Q terms combine into L_A(Y). The R term depends only on C. For at least half the A, L_A is nonzero. If the P coefficient vanishes this is immediate. Otherwise the exceptional A satisfy H A=H' for fixed H nonzero, a coset of a proper stabilizer if nonempty. Properness follows from the difference span. Condition on a good A and take bases on C and B^-1. For a target involving only R use C and A^-1, fixing B arbitrarily. Thus no nonzero scalar target is affine in the raw inputs, and the output dimension modulo them is D.

## First intersection and errors

For each target plus arbitrary affine input terms, every j-AND scalar circuit has disagreement probability at least (s-4^j)/(2h^2) when 4^j<s. Indeed, with the third input fixed the circuit is an affine output plus a function of at most 2j affine slopes in the two remaining inputs. This follows by expanding each operand as raw affine plus earlier gate outputs. The left-side slope signature has at most 4^j values. After mixed differencing, the circuit matrix therefore has rank at most 4^j, including with reconvergence. The target mixed matrix has rank at least s on the grids above. Thus the original grid contains at least s-4^j wrong cells: mixed differencing is multiplication by row and column maps, so its error rank cannot exceed original error rank, which cannot exceed error weight. Independently translate the two affine bases by uniform permutations in their chosen coordinates. This preserves the basis property and makes each grid cell marginally uniform on the two free inputs. Average and use the good fixed-input probability.

Let S be all successful inputs of the circuit under review. Work modulo restricted affine input functions on S. If a nonzero formal target becomes zero in this quotient, an affine function already agrees with it on S. Apply the scalar bound at j=0. Otherwise the target span on S has dimension D. With q<D+k gates, either q<D (impossible in this case) or at most k-1 dimensions of the gate span on S can lie outside the target span. Among the first k gates there must be a dependence modulo targets. To ensure it yields a nonzero target, first remove labels affine in inputs and earlier gates on S, substituting downstream. This keeps the output unchanged on S, leaves at least D gates, and makes the labels independent there. Since k<=D, the first k labels now give a nonzero formal target on S up to affine terms. The scalar bound applies to this fixed k-gate linear readout, even though chosen using S. Every disagreement lies outside S. For k=0 only the first case can occur. This proves the error claim. On the full domain the first k independent labels must be independent even modulo targets, proving the hidden dimension statement. Average the deterministic error bound over tapes to finish.

## Limits

The additive guarantee is logarithmic in m. The inverse above followed by evaluation gives a uniform polynomial-size generator with zero error. The argument works with arbitrary redesign inside the charged model. It does not prove a lower bound against all polynomial time. Finite checks verify inversion and augmented ranks on small basis grids and scalar ranks for m=3, not the serialized frame or arbitrary circuits.
