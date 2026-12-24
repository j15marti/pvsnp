# GCR-7 | Reconstructing a clique after a memory cut

Unconditional scoped lower bound. Compare [anchored spokes](anchored_spokes.md) for total work and [snapshot tests](memory_continuations.md) for bounded probes. No separation or priority claim.

## Statement

For half-clique on 2k vertices choose b+r=k with b,r positive. At a fixed cut grant an arbitrary s-bit function of the whole graph for free. The suffix has all original edge bits for free, affine maps, unbounded sharing and t binary ANDs. It returns any clique of size at least k on YES graphs. Count all crossing information except raw inputs and fixed constants, including control and already committed answer bits if they contribute to the final vector. The suffix is a single fixed circuit. Input-dependent program selection must be implemented inside it.

Let D(b,s) be the smallest integer d with

$$2^s\sum_{i=0}^d {b\choose i}\ge 2^b.$$

Then

$$2t+b\ge rD(b,s).$$

In particular b=r and s at most a fixed fraction strictly below b force quadratic suffix work, since a ball of radius o(b) has size 2^{o(b)}. At s=b the test family alone admits zero suffix ANDs by storing one answer bit per pair. The full problem may require more.

## Graph

Take a complete core of r vertices and b pairs. Join different pairs completely and leave each pair internally nonadjacent. Add r isolated vertices. The variable pins are the two r-bit missing-edge rows from each pair to the core. Every clique of size k must contain the core and exactly one vertex per pair. For each b-bit orientation allow missing edges only on the endpoint opposite the desired one in each pair. Every such graph is YES. Any nonzero allowed row forces its desired endpoint. A zero row leaves both options available.

## One common restriction for every state

Normalize both operands of each AND and the b first-endpoint answer bits as affine forms in the original pins, state bits and earlier ANDs. Collect only the coefficients of the variable pins, giving a matrix L of at most 2t+b rows. On ker L, for any fixed state, induction makes every AND and each selected answer bit constant. Across the kernel there are thus at most 2^s answer patterns, even if the state was computed by unlimited preprocessing. This is the same set of patterns for every orientation, obtained by evaluating the suffix at zero missing edges with all formal states.

Fix any orientation. Restrict L to its br allowed columns and take a kernel vector maximizing the number of nonzero blocks. Let z blocks be zero. In each of the b-z active blocks mark one coordinate equal to one. On the kernel impose zero at all marked coordinates. Every resulting vector must vanish in the z inactive blocks, since adding it to the maximizer preserves every active block and cannot increase their number. Consequently

$$br-(2t+b)-(b-z)\le (b-z)(r-1).$$

Here the right side counts the unmarked active positions. Rearranging gives rz <= 2t+b. Thus counting gives

$$\boxed{2t+b\ge rD(b,s)}.$$

Indeed the chosen graph forces all but z orientation bits, so the answer patterns cover the cube by balls of radius at most floor((2t+b)/r). Counting their volumes proves the claim. Greedy augmentation suffices in place of maximization: solve for a kernel vector zero on marked coordinates and one at any inactive coordinate, then add it. There are at most b improvements. Finding an orientation far from every formal state is a separate task, with no polynomial-time claim for growing s.

## Tight scaling and limits

On the promise that each pair has at least one fully connected endpoint, retain answers for s pairs (s<=b). For each other pair compute whether the first endpoint is fully connected by r-1 ANDs. Choose it if possible and its partner otherwise. Cost is (b-s)(r-1). Thus for fixed s/b<1 and b=r growing the order is tight on this slice.

For hardware with P AND sites per tick and u ticks after the cut, substitute Pu for t including all routing and memory selection. Cuts overlap, so their bounds cannot simply be summed. Taking the same cut after the answer is known permits linear state. This does not force superpolynomial time or cumulative memory, or establish either barrier escape.

Model background: [Boyar and Find](https://arxiv.org/abs/1407.6169).
