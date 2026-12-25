# From verification to the selector's own marked outputs

25 December 2026. [Finite checks](check_selection_chains.js). Unconditional restricted bounds and one uniform equivalence. No P versus NP separation or priority claim.

## U3801. Negative support without the verifier

Use the graph from [U3798](choice_walk.md) for one $n$ by $n$ bipartite matrix. A half-clique chooses one state per part. The chosen states of the **row** triples alone identify a perfect matching. The decoder reads one marked vertex per row, with no Boolean operation. We inspect just those $n$ one-valued output wires on a successful run. We never inspect the computation of zero outputs, require their duals, or append a verifier. The analysis uses validity as an event.

Use signed binary AND/OR circuits (negations at leaves), constants, arbitrary sharing and no size bound. A joint positive trace starts at those $n$ outputs, retains both children at an AND and one true child at an OR, consistently at shared gates. Its negative support is the set of distinct raw matrix bits appearing negatively in the retained trace, after substituting fixed layout pins. Arbitrary AND/OR/NOT circuits can be put in this form by computing only the needed polarities, at most two per gate. The support claim concerns that representation, not the number of physical NOT gates.

Let $1\le L\le \lfloor n/2\rfloor$ and $B=\binom{n-2L+2}{2}$. For **any** distribution over circuits independent of the input, some fixed satisfiable graph has

$$
\Pr[\text{valid output with some joint positive trace of support at most }t]
\le \frac{2}{(L+1)(1-t/B)^L},\qquad 0\le t<B.
$$

The bound holds on average under the following common distribution as well. An arbitrary fixed list of $J$ randomized solvers has a common graph with the bound multiplied by $J$ for each, by averaging the sum. This trades away the exponential list size of [U3800](choice_walk.md) in exchange for removing the verifier. No correctness hypothesis on other inputs or on individual tapes is needed.

### The increasing chain and its reverse

Start at a uniform permutation matrix $X_0$. At each step choose two distinct as yet unpaired rows uniformly and add the two cross edges between the rows and their matched columns. Mark these rows paired forever. The matrix $X_j$ consists of $j$ complete two-by-two blocks and isolated matched edges. Return a uniform level from 0 through $L$. All levels are YES. The chain is a proof device. The solver receives just one ordinary static graph.

Condition on $X_j$ and the subsequent chain. The original matching orientation in each of the $j$ blocks is still an independent fair bit, and their creation order is uniform. Indeed each choice of these bits and order determines one equally likely prefix. Future steps use only untouched rows visible in $X_j$. For any matching $P$ in $X_j$ specified from that state and the future, the probability it is contained in $X_i$ for $i\le j$ is exactly $2^{-(j-i)}$. This remains true with an independent tape fixed.

### Persistence and the last success

Fix the circuit. At each successful level with a small trace choose one by a fixed rule depending only on that level and the circuit. Call the trace persistent if none of its negative positions is subsequently added through level $L$. Each position can be hit by at most one eligible row pair at a given step. There are at least $B$ pairs. Thus conditional on the current state and past, persistence has probability at least $(1-t/B)^L$, by successive conditioning. No independence between traces is assumed.

When a trace persists, all its selected outputs remain one, by induction on that trace. Any later valid answer must therefore encode the same matching, since a valid mask has precisely one chosen state per row. The solver is free to be wrong between two successes.

Let $j$ be the **last successful** level, ignoring support. Having last success at $j$ is determined by $X_j$ and the future for a fixed circuit. If no success occurs the count is zero. Otherwise let $P$ be its matching. Persistence from $i\le j$ requires $P\subseteq X_i$. Conditional on the last-success state and future, the expected number of persistent small traces (one per eligible level) is at most

$$\sum_{i=0}^j 2^{-(j-i)}<2.$$

Comparing with the persistence lower bound, then averaging over tapes and levels, proves the assertion. The proof does not condition on an earlier success when applying the reverse law.

### Constants, gates and scope

Take $n\ge16$, $L=8$, $t=\lfloor\binom{n-14}{2}/16\rfloor$. The bound is at most $2(16/15)^8/9<3/8$. Thus if success is at least $1/2$ everywhere, some fixed graph has probability at least $1/8$ of a correct answer on which **every** such trace uses more than $t$ negative positions. Any solver with small support guaranteed on success has error greater than $5/8$ somewhere. In particular this is linear support in the $n^2$ free bits. The full adjacency length is of order $n^4$.

For a trace with $a$ distinct binary AND nodes, $o$ retained OR nodes and $b$ leaves, counting retained edges gives $a+o+b-n\le 2a+o$, so $a\ge b-n$. It counts shared gates once. The high-support event forces more than $t-n$ AND nodes in that signed trace, without certifying that a RAM evaluator follows the trace or that the circuit is superlinear. The same probability bound holds for algorithms with individual raw bit probes, replacing support by the number of distinct zero positions probed on a successful run. Fix the tape. If future additions miss these positions, induction on the adaptive queries preserves that entire run. Count all preprocessing probes and give no uncharged input-dependent advice. This statement does not count a word read as one bit query. An identity copy solves the permutation-only promise, but it fails once a pair opens. The mixed levels are essential.

