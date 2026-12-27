# Simultaneous elimination for overlapping subset products

[Checks](check_otr5_subset.py) · [Single degree](otr5_degree.md) · [Cost and pivot method](../latex/routed_contraction.tex) · [Sparse encoding](OTR-5.tex)

## Statement

Use the per-tape XOR/AND distributional cost C_p in the routed contraction note. Each tape is a circuit fixed independently of the input, success is at least p on every YES input, and cost is the maximum number of binary ANDs per tape. Affine operations, storage, cancellation and fan-out are free. There is no restriction on functional degree or depth.

Take a polynomially verifiable core R(x,w) with a nonempty YES domain at a fixed length. Include two witness bits or pad with two free bits. Use B independent n-bit banks X_l and a bank Y of length 2n-1. Fix a nonempty family A of distinct nonempty subsets of [B], of size at most D each. Set M=n|A|. The same banks supply all coordinates

    Z_(S,j) = XOR_{i=0}^{n-1} Y_(i+j) product_{l in S} X_(l,i),   S in A, 0<=j<n.

Flatten in a public order. Put Z_0=Z_(-1)=0 as sentinels for one-based indexing. For two witness controls u,v require the M bits

    T_i = Z_i XOR u Z_(i-1) XOR v Z_(i-2),  1<=i<=M.

This uses the GCR-7 mixed-bit interface, taking the mixed difference of pq times the displayed right side at zero. It is a two-control extension, not a claim about every GCR syntax. For fixed controls this triangular map is invertible. For fixed banks the correction is affine in the controls. The joint relation J returns (w,T) satisfying the core and all tests. Every witness extends for every bank. The selector may depend on the whole bank.

For n>=256 and 1<=D<=floor(log2(n)/4),

    C_(1/2)(J) >= C_(1/2)(R) + M - 5.

The same lower bound transfers to complete sparse OTR-5 selection for an encoding with affine input pins and affine answer extraction. The nontrivial claims are simultaneous charging with no degree restriction, extraction without loss of success, and the scaling limitation below. No separation is asserted.

## 1. Isolating an arbitrary cancellation

Any nonzero parity of Z has correlation at most epsilon=exp(-n/4^D) with every affine bank function, in absolute value. More generally, if S is any inclusion-maximal subset with a nonzero shift mask in the parity, the same holds against any polynomial of degree <= |S|.

Indeed set t=|S|. Apply Cauchy-Schwarz once for each bank indexed by S, duplicating that bank independently. The original absolute correlation raised to 2^t is bounded by the resulting mixed-difference sign mean. Every other participating subset misses a bank of S by maximality and vanishes. Any surviving predictor monomial contains all t bank types and so cannot involve Y. The Y-dependent term left is

    XOR_i (XOR_j a_j Y_(i+j)) product_{l in S}(X_(l,i) XOR X'_(l,i)),

where a is the nonzero shift mask on S. The n shifts of a have distinct first nonzero coordinates. Averaging over Y therefore leaves at most (1-2^(-t))^n, since every product must vanish. Taking roots proves the claim. We do not union bound over subsets or parities.

## 2. Success loss on a deficient tape

Fix a tape. Write the proposed vector as T=L(x,banks)+A G, with G the formal AND labels and L affine. Let r=rank A. If r<=M-l, choose l independent left null vectors. For every fixed YES x, success requires l affine predictions to match l parities of Z transformed by the controls. For each of the four fixed control pairs the parities remain independent. Expanding the equality indicator gives a bound 2^(-l)+epsilon for each pair by Section 1. Union over the four pairs without conditioning the bank distribution on them. Success on uniform banks is at most

    eta_l = 4(2^(-l)+epsilon).

With l=4 this is below 1/2 for the stated parameters. This holds for each fixed core input, including all possible witness choices.

For at most 2 N^c controllers of any design, set l=ceil((c+1)log2 N)+5. If epsilon<=2^(-l) and l<=M, the aggregate success on tapes with rank <=M-l averages at most 1/(2N). Thus for each YES core there is a single bank where that aggregate is at most 1/(2N). Only successes on deficient tapes are counted. If all inputs have success >=1/2, the fraction of tapes above this rank threshold is at least (1/2-eta_l)/(1-eta_l) whenever eta_l<1/2.

## 3. Eliminate all stages in the same circuit

Keep tapes with r>=M-3. Their mass a is positive and independent of the core. For every fixed YES x, conditional success averaged over retained tapes and fresh uniform banks is at least (1/2-(1-a)eta_4)/a >= 1/2. Hardwire the sampled banks. The two controls have affine expressions in x and G. Substituting them into the success equations subtracts a matrix of rank at most two from A. The right side is affine in x. Rank remains at least M-5.

Pivot on latest gate labels first. Each pivot expresses one AND as an affine combination of x and earlier nonpivot labels on every previously successful input. Substitute in topological order. By induction all required values agree on that set, even with arbitrary sharing, and the core witness survives. This yields a common distribution for every core input at the same success and with M-5 fewer gates. Exact conditioning concerns distributions. A uniform bounded sampler can retry j times with failure (1-a)^j, and must charge sampling and elimination work. No time saving is inferred automatically.

## 4. Testing superpolynomial growth

Take B=floor(log2 n), D=floor(B/4) and all nonempty subsets up to D. There are n(B+2)-1 raw bank bits. By binomial growth M=n^(1+H_2(1/4)+o(1)), roughly n^1.811. With B=ceil((log2 n)^2) and the same D=floor(log2 n/4), the binomial lower bound (B/D)^D gives M=n^Omega(log log n). This is superpolynomial in the bank length only.

For sparse U3822, compile the verification circuit with functional clauses, reserve variables for all M answers and pin public data with repeated-literal units. Free-role position pairs have fixed starts, so a differing binary position bit recovers the variable up to complement. Each sign-dependent clause bit is affine in a single pin. With x_roles roles and quadratic padding, total length N>=2 x_roles^2>=2M^2. No superpolynomial bound in N follows. When M is superpolynomial in bank length this is no longer a polynomial-size reduction from those banks.

A succinct selector asking for one (S,j) can compute the requested value and its two predecessors in O(nB) ANDs for the all-subsets-through-D family if the triple of valid subset masks and shifts is supplied: select each factor with a mask bit, shift Y with a barrel shifter costing O(n log n), and evaluate the products. For B>=log2 n this is O(nB) per triple. For ordinal indexing, neighboring subsets in cardinality then lexicographic order are also computable in polynomial time by elementary combination ranking. The same fixed circuit handles all triples. This computes the added answers given a core witness. The all-output logical extension itself costs at most C_(1/2)(R)+O(M(n+D)) by sharing each product row over all shifts. Thus the additive bound does not multiply core cost. Compulsory simultaneous recovery from a short interface remains open.