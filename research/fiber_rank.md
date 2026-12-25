# Removing gates throughout a five-bit OTR-4-v2 matrix solver

[Finite controls](check_fiber_rank.py). Uses [U3758, literal encoding](otr4_matrix_prefix.md) and compares [U3759](adaptive_prefix.md) and [U3772](joint_rows.md). Scoped unconditional theorem. No separation or priority claim.

## U3774. No loss above three quarters

Let R(z,w) be a fixed verifier on k-bit data with a nonempty YES domain. Let E be the labeled matrix frame of U3758 with k by r binary X, nonzero r-bit y, and z=Xy, r>=4. Use free affine gates and an input-independent probability distribution over circuits, each costing at most q binary ANDs. Success is joint across all required outputs on every YES input. B denotes the minimum such budget. No uniformity claim.

For p>3/4,

    B_E(p) >= k(r-1) + B_R(p).

The same bound applies if we require only the child witness and fixed affine decodings of the individual products P_ij=X_ij y_j from the answer and pins. The U3758 frame includes product sites. Sequential accumulator sites also suffice by adjacent XORs if all partial sums are exposed. This does not apply automatically to a task returning only the final sums or only the child answer.

For deterministic exact search, writing d for the affine dimension of the child YES domain, the additive term improves to k(r-1)+d. In particular all kr products are charged when YES inputs affinely span the data space. The same improvement holds at mixture success one by finiteness.

## 1. A distribution above each child input

For any fixed YES z, draw a weight h uniformly from the two entries floor(r/2),ceil(r/2) (coincident for even r), and y uniformly among vectors of weight h. Each coordinate is active with probability 1/2. Choose X uniformly on Xy=z. This law depends on z but is independent of the solver tape.

Write a deterministic circuit's decoded product outputs as M G plus affine pins, where G is the vector of all AND labels in topological order. If rank M < k(r-1), its left kernel contains a coefficient matrix A whose r columns are not all equal: the constant-column space has dimension k. Correctness requires

    sum_ij A_ij X_ij y_j = sum_ij D_ij X_ij + b(y)

for fixed D and affine b. At fixed y the equality has probability exactly 1/2 over X unless the coefficient difference vanishes on the direction space of the fiber. The exception requires that for some k-bit u,

    D_j = 0 for inactive j, and D_j + A_j = u for active j,

using column notation. Indeed the annihilator is exactly the matrices u y^T.

If D is nonzero, an exception requires a specified nonzero column to be active, probability at most 1/2. If D=0, the support of y must be monochromatic under the nonconstant coloring j -> A_j. For class sizes n_i this probability at weight h is sum_i binom(n_i,h)/binom(r,h). Transferring a point from a smaller class to a larger one never decreases the numerator by Pascal's identity. The maximum with at least two colors is at sizes r-1,1. Since h>=2 this gives (r-h)/r, averaging to 1/2. Thus every low-rank circuit succeeds on at most 3/4 of the fiber distribution for EACH z. A parity check on a single product against zero attains 3/4 under this law; this is not a sharpness claim for the entire search problem.

## 2. Conditioning preserves success simultaneously

Let g be the mass of circuits of rank at least k(r-1) and H_z their conditional mean success on the distribution above z. We have

    p <= g H_z + (1-g) 3/4.

Hence g>0 and H_z >= 3/4 + (p-3/4)/g >= p for every YES z. The conditioning event uses only circuit syntax. It is identical for every z. At the boundary p=3/4 this argument need not give positive g.

## 3. Remove labels without assuming an identifiable subsolver

Choose the circuit from that conditional mixture, then sample y and all columns of X except one active column uniformly (y as in Section 1). Solve the remaining column by XOR with z to achieve Xy=z. For every random choice this is one affine section for ALL z. The correct values of all P_ij are now affine in z.

Keep formal gate labels, even for specialized constant gates. Equate decoded product outputs to those known values. Row reduce these equations with the latest gate column first. Each pivot is expressed in earlier nonpivot labels and affine pins. Delete its defining gate and substitute throughout the suffix. Every original successful execution is preserved by induction in gate order. Dependent consistency equations can be discarded because only success preservation is required. This deletes rank M distinct gates even with shared descendants. The remaining output w solves R with probability at least p by Section 2. The inverse consequence is a common physical frame of success below p if a cheaper child mixture cannot attain p.

For exact circuits the kernel can contain only constant-column A, by Section 1. For such an A with common column a, the left side is a dot z. Exactness forces D=0 by the inactive-column argument. Then a dot z=b(y) on every YES z and all allowed y, so a annihilates all YES differences. Kernel dimension is at most k-d. Apply the same deletion.

## 4. Scope

The charge is insensitive to gate order, sharing, cancellation and retention. It is linear in the number of exposed product coordinates. In a variant requesting just (P,w), computing all products and calling a child solver costs at most kr+B_R(p). This upper bound needs extra verifier work for the literal full frame. At full affine dimension and exact success the projection variant thus has exact additive cost kr. Reusing the same output equations after elimination cannot charge the pivots twice. The unsolved direction is obtaining comparable constraints on internal labels that are not recoverable by affine decoding of mandatory outputs. No superpolynomial or oracle-barrier conclusion follows.
