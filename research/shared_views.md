# Overlapping matrix challenges and bounded sampling of reduced circuits

24 December 2026, Pacific time. [Finite diagnostics](check_shared_views.js).

The same raw bits drive many implicit edge repairs on one graph. A solver may be wrong on some of the views even on average. We remove gates once across the views and retain the underlying search task. A second result implements the success-preserving transfer with bounded trials, including for [U3780](edge_repair.md) itself. The sampler constructs circuits. Its work does not count as free execution time on a uniform machine.

## U3781. One rank bound for many overlapping challenges

Use the robust child H, its filters, t masks, three colors and supplied maximum clique of [U3779](edge_repair.md). In particular each filter allows at least two colors. A repair for forbidden trit d must project to a child solution of color different from d. Let B(p) be the free-mixture binary AND cost of returning a child solution for every filter simultaneously with probability at least p on each robust H. As in U3780, fix sizes with a nonempty robust domain. Allow affine operations, fan-out, arbitrary depth, retention, cancellation and redesign. Count input-dependent nonlinear preprocessing. Mixtures select a whole circuit independently of the data, with a maximum per-circuit budget.

Take the exact maps G,T of [U3777](uniform_orbit.md), for fixed positive integer A and sufficiently large n. Write

    m=ceil(log2 n), h=m^C, b=m^4, t=m^2, L=m,
    Q=(n-h+1)(n-L-h+1), N=n^4.
    1 <= a <= t,  k=n^2-Q+2a+1,  D=N-k+1.

Here C is a sufficiently large fixed constant from that proof. There is an explicit polynomial-time list of J binary linear maps P_j from N bits to n by n matrices with J a power of two and J=O(n^3 polylog(n)).

The public data are H, a single N-bit string Z and one n-bit initial column v. Each view j uses X_j=P_j Z. Starting from the **same** v in every view, iterate z_i=X_j v_(i-1), v_i=G(z_i) for L steps. Reduce T(z_1)||...||T(z_L) as a binary integer modulo 3^t and use its base-three digits as that view's forbidden colors. For each digit the challenged graph is obtained by deleting one edge from the same original graph as in U3779. No deleted-edge pins are exposed. The solver supplies all J batches of t vertex masks **before** an independent uniform view is scored. One batch scores one if all its masks are valid, zero otherwise. No agreement between batches is required.

Suppose for each robust H the expected score is at least p over uniform independent Z,v, circuit selection and the scoring index. Worst-input simultaneous success p suffices. Set

    alpha=(2/3)^a + 2 n^(-A) + 1/16.

Then the solver's AND budget q satisfies

    p > alpha  implies  q >= D + B(p).

In fact D=N-O(n polylog(n)). For a=t and large n this works at p=1/2. It applies to the mask projection of a full five-bit OTR-4-v2 repair by the [U3758 compiler](otr4_matrix_prefix.md) using affine raw pins and a polynomial verifier. The score guarantee concerns projections of masks only. The frame and full witness can be much larger than the raw input.

### Explicit views

