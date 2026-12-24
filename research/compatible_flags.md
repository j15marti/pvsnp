# GCR-7 | A weak test for compatibility across an algorithm and its circuit

The pairwise three-choice template includes ordinary graph 3-coloring. Forbid equal colors on edges and allow every pair on nonedges. This note gives an exact reformulation of the uniform search question using a corollary of Feige, Langberg and Nissim (FLN), and a separate unconditional counting bound for a restricted class of strategies. Neither separates P from NP. Compare [three matches](three_match_protocol.md) and [algorithm and circuit cuts](continuations.md).

## Local safety and simultaneous safety

In any unpinned 3-colorable graph one may exclude any one named color at any one vertex, by permuting a coloring. On an odd cycle, excluding blue at every vertex destroys all colorings, yet every proper subset of these exclusions works. Color an unexcluded vertex blue and alternate red and green on the remaining path.

One bit per vertex suffices for the exact search reduction. Let each bit exclude either red or blue. Ask that some **one** coloring respect all exclusions. Given a coloring, exclude a different color at each vertex. Conversely every remaining list has size two. Each forbidden pair eliminates a binary assignment with a 2-CNF clause. Solve this 2-SAT instance and verify the output. This also works with arbitrary pairwise compatibility tables and unary restrictions, handling empty and singleton lists directly.

A sequential variant on instances with unary restrictions needs just one safe deletion at any still ternary variable chosen by the procedure. Reapply to the updated instance. After at most n calls all lists have size at most two. A rule promised only on unrestricted graphs would not justify these calls.

## A weaker output condition

Fix a constant rational $0<\delta\le 2/9$. On every 3-colorable n-vertex graph, n positive, output polynomially many subsets of the vertices. Success means that for at least one reported S, at least one proper coloring and at least one of its color classes C,

$$
|S\cap C|\ \ge\ |S|/3+\delta n.
$$

The procedure need not identify the winning subset, class or coloring. The normalization is by the entire graph. All bounds concern worst-case polynomial clocks, with arbitrary answers permitted off promise.

**Equivalence.** A deterministic polynomial-time procedure exists iff P = NP. With arbitrary polynomial-size circuit families the corresponding condition is NP contained in P/poly.

*Forward from exact search.* Return a largest color class as S. It has size at least n/3 and excess at least 2n/9. Decision yields search by fixing variables while preserving extendibility. In the nonuniform case unroll polynomially many decision queries, padding or multiplexing the polynomially many possible query lengths.

*Backward to a coloring approximation.* For each reported S predict red on S. Try each of the three constant colors on its complement. Relabel the favorable proper coloring so C is red. On S there are at least $|S|/3+\delta n$ correct predictions. Across the three choices the average number correct outside S is $(n-|S|)/3$. Thus one word agrees with a proper coloring on at least $(1/3+\delta)n$ vertices. It need not be proper.

*Why a polynomial list suffices.* Apply FLN, [On the Hardness of Approximating NP Witnesses](https://doi.org/10.1007/3-540-44436-X_13), APPROX 2000, Theorem 1 and Claim 5. Use the decoding reduction, not a hypothetical test of closeness on an arbitrary graph. For clarity, here is the amplification and list step in detail.

1. Encode a satisfying assignment of a given 3-SAT formula with a polynomial-length ternary code efficiently list decodable up to relative distance $2/3-\delta/2$. Build the graph of the FLN reduction enforcing satisfiability and correct encoding. Its palette triangle identifies the colors up to a common permutation. There is a designated vertex for each code symbol. In any proper coloring these vertices read an encoded satisfying assignment relative to the palette. Every satisfying assignment extends.
2. One explicit way to realize these readouts is to enforce one-hot Boolean symbol indicators in the verifier circuit before conversion to 3-SAT and the usual palette-based 3-coloring construction. A Boolean vertex in a two-color list can be recoded into any ordered pair of distinct colors. A triangle with the three different two-color lists has exactly two colorings, one per choice of the original vertex. A same-list edge reverses a Boolean encoding. For each possible symbol i, recode its indicator twice. The two neighbors of the readout contributed by this indicator both carry i when false and carry the two other colors when true. Thus the six neighbors collectively force the indicated color. Two-color lists are edges to palette vertices. No externally fixed color names are required.
3. Give each code symbol the same number of readout copies with those same neighbors, so the non-readout fraction is at most $\delta/4$. Copies are organized into layers, each containing one readout per symbol. A prediction with agreement $1/3+\delta$ on the entire graph has agreement at least $1/3+\delta/2$ on some layer by averaging. Try all layers and all six palette permutations for each predicted word. Run the decoder and verify every candidate assignment against the original formula. Polynomially many words still cost polynomial time. No incorrect candidate can cause false acceptance, even on an uncolorable reduction graph.
4. This is a deterministic polynomial-time reduction with one graph query. Its preprocessing and verification can also be unrolled into polynomial-size circuits. This gives the claimed nonuniform implication.

Consequently P differs from NP iff for every deterministic polynomial-time flag procedure there is a 3-colorable graph where **all** of its reported subsets fall strictly below the threshold for **every** proper coloring and every class. This is a target, not an existence proof of such graphs. Any polynomially enumerable masks extracted from an algorithm's trace, memory, or uniformly generated circuit can go in the same list. Arbitrary subsets encoded implicitly in a state need not be enumerable. Giving the solver all input bits is allowed.

## A sharp distinction between a fixed menu and an input-dependent computation

Let n = 3m. Partition named vertices into m triples. Independently permute the three labels within each triple. Make the complete tripartite graph on the three resulting classes. Every proper coloring is this partition up to permutation. For a fixed S and fixed class, the intersection size is a sum of independent indicators, one per triple, of mean total $|S|/3$. [Hoeffding's inequality](https://fan.princeton.edu/sites/g/files/toruqf5476/files/documents/Notes2.pdf) bounds the upper tail at $\delta n$ by

$$
\exp(-2\delta^2 n^2/m)=\exp(-6\delta^2 n).
$$

Thus any menu of L fixed sets succeeds on at most a $3L\exp(-6\delta^2 n)$ fraction of the draws. If a solver uses b graph-dependent bits to choose among fixed lists of length L, universal success requires

$$
b+\log_2 L \ge (6\delta^2/\ln 2)n-\log_2 3.
$$

This charges the number of distinct lists that can be selected, not the size of general programs that generate them. For an explicit menu below threshold one can construct a failing graph in time polynomial in n and the menu length. Fix triples successively, choosing the permutation minimizing the conditional expected number of successful set/class pairs. The remaining sum for each pair has independent Bernoulli probabilities equal to the fraction selected in each remaining triple. Compute its tail by convolution with exact rational arithmetic. The initial expectation is below one, so the final integer count is zero.

The same family admits an easy uniform solver. Take one vertex and return all its nonneighbors, including itself in a loopless graph. This returns a whole class merely by complementing an adjacency row. With free affine operations it uses zero AND gates. The output range can be exponential even for this simple computation.

## What remains

The fixed-menu adversary chooses the partition after seeing a menu independent of that partition. For a general algorithm A the necessary condition refers to the list A(G) generated on the very graph G being constructed. Suppressing the bias of that list for all proper colorings, with no menu restriction, is the unresolved uniform separation. This argument gives neither a superpolynomial general circuit lower bound nor a barrier crossing.
