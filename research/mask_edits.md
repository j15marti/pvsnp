# Editing a clique graph with a fixed number of controls

26 December 2026. [Finite checks](check_mask_edits.py). Unconditional circuit bounds for specified functions and relations. No complexity class separation or priority claim.

## Problem and result

Use the active graph and legal raw input image of [U3770](coupled_hidden.md) and [U3811](robust_trace.md). Put $q=2\ell$ and $m=2\ell^2$, with $\ell$ a positive multiple of four. An arbitrary graph $H$ has $3\ell$ vertices, a bank $P$ of $2\ell$ vertices and a bank $B$ of $\ell$ singles. The graph has **all** possible base pins, including those within each bank. Only the $m$ edges in $P\times B$ are edited. Partition $P$ into eight equal groups and $B$ into four equal groups. In the resulting 32 rectangles set

$$
 G_e=H_e+x_e y_{b(e)}
$$

where $x_e$ is private, $b(e)$ is the rectangle index and $y$ has 32 bits. Addition is XOR. Leave the other edges unchanged. Raw data are $H,x,y$. All-zero controls recover the entire arbitrary base problem. All-one controls edit every cross edge.

Charge binary AND gates with arbitrary affine maps free, unlimited depth, fanout, storage, cancellation, recomputation and independent redesign per size. Let $S,A$ be the minimum costs on the base problem for, respectively, returning any exact $q$-clique mask on YES with unrestricted NO outputs, and total decision. Write $W,D$ for the corresponding edited minima. There is **no** sum output, count trace, product array, address output, or decision bit in $W$. The mask has exactly the same $3\ell$ bits in both problems.

**U3872.** The mask increment is determined within one gate.

$$
 \boxed{ S+m-1\ \le W\le S+m. }
$$

**U3873.** Decision obeys $D=A+m$. This equality holds even with all controls tied to one bit. With just that bit the mask cost is at least $S+\ell^2$. If edits are confined instead to one rectangle with $s$ edges, the single bit gives mask cost between $S+s-1$ and $S+s$ and decision cost $A+s$. One can use a larger single rectangle on any two subsets of the banks with total size at most $\ell+1$, for example $s=\lfloor(\ell+1)^2/4\rfloor$.

Thus a constant number of shared controls suffices for a quadratic increment in the number of vertices, at fixed answer length. Unlike [U3868](routed_clique.md), the proof does not charge extra output coordinates. Unlike U3871, it does not require independent second factors. It still spends one fresh first factor per edited edge. Fixing the controls alone is not asserted to realize all deletions by propagation.

### Encoding and completeness

In each paired-vertex/single cell use the two private first factors and set their respective second factors to the indicated controls. Fix the third product to zero. Assigning several load pins to the same bit is affine. The literal frame of U3811 uses a unary site count, five bits and thirteen bounded addresses per site, equal registers and overlapping four-bit windows. A 00010 site with selector zero loads a raw bit through its repeated 0/1 address. The 01111 gadget gives the sum of two products by its two selector cases. For a selected edited edge with base $h$ the three obstructions are $(1+h)(1+x),(1+h)(1+y),hxy$. They all vanish exactly for $h+xy=1$. Free sites and the counting tree enforce the size of the clique. The remaining sum and trace values extend a legal mask. Thus the decision agrees, and every full answer exposes the required mask. Use the canonical emitter and check equal copies and format by re-emission. The bounds on raw functions transfer as lower bounds by wiring. Upper counts concern raw pins or their recoverable legal image, not arbitrary layout validation. In particular the upper bound for the mask does not compute the full frame.

As in [U3828](masked_verifier.md) and U3871, take a verifier description, data and unary bounds on time and witness length, rejecting malformed strings. Unroll the bounded verifier, impose Boolean gate constraints and acceptance in 3-CNF, and take the consistency graph of literal occurrences in different clauses. A clique of size the clause count selects a consistent literal in each clause, and conversely. To reach half-clique from $n$ vertices and threshold $t$, add $n-2t$ universal vertices if nonnegative, otherwise $2t-n$ isolates. Handle trivial thresholds separately. Add universal/isolate pairs as needed, with one more required vertex per pair, to get a half-size divisible by four. With $2\ell$ vertices and threshold $\ell$, add $\ell$ universal vertices and use zero controls. Existence and polynomial witness recovery hold in both directions. The edited decision problem is NP-complete. The same holds for the one-control restrictions. The ordinary prefix-extension language for a polynomially balanced verifier is in NP, so a universal polynomial decider also gives a clocked witness algorithm.

## Proof of U3872

