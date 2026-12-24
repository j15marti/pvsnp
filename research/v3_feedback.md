# OTR-345-v3: static cyclic repairs with a bounded number of witnesses

[Checks](check_v3_feedback.py). Extends [late selection](v3_late.md) to a single static frame by a different, Fourier-based argument. The upper and lower bounds do not separate RP and NP.

## Frame and feedback

Use d>=2 data positions and 1<=b<d. Both u and x are d-bit input vectors pinned by mandatory 000/001 opcodes. The unknown y is indexed 1..d. Set y_0=y_d and y_{-1}=0. Let s be the last b bits of y and let j(i)=1+((i-1) mod b). Require

$$a_i=u_i\oplus s_{j(i)},\quad z_i=a_i y_{i-1},\quad y_i=x_i\oplus y_{i-2}\oplus z_i.$$

In the framed specification, use one zero site pinned by 000, and sites for u,x,a,z,y and temporary bits t_i=x_i XOR y_{i-2}. Use 1000 for a_i,t_i,y_i. For z_i use 10001, first source zero or y_{i-1} selected by a_i and both second sources equal to a_i (set second selector to the zero site). Thus the result is a_i y_{i-1}. Alternatively pin one and use it as the second operand. For every original site add a complement via 011. With L=6d+1 set m=2L, h3=2d+1+L, h4=3d, h5=d and counts (L+h3,L+h4,h5). Use 0000 fields, one-based indices and unused fields set to 1. All-zero choices violate all complement checks. Only 2d opcode bits vary. Frame length N=Theta(d log d). No hidden query, input order, path or erasure assumption.

Guessing s fixes y_0 and all selectors. Run the recurrence and check the final b bits against the guess. This gives a bijection between accepted guesses and witnesses, at most 2^b. Deterministic search costs O(d 2^b) Boolean gates by parallel trials and a balanced tree selecting a successful witness. One can instead enumerate serially with O(d) working bits. A trial has exponentially many formal paths in the recurrence: for fixed s the coefficient of x_1 in the computed y_d is a sum over 1- and 2-steps from 1 to d with factors a_i for 1-steps and 1 for 2-steps. The monomials are distinct in a_2,...,a_d since the last step can be recovered from whether a_d occurs, then recursively. Fibonacci many terms still admit the linear trial. This concerns a trial before the consistency check.

## General planted bound

More generally let x=L y XOR diag(u) P y XOR g(y) over the binary field, with P a permutation, L of row weight <=w and g independent of u with each g_i depending only on (P y)_i and at most one additional coordinate from a common set E of size e. Suppose each (u,x) has at most B solutions y. The frame above has P the cyclic predecessor, L y at i equal to y_i XOR y_{i-2} with the boundary above, w=2, g_i=s_{j(i)}y_{i-1}, B=2^b, e=b.

Sample u,y independently uniformly and form x by the equation. These are all YES trials. Any randomized XOR-AND circuit with q ANDs per seed, including one where the seed selects the entire deterministic DAG for free, has average probability of producing **any** valid witness at most

$$\min(1,B\min\{\rho_{w+2}^{(d-q)_+},\rho_{w+1}^{(d-q-e)_+}\}),\qquad \rho_j=(1+2^{-1/j})/2.$$

Fix a seed. The d candidate output bits are affine in u,x and the q AND outputs. Eliminate the latter by the left kernel of their coefficient matrix. A subspace K of dimension h>=(d-q)_+ remains. Exact recovery of the planted y implies each character equation

$$\lambda^T y = \mu^T x \oplus \nu^T u \oplus c,\qquad \lambda\in K,$$

where the coefficients depend linearly on lambda. Orthogonality averages the corresponding signed biases over K to give the probability that all equations hold.

For a character let J be the support of mu. Averaging over u first forces nu_i=mu_i (P y)_i for every i. These requirements alone have probability at most 2^(-|J|). For the remaining average over y, if lambda has a nonzero coordinate outside the union of the supports of the selected L rows, their P coordinates and the extra g coordinates, summing over that bit cancels the bias. Hence a nonzero bias requires weight(lambda)<=(w+2)|J|, and the weight outside E is at most (w+1)|J|.

Project the uniform lambda in K onto h independent pivot coordinates. They are uniform, so averaging 2^(-weight(lambda)/(w+2)) gives at most rho_{w+2}^h. Alternatively there are at least (h-e)_+ pivots outside E, giving the second bound. This bounds planted recovery. Conditional on u,x the planted solution is uniform on its fiber. Even a solver outputting a completely different valid witness thus recovers the planted y with probability at least 1/B times its valid-output probability. Average over seeds. This proves the stated bound.

## Consequences and limitations

For the frame let c=-log2 rho_3=0.15706096... . Worst-case success at least half requires

$$q\ge d-b-(b+1)/c.$$

For b=ceil(log2(d)^2) and sufficiently large d this is d-O(log² d). Enumerating feedback assignments now gives a superpolynomial upper bound only. No claim that enumeration is necessary. In fact for b=1 an O(d) circuit is sufficient despite the exponentially many trial monomials.

If a precomputed s0-bit summary of the entire frame can select a continuation circuit with q additional ANDs, union over all 2^s0 summaries for each seed. This multiplies the bound by at most 2^s0, so half success requires

$$s_0+b+1\ge c(d-q-b)_+.$$

All raw inputs remain accessible. With full uncharged storage the cut bound becomes trivial. If preparation is part of the circuit apply the original bound to total ANDs, with no storage penalty. This proof charges only d projected outputs. It cannot reach superpolynomial cost by increasing b. The missing claim is a lower bound on finding one consistent feedback assignment without evaluating all branches.

The checks exhaust all 25,488 choices of (d,b,u,x) for 2<=d<=6 and 1<=b<d. They compare planted fiber counts to guessing and verifying all suffixes, not a binary frame parser.