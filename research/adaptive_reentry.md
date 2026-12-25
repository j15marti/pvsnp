# Adaptive input order in one coupled frame

25 December 2026. [Finite checks](check_adaptive_reentry.js). These are unconditional results for a specified access interface. No separation or priority claim.

## U3818. From paired tables to a graph of possible matches

Use [U3770](coupled_hidden.md), the literal [U3811 audit](robust_trace.md), [U3813](odd_trace.md) and the four chains of [U3816](access_phases.md) built using [U3798](choice_walk.md). We replace pointwise agreement by two bounded-degree relations. The graph can be public before the solver is designed. The construction does not need to hide a permutation.

Write $m$ for a positive multiple of 32, $l=12m$, $g=l^2$, $M=2m^2$. There are $4m$ quartets among the paired-bank vertices, $2l/3$ singleton parts there and $l$ more singleton parts. These $2l$ parts have no internal edges. Require a clique of weight $2l$. Fix product factors to zero so the raw base edges equal edited edges. More generally one may compensate for fixed products at the edited base positions. The full four-option family on these sizes remains NP-complete by U3813, padding 3-CNF to a multiple of 128 clauses by repeating clauses, handling trivial cases separately. One quartet per clause chooses a literal with one repeated option, and edges enforce pairwise consistency. The specialized graphs below alone are easy.

Label the four lists of quartets $A_i,B_j,C_k,D_h$ for indices in $[m]$. Each chain forces exactly one chosen position by allowing adjacent statuses before-before, before-chosen, chosen-after and after-after, forbidding after at the start and before at the end and disabling the fourth option via a mandatory singleton. For two bipartite relations $E,F$ on $[m]\times[m]$ place the following edges between chosen options:

* $A_i B_j$ and $C_k D_h$ carry distinct raw pins $X_{ij},Y_{kh}$.
* $A_i C_k$ and $B_j D_h$ carry the fixed bits $E_{ik},F_{jh}$.

Allow other unspecified cross edges. Thus a mask exists precisely when the set of one bits among the $M$ pins contains both endpoints of an edge of the bipartite graph $G$ with adjacency $E\otimes F$. Every valid mask identifies such an edge. Every such edge gives a mask and hence a full witness by U3770. The two variable tables use unedited edges. The serialized size $N=\Theta(M\log M)$ includes copies of addresses, not additional independent variables.

### Choosing the public relations

There are constant-degree choices giving a perfect matching and a matching of size at least $m^2/1024$ across **every** partition with both sides of size at least $M/8$.

Indeed take for each relation the union of $d=2048$ independent uniform permutations, dropping duplicates. The chance a specified pair of subsets of size $m/32$ has no connecting edge is at most $\exp(-dm/1024)$ by sampling without replacement. Even after multiplying by $4^m$ this is less than one. Fix one successful relation and use it for both factors. It contains a permutation. Any two index sets of size at least $m/16$ have a matching of size at least $m/32$ by greedily deleting endpoints. The maximum degree of $G$ is at most $D=d^2$ and the product of the permutations is a perfect matching. This is existence of public wiring, with no efficiency assumption on finding it. The main lower bound permits arbitrary nonuniform preprocessing of that wiring.

For a cut let $a,b$ be the fractions of the two tables on the first side. Then $1/4\le a+b\le7/4$. Either $a,1-b$ are both at least $1/8$ or $1-a,b$ are. Use the resulting two opposite portions, each of size at least $m^2/8$. Each contains at least $m/16$ rows with at least $m/16$ entries each, by counting entries. Match at least $m/32$ such rows via $E$. For each matched row pair match at least $m/32$ available columns via $F$. This proves the assertion.

## U3819. A memory bound with fully adaptive order

Take a deterministic terminating decision solver correct on all instances or a clocked mask searcher correct on every YES, allowing arbitrary NO output for search. Each input probe to a physical occurrence reveals one table bit. All aliases of that bit refer to the same pin. Reading two copies counts as two probes. Other input data are fixed and freely available. Preprocessing that reads table data is part of the computation. Allow arbitrary computation, shared storage, caching, cancellation, recomputation and input-dependent addressing. A probe to a retained value is internal, with the retained information charged in the state. No free computed input summaries are supplied.

Cut immediately after $k=M/4$ distinct table pins have been read. Include the application, kernel, mutable code, addresses, head positions, caches, clocks if used, and every readable output in the resumable state. Length-only constants are free. Allow a separate write-only mask stream with identified positions emitted once, as in U3816. A proof-side observer can track with $O(\log M)$ bits whether each list has exactly one chosen bit set and where, with a count saturated at two. The search output consists of fixed mask positions, with absent bits treated as zero. Extra output can be ignored. The observer supplies no feedback.

For a particular prefix $\pi$, let $P_\pi$ be its set of probed pins and $R_\pi\subseteq P_\pi$ those probed again on **at least one valid completion of that very prefix**. Completions keep the values on $P_\pi$ fixed and can be YES or NO. Different pins may use different completions. This definition uses no syntactically inconsistent path. Denote by $s_\pi$ the bit length of a complete state code. Then on some single YES execution reaching the cut,

$$
s_\pi+|R_\pi|=\Omega(M).
$$

In particular if table bits are read at most once, peak state on a YES input is $\Omega(M)=\Omega(N/\log N)$ bits. The order can be chosen online using all observed values. The same holds if the set of old pins available for future probes is sublinear for each prefix. The latter set can vary with the prefix. No phase sets, fixed access order or uniformity of the solver are required.

### Proof