Use the symbolic pivot of [U3859](deep_leaf.md), retaining $H,y$ and eliminating only $x$. At the earliest AND with an operand containing a free coordinate solve that operand to a chosen bit for one such coordinate. Replace the AND by zero or its other operand. Previous labels do not use any free coordinate, so substitutions are acyclic. Stop when no AND sees a free coordinate. Keep choices syntactic, without evaluating retained pins. On every path of $d$ steps, for each retained setting, the inputs and outputs take the form

$$
 x=o(H,y)+Tv,\qquad \text{answer}=a(H,y)+Rv,\qquad v\in\mathbb F_2^{m-d}.
$$

The matrices are fixed on that path and $T$ has full column rank. Indeed each pivot has constant coefficients on the surviving coordinates and an origin involving only retained data. At termination all surviving products depend only on retained data. The path represents a nonempty affine fiber at every retained setting. Its relative size is $2^{-d}$.

Set controls to zero and take a base graph consisting of a $q$-clique and isolated vertices. The unique mask forces $R=0$. This holds on every path and therefore at all retained settings on that path.

If two independent rows of $T$ remain, denote their edges by $e,f$. Turn on just their rectangles, using one if equal. The touched vertices lie in at most two row groups and two column groups, hence number at most $\ell$. Choose $q-3$ common vertices and two distinct private vertices outside the touched set. In the base graph:

1. The common vertices form a clique joined to every other vertex.
2. The two private vertices are nonadjacent. Each is joined, beyond the common vertices, only to the two endpoints of its own edge.
3. All other edges are absent before editing.

After editing, outside the common vertices and the two private vertices the graph is bipartite, so at most two of those vertices can be used. A $q$-clique therefore needs all common vertices, a private vertex and both of its designated endpoints. There are exactly two potential masks and each works precisely when its designated edge is present. This covers shared endpoints, different rectangles and arbitrary unwanted edits in the active rectangles. The independent rows realize patterns 10 and 01 on the same fiber regardless of its origin. They force different unique masks, contradicting $R=0$.

Hence every path removes at least $m-1$ ANDs. Fix zero controls and any leftover free coordinate to recover a circuit for every base YES input. Computing the edits first gives the upper bound. The same argument with a single small rectangle uses $q-1$ outside vertices. The proof also works for threshold masks with size at least $q$ if both minima use that convention.

**Constructivity.** Follow just the zero replies. A nonzero slope gives two different outputs on the unique recovery graph. If two independent rows survive, solve two binary linear systems and test the incompatible pair. Evaluating the original on the resulting inputs exhibits a YES error in either obstruction. Otherwise the transformation removes the claimed gates. Re-evaluating the saved substitutions lifts any supplied child YES error. This takes polynomial time in the explicit circuit and layout sizes and does not certify a candidate with no known error.

## Proof of U3873

For total decision the output slope vanishes at zero controls. A single free row suffices for contradiction on a small rectangle. Take $q-2$ outside common vertices forming a clique joined only to the two designated endpoints beyond their clique. The remaining graph is bipartite. Decision now equals that edge. This also works by enabling one rectangle in the 32-control layout.

For **one bit enabling the entire bank**, use the slope observation and the parity argument of [U3795](rank_cuts.md) and [U3870](routed_clique.md). Set the bit to one. Make $P$ complete between its $\ell$ pairs and empty within each pair. Make $B$ complete. Set cross base edges to zero. Every solution uses all singles and one vertex per pair. For each pair at least one of two independent length-$\ell$ rows must be all ones. The number of accepting assignments is

$$
 (2^{\ell+1}-1)^\ell,
$$

which is odd. The symbolic paths partition the cube. On a decision leaf the answer is constant, so some accepting leaf is a singleton. Recover at zero control on that path to remove $m$ gates. The direct upper bound matches.

For search the unique recovery graph again forces zero slope. A leaf with any YES point has a fixed transversal. Within the leaf YES is exactly the condition that its $\ell^2$ specified edge bits are one, by correctness and sufficiency of that transversal. Odd weight forces a nonempty singleton YES intersection on some leaf, so its dimension is at most $\ell^2$. Thus at least $\ell^2$ gates can be deleted. These parity arguments prove existence. Finding the deep path efficiently is not assumed.

## U3874. Randomized extraction without a conditioning sampler

Return to the 32-control layout. Use any distribution of static circuits costing at most $C$ with per-input error at most $\epsilon$ on YES for search or on all inputs for decision. For $2\le r\le m$ put $\rho=\binom r2/\binom m2$ for search. For decision use $1\le r\le m$ and $\rho=r/m$. There is a base distribution costing at most $C-(m-r+1)$ with error at most

$$
 \boxed{\epsilon(3+2/\rho)}
$$

whenever this error bound is below one. This is a high-success transfer. It does not give the same error at no cost.

Sample the circuit and independent fair pivot replies as in [U3853](scalar_query.md). Each path has the same weight as for uniform $x$ at any fixed retained setting. On the unique recovery test, a nonzero slope is correct on at most half that fiber, so its total probability is at most $2\epsilon$.

