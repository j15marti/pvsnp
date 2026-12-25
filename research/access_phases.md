# Memory across access phases in the coupled frame

25 December 2026. [Finite checks](check_access_phases.js). Unconditional bounds in explicit models. No class separation or literature priority claim.

## U3815. Exact full-family depths at powers of four

Use the [U3770 frame](coupled_hidden.md), the [U3811 encoding audit](robust_trace.md), and exactly the output and parity-query conventions of [U3813 and U3814](odd_trace.md). There are $3l$ active vertices, target $2l$, $B=\binom{3l}{2}$ edges and $g=l^2$ cells. At every $l=4^j$, $j\ge1$, the **full** family has minimum worst YES depths $B+2g$ for decision and $B+3g$ for decision plus a witness, with constant flag per leaf. Subtract one in each case with a free affine flag. The free-affine binary AND floors are respectively $B+2g-1$ and $B+3g-1$, without claiming circuit attainment.

Indeed the [earlier full-graph parity proof](half_clique_parity.md) gives odd weight at these sizes. For completeness let $l=2^e$. Use independent complete binary tree automorphisms on the blocks of $2l$ and $l$ vertices. Nonfixed orbits are even. Each invariant block has one bit per tree level, choosing disjoint union or complete join of identical halves. Its clique number is two raised to the number of join levels. The cross bit joins or separates the blocks. When the larger block is complete both cross choices accept and cancel. Otherwise acceptance requires the cross join and both clique numbers equal to $l$. There are $e+1$ such choices. The parity is odd when $e$ is even. This argument is on edited graphs, before counting preimages.

Fix any base pattern on the $2g$ edited edges. A prescribed edited graph has one or three choices for the two input bits of each required product. For decision, fix the third product's factors per cell. For witnesses prescribe the second sum $b_i+c_i$ per cell instead, leaving the third pair free. In both cases every edited graph has odd preimage count. By U3813 the accepting fiber of odd size forces full affine rank after adjoining zero or $g$ output equations, respectively, on cubes of dimension $B+2g$ and $B+4g$. The U3814 upper procedures attain the resulting bounds. The lower proof gives distinct hard inputs for every pair of edited base pattern and second-sum target, at least $2^{3g}$ inputs for each fixed correct decision-with-witness implementation. The odd-weight proof fails for odd $e$ and implies no depth drop there.

The sizes still encode arbitrary CLIQUE. For target $t$ on $n$ vertices choose the next power of four $l\ge n$ and join $2l-t$ universal clique vertices to the original graph, padding to $3l$ with isolated vertices. Use zero products and handle trivial cases separately. The clique test and frame verification are polynomial. This closes the additive gap on a subsequence only. The query upper bound allows unbounded computation at the leaf.

## U3816. A memory and access tradeoff on the four-option family

