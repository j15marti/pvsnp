# U3823. Adaptive memory with only one varying answer position

[Finite checks](check_otr5.js). This is an unconditional access-model result. It transfers the hard restriction of [U3818 and U3819](adaptive_reentry.md) inside the [U3770](coupled_hidden.md) frame to [OTR-5, U3821 and U3822](OTR-5.tex). It does not assume that arbitrary reductions preserve memory.

## Construction

Take the public bounded-degree bipartite graph $G$ of U3818 on $M=2m^2$ pins for $32\mid m$. Use simple edges, dropping multiplicity. Write $z_i$ for the bit at vertex $i$. A YES means some edge has both bits set. In U3818 the four chosen chain positions specify exactly such an edge, and conversely each edge with set endpoints gives one mask, since before and after statuses are forced. Use the same graph and pin assignment below.

Set $x=M+1$. Use the exact U3821 block format with labels $C_i$, root $C_1$, and $C_{x+1}=C_1$. Sort blocks by role and final options lexicographically by edge.

* For each $1\le i\le M$ put one block of role $i$, with opcode 00110, value digit $z_i$ and role addresses $(i,0)$. This is the legal identity equation $v_i=v_i$. The value is fixed by that digit. There is only one physical occurrence of the input variable. No address, opcode or label depends on its value.
* For each edge $\{i,j\}$ put one block of role $x$ with opcode 00010, value digit one and role addresses $(i,j)$. The equation is $1=v_iv_j$.

The synchronization proof of U3821 holds for either choice of every value digit. Thus the first $M$ answer positions are fixed. Valid final positions correspond bijectively to edges whose endpoints are one. In particular the number of selections equals the number of masks above. This statement concerns the specified restrictions, not all formulas. The blocks can be emitted uniformly given the public graph. Existence of the graph family from U3818 suffices because a general solver must handle every graph.

The number of blocks is $M+|E(G)|=\Theta(M)$ and each uses $\Theta(\log M)$ bits. Use either no extra padding or append $x^2$ pairs 01. These give $N=\Theta(M\log M)$ and $N=\Theta(M^2)$ respectively. In the latter case the selection length is $\Theta(\sqrt N)$.

## Transfer

For a terminating deterministic decision solver, or clocked positions solver with arbitrary NO output, cut just after $M/4$ distinct variable digits have been acquired. Use the U3819 bit probe and complete resumable state conventions. Then some YES execution satisfies

$$s_\pi+|R_\pi|=\Omega(M).$$

Here $R_\pi$ is the union of previously probed digits read later over completions agreeing with the prefix, with graph and padding held fixed. For read-once acquisition this forces $\Omega(N/\log N)$ state in the compact layout and $\Omega(\sqrt N)$ in the padded layout.

Indeed run the solver on the virtual string, answering every constant digit locally and each variable digit by one probe of its corresponding graph pin. A public map from position to pin is fixed for the graph and requires no observations of the variable data. In a uniform implementation one may instead compute the block and within-block offset with logarithmic work space. Simulate without first materializing a copy. Since all assignments are legal and mapped injectively, prefixes have exactly the same compatible completions on the two sides. A write-only positions answer in order can be monitored with a counter and one final index, using $O(\log N)$ bits. Decode that index to an edge or a failure symbol. Success on YES always returns a set edge. In the U3819 proof, group NO inputs by the monitored state and final proposed edge (or failure) and its two bit values. This costs only $O(\log M)$ additional bits. The first-return and splice arguments apply verbatim to this edge proposal, since the proposal still fails on the splice. The graph matching and independent-set count are unchanged. Absorb the logarithmic overhead into the linear bound. The argument even permits requesting only the last position on this restriction.

## Limits and four-track audit

On this restriction a solver can scan the final blocks, read both named inputs for each edge and retain one answer index. The scan costs at most $2|E(G)|$ variable-bit probes, $O(\log N)$ work bits with indexed read-only input, and polynomial bit time including addressing and emitting the fixed positions. Alternatively retain all $M$ bits. Independent circuits can compute one AND per edge and a priority encoder by a prefix OR chain with shared wiring, then output the index using $O(M\log M)$ gates for fixed public wiring. This is an explicit counterexample to extracting superpolynomial complexity from the restriction, even though its read-once memory requirement survives arbitrary adaptive order.

The state includes live program and kernel information, addressing, caches, initialization and all readable output. A circuit evaluation respecting the same interface must include retained wires. Repeated input fanout in unrestricted hardware need not meet the read-once hypothesis. As in [U3817](access_phases.md), building and evaluating the uniform simulation of a padded polynomial-time algorithm costs polynomial resources, counting each physical action once. Possible future probes are not simultaneous traffic. A hard input for one solver need not be hard for an independently designed second solver. The transfer gives no RP lower bound and no barrier bypass.