For search choose a uniform pair of distinct edges and the corresponding private-vertex test. Draw $x$ uniformly conditioned on their pattern being 10 or 01. This event has probability one half before conditioning. On a zero-slope leaf of dimension at least $r$, at least $\binom r2$ pairs have independent rows, by choosing a row basis. For each such pair the conditioning preserves the leaf mass and the two masks are equally likely there. Hence the average error is at least $\rho/2$ times the probability of these large zero-slope leaves. The test input distribution is independent of the sampled circuit. For decision use a uniform edge with the one-edge test and uniform $x$. At least $r$ rows are nonzero, and on those tests the answer is balanced within the leaf. Thus in either case the large zero-slope mass is at most $2\epsilon/\rho$.

If fewer than $m-r+1$ gates were removed, return a constant circuit. Otherwise set controls to zero and sample the residual $v$ uniformly. Before discarding short paths this reproduces the original success on uniform $x$ at each fixed recovery graph, costing at most $\epsilon$ error. A union bound gives the displayed result. Sampling and transformation are polynomial in the supplied description when the original sampler is efficient. The sampled circuit is charged here, not a single static circuit multiplexing its descriptions. If the cost budget is below the deletion threshold every path is short, forcing $\epsilon\ge 1/(2+2/\rho)$ by the two tests alone.

## U3875. Tight mask-only acquisition on one YES input

Pair each vertex in row group $i$ with its counterpart in group $i+4$ for $0\le i<4$. Set every private bit and control to one. Choose $H$ so the edited graph is complete except for the $\ell$ absent pair edges. On this one input, the minimum distinct literal raw pins inspected by an always correct deterministic YES mask solver is

$$
 \boxed{2\ell^2+\binom{\ell}{2}+16+\ell.}
$$

Indeed every mask selects one per pair and every single. It must read both pins $H_e,x_e$ for each selected cross edge and the base edge joining each pair of selected row vertices. Flipping any such pin invalidates the answer and a twin replacement preserves YES. At least four row groups are represented, meeting at least 16 rectangles. Each of those controls must be read, since a flip spoils the answer and all affected selected vertices can be replaced by twins outside that group.

Finally it must read either every absent pair edge or every edge between singles. Otherwise add an unread pair edge and delete an unread edge between singles. The answer fails, yet taking both members of the newly joined pair and omitting one affected single gives a solution. The extra cost is at least $\min(\ell,\binom{\ell}{2})=\ell$.

For equality propose the first four groups and all singles. Verify the selected cross edges, selected row edges and absent pair edges. On YES these nonedges force all singles to be present in any solution, so no single-to-single edge needs checking. On test failure fall back to complete search. This is a tight acquisition result for promised YES correctness, including preprocessing and aliases. It is not a time upper bound on arbitrary inputs. Compare [U3814](odd_trace.md) for a different output convention.

### Joint accounting and failed amplification

On the same input a correct all-input mask circuit has capacity at least $S+m-1$ and its literal implementation must pay the stated acquisitions. This is a conjunction. An AND upper bound on one circuit does not imply a bound on the number of executed instructions of an adaptive implementation, and the capacities cannot be multiplied.

Apply [U3817](access_phases.md) to a fixed clocked solver with total time $T\ge N$ including a fixed polynomial-overhead kernel on a local machine. A length-uniform generator writes $O(T^2)$ local records with logarithmic addresses, and a streaming evaluator needs two rows of $O(T)$ words and $O(T^2)$ word traffic including initialization and reset. Account separately for description storage if materialized. Give the same input and tape to reproduce the same output. Charge generation and evaluation once each, without adding the simulated run again. Polynomial-time uniform polynomial-size circuits also admit polynomial-time evaluation. Independent nonuniform minima give no builder.

The paired test itself reduces to choosing between rows of bits. Even with unrestricted base graphs the direct editor adds only $m$ ANDs. Repeating with fresh layers pays at most their total edge count above one base solver. Reusing identical edits twice cancels them. The remaining challenge is to force a repeated charge after the data have been retained, without spending a new input bank. No separation or escape from relativization or algebrization follows.

Related work. [Golovnev et al.](https://eccc.weizmann.ac.il/report/2016/119/) study limits of gate elimination. [Braulov et al.](https://arxiv.org/abs/2612.22834) study directional affine dispersers for scalar Boolean functions. Here two incompatible search answers are forced by a retained setting chosen after the symbolic path. [Partition Rank and Algebraic Circuit Lower Bounds](https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/html/LIPIcs.ESA.2026.63/LIPIcs.ESA.2026.63.html) concerns algebraic circuits. Its polynomial rank bounds do not automatically apply to Boolean clique existence.
