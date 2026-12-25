# Coupled clique masks, randomized gate deletion and directional errors

25 December 2026, Pacific time. [Finite checks](check_coupled_masks.js). These are scoped unconditional results. No class separation or historical priority is claimed.

## U3788. Two disjoint charges on a single randomized selector

### Model and parameters

Use the implicit GCR-7 convention of [U3783–U3785](cyclic_mask.md) and the projection to compact answers in [U3758](otr4_matrix_prefix.md). A core H has u independent parts and s vertices in a fixed layout, s <= N^(1/3). It is YES if there is a transversal clique. Let B(p) be the minimum maximum number of binary ANDs in an input-independent distribution of circuits that returns a core witness with probability at least p on each YES H. Let B_exact denote deterministic exact cost. Assume a nonempty YES domain. Circuits over F2 have free affine operations and arbitrary sharing, cancellation, retention and redesign. Randomness can choose the whole circuit. Gates within a circuit are counted once.

This is a new verifier. The N data bits are split into X of length n and Y=(a,b) of length 2m. A public tag tau chooses one of r+2 modes with r=N. It uses O(log N) further bits, decoding unused strings to mode zero. The core graph takes O(s^2) bits. No extra independent data bank of length r is used.

For every fixed integer A>=1, choose

    t = 4(A+2) ceil(log2 N),    m = (A+4) ceil(log2 N),
    k = ceil(log2 N)^C,         h = k+1,    eps <= N^(-4(A+2)-3).

Take C a sufficiently large fixed integer. All assertions below are for sufficiently large N. Use an explicit ordinary affine extractor E on the joint (X,W) bits with threshold k, 4t output bits and error eps. Also use a Boolean f on n bits such that for every affine flat of dimension at least k and every nonzero direction d parallel to that flat,

    | E_x (-1)^(f(x)+f(x+d)) | <= eta,    eta <= 2 eps,