We now allow unlimited local computation while charging information that must survive between phases. The argument uses the communication method of [Alon and Maass](https://web.math.princeton.edu/~nalon/PDFS/Publications/Meanders%2C%20Ramsey%20Theory%20and%20lower%20bounds%20for%20branching%20programs.pdf) and [Beame and collaborators](https://homes.cs.washington.edu/~beame/papers/branch.pdf), with a placement of two tables inside the same graph. Compare [U3740](memory_continuations.md), [the clique memory cut](clique_memory_cut.md) and [U3798](choice_walk.md). Unlike a cut with free access to all original bits, here each phase has a specified set of freely accessible input coordinates. Unscheduled reads have a separate charge.

### Input and statement

Use $l$ divisible by 12. The $2l$ paired-bank vertices are partitioned into $n=l/3$ quartets and $2l/3$ singleton parts. The remaining $l$ vertices are also singleton parts. No internal part edges are present. There are $2l$ parts, so a clique takes one per part. This is the NP-complete four-option family of U3813. Four choices per clause suffice by duplicating a literal, with contradictory choices forbidden across clauses and singleton edges present. Conversely a clique selects consistent literals. The restriction $4\mid n$ is obtained by padding clauses. Set product factors to zero in this reduction. For the lower bound below they can be any fixed known constants, compensating the edited base bits to set the desired singleton edges. A change of paired-bank adjacency is a change to the corresponding raw base pin alone.

Designate one vertex of each quartet as its chosen option. Call the $H=\binom n2$ base pins connecting two chosen options the table pins. This designation is fixed before considering an implementation. Each physical occurrence of a raw bit in the serialized frame is assigned to that bit. Other input pins may be reread for free in this proof. They will all be public constants on the selected restriction.

There are $r$ phases with public sets $P_1,\ldots,P_r$ of table pins fixed by length and implementation, independent of the data. For integers $1\le p\le H/32$ assume

$$\sum_i |P_i|\le pH,\qquad \max_i|P_i|\le H/(16p),\qquad n\ge16.$$

Inside each phase allow arbitrary adaptive reads and rereads in its set, unlimited local storage and computation, and arbitrary probes of table pins outside the set. Count the latter as exceptions $q(x)$. A retained cached copy can be used freely inside a phase, but if it crosses a boundary it is part of the transmitted state. Include all application and kernel state, persistent storage, addresses, caches, output available for future reads, initialization, and instance-dependent program choices. Length-only constants are free. Let $s_i(x)$ be the length of a self-delimiting encoding of the state needed to resume at the next phase. Fixed-size states may instead use their known lengths. Pad early halts, accounting for halt status and any decision bit. For witness output allow a write-only stream with each position emitted once and identified, including a fixed-order stream with its cursor in the state. An output buffer with overwrites is ordinary memory until final emission.

For every deterministic solver correct on the family, **some single YES input** satisfies

$$
r+\sum_{i<r}s_i(x)+q(x)\log_2 H+\log_2 H
  =\Omega\!\left(H\,2^{-3p}\right).
$$

This covers decision and also **search with completely arbitrary NO answers**, requiring just the clique mask on success. No parity, gate polarity or affine-leaf restriction is used. Constant factors are absolute. The left side is a communication upper bound in bit units, not an assertion that retained memory was physically copied at every boundary.

### Two tables inside one frame

Write $m=n/4$. Arrange the quartets as four ordered lists $A_i,B_j,C_i,D_j$ of length $m$. Each quartet has states before, chosen, after and disabled. Forbid disabled by a nonedge to a mandatory singleton. Within each list use the U3798 adjacent allowed pairs before-before, before-chosen, chosen-after and after-after. Exclude after at the first and before at the last using singleton edges. Each list selects exactly one position. Require chosen status to agree at corresponding positions of $A,C$ and $B,D$ by pairwise incompatibilities. The chosen-chosen edges of $A_i,B_j$ and $C_i,D_j$ hold $X_{ij}$ and $Y_{ij}$ respectively. All other unmentioned cross edges are present. The list, agreement and data constraints use disjoint classes of quartet pairs. Singleton restrictions combine by intersecting allowed options.

Thus a solution exists precisely when some coordinate has $X_{ij}=Y_{ij}=1$. Every successful mask reveals such a coordinate by the chosen positions in $A,B$. Conversely any common one gives a clique and extends to the certified OTR frame by U3770. We choose the ordering below. It is public once chosen and the algorithm receives just the ordinary frame. Data can be fixed to zero in both tables outside any selected subset of coordinates.

### Placing many separated coordinates

Choose a uniformly random permutation of the $n$ quartets into the four lists and independently color each phase red or blue with equal probability. A table coordinate is good when every phase containing its first pin is red and every phase containing its second pin is blue. An unscheduled pin imposes no condition.

For each coordinate the two pins form a uniformly random ordered pair of vertex-disjoint edges of the complete graph on the quartets. There are $H\binom{n-2}{2}\ge H^2/2$ such ordered pairs. At most $\sum_i |P_i|^2\le H^2/16$ ordered pairs share any phase. With probability at least $7/8$ there is no conflict. The expected total phase membership of the pair is at most $2p$, so conditional on no conflict it is at most $16p/7$. With $d$ such memberships and no conflict the coloring succeeds with probability $2^{-d}$. By convexity the good probability is at least $(7/8)2^{-16p/7}\ge 2^{-3p}/2$. Fix lists and colors giving at least $m^2 2^{-3p}/2$ good coordinates. No constructive sampler is needed.

### Why one YES execution pays

Let Alice hold the first bits and Bob the second bits at those $k$ good coordinates. Fix all other table entries in the two arrays to zero. The remaining graph wiring is public. Alice simulates red phases and Bob blue ones. Each scheduled varying pin is local to its simulator. A remote exception costs an index and a reply, with control tags to delimit requests. Transfer the resumable state at each color change. Local exceptions need no communication. This costs at most a constant times the displayed left side, including a final answer.

For search, each simulator keeps a private record of the chosen positions written in $A,B$, or marks malformed output. They can combine these records with $O(\log H)$ final bits, propose one position, and test its two bits. The private records need not be exchanged at phase changes because the simulated program cannot read write-only output. A YES answer supplies a valid coordinate, and no NO output can pass the two-bit check. Premature abort rejects.

If that total bound were small on every YES, truncate the communication protocol at the corresponding public maximum, rejecting on overflow. It is still correct on NO by rejection or by correct completion. This step uses a clocked, terminating implementation. A deterministic protocol for disjointness on $k$ bits needs at least $k$ communicated bits. The $2^k$ disjoint pairs $(Z,\overline Z)$ cannot share a rejecting transcript for intersection, since swapping the second inputs of two distinct pairs makes at least one cross pair intersect. This proves the claim on a YES input, without adding separate worst cases.

With a common fixed phase cover and uniform worst-case resource caps, public randomness and bounded error also give the tradeoff by [Razborov's disjointness lower bound](https://people.cs.uchicago.edu/~razborov/files/dis.pdf). The same restriction works across tapes because it depends only on the cover. For a randomized searcher with success at least half, the final intersection test has no false positives, and a constant number of independent runs gives bounded error. We do not infer the deterministic single-execution conclusion for a cover chosen separately on each random tape.


## U3817. Scheduled probes with deviations

Suppose the implementation has a length-dependent list of $L$ table-bit access slots. It may skip any of them and make $q(x)$ additional, arbitrarily addressed table probes, counting all initialization that depends on those bits. Charge physical copies as accesses to the underlying pin. Suppose $S(x)$ bounds the number of bits needed to resume at any cut, including control and all persistent information. A variable length up to $S(x)$ can be delimited in $O(S(x)+1)$ bits.

Put $p=\max(1,\lceil L/H\rceil)$. When $p\le H/32$, cut the list into chunks of $\lfloor H/(16p)\rfloor\ge H/(32p)$ slots, allowing a short last chunk, and use at least one phase even for an empty list. Attach intervening work to a neighboring phase. The sets of distinct pins in the chunks satisfy U3816 with $r\le 32p^2+1$. Thus one YES run satisfies

$$
(p^2+1)(S(x)+1)+(q(x)+1)\log_2 H
   =\Omega\!\left(H\,2^{-3p}\right).
$$

In particular for bounded $p$ either $S(x)=\Omega(H)$ or $q(x)=\Omega(H/\log H)$ in the sense that at least one threshold holds on the selected run, with constants depending on the bound on $p$. For zero deviations and a worst YES space cap $H^{1-\delta}$ with fixed $0<\delta<1$, the list must have $\Omega_\delta(H\log H)$ slots. Indeed $p\le(\delta/6)\log_2 H$ would give a right side of order at least $H^{1-\delta/2}$ against $O(H^{1-\delta}\log^2 H)$ on the left. Larger $p$, including $p>H/32$, already suffice. Only a schedule executed without skips converts the slot conclusion directly to a probe lower bound. Here the **serialized** length is $N=\Theta(H\log H)$ by U3811. Even this longer list bound is only linear in $N$.

The proof applies to a nonuniform circuit evaluated in any fixed topological order by counting accesses from the raw pins and all live values at cuts. Copies retained across cuts count toward space, including values on wires used again. If every gate has bounded fan-in and the evaluator takes its inputs directly from wires or the input store, the slot count is bounded by a constant times the gate and output count. Free unbounded affine wiring requires charging its raw input accesses separately. The result allows arbitrary DAG sharing, cancellation, recomputation and redesign. It concerns evaluation under this access model. It does not imply a bound on the peak storage of every possible parallel device from a single chosen evaluation order.

### Testing the limits

* **A changing schedule.** On the two-table promise, encode the quartet permutation in $n\lceil\log_2 n\rceil$ ordinary disabled-to-disabled edge bits, available for large $n$ since $H$ such edges are unused. Leave each disabled vertex forbidden by a singleton. These extra settings cannot affect feasibility. In U3816 the permutation is fixed on the selected subfamily, so the settings can be public there. With unrestricted addressing, read and retain the permutation, then scan corresponding pairs of entries side by side. This takes $O(H)$ table probes and $O(n\log n)$ work bits to decide or select a mask, counting addresses. This is a promise algorithm, with no claim on other graphs. It shows why one cannot simply reorder probes in the proof after seeing the data.
* **Retention.** A solver can retain every raw pin, using $O(H)$ bits here, and then solve by enumeration. This respects the access bound while taking potentially exponential time. A final cut after graph reads could also come after the answer has already been computed. U3816 forces a tradeoff across a collection of cuts, without locating one particular cut.
* **Simultaneous accounting.** For decision plus the literal witness, correctness on the full U3770 family forces at least $B+6g$ raw bits delivered even on the YES input of U3817, by [U3814](odd_trace.md). This counts direct forwarding too. It is a simultaneous inequality, not an extra charge for the same read. U3815 uses different sizes and supplies no additional same-input claim here. The search-only version of U3817 needs no full-output traffic claim.

### Four-track audit

Use the [U3809](repeated_matching.md) universal verifier input consisting of a Boolean circuit, data and unary witness length. Every fixed NP verifier has a polynomial-time circuit construction with the witness as free inputs, padding and checking length as needed. Fixing a verifier for the frame transfers these tests when the raw-pin interface is preserved. Polynomial reductions need not preserve probe layout. A decider supplies search by fixing a prefix and asking extension questions, charging the resulting polynomial work. A total clocked searcher supplies decision by verification. A deterministic failure for every polynomial clock on some satisfiable input would suffice. A finite set of failures per fixed clocked program could be repaired by a finite table.

For one deterministic program use a fixed kernel with padded single-tape time $T\ge N$ including overhead. The length-only builder unrolls local configuration updates in $O(T^2)$ gates. A polynomial-time uniform builder can generate and consume these in order, writing $O(T^2)$ records of $O(\log T)$ bits. Evaluation by the kernel takes $O(T^2)$ word operations and traffic, using two rows of $O(T)$ words, including initialization and indexing. Bit costs for these sequential records and counters incur at most polylogarithmic overhead. Construction and execution are separate, the same action is paid once, and the simulated program is not a second physical evaluation. This reproduces the same outputs on every input, with any bounded random tape supplied identically as extra input. Conversely a polynomial-time uniform polynomial-size circuit family can be built and evaluated in polynomial time. Independent nonuniform redesign has no such construction guarantee.

Thus an all-input polynomial solver would have a simultaneous polynomial implementation. Neither U3816 nor U3817 excludes polynomial retention and unrestricted addressing. U3770 already permits keeping or hiding the extra product dimensions with polynomial overhead above a core solver. No superpolynomial bound, nonrelativizing step or nonalgebrizing step follows here.
