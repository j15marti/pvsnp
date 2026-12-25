# Reusing one matrix and one router through a recursive repair

[Finite checks](check_otr4_orbit.py) · [One-step flat analysis](hidden_flats.md) · [Simultaneous output masks](otr4_windows.md)

## Statement

Let n>=1024, h=32 ceil(log2 n), d=n-h+1, 1<=L<=n-h, 1<=b<=n^2. There is a fixed public polynomial-size binary map (G,T) with n input bits and n+b output bits. It can be shared across all L steps. From independent uniform X (n by n) and v_0 (n bits, including zero) form

    z_i = X v_(i-1),   v_i = G(z_i),    1 <= i <= L.
    Answer = T(z_L).

All operations are binary. The only varying data are X and v_0. Put

    Q = d (n-L-h+1), epsilon=2^(-h/4), eta=epsilon+L(2^-h+epsilon).

For a fixed XOR/AND circuit with fewer than Q binary ANDs, every nonzero parity of the b answers has absolute prediction correlation at most eta. The circuit can be designed knowing the entire map. All input-dependent computations are charged. No intermediate output is required. Arbitrary depth, affine gates, cancellation, reuse, retention and independent mixtures are allowed.

For an l-dimensional linear projection of the answer (1<=l<=b), exact computation needs at least Q+l-1 ANDs. For a q-gate predictor of this projection and 1<=a<=l with max(0,q-l+a)<Q, average joint success is at most

    2^-a + (1-2^-a) eta.

In particular exact computation needs at least Q-1 independent nonlinear functions outside the projected answer span modulo affine inputs. These are bounds on a family, not on a circuit hardwired to one input.

## A fixed map for all histories

Choose a map such that for every uniform affine source of dimension at least h, every nonzero parity of (G,T) has signed bias of magnitude at most epsilon even after adding any affine bit of the source. This property concerns the whole flat, not pointwise uniformity.

Here is an existence proof with polynomial circuit descriptions. Use t=2n^2-wise independent uniform outputs, by concatenating independent degree <t polynomial evaluations over the field of 2^n elements and truncating. On up to t distinct points uniformity follows by interpolation. Fix a field representation. Binary addition is affine and multiplication has a polynomial-size Boolean circuit by expansion in a basis. Random coefficients are chosen once, never per input. For a flat of size M, fixed mask and affine bit, the resulting signs are t-wise independent fair signs. In the t-th moment of their sum only tuples whose indices all occur evenly survive. Pair their positions in at most t^(t/2) ways and assign each pair a point in at most M^(t/2) ways. The probability of bias above epsilon is at most

    (t/(M epsilon^2))^(t/2) <= (2n^2 2^(-h/2))^(n^2).

