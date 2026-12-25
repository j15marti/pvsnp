# Exact sharing across overlapping OTR-5 and GCR-5 inputs

[Checks](check_otr5_overlap.py) | [Linked OTR-5 U3821](OTR-5.tex) | [GCR-SAT-v5 U3708](witness_gcr_overwrite.md)

This gives a counterexample to adding restricted costs on the basis of overlap, independence and small correlations alone. It does not rule out a harder family.

## One fixed solver

For n >= 2 take input strings X,Y,Z,R of n bits each. Y is a common coordinate for comparing restrictions. To make all four strings participate in the unrestricted computation use V=X XOR Y XOR Z. With P_0=0 define for i=1,...,n

    U_i = V_i XOR P_(i-1)
    P_1 = U_1,   P_i = U_i AND P_(i-1) for i>=2
    A_i = R_i AND U_i.

Require all P,A bits. The preceding witness value controls the next computation. This dependence is triangular. One circuit uses 2n-1 ANDs with arbitrary reuse. For each binary mask b restrict Z_i=b_i Y_i. Then V_i=X_i XOR (1 XOR b_i)Y_i. Each region has 2^(3n) points and regions at distance d intersect on 2^(3n-d) points. Their common intersection has 2^(2n) points.

On every restriction the exact minimum is 2n-1. Set Y=0. The U bits are a triangular bijective function of X, and

    P_i = X_1 product_(j=2..i) (1 XOR X_j).

The P_i for i>=2 are independent modulo affine functions by their distinct leading degrees. In any affine relation involving A_i, the coefficient of R_i is a constant plus the corresponding scalar times the nonconstant U_i, forcing that scalar to vanish. Thus 2n-1 independent nonlinear outputs are required. Each AND contributes at most one dimension beyond the affine span. This proves equality even on the common intersection. Consequently the sum of exact restricted optima divided by the universal optimum on this family equals 2^n.

## Exponential simultaneous cost

Use common coordinates X,Y,R and define F_b=P_n XOR parity(A) on restriction b. These 2^n functions are independent modulo affine functions. Set R=0. The degree-n part is the product over i of X_i XOR (1 XOR b_i)Y_i. Its coefficient at the monomial taking Y on S and X elsewhere is the indicator that S is contained in the zero set of b. This subset incidence matrix is triangular with unit diagonal after ordering by cardinality. Hence any circuit returning every F_b at once needs at least 2^n ANDs, even if it can share everything. The same lower bound applies if all are affine readouts of one retained state on common coordinates.

Under uniform X,Y,R the sign correlation of F_b and F_c is exactly 2^(-distance(b,c)). Averaging over R eliminates all terms unless the U vectors agree. By triangular invertibility this means V agrees, which forces Y to vanish precisely on the differing coordinates in the sense of imposing zeros there and no constraints elsewhere. On agreement P also agrees. Greedy deletion of Hamming balls of radius floor(n/4) retains at least 2^((1-H_2(1/4))n) masks with exponentially small pairwise correlation. The same exact sharing ratio equals the size of this subfamily. H_2 is binary entropy.

## Coordinate restrictions with an easy common intersection

Pin Z=0. At coordinate i pin Y_i=0 if b_i=0 and X_i=0 otherwise. Use the same common X,Y,R coordinates, ignoring the pinned arguments. Now V_i selects X_i or Y_i. Every restriction still has independent uniform V, and the lower bound follows by renaming its live coordinates. Two regions at distance d intersect in 2^(2n-d) points. The common intersection has X=Y=0 and arbitrary R, so all required P,A outputs are zero there. The degree-n products now give distinct monomials directly. Agreement requires X_i=Y_i at each differing position, giving the identical correlation formula. Both the exact cost ratio and the approximate bound below persist. There are no affine substitutions needed to create these regions, only coordinate pins.

## Approximate answers

For each restriction individually, under uniform X,Y,R and independent coins a q-AND circuit with q<=n has probability at most

    min(1, sum_(j<=e) binom(n,j) (3/4)^(n-q))

of getting all but e of the A bits correct. Fix coins. A space of n-q output masks kills all AND columns. For a mask of weight w the parity of true A has absolute correlation at most 2^(-w) with any affine function. Average over R first, which pins w independent uniform U bits or gives zero. Expand the indicator of the masked equalities for any fixed error pattern in characters. Project the mask space bijectively onto pivot positions. Full weight dominates pivot weight, giving the stated average, then union over patterns. Thus q<=3n/4 and e<=n/100 give success at most 2^(-0.0229n). This concerns designated bits only. Robust hardness below the budget still does not add across regions.

## Compiling the relation

Use U3821 blocks with pinned input bits (one constant option per input), then two options in increasing value order for every computed bit, using the same appropriate XOR, copy or AND opcode for both options. No acceptance role is needed. The header proof applies unchanged. All serialized data are affine in input bits. Each returned binary start has two fixed possibilities, so each bit is affine in the computed value and a differing bit recovers that value up to complement. The 2n-1 bound is exact for complete position output on this fixed family, with free affine operations. For approximate results decode even malformed outputs by a fixed differing bit.

For U3708 pin inputs, impose affine steps in the background and encode each AND by constant-size clauses using its selector construction. Select the first true literal in each valid clause. This costs O(1) ANDs per clause. The numerical cyclic extension has two fixed encodings per free bit. Thus full witness cost is O(n) with the same lower bound by projection, not necessarily the exact OTR-5 optimum. The argument permits retaining every intermediate result. The families are satisfiable by construction and their syntax is fixed at each n. A general solver must handle them, but this upper bound says nothing about its cost elsewhere.

## Boundary

A multi-output lower bound on the common coordinates only transfers if all the answers are forced into the same execution with suitably cheap decoding. Substituting a different input into one circuit for each mask is not such a decoding. This example exhibits the exponential gap even when all specializations are independent modulo affine functions.