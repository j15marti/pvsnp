# GCR-7 | Address elimination before quadratic elimination

Unconditional circuit results for explicit pins. [Previous chain](translation_chain.md) and [affine test lemma](repair_span.md). The second and third results below use modified interfaces. No class separation or priority claim.

## 1. The existing chain

Use the chain in the linked note with at least two layers and positive widths. B is HALF-CLIQUE. H accepts if a common clique witness passes the enabled test. On the unique-witness graph with enable one its answer is

    1 + Q(W) + ((a + M(w)) dot W) f_2

over GF(2), with W=(X,Y) of length 2m, Q=X dot Y, and f_2 independent of W,a. Both tail values occur (zero banks, or set Q_2=1 and the effective second address to zero). Reset gives B on all graphs. Write MC for minimum binary AND count with free affine operations, unrestricted depth and arbitrary sharing.

**Claim.** MC(H) >= MC(B) + 3m. This improves the earlier 2m bound at equal widths.

First eliminate the address a alone. At the earliest product using a remaining address bit, solve one affine operand to zero for such a bit. Substitute globally, deleting the product. Earlier products are independent of remaining address bits, so this creates no cycle or product. At termination a=Uu+v with constant full-column-rank U (identity on surviving rows) and v independent of u, possibly nonlinear in every other input. The answer has a constant slope in u, necessarily zero by reset. On the unique-witness slice with tail one that slope is W^T U. Vary W freely. Hence U has no columns and 2m distinct products have disappeared. If a column survives, reset or the active test with W a suitable basis vector gives a disagreeing pair after lifting through the substitutions.

Now fix the tail pins giving zero on the same unique-witness graph. This preserves reset for every graph. The active answer there is 1+Q(W) regardless of v. Repeat elimination on W. The surviving direction space V must be totally isotropic for the polar form of Q, since every second difference of the final affine output vanishes. That form exchanges the halves and is nonsingular, so V lies in its orthogonal complement and dim V <= m. This deletes at least m further products. Otherwise a translated four-point face witnesses a disagreement. Fix remaining pins and reset to obtain B. The two passes delete disjoint gates from one evolving circuit. No duplicate evaluation of v occurs.

## 2. One decision bit, fully shared W

Use d independent public addresses a_i of length 2m and enable bits t_i. Replace the active test by

    Q(W) + sum_i t_i ((a_i + M_i(w)) dot W).

Accept if some half-clique witness makes the test zero, or passes with the global enable off. This means a witness is required even at reset. Polynomially computable masks and explicit pins give NP membership and reset gives NP-hardness.

Eliminate the concatenated address bank. On the unique-witness slice set t to each unit vector in turn. The slopes W^T U_i force every row block U_i to vanish. With t=0 the untouched quadratic test gives m more deletions as above. Thus MC(H) >= MC(B)+2md+m. All probes use exactly the same W. The addresses are independent. For public zero masks the upper bound is MC(B)+2md+m+d+2 by computing Q once, the d dot products, their enables and the global enable and decision. This competitor need not work for private masks.

## 3. Exact vector search cost with a witness-dependent translation

Assume at least one input at the size in question has a unique witness. Let R(F,w) be a polynomially balanced, efficiently verified search relation with fixed padded output length at each size. Require a valid answer only on solvable F. Let S(R) minimize AND count over all circuits selecting any valid witness there. For example take half-clique witness search. Add free input pins W and a_1,...,a_d as above. Require the solver to return w and the vector

    (Q(T), a_1 dot T, ..., a_d dot T),    T=W+M(w),

where M is any fixed affine map to 2m bits. Call this relation R+. The verifier checks every bit against the same returned witness. This variant uses a translated register instead of translated addresses.

**Exact identity.** S(R+) = S(R) + 2md + m.

For the upper bound use an optimal selector followed by the products displayed above. For the lower bound eliminate the joint address bank throughout all outputs. On any solvable F the residual witness is affine in u with constant slope. If F has a unique witness the slope vanishes there and therefore everywhere. On that slice T ranges freely, so each dot-product output has slope T^T U_i, which must be constant in W. Thus U_i=0 for all i. The retained quadratic output on the same slice has nonsingular polar form in W, costing another m deletions. Finally fix remaining pins. At every substitution a legal extension of each solvable F was used, so the remaining circuit still selects a valid witness, even if its choice changed. This proves the lower bound under the stated uniqueness hypothesis. Half-clique has the required slice for even orders at least four.

The exact identity tolerates any number of valid witnesses elsewhere. It charges the cost of selecting one witness only once. It provides no independent lower bound on S(R). With explicit addresses the increment is linear in the added pins. If all addresses coincide, the d dot-product outputs coincide and can be copied freely, giving the one-address cost. Any encoding into a formula must also account for generating its pins. These arguments give neither a uniform separation nor an escape from relativization or algebrization.

## 4. Partial overlap, including cancellation

Let p be the physical address pins. At coordinate j of T let the d address entries be A_j p for a fixed binary matrix A_j. The vector of dot products is now sum_j T_j A_j p. Put rho equal to the rank of the vertical stack of A_j. The exact increment lies between

    m + rho   and   m + sum_j rank(A_j).

Indeed surviving directions must satisfy A_j U=0 by taking T=0 and T=e_j on the unique slice. Thus at least rho address products disappear. The quadratic argument is unchanged. Factoring each matrix through its rank gives the upper bound by multiplying only the independent forms by T_j. In particular if different coordinates use disjoint physical pin sets the ranks add and equality holds, even for arbitrary linear mixing across outputs within a coordinate. For direct copies within each coordinate this counts one product per distinct used physical pin. Cross-coordinate reuse can leave a gap. For one physical bit p and A_j equal to the j-th unit column in d=2m outputs, the outputs p T_j are linearly independent modulo affine functions on the unique slice, forcing at least 2m products even before accounting for Q. Thus the stacked rank alone need not determine the cost.

[Finite rank checks](check_address_first.py) enumerate small matrices, not minimum circuits.
