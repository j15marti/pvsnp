# A sharp probe budget for one-defect OTR-4-v2

Use [the repair prediction task](otr4_one_defect.md). For any finite family of same-shape input strings indexed by t with distinct repairs D(t) in F2^m, set

    c(t) = E_{r,coins} (-1)^(P(t,r;coins) + r dot D(t)).

The probe r is independent and uniform. Use a fixed XOR/AND DAG with free constants, affine gates, fanout and retention. Allow arbitrary functions of the instance and random tape as additional probe-independent inputs. Count q binary ANDs with probe dependence (even one dependent operand counts). All choices of probe wiring must be accounted for in this circuit. One may mix such circuits independently of t. A different free choice of wiring after seeing t is excluded. This distinction matters for RAM algorithms.

## Absolute mass theorem

    sum_t |c(t)| <= 2^q.

Fix coins. In topological order branch on the first operand of each charged AND. On a branch replace the AND output by zero or the second operand according to the answer. All previously processed wires are now affine in r with slopes independent of t on that branch. Only their offsets can depend on t. This induction includes shared wires and cancelling terms.

At a leaf the probes satisfy B r = b(t) for a fixed matrix B of rank k, and the output has slope v independent of t. An inconsistent system contributes zero. Otherwise its normalized signed contribution has magnitude 2^(-k) if D(t)+v is in the row space of B and zero otherwise, by cancellation along a kernel direction. At most 2^k distinct repairs qualify. Thus the sum of absolute contributions of this leaf is at most one. Sum over at most 2^q leaves, then average over coins by convexity. More generally the same proof charges the actual number of nonempty leaves across the whole family per tape. The leaves are proof objects, not a cost attributed to the implementation.

## One input against many programs

For 2^n distinct repairs and any finite portfolio, there is a common t with

    sum_j |c_j(t)| <= sum_j 2^(q_j-n).

For each fixed polynomial clock and fixed compiler, take all binary programs of length <= L whose compiled circuits have q<=Q. At most 2^(L+1) programs qualify. With L=floor(n/4), Q=floor(n/2), the same instance gives correlation <= 2^(1-n/4) for every qualifying program. No uniform construction of the adverse index is asserted. The clock alone does not imply the gate bound.

Stronger tail form: prune each branching tree at depth Q and count only completed leaves of depth <=Q. The same averaging yields one t where, simultaneously for each j,

    |c_j(t)| <= Pr[branch depth > Q on t] + (# programs) 2^(Q-n).

Here depth is the auxiliary tree's depth, not a machine execution time.

## Exact framed family and saturation

Use m=n+4 sites, zero reference, e=1 from field 00000 on zeros. Let b be free via field 01111 on zeros routed by b to zero or e. Next place n sites with field 01111 on zeros, both route targets equal to b's address if t_i=1 and zero otherwise. Thus x_i=b t_i. Finish with u=NAND(b,b) and z=NAND(z,u) using 01111 on (e,e,s) with selector v for NAND(s,v), route zero. All backward route requirements hold. Use all three equal registers.

Start at (e,b,x,u,z)=(1,0,0^n,1,1). Only the last third-layer equation fails. The sole solution is (1,1,t,0,1), so D(t)=(0,1,t,1,0). Each t_i is a fixed bit of the encoded target address (b has address 2). For 0<=q<=n predict

    r_b + r_u + sum_{i<=q} t_i r_{x_i}  (mod 2).

The correlation is one on 2^q strings with zero remaining suffix and zero elsewhere. Guessing a uniform suffix by tape-dependent affine wiring instead gives correlation 2^(q-n) on every input in the mixture model. Thus even the best worst-case mixture bound is exact. With q=n this is a single exact uniform circuit. The general upper bound of m probe ANDs after arbitrary instance preprocessing follows by precomputing D itself. This measure cannot yield superpolynomial cost without charging the computation of the coefficients.

For the uniform separation, what remains is a lower bound on the generation of the correct probe slopes or offsets from the encoded instance, allowing every shared intermediate computation. Neither rank nor the mass inequality establishes it.