We use folded Wronskians as in [Forbes and Guruswami](https://arxiv.org/abs/1411.7455). Compare [U3200](https://github.com/j15marti/pvsnp/blob/9bc0fe257dbd1c0921f943f216a4380368de3718/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-16_140720Z_self_referential_tied_seed_rank_pencils.md) and the [MRC-1 discussion of extension width](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-02_064057_ALGEBRAIC_MOORE_RANK_CONDENSER.md). All bit costs below include extension-field expansion.

Put w=ceil(4 log2 N), f=floor(n^2/w), and let J be the least power of two at least 16 k(N-1)/(f-k+1). For large n, k=O(n polylog(n)), f>=2k, and J f < 2^w-1. Over the field of 2^w elements choose a primitive element gamma. Exhaustive irreducible-polynomial and order tests are polynomial in N since 2^w is polynomial in N. Use a fixed binary basis. Treat Z as the coefficients of a degree <N polynomial. View j, starting at j=0, concatenates its evaluations at gamma^(jf+i) for 0<=i<f and pads by zero bits to n^2. This is binary linear. The whole list has polynomial description and each view uses many of the same bits. All the evaluations depend on all coefficients as field symbols.

For **every** binary subspace U of dimension at least k, at least 15/16 of the views satisfy dim P_j U >= k. Choose k independent polynomials from U. They stay independent over the extension field by a nonzero binary minor. Change basis to distinct leading degrees. The determinant of their evaluations at x,gamma x,...,gamma^(k-1) x is nonzero: its leading coefficient is a product of leading coefficients times a Vandermonde on distinct powers of gamma. Its degree is at most k(N-1). A view of binary rank below k on U has dependent evaluations on those k vectors even over the extension field. Every consecutive k-window inside that block gives a distinct root. There are f-k+1 such roots, disjoint across blocks. The degree bound proves the claim. No single view is asserted to work for every U.

### Proof of the transfer

Use [U3780's slope rule](edge_repair.md), now on Z, keeping H and v symbolic. In gate order split on an operand with nonzero free Z slope if possible, solving for a pivot coordinate. Replace the AND by zero or the other operand with the pivot substituted. Keep gates with both slopes zero as offsets. Choices use only slopes and previous branch bits, never offset values. As in [U3759](adaptive_prefix.md), earlier surviving gates depend on no remaining free coordinate. Slopes depend only on the circuit and path. Uniform Z gives fair branches independently of H and v. On a path of s splits the direction U of the affine Z fiber has dimension N-s. The fiber translation can depend on both parameters.

If s<D, then dim U >= k. Fix this path and H. For at least 15/16 of scoring indices, the matrix image direction has dimension at least k. For each such index separately refine the path by at most 2a affine splits, fixing the first two color bits in each of its first a masks given H,v. This fixes the proposed colors on valid masks. Decode malformed pairs arbitrarily. Under a further restriction of codimension r the rank of a linear image can fall by at most r. Thus the refined matrix direction has dimension at least

    k-2a = n^2-Q+1.

These refinements are for analysis only. In particular we never split on all J batches. Each refined transcript is still independent of v, and uniform free coordinates map uniformly to the translated matrix flat. Its direction is independent of v.

The per-transcript estimate in [U3780](edge_repair.md) now applies. To spell out the point, the matrix annihilator has dimension <Q. After j previous controls the bad span has dimension at most j+floor((Q-1)/(n-h+1)) <= n-h by [U3777](uniform_orbit.md). The first control is uniform. Each next bad span is determined before exposing the preceding matrix image. On good prefixes the image has dimension at least h. The same hybrid bound L eps + L(L+1) delta/2 <= n^(-A) holds jointly with v for the fixed transcript. Thus the chance of avoiding the first a forbidden trits is at most (2/3)^a+2 n^(-A), including modular rounding. Averaging over scoring indices gives at most alpha, for every low path and H. No independence between views is used.

Let g be the common mass of paths with s>=D. For each H, p <= (1-g) alpha + g S_H, where S_H is the conditional mean score on these high paths. Thus g>0 and S_H>=p. Condition on a high circuit and path, draw v and the remaining free coordinates uniformly, and select a uniform output batch. The resulting circuit on H uses at most q-D ANDs. Each pivot is reconstructed by affine operations on earlier offsets and remaining free coordinates. No later product is substituted into an earlier surviving one. A valid selected batch projects by fixed wires to a valid child witness, proving the inequality. Even for the average guarantee, the simulation samples the correct conditional input law for each H.

### Size, failure and reuse controls

For a fixed robust H, if q<D then average batch score is at most alpha, so some fixed Z,v has that bound over circuits and scoring indices. For simultaneous validity one can drop the 1/16 loss by choosing **one** good view per low path before refining, since all views must succeed. This gives upper bound (2/3)^a + 2 n^(-A) and the common-input union bound for separate lists. The scoring index must remain hidden until output. If supplied first, a solver may use just one matrix.

The number of masks Jt is o(N). For graphs of polylog(n) vertices even the total number of mask bits is o(N). At fixed H one may hardwire two differently colored solutions per filter, compute each view and select a permitted one. Computing all challenges is polynomial. Repeated identical views would give no rank coverage: the common kernel can have dimension at least N-n^2. Conversely the present proof never charges J separate costs of Q. On every path a split consumes one dimension of the *same* free space. Even across adaptively chosen subsequent linear views of the remaining coordinates, the sum of such losses telescopes to at most N. An invertible change of basis preserves dimension. This ceiling is specific to this accounting, not a general upper bound on circuit complexity.

## U3782. Bounded sampling with no decrease in the target success

This applies to both U3780 and U3781. Suppose the parent circuit distribution has a polynomial-time sampler with a polynomial worst-case bound on fair bits and description length. A single fixed circuit is allowed. Given bounds p>alpha as above, put

    R = ceil(p/(p-alpha)).

Use rational certified lower and upper bounds for p and alpha, respectively, if needed, with the desired success target p fixed. A trial samples the parent, performs the symbolic gate splits with fair coins, and rejects low paths. On a high path sample the remaining constants and the output batch as required and emit the reduced child circuit. Take the first accepted trial among R independent trials. If none accepts, emit a constant mask circuit. The procedure never queries H or tests witness validity.

Write u=1-g. On each H the mean success S of an accepted output is at least alpha+(p-alpha)/g by the preceding inequality and projection. The capped sampler therefore achieves at least

    (1-u^R) [alpha+(p-alpha)/g] >= p.

For u=0 this is immediate. Otherwise it suffices that u^(-(R-1)) >= 1 + alpha g/(p-alpha), which follows from (1-g)^(-(R-1)) >= 1+(R-1)g. The slack from discarding low paths pays for the probability of exhausting the trials. This does not require exact simulation of a conditional distribution using bounded coins.

For alpha<=1/4 and p=1/2, two trials suffice. For deterministic exact correctness every positive-mass path is high, and every completion is successful on every eligible H by finite full support. A fixed explicit exact circuit can therefore be reduced deterministically by always taking zero branch bits and fixed completions.

### Counterexample transfer for an untrusted deterministic solver

For a proposed deterministic simultaneous solver, follow one symbolic gate path, for example always zero, without presupposing correctness. If it is high, fix the remaining coins, free bits and chosen batch. Return the smaller circuit together with the pivot reconstruction. Every robust H on which the smaller circuit fails lifts to an actual failed parent input by evaluating that reconstruction, since simultaneous correctness implies the projected answer is valid.

If the path is low, use any explicit robust H and draw a uniform completion on this path, including v. With probability at least 1-(2/3)^a-2 n^(-A) the candidate fails simultaneous repair by the one-good-view argument. This samples the path directly, without waiting for it to occur under unconditioned inputs. A failure can be checked by the polynomial verifier. Robust H may be supplied with two compatible solutions of different colors per filter as a YES certificate. This is a local alternative at a fixed size. There is no guarantee of finding a failed child at the end of a high path.

### Composition and costs

For a chain of compatible transfers with common low bound alpha, one trial may run the **entire chain**, stopping at the first low path. Each intermediate conditional mixture must meet the next theorem's domain and output requirements. Each stage must have the same affine projection and simulation guarantee for its own child law. If g_i is the conditional high mass and p_i the guaranteed success after i conditional stages, we may take

    p_i = alpha + (p_(i-1)-alpha)/g_i.

Induction gives p_final >= alpha+(p-alpha)/product_i g_i. Thus the all-high probability is at least (p-alpha)/(1-alpha), and the same R trials suffice for the entire chain. One must not infer that an arbitrary U3779 child automatically contains a further admissible instance.

For an explicit chain of polynomial total dimensions and gate counts, keep all affine forms as coefficient vectors in inputs, constants and surviving AND labels. Each pivot updates these vectors by binary row operations. Renormalizing at each stage avoids formula expansion. This takes polynomial work per trial, including sampling the initial circuit. With inverse-polynomial slack, total work and random bits are polynomial. Each emitted circuit respects the cumulative gate reduction. The generator's time, tests and random choices are **external** to that circuit. This does not prove a gate-preserving conversion to a single fair-coin DAG, or a speedup for an arbitrary Turing machine.

## Computational checks

[The checker](check_shared_views.js) tests small folded determinant rank defects, bounded conditioning on integer probability grids and a full binary branch tree for a fixed split rule. In the latter example the gates are adjacent products x_i x_(i+1) and the first operand is always chosen. All 2^d transcripts occur for d products, even though the input has only d+1 bits. This rules out assuming a saving from common path probabilities alone. Other split rules or algorithms may do better. The checks do not instantiate the asymptotic extractor or formally verify the proofs.
