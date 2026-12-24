# Adaptive prefix deletion for five-bit OTR-4-v2

[Checks](check_adaptive_prefix.py). Strengthens [U3758](otr4_matrix_prefix.md), in exactly its free-mixture model. No separation. This is the five-bit overlapping-instruction frame with three witness registers. It is not the signed-source variant.

## Transfer

Take any k-bit child search relation R with polynomial-size verification, defined on YES inputs. A parent input has raw x and nonzero r-bit y. Its hidden child is z=L_y x for a full-row-rank binary matrix L_y. Require every parent answer to project to a child answer and every child YES to have a parent answer on every encoding. Input pins of the frame must be affine in (x,y). A q-AND free mixture is an input-independent distribution of XOR-AND circuits costing at most q ANDs each, with unrestricted affine gates, sharing, cancellation and retention. It need not be uniform. Put

    M = max over nonzero v of the number of nonzero y with v in row(L_y).
    delta = min(1, M (2^t - 1)/(2^r - 1)).

For 0<=t<=q, worst-YES success p on the parent gives a (q-t)-AND child mixture with worst-YES success at least max(0,p-delta). For deterministic exact solvers and delta<1, one affine section preserves all child inputs with no success loss. Equivalently, if child success p-delta>0 needs B>0 products, the parent needs at least B+t (pad to t if necessary).

## Freeze one operand per product

Fix the circuit before seeing the input. Expand all affine wiring, using gate labels in topological order. Regard y as an external parameter, and x initially unrestricted. Throughout a branch maintain x=b(y)+D u, with u free and D injective and independent of y. All earlier AND labels are affine in u with slopes independent of y. Intercepts can depend arbitrarily on y. This holds initially.

At the next gate both operands are affine in u with slopes independent of y. If both slopes vanish, the gate is constant in u and costs nothing on the branch. Otherwise choose the first operand with nonzero slope, even if the other operand is already constant in u. Split by its value c=0 or 1. Solve the equation for a pivot free variable using only the slope to select the pivot. The new direction matrix and all old slopes remain independent of y. The product now equals c times the other operand, so its slope also is independent of y. The deliberate split when the other operand is constant prevents an unknown y-dependent multiplier from entering the slopes.

Stop after t gates. Each leaf has codimension a<=t in x and probability 2^-a under uniform x at every y. Branch locations and directions depend on earlier branch bits, never y. This induction is why one may count only one equation per product; simply fixing raw parts of first operands would not suffice.

## One randomized input distribution

For a leaf let H be the annihilator of its direction, dimension a. A leaf is good for y iff H intersects row(L_y) trivially. At most M(2^a-1) choices of y are bad by union over nonzero H. On a good leaf L_y D is onto. Solve for the k child equations, choosing leftover coordinates uniformly. Each fixed choice gives an affine section x(z) on all z and the first t products can be removed.

Sample circuit, uniform nonzero y and unbiased branch bits before seeing z. On good leaves use the section above. On bad leaves give a dummy answer. To check the transfer compare to sampling the original circuit independently of uniform y and uniform x conditional on L_y x=z. Each good leaf contains exactly 2^(dim(x)-a-k) points over each z. Its conditional mass is therefore exactly 2^-a. The simulations agree on all good mass even though individual bad leaves may have distorted conditional mass. Total bad mass is the complement, bounded on average by delta for every z. This proves the claim. If a z defeats the transferred solver below p-delta, averaging yields one physical frame where the original mixture succeeds below p. No efficient way to find that z is assumed.

## Two encodings

1. For U3758, x is a k by r matrix X, L_y x=Xy. Every nonzero row-space element has all nonzero rows equal to y, so M=1. The new loss replaces the old exponent 2t-1 by t. The union bound for a fixed leaf is sharp as a subspace statement: take H supported in a single matrix row with t free columns. This is not a lower bound on the optimal simulation loss.

2. Use just k+r-1 bits of x with z_i = XOR_j x_(i+j) y_j (zero-based). A nonzero combination u of rows has last nonzero entry at last(u)+last(y). Thus the rows are independent. For fixed nonzero u, distinct y give distinct combinations by applying that fact to their difference. Hence M<=2^k-1. In particular t+k<=r-c gives loss below 2^(-c) for positive t,k. This saves independent raw bits, not record count.

Use U3758's affine data pins. Compute a row with r accumulator records: selector zero, field 00010 gives opcode 0001 computing UV, direct operands x_(i+j), y_j, route to the previous accumulator or reference zero initially. At full consistency this XORs in the product. Compile the child verifier as in U3758. There are O(kr) accumulation records. The same y and overlapping x participate in every row, but all input pins and the verifier together remain polynomial size.

## Witness-selected rows

For k=2d, allow the child relation to be T(v,w) with v_i = z_(2i+w_i) for i<d and w containing at least d bits. The controls are part of the sought witness. One can compute both rows and use OTR operand triples to select. Alternatively implement only d accumulators: in each product read x_(2i+j) or x_(2i+1+j) according to w_i. This has identical projection and extension, so the same transfer applies. This relation includes arbitrary d-bit search on the diagonal z_(2i)=z_(2i+1); off the diagonal the selected values can differ. The diagonal argument alone proves no extra cost for finding the controls.

## Ceiling

Every genuine split spends an independent direction. The matrix test can lose all y at dimension r. The method gives no reason for deletions proportional to an arbitrary solver size. The explicit accumulator algorithm evaluates all candidate rows in O(kr) products. The theorem neither forces repeated superpolynomial work nor converts a nonuniform child simulation into a uniform RP algorithm.
