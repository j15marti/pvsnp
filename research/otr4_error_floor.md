# A signed error floor with all preprocessing charged

Use the [one-defect task](otr4_one_defect.md). Error means actual disagreement with the correct parity, over uniform probes and independent coins. A complemented predictor has the opposite error. Count all binary AND gates of a fixed XOR/AND DAG, including preprocessing. Allow arbitrary sharing, constants, retention, affine maps, and independent random mixtures of DAGs. Inputs to the circuit are the raw frame, supplied initial assignment, and probe. No free instance-selected wiring.

## Frame

For n varying bits x use the zero-reference convention, the constant e, free b and final u=NOT b, z=NAND(z,u) of the [probe construction](otr4_probe_budget.md). Between b and u insert the prefix chain p_0=b, p_i=p_(i-1) x_i. Use field 01111, zero operands and both routed targets equal to the preceding site if x_i=1 and zero otherwise. Each raw address bit is constant or x_i. Use equal registers. Start at e=1,b=0, all prefixes zero,u=z=1. Only the last site fails. The unique repair changes b,u and the prefixes before the first zero. Exactly n+1 repair vectors occur. Their probe parity is

    F(x,r) = r_b + r_u + sum_i r_i product_{j<=i} x_j

over F2. The same starting assignment works for all x.

## Signed cube argument

Fix Q<n, d=Q+1. Let the first d bits vary and fix all later bits to one. For any randomized predictor using at most Q total AND gates per tape, some single instance of this cube has error at least 2^(-Q-2).

Indeed a Boolean XOR/AND circuit with Q ANDs has multilinear degree at most Q+1. For a proof replace its first AND by a new input. Induction bounds the remaining polynomial degree by Q, and substituting a degree-two expression for the new input increases degree by at most one, since powers reduce to a single copy. This accounts for fanout.

Fix a tape and XOR the predicted bits over the entire d-cube, holding the full probe fixed. The result is a constant independent of the probe since each surviving monomial contains all d instance bits. The corresponding XOR of target bits is the nonconstant fair bit sum_{i>=d} r_i. Thus for exactly half of probes the number of errors across the cube is odd. Averaging over tapes and probes gives a sum of error probabilities at least 1/2. Averaging over instances gives the claim. The same proof handles an arbitrary fixed instance-dependent complement of the output, since it contributes only a constant to the cube XOR. Choosing complements by the sign of each instance's correlation yields

    sum_x min(error_x,1-error_x) >= 1/2

on this cube. Thus for some x, absolute correlation is at most 1-2^(-Q-1). This does not force negligible correlation. For Q=n-1 the error threshold is 2^(-n-1), not 2^(-n).

More generally on any d-dimensional affine family of raw input strings, the same proof applies when the XOR of all repairs is nonzero and Q<d. For disjoint such cubes, add their inequalities. Fractional nonnegative cube weights with total incident weight at most one at each input also give a lower bound of half the total weight on the sum of minority errors.

## Controls and ceiling

The full parity is exactly computable with 2n-1 ANDs by using p_1=x_1 in the solution, then n-1 prefix products and n probe products. Omitting the last term alone incurs error 1/2 only at the all-ones instance, demonstrating error concentration (this truncated circuit need not have n-1 gates). For the last coordinate alone a randomized test of s independent uniform linear forms on x+1 accepts iff all vanish. It has no error at all ones and error 2^-s elsewhere with s-1 ANDs for s>=1. This control concerns a single coordinate, not full parity.

For the unrestricted goal, a sufficient and necessary separation criterion is that every uniform polynomial-time parity predictor have error at least 2^-N on some promised input of encoded length N, for ordinary signed error. Under RP=NP, recover and verify the repair with constant success, repeat independently N+1 times with success at least 1/2 per try, then answer exactly when successful. Conversely error below 2^-N everywhere yields constant advantage for N>=2 and the previous equivalence applies (finite exceptions can be handled directly). No positive error bound on a fixed circuit transfers automatically to all amplifications. Cube dimension cannot exceed the number of input bits. This method alone cannot exclude arbitrary polynomial AND budgets.