For the signed-trace variant of [U3758](otr4_matrix_prefix.md) use one matrix column, multiplier one, and the above mask verifier as child. All varying physical bits become constants or literals in the raw data. A valid OTR-4-v2 answer projects to the mask. Apply the bound to its chosen row wires after substitution, counting signs on the raw coordinates. The proof works with frame validity defining success. No inversion-count claim on the unprojected signed pin map is implied.

## U3802. Exact NOT count for the matching selector, without a size cap

Here use positive raw inputs, constants, binary AND/OR and **charged unary NOT**, with arbitrary fan-out. The $q$-matrix version of U3798 joins all layouts. A valid mask must solve each block. On NO inputs anything is permitted. Put $D=q(n-1)^2$. The minimum number of NOTs is exactly

$$\left\lceil\log_2(D+1)\right\rceil.$$

The upper bound here allows large monotone circuits. The output consists only of the half-clique mask.

**Transcript.** As in the [rank-sum note](../latex/rank_sum.tex), [NTF-1](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/nonrelativizing/2026-12-06_ATC_M49_NTF_NEGATION_TRACE_FORK.md) and the classical [inversion complexity argument](https://doi.org/10.1137/S0097539794275136), read the inputs to all $r$ NOTs as an integer, most significant first in topological order. This integer cannot fall on an increasing input chain. At a first difference the preceding NOT outputs are constant, so the differing input rises. While the transcript is constant every output is nondecreasing. Two different valid matchings on comparable inputs therefore require a strict transcript increase.

**Faces.** Use the product of $q$ Birkhoff polytopes, one nonnegative matrix per block with all row and column sums one. Its vertices are the permutation tuples. Indeed positive entries support a perfect matching by the row and column sums and Hall's condition. Subtract the smallest weight on that matching times its permutation matrix and renormalize if necessary, eliminating a positive position. Iteration gives the convex decomposition. Permutations are extreme by their supports. Its dimension is $D$ since the upper-left $(n-1)$-square is free locally around the uniform matrix and determines the rest. Compare [Paffenholz](https://arxiv.org/abs/1304.3948).

The feasible polytope of a YES input is the face obtained by fixing absent coordinates to zero. Conversely every nonempty face occurs this way using the union of its vertices' supports. To see this, average its vertices. Any feasible point supported inside that union can be extended through the average by a small positive distance without violating nonnegativity or the sum equations, and hence belongs to the face. In particular faces with nested supports are nested.

Start with the full polytope and at each step give the selector the current face's support. Its answer picks a vertex. In positive dimension some facet omits that vertex. Otherwise all defining facet inequalities in the affine hull would be tight there, and a ray from it through a different point could continue indefinitely in a bounded polytope. Pass to such a facet. This forces $D$ changes on a descending chain of YES inputs, independently of tie breaking. Read the chain in reverse to get $2^r-1\ge D$. This chain may depend on the selector.

**Attainment.** Choose a canonical matching tuple on each nonempty face and output its unique mask. Give a YES input rank equal to its face dimension, and a NO input rank zero and zero output. The rank is monotone. At equal rank comparable YES inputs have the same face. Thus outputs on each rank are monotone on that level, including the NO convention. Every such bit has a monotone extension by upward closure of its one-inputs on the level. Every rank threshold is monotone too. Their truth-table DNFs may be exponential.

For a monotone integer $T$ in $[0,D]$ with unary thresholds available, produce its complemented binary digits from high to low. At bit $j$ negate the test

$$T+\sum_{\ell>j}2^\ell(1-T_\ell)\ \ge\ 2^r-2^j,$$

where $r=\lceil\log_2(D+1)\rceil$. The right side is the sum of weights above $j$ plus $2^j$. The test returns $T_j$ because the higher true and complemented weights sum to a constant. A monotone threshold on repeated unary wires suffices. Use those complementary digits to test $T\le s$ monotonically and intersect with $T\ge s$ to route each level. Rank zero alone needs no NOT. This proves attainment.

## U3803. An ordinary NP-complete family at the exact threshold

Take $R=2^r$ for sufficiently large integers $r$. Use $q=15R/256$ side-four blocks, with $16q=15R/16$ free inputs. Join their layout to $h=\lfloor\sqrt R/16\rfloor$ disjoint triples and $h$ singletons with variable cross edges inside this last component. The latter has at most $\binom{4h}{2}\le R/32$ pins. The join adds every edge between components, with no edges within a part. Every solution is one ordinary half-clique mask. There are at most $R$ free pins in all.

Decision on this fixed-layout family is NP-complete. For a 3-CNF choose the first permitted $r$ with enough triples for all clauses, padding unused triples with unconstrained choices. Join literal choices across clauses unless contradictory and make singleton edges universal. Use full matching matrices. This is polynomial padding and any transversal projects to a consistent selection of literals. Conversely a satisfying assignment supplies one choice per clause.

* **Deterministic lower bound.** Fix the clause component to be complete between parts. U3802 requires $2^{\#\mathrm{NOT}}-1\ge 9q=135R/256>R/2$. Thus $r-1$ NOTs are impossible at any size.
* **Deterministic upper bound.** If the actual pin count is $p\le R$, every YES has weight at least one. Compute the monotone integer $T=\max(0,|x|-1)$ in unary by monotone threshold DP. Use the digit construction above for $T\le R-1$ with $r$ NOTs. On YES inputs $\neg x_i$ is exactly the test $\sum_{j\ne i}x_j\ge T+1$, computed by an OR over threshold pairs $[T\le s]\land[\sum_{j\ne i}x_j\ge s+1]$. With both input polarities, any circuit can be simulated in dual form with polynomial overhead. This gives $r$ NOTs with unrestricted size and a uniform polynomial-overhead conversion for any supplied solver.
* **Uniformity.** Consequently polynomial-time constructible polynomial-size selectors at exactly this minimum NOT count exist iff P=NP. Under equality, search for a mask by deciding prefix extension and unroll the polynomial clock, then apply the conversion. Conversely, construct and run the circuits on the padded graph and verify their answer, including on NO. Nonuniform polynomial size alone yields only the corresponding nonuniform conclusion. This does not establish either side of the equivalence.
* **Random tapes.** In each side-four block start at an independent uniform permutation. In a fixed order open just one uniformly random row pair per block, producing $q+1$ levels with a fixed complete clause component. As in U3801, given the current state and future at level $j$, a matching selected there belongs to level $i\le j$ with probability $2^{-(j-i)}$. Each newly opened block has one independent fair orientation. For a fixed tape and a fixed transcript value, take its last successful occurrence. All earlier successes with that transcript must give the same matching by monotonicity with frozen NOTs. The same reverse sum is less than two. Hence with $b$ NOTs per tape, average success at a uniform level is less than $2^{b+1}/(q+1)$. Worst-case success at least $1/2$ requires $2^b>(q+1)/4$, hence $b\ge r-6$. Arbitrary mixtures of redesigned circuits are allowed.

The last component can be fixed to a known easy YES graph. The resulting polynomial-time matching problem already obeys both lower bounds. This construction compares with the artificial complemented outputs in [the rank-sum note](../latex/rank_sum.tex) and [Kardeş](https://arxiv.org/abs/2612.00464). The threshold here concerns the actual chosen mask. The proof of NP-hardness does not force any extra negations due to solving the clause component. A superpolynomial bound at $r$ NOTs is still missing.

## U3804. Partial matching and a wider range for the verified version

Return to the separate [U3799 and U3800](choice_walk.md) sampler on $q$ matrices of side $n$. For fixed rational $0<\beta<1/2$, $d=\lfloor n^\beta\rfloor$ and $q\le 2^d$, even a signed candidate asked to report only a matching of at least $\lceil n/2\rceil$ edges in each block satisfies the same verified low-support bound. Here the verifier can use both polarities of output bits to check sizes and disjointness, but checks availability only with positive raw inputs. Its support definition includes the dual outputs, unlike U3801.

Indeed, [Rao, Theorem 1, September 3, 2026](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf) gives monotone size $\exp(\Omega(\sqrt n))$ for separating perfect from no matching of size $\lceil n/2\rceil$ on $2n$ vertices. A monotone test sound for these partial matchings, accepting fraction $f>0$ of permutations, can still be ORed over $\lceil(1+\ln(n!))/f\rceil$ column permutations to accept every perfect input and remain sound for the smaller threshold. As in U3799, size $2^{Cd}$ for any fixed $C$ therefore forces $f\le 2^{-4d}$ eventually. Project other blocks to ones and use the identical small-bias walk proof to get joint coverage at most $2^{-qd}$. After the U3800 negative-support substitution, the surviving test is still sound for partial matchings by monotonicity. Thus the joint event of success with a verified trace of support at most $\lfloor qd/(4\log_2(qn^2+1))\rfloor$ has probability at most $2^{-3qd/4}$ over the sampler and tape. Averaging the sum over a fixed list of at most $2^{qd/4}$ polynomial-size candidates of common size cap gives one permutation tuple where each probability is at most $2^{-qd/2}$.

A size-$n/2$ matching is not a full half-clique witness. This extension concerns partial recovery. The earlier $1/3$ range is also supported by [Cavalar et al., Theorem 1](https://arxiv.org/pdf/2507.16105). The finite tests check only small face and chain computations. No argument excludes a polynomial solver with large traces, or handles arbitrary opaque oracle gates and their algebraic extensions.