This uses the matching and counting method for [expander CNFs](https://arxiv.org/abs/1411.1995) and the [read-once branching program setting](https://doi.org/10.1016/0022-0000(87)90010-9). The details below handle adaptive prefixes, actual compatible completions and arbitrary search outputs on NO.

1. **NO prefixes extend to YES.** A NO input is an independent set of $G$. On each NO computation at least $M/2-1$ distinct pins must be probed. Otherwise two perfect-matching edges remain untouched. For decision, setting one such pair to one gives a YES with the same transcript. For search, the emitted mask proposes at most one candidate edge and it fails on this NO. Preserve a missing endpoint of that candidate by using an untouched matching edge avoiding it. A malformed proposal already fails. The new YES still receives the wrong answer. This also proves every NO path reaches our cut. At the cut an untouched matching edge can always be set to one, so each prefix counted below occurs on a YES input with exactly the same state and possible reread set.

2. **Group the independent sets.** Group by state, observer state, $R_\pi$ and the values on this set. In the search case further group by the final observer result and the two input values of its proposed edge, using a special label for a malformed or nonedge proposal. These last labels cost $O(\log M)$ bits. In one group call the common set $R$ and let $U$ be the union of the prefix sets $P_\pi$ of its members.

3. **The first return argument.** No suffix in this group probes any pin in $U\setminus R$. Otherwise consider the first such probe in one suffix and choose another prefix in the group that read that pin. Start from the latter prefix and supply the former suffix's input values off the latter prefix set. Before the specified probe, the only previously read pins of that prefix probed by the suffix belong to $R$, where values agree. Determinism and equal resumable state therefore reach the specified probe on a genuine completion. This contradicts its absence from the common $R$. The argument also works when the two prefixes coincide. Consequently $|U|\ge k$ and $|U^c|\ge M/2-1-k\ge M/8$, since each NO run needs that many distinct new pins after its cut.

4. **Splicing.** For any group members $x,y$, take $x$ on $U$ and $y$ elsewhere. It follows the prefix of $x$ and suffix of $y$ because the suffix can touch $U$ only in $R$. It must still be NO. For decision this follows from the returned flag. For search the observer at the cut agrees and its final proposal is still invalid, since the group fixed the values at both proposed endpoints or the proposal was malformed. A YES splice would contradict search correctness.

5. **Counting.** By U3818 there is a matching of at least $M/2048$ crossing edges. Each of those edges has an endpoint constantly zero throughout the group, as the splice of two members witnessing opposite ones would otherwise be YES. These endpoints are distinct. Under the uniform law on independent sets, after conditioning any earlier such vertices to zero, the chance the next one is present is at least $1/(1+2^D)$. In the remaining induced graph, map each independent set omitting that vertex to one containing it by deleting its neighbors and adding it. At most $2^D$ choices map to each image. Hence each group has mass at most $2^{-cM}$ for an absolute $c>0$. The constant is small and the bound is asymptotic.

If $s_\pi+|R_\pi|\le\epsilon M$ on all YES runs at the cut, the number of groups is at most

$$
2^{\epsilon M+O(\log M)}
\sum_{i\le\epsilon M}\binom Mi2^i
\le 2^{(2\epsilon+h_2(\epsilon))M+O(\log M)},
$$

where $h_2$ is binary entropy and $0<\epsilon<1/2$. For sufficiently small fixed $\epsilon$ this cannot cover all independent sets. Step 1 transfers the resulting large prefix to a YES execution. This proves the claim.

### Resource audit and counterexamples

* **Actual versus possible rereads.** A program can first read a fixed block of $k$ pins, use the next $\lceil\log_2 k\rceil$ fresh bits to select just one old pin, and reread it. At that cut the pool has size $k$ even though that operation costs one probe. This illustrates the metric gap, without claiming an efficient solver. The theorem cannot charge $|R_\pi|$ as executed traffic.
* **Upper controls.** Retain the tables in $M$ bits and scan the public edges internally. Alternatively probe both endpoints of each public edge in sequence and keep a successful edge. This uses $O(DM)$ table probes and $O(\log M)$ work bits with a public indexed edge list for decision or mask search, including the index and output cursor. The latter list can also be generated from public row and column relations by nested loops with polynomial time and logarithmic work space. Both edge scans may reread. Thus the restricted examples admit polynomial solutions. Validating a promise and falling back to enumeration on other graphs also gives a total correct solver with no general polynomial guarantee.
* **Four tracks.** U3819 applies directly to one algorithm and its fixed kernel under the stated interface. For a full-frame decision and witness solver, [U3814](odd_trace.md) additionally forces $B+6g$ raw bits delivered on that same YES, $B=\binom{3l}{2}$. Count input initialization and forwarding once. For a fixed circuit evaluation order with one acquisition per designated pin, all retained wires and control crossing the cut are state. This also covers nonuniform redesign respecting the interface. Reading an input wire again is a new probe unless its value is retained. Unrestricted circuits may fan out freely, so this is no exponential gate bound. [U3815](access_phases.md) uses different sizes. No addition of unrelated worst cases is justified.
* **Uniformity.** For the [U3809](repeated_matching.md) universal verifier, decision and witness search interreduce by prefix extension and verification. These reductions charge polynomial work and need not preserve the access restriction. The U3817 uniform simulation of one fixed program and kernel with padded time $T$ still uses $O(T^2)$ gates, polynomial construction and $O(T^2)$ evaluation word traffic with two $O(T)$ rows. It reproduces identical outputs on identical inputs and tapes. Charge generation, initialization, addressing and execution once, with bit costs for indices. A polynomial-size uniform implementation can retain the input. The proof gives neither a randomized lower bound nor a nonrelativizing or nonalgebrizing separation.
