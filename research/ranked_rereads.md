# A ranked reread bound for three-coloring after one edge

**Scope.** This is a transfer and refinement of Borodin, Razborov and Smolensky (BRS), [Theorem 12 and §5](https://www.cs.toronto.edu/~bor/Papers/lower-bounds-read-k-times-branching.pdf), computational complexity 3 (1993). We use their lower bound, not a new proof of it. The ranking argument below allows arbitrary syntactic rereads on all positions outside the chosen subset. It does not lower-bound the time of an unrestricted algorithm. No priority claim.

## Target and coordinates

Use ordinary 3-colorability on upper-triangular adjacency bits, even restricted to graphs of maximum degree four. Alternatively give a properly colored graph and ask if it stays 3-colorable after one specified edge is inserted, with degree at most four after insertion. Both are NP-complete by the [one-edge reduction](one_edge_switch.md) (and for the ordinary problem simply include the trigger). We give hard restrictions directly in these input spaces. No supplementary decision predicate is appended to the problem.

For each power of two n ≥ 2 there is a fixed host on V = Θ(n log n) vertices and a matching of optional data and programming edges. There are n data positions, each a group of three presence bits encoding one ternary symbol by one-hot selection. A fixed initial coloring works for every optional subset until a single last edge is inserted. The lower bound on these hosts only needs programs correct on the designated legal masks. The once-colored starting graph includes the chosen data and programming edges. For ordinary coloring fix the trigger present.

In a nondeterministic branching program count labeled edges as size S, allowing free edges. Define r_i as the maximum number of tests of **any of the three bits together** at position i on one syntactic source-to-accept path, including inconsistent paths. Let r_(1) ≤ ... ≤ r_(n) be their sorted values. The maximizers need not be the same path. Count each adjacency bit once in the input layout, not duplicated symmetric entries. Advice depending only on the host is free in choosing the program, whose entire size is charged.

## A programmable restriction

For each power of two t with 2t ≤ n the host allows any ordered 2t distinct positions to become X,Y in F_3^t, each used once. The predicate selected is either

$$
g_t(X,Y)=[X^T H_t Y=0]\quad\text{or its complement},\qquad
(H_t)_{ij}=(-1)^{\langle i,j\rangle\bmod 2},
$$

where the index inner product uses binary index vectors. H is the character table of the elementary abelian 2-group over F_3. The field contains both signs, so this is a generalized Fourier matrix in BRS.

Here are construction details to keep the input projection local.

1. Route n trits through a recursive permutation network. Pair consecutive inputs and consecutive outputs. Each routed item joins its input pair to its requested output pair, giving a bipartite 2-regular multigraph. Alternating colors on each even cycle send one item at every pair to each half-size subnetwork. Recurse to size one. This uses O(n log n) Boolean gates and programmable binary switches. Send the desired list to the first 2t slots.
2. At every dyadic t compute the test on the first t and next t slots. The recurrence H_(2t) = [[H_t,H_t],[H_t,−H_t]] computes each transform by additions and subtractions. Total size over all scales is O(n log n) by a geometric sum. A one-hot scale selector and one polarity bit select the output. Check trit and scale validity. Use constant-size truth tables for ternary operations.
3. Each external binary setting has two possible optional edges, one for each value. Likewise each trit has three. Implement each candidate edge as forcing a separate Boolean indicator true via an edge to palette F. Require exactly one true indicator per group inside the circuit. On the promised mask exactly one edge per group is present, so the settings are forced without using an input bit at any other graph edge.
4. Encode circuit consistency and acceptance by Tseitin clauses of width at most three, repeating literals if needed. Apply the linked one-edge construction without the distance padding. In detail, gate each clause (a,b,c) by NAE(a,b,u), NAE(¬u,c,v), NAE(¬v,¬s,F) with fresh u,v. This is equivalent after projection to a OR b OR c OR ¬s. Use palette triangles, Boolean pairs, NAE triangles and equal-copy trees as in that proof. With s false all external indicators may be true, even though they would fail the disabled validity clauses. Assign remaining gate variables arbitrarily and extend each disabled clause locally. The same coloring works on every mask. The trigger s–F forces s true. Reserve separate leaves for every optional endpoint and the trigger, so they form a matching. Each copy split adds two adjacent auxiliaries joined to parent and two children, forcing equal copies and preserving maximum degree four. All sizes remain O(n log n), with Θ(n log n) switch locations in this construction.

Only the header settings depend on the chosen ordering. The designated data positions are the same physical edge triples for all orderings. In particular the program cannot change before the adversary selects the header. A solver that examines the header and changes its subsequent strategy is allowed.

## Ranked bound

For either decision polarity, every dyadic t with 2t ≤ n and every k ≥ 1 with r_(2t) ≤ k satisfy

$$
\log_2(2+S)\ \ge\ \Omega\left(\frac{t}{4^k k^3}\right).
$$

Choose the 2t least-read groups after inspecting the program. Freeze the routing, scale and polarity so that acceptance on this slice equals g_t. Fix all unused data. A fixed test becomes free or is deleted. A surviving test becomes a ternary equality label or the disjunction of two such labels implemented by parallel edges. Each new path projects to an old path and makes at most k tests per surviving ternary variable. The resulting ternary nondeterministic syntactic read-k program has size at most 2S. BRS Theorem 12 now gives the inequality. The argument does not need to bound tests on the remaining groups, headers, fixed edges or supplied colors.

**Backward budget.** For input length N polynomial in n (including N=binom(V,2)), assume S ≤ N^100 or any fixed polynomial. Then

$$
\#\{i:r_i\le k\}=O(4^k k^3\log n).
$$

Indeed round half the count down to the previous power of two, losing a constant factor, and handle counts below two separately. In particular at most O(log n) positions have ceiling two. At k=floor((1/2−δ)log₂ n) for fixed 0<δ<1/2 the exceptional count is o(n). Even k=floor((log₂ n)/2−3log₂ log₂ n) leaves only O(n/log² n) exceptions for large n. This is a profile of path maxima, not a lower bound on the sum of reads in a single run. On oblivious fixed schedules with one common test sequence the maxima do add, forcing at least (1/2−o(1)) n log₂ n grouped data probes. This remains polynomial.

For fixed k and 2t=n the size bound is exponential in n, hence exp(Ω(V/log V)) in vertices and exp(Ω(√N/log N)) in dense adjacency length. It eventually exceeds N^100 in that model.

## Complementary computation

On the legal host masks the displayed circuit decides the entire activated restriction with O(n log n) gates on the mask bits and locally produces an accepting coloring when feasible. It need not decide arbitrary graphs. A polynomial-size unrestricted deterministic branching program also suffices: read the header to locate the chosen scale, trace a requested output wire backwards through O(log n) layers storing its current index, and look up its data trit. Sum the t² products with their signs using index counters and a ternary accumulator. With random input access this uses O(log n) work bits and polynomial time, hence polynomially many layered configurations. Rereading both data and switches is allowed.

For fixed programming, preprocess the routed positions, X,Y and both transforms. Maintain the scalar and pending coordinate differences since the last rebuild. A change Δ at X_i adds Δ times the current (H_t Y)_i to the scalar. Recover that coordinate from its snapshot plus the signed pending Y differences. Use symmetry for Y updates. The change is a replacement of a one-hot selection, with the promise only at completed updates. Rebuild after b updates. The amortized cost is O(b + t log(2t)/b) word operations with O(log n)-bit words and unit-cost index parity, after O(n log n) initialization, with O(n) working words besides the program. Choose b=ceil(sqrt(t log₂(2t))). A header change can require full reinitialization. This maintains the decision bit, not a materialized coloring. [Executable checks](ranked_rereads_check.py) verify routing, transforms and updates on finite cases.

## Limit

This strengthens the previous [two-read control](fixed_host_reads.md) in a different family of masks. The lower bound survives every constant syntactic read cap and a range of growing caps. It does not transfer to semantic read counts, arbitrary circuits or unrestricted uniform time. The restricted hard functions themselves have fast uniform algorithms. No new nonrelativizing or nonalgebrizing inference is supplied.