where x is uniform on that flat. Both families follow from [Li and Zhong, Theorem 1.2](https://arxiv.org/pdf/2404.17013#page=5). Pad to N^P bits by zeros, first choosing constant P large enough for the error, then C large enough for the entropy requirement and output length. A nonzero translation in the original positions is fixed-point-free in the padded space. Dropping the translated output gives ordinary extraction. Keeping one bit of each word gives the displayed derivative bound by comparison with a fresh fair bit independent of the translated word. See also [U3777](uniform_orbit.md) for the ordinary padding argument. Polynomial time here can have a large exponent depending on A.

### Coupling the actual answer

The graph and mask W are as in U3783, with one center, h+r+1 pairs and t triples in addition to H. All pairs and triples are independent parts. Distinct parts are completely joined except for original core adjacencies. The extractor E(X,W) chooses the forbidden colors by reducing modulo 3^t and reading the t ternary digits, one center edge removed per triple. A legal mask is a clique selecting one vertex per part after these deletions. Write C_H for the actual s-bit core mask. Let U be the first membership bits of h pairs and V those of the other r+1 pairs. Equations below are additional verifier tests.

Identify a,b with elements of GF(2^m) in a fixed polynomial basis. Use the binary dot product of coordinate vectors and put

    G_i(a,b) = b dot coord(a^i),    i=1,...,r.

For a nonempty core layout and i=1,...,r+1 let j_i=1+((i-1) mod s), and let l_i(tau)=2 if tau=i and 1 otherwise. Require

    V_i + U_{l_i(tau)} + (C_H)_{j_i} = G_i(Y)    for i<=r,
    V_{r+1} + U_{l_{r+1}(tau)} + (C_H)_{j_{r+1}} = f(X).

The left sides mix the selected core with the repair. The same submitted mask, including V, enters its own forbidden-color computation. Any fixed linear forms on the core could replace the indicated coordinates. These equations are part of an implicit verifier. They do not follow from ordinary clique on a supplied graph. They can be implemented by the U3758 five-bit OTR-4-v2 NAND construction with affine input pins and free witness sites. Lower bounds use the raw pins. The expanded verifier and trace can be much larger.

Fix any core solution, X,Y,tau and colors. As U varies, the well-formed masks form an h-flat before the color test. Even fixing any one U coordinate leaves dimension k. By U3783 the passing fraction in each such flat lies in [rho-e,rho+e], where

    rho=(2/3)^t,   e=eps+3^t/2^(4t).

Here e=o(rho). Thus every core solution extends, with at least 2^h(rho-e) different masks even for prescribed colors. Every U and V bit can vary on each input. No nonzero parity on (U,V) is determined on all inputs. Indeed any nonzero coefficient on V can be toggled between tags zero and its index, changing the resulting linear form on U by U_1+U_2. Some tag therefore gives a nonzero form on U. A nonzero parity on U alone already does so. Each half defined by that form has dimension k and contains successful masks. This property concerns the pair register, not one-hot redundancies or all core bits.

The variable-core decision problem is NP-complete by the U3783 literal-occurrence reduction with polynomial padding. Conversely, with a supplied core solution, random U trials at fixed colors take polynomial expected time for each fixed A, since rho is inverse polynomial. Below we also give a deterministic control.

### A seed that resists affine guesses

For any nonzero binary vector e' of length r, the parity e' dot G has correlation at most beta=r/2^m with every affine function of a,b. Average first over b. A nonzero contribution requires the field polynomial sum_i e'_i a^i to equal the fixed coefficient of b in that affine function. This nonconstant equation has at most r roots. This is the finite-field small-bias idea of [Alon, Goldreich, Håstad and Peralta](https://doi.org/10.1002/rsa.3240030308), with the constant power omitted so that affine terms in the seed are allowed. A degree-m irreducible polynomial can be found by deterministic enumeration and trial division in polynomial time in N because m=O(log N).

Consequently L independent parities of G simultaneously equal prescribed affine functions of Y with probability at most

    beta_L = 2^(-L) + (1-2^(-L)) beta.

Expand the indicator that the L differences are zero in binary characters. Independence means linear independence of the parity vectors. It does not assume stochastic independence of the values.

### Randomized theorem

Fix any tag. Suppose a mixture of q-AND circuits succeeds with probability at least p on uniform independent X,Y for **each** YES H, including the coins in the average. For 1<=L<=r define

    a0=rho+e,   D=n-k-2t+1,   R=r-L+1.

Then

    p > max(a0,beta_L)   implies   q >= R + D + B(p).

The hypothesis follows from worst-input success p. At L=(A+2)ceil(log2 N), every p>=N^(-A) satisfies it. At any fixed p>1/2 one may take L=1. For deterministic exact solutions replace B(p) by B_exact and use R=r.

**First deletion.** On a fixed circuit express the first r left sides as affine combinations of raw inputs and AND labels. Let M be their r by q coefficient matrix on the labels. Rank below R gives at least L independent left null vectors. On success these force L independent parities of G to be affine in Y at fixed H,X. Thus every low-rank circuit has average success at most beta_L for each H. The high-rank mass g is common to all H. Since p <= (1-g)beta_L+g S_H, it is positive and conditional high success S_H is at least p for every H.

For each retained circuit sample Y and hardwire it, leaving X,H symbolic. Select R independent equations. As in [U3751, Section 1](otr_random_cost.md), eliminate pivot AND labels in reverse column order, using the **latest** available label as pivot. After row reduction each pivot is an affine expression in raw inputs, constants and strictly earlier labels. Substitute in increasing gate order into all later operands and all outputs, deleting R products. On every originally successful execution these equations are true. Induction gives precisely the old wire values there. No behavior is required of the rewrite on other executions. In particular no core witness is supplied or guessed. This step works because the right sides are constants after Y is fixed. Keeping X symbolic is essential.

**Second deletion.** Apply the symbolic split argument of [U3784](cyclic_mask.md) to the remaining q-R gates on X,H, ignoring the extra equations when bounding acceptance from above. Process gates in topological order. If an operand has nonzero slope in the remaining X coordinates, split on its value and solve for one X pivot. Substitute globally and replace the product by zero or the other operand. Otherwise the gate is an offset depending only on H and earlier choices. At each step all slopes are independent of H. The split bit is fair for each H. Thus the path distribution is common, and after j splits at fixed H the graph (X,W(X)) is affine of dimension n-j.

If j<D, partition this graph by two membership bits per triple. Every nonempty cell has dimension at least k. The chosen colors are determined on well-formed answers and malformed answers only decrease success. Extraction bounds the average by a0. Condition on paths with at least D splits, again retaining at least p on each H. Sample the remaining free X coordinates and reconstruct pivots from the recorded affine equations and surviving offsets. Earlier offsets have zero free slope, so reconstruction creates no cycle. Project to the core mask. The resulting input-independent mixture has at most q-R-D ANDs. For exact circuits any path works after the low paths have been excluded. This proves the theorem.

The two deletions cannot double count a gate. The second acts on the rewritten circuit after the first products are gone. Conditioning is an existence argument for free mixtures. It does not give a uniform sampler at arbitrarily small slack. The bound counts neither the compiler nor the cost of finding a defeating H.

### Exact and internal dimensions

Fix even a single YES core. After the first r deletions the last equation reads out f(X) affinely from the retained outputs. By [Braulov et al., Theorem 1.1](https://arxiv.org/abs/2612.22834) as proved in [U3787](cyclic_synthesis.md), every exact selector therefore has

    q >= r + ceil(3n/2) - k.

For the full varying-core exact task take the maximum of this and r+D+B_exact. We cannot add B_exact to the directional term by these arguments. By removing dependent labels modulo affine inputs as in U3784 the same fixed-core bound applies to gate dimension. The compact mask contributes at most r+1+h+2t+s-u dimensions modulo affine inputs. Thus the internal dimension outside all its bits is at least

    ceil(3n/2) - k - 1 - h - 2t - (s-u).

These are (5/2-o(1))N total and (3/2-o(1))N internal. For randomized selectors the first theorem gives (2-o(1))N+B(p) **total**. The r extra units are output-related. This does not double the internal bound.

### Control against an unwarranted hardness inference

Even the coupling to C_H does not preclude an efficient extension. For a concrete deterministic control use the construction of [U3786](cyclic_synthesis.md) with the reserved register of U3786 now taken from U_3 onward, away from the two controls. Use b0=4t reserved pairs. On fixing those first bits and two bits per triple, a k-flat retains dimension at least k-b0-2t in the complementary coordinates of U3786. Choose C large enough for ordinary extraction there of 3b0 bits and error eps. In the density estimates use eps+(rho+3^t/2^b0)^2 in place of eps, still o(rho). Set the two controls and remaining nonreserved bits first, form V using the core, and complete the reserved pairs by the explicit zero-shift formula in U3786. This leaves V unchanged. Hence even the two simultaneous lower bounds above are compatible with deterministic polynomial extension given the core. This control is a particular choice of E.

## U3789. Directional error with arbitrary sharing

This addresses the error-concentration objection to preserving just one pair of inputs. It uses the derivative bias assumption on f above. Mere nonconstancy without quantitative bias is weaker.

### Collision bound

Let a Boolean circuit g on n bits use at most n-k+j ANDs, with 0<=2j<n. Pad by unused gates if necessary. Split after the first n-k ANDs. By the suffix decomposition in [Braulov et al., Lemma 3.3](https://arxiv.org/pdf/2612.22834) and [U3787](cyclic_synthesis.md),

    g(x) = c(x) + J(T(x)).

Here c and all 2j coordinates of T are affine combinations of raw bits and prefix labels. Each suffix operand contributes its affine part before prior suffix values are added. Let p_z=Pr[T(x)=z] for uniform x, P=sum_z p_z^2, M=max_z p_z, K=2^(2j), and delta=Pr[f(x) != g(x)]. Then

    delta >= (1-eta)(P-2^(-n))/(4M)
          >= (1-eta)(1-K/2^n)/(4 sqrt(K)),

    | E_x (-1)^(f(x)+g(x)) | <= sqrt(K (2^(-n)+eta (P-2^(-n)))).

**Proof.** Fix a nonzero difference d. Partition the entire cube into parallel-to-d affine cells on which c,T are affine, using at most n-k splits per path. Initially the whole cube works for raw bits. At an AND with affine operands A,B on the current cell, if one has zero derivative in direction d, split on that operand. Otherwise split on A+B, whose derivative is zero. Each child retains d. The product is affine on each child, since on A+B=0 it is A, and on A+B=1 it is zero. Skip vacuous splits. The terminal dimension is at least k.

On each cell the event T(x)=T(x+d) is constant, since T is affine there. On a colliding cell J cancels and the derivative of g is constant. Hence the sign of the derivative of f+g has absolute mean at most eta on each colliding cell. In particular at least (1-eta)/2 of those ordered pairs have different error bits. This uses all colliding cells, without selecting any error-free pair.

Average over all differences, equivalently two independent uniform inputs x,x'. Off-diagonal collisions have mass P-2^(-n). The probability of a collision with an erroneous endpoint is at most 2 M delta by conditioning on the erroneous endpoint. This proves the first inequality. Use M<=sqrt(P), P>=1/K for the second.

For the correlation statement put w_z=E[1_{T(x)=z} (-1)^(f(x)+g(x))]. The sum of w_z^2 is the signed collision mass. The diagonal contributes 2^(-n), and the off-diagonal contribution is bounded above by eta(P-2^(-n)). Apply Cauchy–Schwarz to the sum of at most K terms w_z. This finishes the proof.

### Implications for one fixed input against random tapes

On the U3788 relation fix a YES H and a tag. If q<=r+n-k+j then every distribution of such circuits has some single (X,Y) with failure probability at least

    min(1-beta_1, (1-eta)(1-2^(2j-n))/(4*2^j)).

Indeed on a rank-deficient tape average success is at most beta_1. On a full-rank tape fix Y and remove all r pivot gates. The remaining affine readout of the last equation must equal f on every previously successful X. Its errors imply original failures. Apply the scalar result at each Y, and average over Y and tapes **before** choosing the input. This gives positive error strictly below the exact directional threshold. For large j this floor can be exponentially small, so it does not exclude constant-success RP.

A sharper conclusion holds for the subclass in which the chosen decompositions on full-rank tapes satisfy average K P <= D0 over those tapes and Y. Their conditional average success is at most

    (1 + sqrt(K/2^n + eta D0))/2

by concavity. For all tapes take the maximum with beta_1. This is near half if 2j is bounded away from n by a growing gap and eta D0 tends to zero. The balance assumption is measurable on the suffix input map. It is not automatic. For example with n sufficiently large and j=floor(n/4), use 2j prefix gates to produce T_i=x_1 x_(i+1) and let the j suffix gates pair those coordinates as operands. Then P>=1/4 despite all 2j coordinates being nonconstant, linearly independent modulo affine inputs, and all used by the suffix. This shows the limitation of this inference, not the existence of a successful approximator with these statistics.

### Scope and open step

The bound on arbitrary mixtures uses a counterexample depending on the mixture. A fixed instance can have a hardwired answer. No propagation from a small error fraction to constant error at nearly 3n/2 scalar gates has been proved for arbitrary skewed T. Nor do we have a superpolynomial bound on the core. Substituting a new instance as the core repeatedly spends new explicit coordinates, while the deterministic control shows why simple composition cannot certify superpolynomial extension cost. The hardwired seeds, sampled circuits, affine substitutions and unrestricted uniform algorithms must not be identified. Neither argument is a nonrelativizing or nonalgebrizing separation.
