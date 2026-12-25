# Hidden matrix products: a flat agreement bound and a parity simulation

24 December 2026, Pacific time. [Finite checks](check_hidden_flats.py). These are unconditional restricted-family results, not a separation or priority claim.

Start with [U3758's five-bit frame](otr4_matrix_prefix.md), [U3759's adaptive splitting](adaptive_prefix.md), [U3762](otr4_incidence.md), [U3772](joint_rows.md) and [U3774](fiber_rank.md). The last proof charges exposed products. Here the predictor need not output any of those products, their accumulated parities, or a certificate. Compare the [shift-bank argument](otr4_windows.md). General background on gadget and parity models: [Lifting to Parity Decision Trees via Stifling](https://arxiv.org/abs/2211.17214); no external lifting result is used.

## U3775. Many lost dimensions at once

Let X be k by r binary and y nonzero of length r. Put z=Xy over F2. The predictor sees all X,y and returns just a response w for a relation R(z,w). Allow input-independent mixtures of arbitrary circuits with q binary ANDs and free affine operations, depth, cancellation and retention. This includes fixed circuits with random pins. Use independent uniform X and uniform nonzero y. For now R is total. Define a_d to be the maximum agreement probability of an affine response on any uniform affine subspace of z of codimension strictly less than d. For 1<=d<=k the average success, hence also worst-input success, is at most

    a_d + (1-a_d) min(1, (2^floor(q/d)-1)/(2^r-1)).

Proof. Fix a circuit. Apply U3759 through all gates, splitting on an operand with nonzero slope in remaining X directions whenever possible. Even if the other operand depends only on y, split the variable operand. Each split is fair for each y, and once the branch value is fixed all surviving slopes are independent of y. Thus a transcript has the same probability for every y. Its X-domain is an affine translate depending on y of a direction U independent of y. Its annihilator H has dimension at most q. All outputs are affine on this domain for fixed y.

The image under X -> Xy is uniform on a flat of codimension

    c(y)=dim(H intersect V_y),  V_y={u y^T : u in F2^k}.

Here the key is to count controls costing d dimensions, not controls costing one. For independent y_1,...,y_j the spaces V_yi form a direct sum, by testing a matrix relation against dual vectors. Thus controls with c(y)>=d span dimension at most floor(q/d): take a maximal independent subset and count its contributions to H. Their number is at most 2^floor(q/d)-1. This estimate is sharp for subspaces H by taking all outer products of two fixed subspaces of dimensions d and floor(q/d) when the latter is at most r.

For other controls choose affine coordinates on the leaf consisting of z coordinates on the image and independent uniform kernel coordinates. Fixing the latter makes the predictor affine on the image, giving success at most a_d. Average over the kernel, leaves and circuits. No identification of a canonical internal wire is needed.

### One-bit answer

For k=2m take f(z)=XOR_i z_(2i) z_(2i+1) with zero-based i<m. On a flat of codimension c its alternating polar form has rank at least k-2c: restricting both axes loses at most 2c. Subtracting an affine prediction does not change that form. Squaring the signed bias and averaging over translation directions bounds its square by the fraction of directions in the radical, since all others give a balanced derivative. Hence a_d <= 1/2 + 2^(d-1-m)/2 for d<=m.

Taking d=m gives a_m<=3/4. If q<mr the exceptional fraction is strictly less than 1/2, so average success is strictly below 7/8. Therefore worst-input success at least 7/8 requires **kr/2 ANDs for one bit**. With d=ceil(m/2), q<dr/2, the advantage over 1/2 is at most 2^(-floor(m/2)-1) + 2^(-floor(r/2)-1). This is a prediction statement, not one-sided decision.

### A short answer nearly attaining the raw matrix size

Identify z with an ordinary binary polynomial Z of degree <k and output the 3k-2 coefficients of Z^3, with no reduction modulo a polynomial. For any nonzero difference D, two base points Z,W give the same output difference precisely if

    D (Z+W) (Z+W+D) = 0.

This follows by expansion in characteristic two. There are no zero divisors, so at most one unordered pair gives any prescribed nonzero input difference and prescribed output difference. For an affine predictor agreeing at s points on a flat of dimension h, every pair among them must have distinct input difference. Thus binom(s,2)<=2^h-1. In particular agreement is at most 3/4 for h>=2 (for h=2 directly, and for h>=3 by the inequality). More generally it is at most 2^(-h)+sqrt(2) 2^(-h/2).

Take d=k-1 for k>=2. Worst-input success at least 7/8 requires **(k-1)r ANDs**, none of whose labels are specified. A direct algorithm uses at most kr+k(k-1) products by forming z and multiplying Z by its free square. For growing k and r/k tending to infinity these match to leading order. Exact output length is independent of r.

Both predictions are projections of unique-witness five-bit OTR-4-v2 frames: pin X,y affinely as in U3758, use the accumulators of U3759 and deterministic NAND gates for the final functions, and copy the registers. Every derived site is forced in order. The lower bounds ignore all other outputs and allow arbitrary redesign without evaluating the frame. The upper bounds just quoted are for the projections. The literal layout uses O(kr+k^2) records (O(kr) in the one-bit case), each of logarithmic bit length. The tasks are in P.

## U3776. Transfer for any YES relation, allowing a bounded parity tree

Now allow a partial relation R. An answer to the encoded problem on every YES fiber must project to a valid child answer. Suppose q gates give worst-YES success p. For any t<=q and 1<=d<=k there is a child mixture of adaptive parity trees of depth at most d-1 with a (q-t)-gate circuit at each leaf and worst-YES success at least

    max(0, p - 2^(d-1) min(1,(2^floor(t/d)-1)/(2^r-1))).

The selection of a tree and its wiring is free and independent of z. The parity queries and their branching are a separate resource. This is not a (q-t)-gate circuit simulation with free adaptive control.

Proof. Sample a circuit and y as above. Simulate its first t gates by the same operand splits but sample X uniformly conditional on Xy=z. At any reached node a splitting bit is either fair on that fiber or forced by it. Which case holds depends only on the linear directions and y. In the forced case its value is affine in z on the projected node and can be obtained by one parity query. This case increases the image codimension by one, while a fair split does not change it. Stop before query d and declare failure. At completion the remaining X coordinates can be sampled by an affine section plus uniform kernel choices. Substitute along the path and run the suffix. All fair choices can be pre-sampled for all nodes. Correctness up to stopping follows from conditional uniform sampling.

For fixed z,y a first stopping node has image codimension d-1. Its conditional probability is at most 2^(d-1) times its ordinary probability by the fiber size ratio. Both ordinary children already have codimension d and the remaining splits cannot decrease it. The stopping nodes are disjoint. Apply the simultaneous dimension count to the ordinary t-gate leaves, then average over y and tapes. This proves the claimed loss. For d=1 it recovers U3759. For t<dr it can go well beyond the first-intersection budget but the bound can be vacuous near dr.

## What remains

If a relation is encoded by a compact witness, the second theorem leaves an adaptive parity interface that can depend on earlier answers. A lower bound for the restricted child model is still required. Merely enumerating its leaves may cost 2^(d-1). And U3775 cannot directly charge more than kr dimensions. Neither result establishes superpolynomial complexity or escapes the oracle barriers.
