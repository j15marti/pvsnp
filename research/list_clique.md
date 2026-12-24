# GCR-7 | Joint failure of a list and additive cost over unrestricted half-clique

Unconditional scoped results. Builds on [paired preparation](paired_preparation.md), [column selection](reservoir_cut.md), [anchored elimination](anchored_spokes.md) and [neighborhood exclusions](visible_squares.md). [Executable checks](check_list_clique.py). No novelty or separation claim.

## The resource and the bound

All input bits, affine Boolean operations and fan-out are free. A single circuit with s binary ANDs emits L candidate membership vectors. They may depend on all inputs and share all gates. Grant free verification and selection among them. On YES graphs at least one must be valid. There is no condition on NO. A computation generating further candidates from verification results must include that feedback in the circuit.

Form P with a complete r-core, b nonadjacent pairs, all edges between distinct pairs and arbitrary missing-edge rows from each endpoint to the core. At least one row per pair is zero. Pad with r isolates. For b,r >= 2 its maximum clique size is b+r, exactly half. Each maximum clique includes the core and one clean endpoint per pair.

For L>=1 let m be the least positive integer with 6^m > L·5^m. Let S_L denote minimum AND count in this model. Define

$$D=(r-1)\max(0,b-m+1).$$

Then

$$D\le S_L(P)\le (r-1)\max(0,b-\lfloor\log_2 L\rfloor).$$

The upper bound enumerates all choices on up to floor(log2 L) ignored pairs and computes cleanliness of one designated row on every other pair. For L=1 both bounds equal b(r-1). For r=b and polynomial L the asymptotic leading coefficient is still 1.

**Additive form.** Let X be unrestricted half-clique on 2u vertices, u>=2. Join X to P by including every edge across the parts. Then

$$S_L(X\vee P)\ \ge\ S_L(X)+D.$$

For L=1 equality holds by adjoining the paired solver. This is an additive charge even if the two computations are interleaved. The graph has explicitly more vertices and pins.

## First pass at one old graph

Fix an old graph with exactly a u-clique and isolates (or omit X). Write x for missing pins of P and start with x=0. Process all products in order. At each product designate its first operand. Record its affine slope in x after earlier products have been replaced by their affine surrogates. Replace this product by its second operand times the first operand's constant at zero. Call the matrix of recorded slopes A. On ker A every original first operand has its original constant by induction. All L outputs agree there with their affine surrogates. Conversely any x preserving those first-operand values lies in ker A.

Scan the b pairs. Maintain independent columns of A, initially none. If one endpoint contributes at least r−1 independent columns modulo those kept so far, keep r−1 of its columns and reserve this pair. Never use its other endpoint. Otherwise each endpoint has at least two independent combinations of its own columns in the earlier span. For each combination cancel that image using earlier kept columns. This yields two kernel vectors per endpoint with independent private projections on that row. All corrections touch only reserved rows, never both endpoints of a pair.

## A simultaneous failure if m pairs are unreserved

Select m unreserved pairs. Independently at each choose one endpoint uniformly and a uniform nonzero combination of its two kernel vectors. XOR the chosen vectors. The selected rows are nonzero, their partners are clean, and reserved pairs have one permanently clean endpoint. Every graph is YES. Both parts must reach their maxima at this old graph. The m first-endpoint membership answers are forced bits y, determined by which endpoint was damaged.

For one candidate let f be its m affine membership bits on this kernel. For every subset J of these indices,

$$\left|\mathbb E(-1)^{\sum_{i\in J}(f_i+y_i)}\right|\le (2/3)^{|J|}.$$

The affine contribution factors over independent pairs. Conditional on the endpoint, each local linear character averages to 1 or −1/3 on the three nonzero binary two-vectors. For a pair in J the desired bit changes sign between endpoints, so the absolute value of their half-difference is at most 2/3. All other factors have absolute value at most one. Expanding the equality indicator gives

$$\Pr[f=y]\le 2^{-m}\sum_{J\subseteq[m]}(2/3)^{|J|}=(5/6)^m.$$

The union bound is strictly below one for L candidates. Enumerating the 6^m settings finds a verified joint failure deterministically in polynomial time in L and the explicit circuit size since m=O(log(2L)). The exponent of L is large.

Otherwise at least b−m+1 pairs are reserved, giving a set C of at least D independent columns supported on one endpoint per reserved pair. Since A has only s rows this proves the first lower bound.

## Second pass with the entire old instance free

Keep only x_C free and set all other missing bits to zero. Every such setting leaves all pairs feasible. Restore all old graph pins as variables. Work on the ORIGINAL circuit in topological order, retaining formal gate names. At each product seeing a remaining free x_C pin in an operand, prefer the first operand if possible, otherwise use the second. Set that operand to its known old-graph, x=0 value by solving for one free pin. Substitute globally including in the reconstruction of the original graph. Earlier surviving gates are independent of the remaining pins, so the substitution is acyclic. Replace the product by zero or the other operand. Do not perform extra product simplifications.

