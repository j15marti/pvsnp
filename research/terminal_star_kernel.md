# GCR-7 | A constructive terminal bound for arbitrary YES witnesses

Extends the [YES adversary](yes_adversary.md). Unconditional, no separation claim. For n=k+1, k>=3, any affine/XOR circuit with binary ANDs returning any clique of size at least k on YES graphs (arbitrary on NO) needs at least 2k-3 ANDs. Below this threshold a deterministic polynomial-time adversary returns a YES failure. There are no assumptions on sharing or memory in the unrolled circuit.

## Actual output equations

Check the complete graph first. If valid, select k vertices J marked one. Write all outputs as affine expressions in edge inputs and topologically ordered products. If there are s products, choose a nonempty parity of J canceling the last min(s,k-1) product coefficients. Gaussian elimination suffices. This parity uses at most m=max(0,s-k+1) initial products, regardless of fan-out.

Pick any vertex v in that parity. Parameterize the k possible missing edges at v by y, leaving all other edges present. At zero the parity is known. At every weight at least two the unique valid answer is all vertices except v, flipping the parity. Single deletions are left entirely unconstrained.

## A common kernel through the actual execution

Start with the even-weight subspace of y. Process the first m products in order. On the current subspace both operands are affine since preceding products are affine there. Impose one homogeneous equation setting the first operand equal to its value at zero. Its product becomes affine, including when that value is one. Record the restriction in a basis by linear algebra and continue. The final subspace has dimension at least k-1-m and the parity is affine on it.

If s<2k-3 this dimension is at least two. For independent p,q in it the four points 0,p,q,p+q have even parity sum for every affine function. The demanded values have odd sum. Evaluate the original circuit at the three nonzero points and return an invalid answer with the known clique omitting v. This proves the claim constructively. No semantic dependence oracle or exponential degree test is required.

## Combining charges and lifting

For n=3l, k=2l, l>=3, run the previous paired-spoke reduction until slack one. Its savings are floor(l^2/4)+l-1. Add the terminal lower bound 4l-3, giving

$$s\ge \lfloor l^2/4\rfloor+5l-4.$$

For any smaller circuit the existing reverse maps lift the terminal failure through every saved embedding. The reduction needs only the stated YES contract. A parent failure found earlier already suffices. The terminal attack also applies to any n>=k+1 by isolating all but k+1 vertices, without adding that charge again.

## Limits

The last products were canceled jointly once. The kernel argument charged a disjoint prefix once. Separate stars cannot be summed by the same reasoning. Indeed at slack one a quadratic circuit finds a witness on YES. Scan missing edges as a stream retaining the one-hot endpoints of the first missing edge by a running seen bit and first-event indicators, XORed into their endpoint positions. Compute for each vertex whether at least two incident edges are missing by a two-bit saturating counter. If any such vertex exists omit it (unique on YES), otherwise omit one endpoint of the first missing edge using its oriented first-event indicators, or none. This direct scan costs O(k^2) ANDs. No superpolynomial amplification or barrier escape follows.
