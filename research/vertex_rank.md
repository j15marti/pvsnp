# One-vertex rank loss and the cost of expanding a witness

Unconditional comparison for GCR-7, 24 December 2026. No separation. See [internal controls](internal_controls.md) and [filtered rank](filtered_loss.md). No priority claim.

## Tasks and rank

Take k=2l and n=3l-j, 0<=j<=floor(l/2), l large. Use the original graph bits. A compact selector returns the k membership bits set to one within an n-bit vector for a chosen k-clique, or all zeros on NO. The expanded selector instead has a bit z_S for each k-set S, one only for the chosen S, all zero on NO. This second task has exponential output. Its compact answer is an affine projection by summing the appropriate coordinates over F2.

Count binary ANDs, free affine maps and arbitrary sharing. Let V contain the affine functions and all gate functions, P_d the functions of Boolean degree at most d, and h_d the dimension modulo P_d. In a minimum circuit h_1 equals size since a dependent AND can be replaced by an affine combination of earlier wires. Deleting vertex v means setting all its incident pins to zero. Restriction maps the filtered quotients onto their images. A restricted circuit can be pruned in topological order to h_1 of the restricted span, by the same dependency argument.

## Simultaneous losses

Write B=binom(n,k), A=binom(n-1,k-1), m=binom(k,2). For every nonempty parity of z coordinates, choose S in its support. Set all edges outside S to zero. On the remaining cube the parity is AND of exactly m bits, since only S can win. Thus the expanded output span W has dimension B modulo P_d for every 1<=d<m. Deletion kills the A coordinates containing v. The others remain independent modulo P_d by the same test. Consequently every expanded circuit loses at least A dimensions at every such threshold, for every v. These are the same directions across thresholds and count once. The surviving task is exactly the expanded selector on n-1 vertices, same k, after dropping zero positions.

For compact selection the same proof gives one forced loss from the v membership bit. More precisely, any parity of membership bits vanishing on all residual k-sets has constant coefficients away from v, by exchanging one element. Since k is even the all-ones coefficient vector represents zero. Thus the output contribution alone is exactly one. Here n-1>k. For decision it is zero, since the answer still has degree at least m. These are output-space statements, with no upper bound on internal losses.

## Constant fraction, including across successive minimum circuits

Partition vertices into three nearly equal blocks. For each pair of blocks tabulate all induced subset clique tests on their union by direct ANDs, using O(n^2 2^{2n/3+2}) products in total. For each S combine three tests in two products. All edges are covered. In a fixed order use one product per S to emit the first success (current test AND complement of previous success flag), updating the flag by XOR. Hence expanded minimum size is at most 3B+o(B) uniformly in the range. Indeed with p=(n-k)/n between 1/5 and 1/3, B>=2^{n H_2(p)}/(n+1) by taking a modal binomial probability, and H_2(1/5)>2/3.

Thus every minimum expanded circuit loses at least (k/n)/(3+o(1)) of its nonlinear rank, in particular at least 1/5 for sufficiently large l. The same fraction holds relative to each original h_d for 1<=d<m. Re-minimize and repeat within the range. Residual decision remains NP-hard along the indicated computable scales by adding 2j universal vertices to CLIQUE(3(l-j),2(l-j)), padding from a smaller half-clique instance if necessary. For arbitrary j in the range this is a per-size embedding. The absolute output charges telescope by Pascal's identity.

## Why the loss does not transfer

Given compact membership wires, tabulate all subset products within each half of the vertex set using O(2^{ceil(n/2)}) products. Each z_S costs at most one additional AND joining the two halves. This is exact because the output has weight k or zero. For just the coordinates containing v the overhead is at most A+o(A). Conversely, even with the membership bits supplied, on the B isolated complete graphs plus the empty graph the A indicator columns are independent. Affine functions of the N=binom(n,2) inputs and n membership bits span at most N+n+1 dimensions. A standalone decoder therefore needs at least A-N-n-1 products. This lower bound does not assume access to hidden solver gates.

More sharply, in the displayed expansion of any compact circuit the additional loss at each d<m is between A-O(2^{ceil(n/2)}) and A+O(2^{ceil(n/2)}) **if the compact size is at most O(2^{ceil(n/2)})**. Indeed full rank is between B and B plus compact and table costs, and restricted rank is between B-A and B-A plus those costs. Thus even a hypothetical polynomial compact algorithm would coexist with the expanded loss.

For an arbitrary expanded circuit the exact excess loss equals the kernel dimension of the induced restriction after quotienting the source and target filtered spans by W and its restricted image respectively. This follows by subtracting dimensions since both maps are onto. For a compact circuit one can adjoin W formally on both sides and take the same quotient, but this can hide compact directions that become pure witness functions only after restriction. It is not by itself a lower bound on compact loss. A valid compact test is to count only original gate combinations that actually become affine on deletion. Establishing a constant fraction there remains open.
