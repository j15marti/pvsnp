# A choice threshold for half-clique and correlated tests for signed witness circuits

25 December 2026. [Finite checks](check_choice_walk.js). These are unconditional bounds on specified representations and on the support of actual computations. The hard examples have polynomial-time witness algorithms. No separation or literature priority claim.

## U3798. Two versus three choices under monotone input encoding

A layout has $k$ nonempty independent parts on $2k$ vertices. Every cross edge is a constant or an output of one shared monotone AND/OR DAG on raw Boolean inputs. Literal positive input pins are allowed. Count both the layout and that DAG. A half-clique is exactly a transversal clique. This is the ordinary graph model of [U3795](rank_cuts.md) with an explicit restriction on the map **into** the graph. A solver on the resulting graph may use either sign.

Let $F$ be the AND of perfect matching on $q$ bipartite matrices of side $n$. Write $N=qn^2$ for the raw input length and $L(n)$ for minimum binary monotone circuit size for one matrix. By [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1](https://arxiv.org/abs/2507.16105), $\log_2 L(n)\ge n^{1/3-o(1)}$.

**Construction.** There is a fixed layout computing $F$ with $2N$ triples and $2N$ singletons, exactly one variable graph edge per input bit, all other edges fixed. One can instead use $2N$ parts of size four and $4N$ singletons by forbidding the fourth option using a fixed nonedge to a singleton.

For each matrix cell put down a row triple and a column triple. Along every row of row triples and column of column triples, the states are before, chosen, after. The only permitted consecutive pairs are before-before, before-chosen, chosen-after and after-after. Forbid after at the first site and before at the last by nonedges to a compulsory singleton. This forces exactly one chosen position, also for length one. Between the row and column triples of a cell, require the chosen flags to agree. The chosen-chosen edge is present precisely for input one. All unmentioned cross edges are present. The chosen cells form one perfect matching per block. Conversely the matchings determine all states uniquely. This also yields an ordinary polynomial-time selector by augmenting paths. The full adjacency representation costs quadratic length in $N$.

**Two-choice upper bound.** For parts of size at most two, feasibility is monotone-circuit computable in polynomial size including the shared input DAG. Give each pair a binary choice and regard singletons as constants. Each missing cross edge forbids one joint assignment. This produces a 2-CNF with units or a direct contradiction allowed. A forbidden pair enables the two usual implication arcs. Compute transitive closure by Boolean matrix operations and detect mutual reachability of complementary literals, or a direct contradiction, using AND/OR. This is a monotone circuit for infeasibility in the *absence* bits by the [2-SAT criterion](https://doi.org/10.1016/0020-0190(79)90002-4). Dualize it by exchanging AND/OR and constants to compute feasibility from presence bits. No negation of an input edge remains. Restricting all but one matrix to all ones now proves an exponential-in-a-power-of-$n$ size requirement for two-choice layouts representing $F$. The asymptotic size comparison in the natural single-block length uses $q=1$. For larger $q$ the next result gives a separate lower bound on the amount of branching.

The construction separates **encoding capacities**. In particular the first larger alphabet is already three. Arbitrary 3-choice layouts with singleton padding admit the usual 3-SAT reduction by taking a triple of literal choices per clause and disallowing contradictory pairs. The matching subfamily used here remains in P. Related monotone compilation barriers appear in [Bessiere et al.](https://ijcai.org/proceedings/2009/76) and [NMG-1](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/polycrystal/2026-12-04_1036Z_NUMERICAL_MONOTONE_GAP_MATCHING.md).

## U3799. A product bound with a short random seed

Fix a real constant $C>0$ and rational $0<\beta<1/3$, put $d=\lfloor n^\beta\rfloor$, and take $1\le q\le 2^d$. For all sufficiently large $n$ there is an explicit distribution on $q$ permutation matrices, hence YES inputs, such that **every** monotone circuit $H$ of size at most $2^{Cd}$ satisfying $H\le F$ on the entire Boolean cube has

$$\Pr[H=1]\le 2^{-qd}.$$

The sampler uses $O(n\log n+qd)$ independent fair bits. The bound concerns a **single joint** circuit that can mix blocks and share arbitrary gates. The sampled matrices need not be independent. This uses [U3679, Theorem 3](repair_polarity/README.md) for one-block coverage and the projection idea of [CL61](../latex/CL60_packing/CL60.tex). Here the joint estimate uses spectral mixing in place of fractional packing of independent source coordinates.

### Projection and coverage

For block $i$ set all other matrices to all ones, obtaining $H_i$. This is sound for matching and has at most the original size $S$. If $H$ accepts a tuple, every $H_i$ accepts its own matrix by monotonicity. Merely knowing soundness on permutations would not justify this step.

A sound monotone test accepting a fraction $f>0$ of permutations can be ORed over $\lceil(1+\ln(n!))/f\rceil$ column permutations to decide matching exactly. Indeed random independent column permutations leave any particular permutation uncovered with probability at most $\exp(-1-\ln(n!))$, so some choice covers all. Every positive matrix contains a permutation. Consequently

$$f\le (S+1)(2+\ln(n!))/L(n)\le 2^{-4d}$$

eventually, since $\beta<1/3$. This covers arbitrary shared preprocessing inside the stated size.

### Generating the tuple

Let $a=\lceil\log_2(n!)\rceil$. Map an $a$-bit integer to a permutation by reduction modulo $n!$ followed by lexicographic unranking. Each permutation has at most two preimages. For each $H_i$ the accepting strings therefore have uniform density at most $\alpha=2^{-4d+1}$.

Start at a uniform $a$-bit string. Each of the next $q-1$ steps XORs an independent mask with coordinates

$$M_j=\ell(A B^j),\qquad 0\le j<a,$$

where $A,B$ are independent uniform field elements of $\mathbb F_{2^e}$, $\ell$ is a fixed nonzero binary linear form and $B^0=1$. Choose $e$ the smallest power of two at least $2d+\lceil\log_2 a\rceil$. For a nonempty set of coordinates, the signed parity has expectation equal to the probability that the corresponding nonzero polynomial in $B$ vanishes. Average first over $A$. The root bound gives bias at most $(a-1)2^{-e}\le 2^{-2d}=\lambda$. See [Alon et al.](https://johanhastad.se/almostindep.pdf) for small-bias constructions. The doubling tower of [U3792](path_cuts.md) constructs the fields uniformly. At each doubling a basis element of trace one exists by the nonzero trace polynomial, and adjoining a root of $z^2+z$ plus that element gives the quadratic extension. Arithmetic, permutation unranking and producing all graph bits take polynomial time in $N$. The random-bit count is $a+2e(q-1)$.

Let $T$ be the transition on uniform-measure $L_2$ and $J$ projection to constants. Binary characters diagonalize XOR convolution, so $\|T-J\|\le\lambda$. For the indicator projections $P_i$ of the accepting sets,

$$\|P_iTP_{i+1}\|\le \alpha+\lambda,$$

since the constant part has norm at most the geometric mean of the two densities. By idempotence of the projections, the probability of visiting all the accepting sets is at most $\alpha(\alpha+\lambda)^{q-1}\le 2^{-qd}$. This applies also for $q=1$. Compare [the expander walk method](https://theory.cs.princeton.edu/complexity/ab_expandchap.pdf). Repeating one identical matrix lacks this bound. The input to the solver consists of the graph, without the sampler seed.

### Consequences for adaptive choices and complete redesign

Any fixed catalogue of $2^b$ such tests covers at most $2^{b-qd}$ of the distribution, even with a free omniscient index choice. In particular let **any** polynomial-size monotone input layout with the same feasibility function have parts of arbitrary sizes $a_i$. Fix the choices in every part of size greater than two. The remaining layout with these singletons has a polynomial-size monotone feasibility test by U3798. This is sound for $F$ even with all other choices unfixed. The size fits $2^{Cd}$ for some fixed $C$ since $\log N=O(d+\log n)$ and the polynomial exponent is fixed. The bound $2^{-4d}$ persists because $\log_2 L(n)/d$ tends to infinity. Thus

$$\sum_{i:a_i>2}\log_2 a_i\ge qd.$$

More strongly any particular fixed tuple of these choices can occur in some valid answer on at most $2^{-qd}$ of the distribution. Every valid selection rule, including a randomized one that always succeeds, therefore gives this tuple at least $qd$ bits of min-entropy. Singleton and pair choices are free. The same argument applies to any fixed family of sound monotone residual tests of the stated size. Computing a new test from the input is free only if its full index in a fixed such family is counted.

## U3800. One graph and arbitrary randomized witness generators

Fix the U3798 layout. Consider any signed binary AND/OR DAG returning a purported clique mask. Sharing, signed leaves and both polarities of wires are permitted. Compile general bounded-fan-in Boolean gates to this form by computing both polarities at constant overhead. Circuit sizes here count **all** such gates. Input-dependent preparation is part of the DAG. After restricting to the exposed input pins, attach the following verifier.

Check exactly one marked vertex per part using both signs of the mask. For every pair of vertices from distinct parts check that at least one is unmarked or the connecting edge is present. This requires only **positive** raw graph pins outside the candidate computation. Accept precisely a valid mask. The composed circuit $C$ satisfies $C\le F$ on every input even if the proposed algorithm is wrong almost everywhere.

An accepting trace keeps a true child per retained OR and both children per retained AND, with consistent choices at shared gates. Its negative support $Z$ consists of distinct raw positions whose negated literals are retained. All of these come from the candidate circuit, including any required dual output wires. This is a measure on traces for **verified** output, not a count of physical NOT gates or proof that a particular evaluator must store a list.

For any fixed $Z$, set its positive input occurrences to zero and its negative occurrences to one. Set all remaining negative occurrences to zero and leave other positive inputs untouched. The resulting monotone DAG $H_Z$ is dominated by $C$ on the input with the $Z$ bits erased, hence by $F$ on the original input. Every true trace with negative support exactly $Z$ survives. This is the erasure argument of [U3679](repair_polarity/README.md), here with an appended positive-input verifier so that incorrect tapes need no special exception. Compare [U3696](present_edges.md) on traces of exact rejection.

Thus any fixed catalogue of $2^b$ supports gives

$$\Pr[\text{some verified trace uses a catalogue support}]\le 2^{b-qd}.$$

In particular put $w=\lfloor qd/(4\log_2(N+1))\rfloor$. The supports of size at most $w$ have at most $(N+1)^w$ names by zero-padded lists. For every fixed polynomial-size candidate, the chance of **any** verified trace with at most $w$ negative positions is at most $2^{-3qd/4}$. This also holds averaged over any input-independent distribution of candidates, since it holds separately on every tape. It bounds the joint event of success and low support.

For **any fixed list** of at most $2^{qd/4}$ randomized algorithms with one fixed polynomial circuit-size cap, there is a **single** sampled graph on which **each** has probability at most $2^{-qd/2}$ of that joint event. Indeed the expected sum of these probabilities is at most $2^{-qd/2}$. One can include every clocked program with fewer than $\lfloor qd/4\rfloor$ description bits for a fixed polynomial step cap, by polynomial-size unrolling with constants for the program and tape. In particular if all successful runs have such a low-support trace, this is a common failure theorem. It does not quantify over all nonuniform circuits simultaneously.

For $q=2^d$ the raw length is $N=qn^2$ and $w=\Theta(N/(\log N)^{2/\beta})$. Any fixed exponent above six can be obtained by choosing $\beta$ appropriately. For these parameters the sampler uses $O(qd)$ bits, the same order as the index lower bound. All rates refer to free pins. Dense adjacency length is quadratic in $N$.

The same support conclusion holds after the literal [U3758](otr4_matrix_prefix.md) compilation with the mask verifier as child, one matrix column, $y=1$ and that column equal to the raw data. Project a proposed OTR-4-v2 answer onto the mask and check it as above. Successful frame answers project to valid masks. Count signs **after** substituting the affine pin encodings and simplifying constants. This is a claim about the projected-mask check, not about every verification procedure.

## Closure audit and a tensor check

On a permutation input a candidate can simply copy the matrix choices and fill in the states. Indeed the chosen indicator is the cell bit, the before indicator is the OR of later bits on the line and the after indicator is the OR of earlier bits. These positive formulas work on the sampled promise. In this case all negative support arises through the **dual outputs** used to check unmarked vertices. It would be incorrect to charge that support as operations necessarily executed by the candidate producing only the positive outputs. On arbitrary inputs a uniform solver can actually find the matchings in polynomial time. Thus large negative support and many possible choice tuples are compatible even with efficient uniform witness generation. An exponential number of possible indices need not be enumerated. No oracle or algebraic-oracle separation follows.

A separate proposed strengthening of U3795 uses the two-slice partition rank of its **formal set-multilinear verification tensor**, one mode per part's mask and per pair's edge table. In the two-choice case isolate two mask modes. Expanding on their two coordinate bases each writes the tensor as at most four terms, each the product of two singleton forms and a tensor on the remaining modes. Even if only edge modes are retained by fixing the masks, two four-dimensional modes give at most sixteen terms when there are at least two such modes. These upper bounds hold over every field. Thus a superlinear rank claim in this mode layout is impossible. This observation uses the $(D-2,1,1)$ partition format, compare [Brand, Kaski and Wang](https://arxiv.org/abs/2607.02241). It says nothing about ranks after regrouping into larger modes or the non-multilinear substitution of an actual selector.