Counting a flat by an origin and n spanning vectors (zero padding allowed), a mask and an affine bit gives at most 2^(2n^2+3n+1) tests, bounded by 2^(3n^2+2n). A union bound is below one. This proves existence, not a deterministic efficient construction of good coefficients. They may be supplied as fixed public frame data. [Background on limited independence](https://cs-people.bu.edu/mbun/courses/599_S22/notes/lec8.pdf).

On such a source G lands in any fixed codimension-h linear subspace with probability at most 2^-h+epsilon, by expanding its indicator in the characters of its annihilator. The conclusion holds also for smaller subspaces.

## Removing gates and preserving the true orbit

Split through the predictor in gate order. Keep v_0 as a parameter. At each AND, if an operand has nonzero remaining slope in the free X coordinates, branch on that operand, eliminating one X degree of freedom. Substitute the resulting bit and simplify the AND everywhere. If both operands are independent of free X, their product is another function of v_0 only on this branch. Inductively every wire already processed is affine in the free matrix coordinates with slopes independent of v_0 and offsets possibly depending on v_0. Use a fixed slope-based choice of operand. Each split is fair for every v_0. The transcript is independent of v_0. At a leaf, given v_0, X is uniform on an affine translate of a direction U with annihilator H of dimension at most q, common across v_0. The prediction is affine there.

Now expose the actual trajectory on this leaf. Just before evaluating Xv_j, the previous evaluations fix X on S=span(v_0,...,v_(j-1)), initially zero. Conditioning on the exact previously exposed z values imposes just these affine constraints once v_0 is fixed. The controls are deterministic functions of exposed values. The remaining direction has annihilator

    K = H + span{u v^T : v in S, u arbitrary}.

For a potential next control v, the codimension of the image of Xv equals c(v)=dim{u: u v^T belongs to K}. This follows by duality of the evaluation map. The bad controls with c(v)>=d lie in a subspace of dimension at most

    dim S + floor(q/d).

Indeed choose bad controls independent modulo S. Their respective d-dimensional spaces of outer products are independent modulo the second summand in K, by applying dual vectors vanishing on S. Their total dimension is at most dim H. This is the quotient version of the one-step count.

If q<Q and 0<=j<L this dimension is at most n-h. At j=0 the chance of a bad control is at most 2^-h by transcript independence. At j>=1 condition just BEFORE revealing z_j, including the previous control v_(j-1). If the earlier controls were good, z_j is uniform on a flat of dimension at least n-d+1=h. Crucially the subspace S for the NEXT test is already known: it includes v_(j-1) but not v_j. Its bad-control span is fixed before z_j is sampled. Hence G(z_j) is bad with probability at most 2^-h+epsilon. No independence of successive controls is assumed. A first-failure union bound gives total bad probability at most L(2^-h+epsilon).

On a good history just before z_L, the image flat has dimension >=h. Split the remaining affine matrix fiber into coordinates for z_L and uniform independent kernel coordinates. Holding the latter fixed makes the prediction affine in z_L on the flat. The fixed map property bounds the signed correlation by epsilon. Average over histories, leaves and tapes to get eta.

## Intermediate subspaces and error transfer

Expand the l predicted bits as affine inputs plus a linear combination of ordered AND labels. Choose a independent output masks killing the last min(q,l-a) labels. Every nontrivial parity of these masks has a predictor using the same prefix of fewer than Q gates. The target parity is nonzero as a formal mask by independence. The character expansion of joint correctness gives the stated success bound. At exact success take a=1. Delete affine-dependent gates by substitution first to obtain the dimension statement. Independence of projected targets modulo affine inputs follows from the scalar bound with zero gates.

If a fraction gamma of fixed tapes has this budget, each such tape is defective and its identity transformation loses zero information. Averaging over the same X,v_0 distribution gives one fixed instance with failure at least gamma (1-2^-a)(1-eta).

## Sparse OTR-4-v2 realization and limitations

Compile the polynomial orbit circuit inside the [shift frame](otr4_windows.md), replacing the shift bits with T(z_L). Mask raw data by the free root via zero-output sites routed to that root or address zero. All initial evaluated values including the fixed map are therefore independent of the varying data at inactive root. Let g count the orbit circuit wires including constants and choose permutation order a power of two >=max(2b,g,n^2+n,2). Encode final bits by adjacent-pair swaps with remaining pairs fixed. Use the same cyclic permutation checks, active-root acceptance and final self-NAND defect. The inverse determines the unique permutation triple. Active and changed sites are O(order^2) among Theta(order^3), as in the cyclic construction. The transformation is affine on the varying input pins. A full output yields the b bits by fixed projection. The static frame is polynomial but large. Sparsity here counts witness sites, not address bits.

For L=o(n), Q=(1-o(1))n^2. This is near the varying matrix size, not near the complete encoding length. The proof counts the same retained matrix throughout. It does not add Q at each step. The direction argument saturates once all matrix coordinates are fixed. Direct forward evaluation of this particular family is polynomial. No unrestricted separation follows. The small checker tests quotient dimensions and image sizes plus sample parameters, not the map construction or the whole frame.
