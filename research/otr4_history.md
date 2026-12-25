# Predicting a recursive permutation with all earlier states supplied

[Checks](check_otr4_history.py) | [Matrix recursion](otr4_orbit.md) | [Prefix removal](otr4_windows.md)

This is nonuniform counting in varying data length d. The fixed description is exponential in d. It gives no separation or multiplicative cost per time step.

Choose independent uniform odd-weight tables f_j on j-1 bits, j=1,...,d. Each step applies the same permutation

    F(x)_j = x_j XOR f_j(x_1,...,x_(j-1)).

Each prefix evolves autonomously in a single cycle: one lap through the lower prefix visits every address once and flips bit j by odd parity, doubling the cycle. The first bit always flips. Addresses are preceding state values. No new data enter.

## Bound

For d>=36 a single table bank exists working simultaneously for every 36<=j<=d, 1<=t<=2j and every parity of the first j coordinates of F^t(x) containing bit j. Even with the j-bit states at times 0 through t-1 supplied as free pins, every circuit of at most q_j=floor(sqrt(2^(j-1))/16) binary ANDs has success at most 5/8 over uniform x. Allow affine wiring, constants, sharing, cancellation, retention and arbitrary redesign knowing the tables. Higher initial bits may be fixed as constants. Higher later states are not given as free inputs. A solver from the raw data alone is covered regardless of what it computes internally. Independent mixtures obey the same bound.

Fix the lower tables, initial bit j, output mask and circuit. Write M=2^(j-1), enumerate the lower addresses u_i in cycle order and put w_i=f_j(u_i). Starting at u_i the free history uses only w_i through w_(i+t-2). The target is w_(i+t-1) plus a known function of those entries, the lower states and the initial bit.

Encode w by its first t-1 entries and the prediction errors for starts 0 through M-t. This is injective: sequentially evaluate the circuit on the recovered window and use its error bit to obtain the next table bit. No independence between overlapping windows is needed. For success above 5/8 on this slice the error vector padded to M positions has weight below 3M/8. The binary entropy bound gives probability at most 2^(t + M H_2(3/8) - M) over 2^(M-1) odd tables. Here H_2(3/8)<0.955.

For p=jt free pins, log2 circuit count is at most (2q_j+1)(p+q_j+1): specify two affine operand lists per AND and one final list. Pad smaller circuits. This is below 0.011 M for j>=36 by substitution, since the polynomial factors divided by the exponentials decrease. Union over two initial bit values, at most 2^j masks and 2j times gives failure below 2^(-0.03 M) at level j. These bounds sum to less than one even though the tables are shared. Advice constants are covered, free input-dependent table lookups are not.

## Intermediate subspaces and errors

Fix t=d>=72 and j>=ceil(d/2). For an l-dimensional target subspace intersecting the first j-1 coordinates trivially, every nonzero mask has highest coordinate at least j and hence success at most 5/8 at budget q_j on raw inputs. Exact computation costs at least q_j+l: choose an output parity annihilating the last l-1 AND columns. A smaller circuit would compute that parity with at most q_j gates. If fewer than l-1 gates are present an affine parity already gives a contradiction. After deleting affine-dependent gates by substitution, at least q_j independent nonlinear dimensions remain outside the l targets modulo affine inputs. For arbitrary l>=j a complement of the low-supported intersection supplies at least l-j+1 such masks.

If a independent masks in the high subspace can annihilate a suffix leaving at most q_j gates, every nonzero parity of their error has absolute bias <=1/4 since complementation is free. Character expansion bounds joint success by 1/4 + (3/4)2^(-a). For the full word, bit d alone gives error at least 3/8. If a fraction gamma of tapes meets budget q_d, averaging gives one fixed input with error at least 3 gamma / 8. Those tapes already fail somewhere. The bound does not force gamma for unrestricted polynomial-in-frame budgets.

## OTR-4-v2 realization and limit

Use binary mux trees with fixed table leaves, costing O(d 2^d) gates for d steps. In the [sparse row compiler](otr4_group_tapes.md) take order m a power of two at least the transition gate count, d and 2. Compare the first d label bits to the final word and force spare labels zero. Supply each raw bit by a zero-output site routed to b or address zero, according to that bit. Evaluate the transition on this masked input. At b=0 the prefix values are independent of the data. Set the final self-NAND site to one for exactly one defect. At b=1 labels and all auxiliaries are uniquely determined. The frame has Theta(m^2) sites and O(m log^2 m) active or changed. Valid label bits are XORs of leaves. All varying input pins are affine in x.

The bank has 2^d-1 table entries. The lower bound is polynomial in encoded length. For any one final bit, split its j initial data bits in half, generate all multilinear monomials on each half by one AND per nontrivial monomial and group the algebraic normal form by left monomial. Multiply each left monomial by its affine combination of right monomials. This costs O(2^(j/2)). Sum over prefixes for O(2^(d/2)) for the entire primary word. This matching-order shortcut is nonuniform. The full witness is uniformly polynomial in frame size. The bound holds already at t=1 and shows persistence under recursion, not successive multiplication of costs.