At the known old graph the all-zero setting of surviving pins still gives x=0. Each original first operand is fixed there for every setting of surviving pins. At its step it was either pinned or already independent of remaining pins. Thus every reconstructed x at that old graph lies in ker A. Independence of C makes x=0 the only possibility. Any unpivoted pin would still be literally free, so all |C| pins have been pivoted and as many distinct products removed.

At every other old graph the substitutions still leave a clean endpoint per pair. Project the L outputs to the old vertices. Since P contributes at most b+r, a valid parent answer projects to at least u old vertices even when the old clique number exceeds u. A child YES failure lifts via the saved embedding even if the original circuit was incorrect. This proves the additive claim. No single list index has to work on every graph.

## Keeping arbitrary SAT while excluding another family of shortcuts

For any 3-CNF with c>=1 clauses of three literal occurrences, join compatible literals in distinct clauses in the 3c-vertex occurrence graph and add c universal vertices. The clique number is at most 2c and equals 2c exactly for satisfiable inputs. A target clique gives a satisfying assignment. Join P to this graph. Put u=2c+b+r, so the joined graph has 2u vertices and clique number at most u.

The following fixed padding also defeats many local graph rules. Work in the complement. Add a_i,b_i for i modulo R=2u. Add the edges a_i b_i and a_i b_(i+1) and the chord b_0 b_1. Join every old vertex to b_0 and b_1 only among new vertices. Complement back. The new target is K=u+R on 2K vertices. At most R new vertices can appear in a clique by the matching. Equality on the alternating cycle forces one whole side, and the chord rules out the b side. All a vertices extend every old clique. Every YES answer therefore selects all a and no b and projects back. The complement is connected, has minimum degree at least two and has no isolated edge component. For u>=4 the graph has minimum degree at least K, so degree peeling below K cannot start.

Allow each additional candidate its own choice of h distinguished vertices. Give them individual colors, and give others colors based on degree and adjacency to the distinguished vertices. Allow j rounds of vertex color refinement, each applying a common function to the old color and neighbor-color multiset, optionally with graph-wide information shared by all vertices. Use any common map from final colors to membership, then flip up to q individual answers. There is no bound on the computation choosing these rules. Arbitrary vertex identifiers outside the exceptions are excluded.

Every such candidate fails if

$$q+2+2j+(2j+3)h<R.$$

At round zero exclude pair indices 0,1 and the radius-one neighborhood in cyclic index distance of each new distinguished index. All remaining new vertices have complement degree two and identical initial data. Old distinguished vertices see all those vertices alike. Enlarge the excluded sets by one index in either direction per round. Outside, both complement neighbors have the preceding common color. In the actual graph, subtract the vertex itself and those two neighbors from the global color multiset. Thus both vertices of each remaining pair still get the same answer, requiring at least one correction per pair. The bound follows by counting excluded indices. This includes directly using short intersections of closed neighborhoods. It excludes arbitrary processing with per-vertex identifiers.

For any given formula specialize the list circuit on the fully padded template to its formula bits and fixed padding. If s<D the first pass finds a setting where none of its L vectors matches the forced pattern. The algebraic construction uses no SAT answer. It works on a NO formula too as a mismatch with a prescribed pattern. On YES, every valid answer must meet the pattern and all additional local rules fail too. The output graph is YES iff the formula is SAT. The transformation is deterministic polynomial time in the formula and supplied list circuit, or in the formula alone for a uniformly polynomial-time constructible list of polynomial length. For instance take b=r=c>=2, so the resulting graph has 24c vertices. Even the domain where this combined search fails retains the unrestricted decision problem.

## Finite controls

The [circuit checks](check_list_clique.py) enumerate all 262,144 affine maps for two pairs of two-bit rows and find maximum agreement 25/36. They test the second pass on 300 shared circuits, joint failure on 200 two-entry lists, and 14,060 landmark/refinement configurations. The [embedding check](check_list_embedding.py) uses b=4, r=2 and two affine candidates on the varying pins. It compares direct satisfiability with a clique search on the padded 60-vertex graphs for all 4,096 ordered two-clause, three-occurrence formulas on two variables, including repeated literals. It finds 4,092 YES and four NO with no disagreement. These checks are finite controls only.

## Limits

A fixed polynomial-time portfolio of full witnesses and a verifier combine by returning the first verified answer. On any NP-complete source the set of YES inputs missed by such a portfolio is either empty or NP-complete. If nonempty, fix one missed YES instance y. Send any verified success to y and every other input to itself. This is a polynomial many-one reduction and on the first branch the original witness is already known. This simple observation by itself does not produce y, and NP-complete is compatible with easy under P=NP. The construction above gives explicit misses on YES formulas for the stated budgets and no need to know y in advance.

An unrestricted algorithm can use more gates or undo the padding. This is linear in the dense input length for b=r comparable to u, and achievable on P. Nothing proves a superpolynomial bound or either oracle barrier escape. For context see [Boyar and Find](https://arxiv.org/abs/1407.6169) for the vector circuit model.
