# One-edge clique repairs with an additive bound for hidden challenges

24 December 2026, Pacific time. [Finite checks](check_edge_repair.js).

## Scope and sources

We replace the permutations of [U3778](uniform_orbit.md) by single-edge deletions from one graph with a supplied maximum clique. Even knowing the earlier repairs, a last repair can encode unrestricted SAT search. We also obtain an additive bound at unchanged worst-input success for **mask-only** answers, using the proof of [U3777](uniform_orbit.md) on individual transcripts. This does not prove a superpolynomial lower bound.

We use the [active GCR-7 convention](reversible_guard.md), [U3758's literal five-bit encoding](otr4_matrix_prefix.md), affine pivots as in [U3759](adaptive_prefix.md), and the conditioning idea in [U3774](fiber_rank.md). U3774 uses a rank test on exposed product outputs. Here the event is a count of gate splits on a path, and the circuit need never output a product. Compare the separate [deletion audit problem](audit_cut.md) and [work on parameterized reoptimization](https://pmc.ncbi.nlm.nih.gov/articles/PMC9420099/). No literature priority claim.

## U3779. One supplied optimum and simultaneous repairs

A child input H is a u-partite graph, u >= 2, with its first part consisting of three colors 0,1,2. There are t public filter masks A_i on the remaining vertices, given as part of H. A child solution consists of t transversal cliques, one per filter. Each selects one vertex in each part, all noncolor vertices in its filter. The same graph and even the same vertices may serve all queries. Call H robust if each filter has solutions in at least two colors. This is a promise for the cost transfer only.

Build one unedited graph as follows. All unlisted edges are absent.

1. Make a clique M of size 1+3t with center c and markers b_(i,j), 1 <= i <= t and j in {0,1,2}.
2. Join M to a fallback clique of size u+1. Join M also to H's graph. The fallback has no neighbors outside itself and M.
3. For each (i,j) introduce a triangle. Distinct triangles have no edges between them. Join this triangle to M except the two markers b_(i,h) with h different from j. Join it to color j alone among colors and to the noncolor vertices in A_i.
4. Put K=|M|+u+1. Supply the explicit K-clique comprising M and the fallback. For each i the task is to output a K-clique after deleting just the edge c b_(i,d_i) from the **original** graph. All t answers belong to one static search task, without successive accumulated deletions. The trits d_i will be implicit.

**Classification.** The supplied clique is maximum even for NO inputs. For deletion i there is a bijection between K-cliques and filter-i transversal cliques of color j different from d_i.

Indeed a clique meeting the fallback has size at most K with equality only for the supplied clique. Without fallback or triangle the cap is K-1. With a triangle the cap is

    (|M|-2) + 3 + u = K.

Equality forces the whole triangle, every compatible marker and center, and a full compatible transversal. The deletion kills the supplied answer and all equality cases using a triangle of another index, since they contain both endpoints. At index i it kills exactly color d_i. These descriptions give the inverse map too. In particular a robust H allows all deletion strings. The color can affect which remaining vertices are feasible. The relation does not prescribe a particular allowed color.

For a graph of v vertices, take ell >= max(v,K), join 2 ell-K universal vertices as a clique, then add isolates to reach 3 ell active vertices. There is room since v-K <= ell. The target 2 ell forces all added universal vertices and exactly an old K-clique. Add ell inactive vertices in the half-clique convention. All graph pins are constants or affine copies of input bits for fixed sizes. The unedited graph is available, but the edited edge lists and the trits are not free input pins.

### Last repair even with prior answers

Consider the ordinary existence language, without a robustness promise. For any t >= 2 in the polynomial schedule below, even with valid repairs supplied for the first t-1 queries, the last existence question is NP-complete. Use the standard [SAT to clique construction](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf). Make one noncolor part per nonempty 3-CNF clause with its literal occurrences and one dummy. Join occurrences across parts unless complementary. Join the dummies across parts. Each color is adjacent to every noncolor vertex. Earlier filters allow only dummies. The last allows only occurrences. Every earlier answer can be constructed from the trits and dummies, and the final answer exists exactly for a satisfiable formula. In that case H is robust. The same reduction recovers an assignment from any valid last answer. Empty or degenerate formulas can be handled separately.

The trits here are polynomial-time computable on the supplied pins, so they and all earlier repairs can be generated in the reduction, even by taking the matrix and initial vector zero. Size parameters can be chosen polynomially large in the formula length. Verification is polynomial. A total polynomial-time algorithm guaranteed to extend such prefixes on YES inputs would decide SAT by running and verifying. Conversely P=NP suffices by prefix search. This equivalence leaves hardness open. For an individual instance identical filters may still permit easy reuse.

As in U3758, a literal OTR-4-v2 family can take the raw bits as affine opcode pins, the masks as free sites and a NAND verifier for the challenges and membership checks with the final self-NAND acceptance test. Every full repair projects to masks and every valid tuple extends. This transfer may increase encoding length polynomially. The mask task by itself has no intermediate output requirement.

## U3780. Removing gates throughout a solver without losing success

Use the exact maps and parameters of [U3777](uniform_orbit.md). For a fixed positive integer A, sufficiently large n and fixed sufficiently large C put

    m=ceil(log2 n), h=m^C, b=m^4, 1 <= L <= n-h,
    Q=(n-h+1)(n-L-h+1).

Use one binary n by n matrix X and one n-bit initial column v_0, including zero. Set z_i=X v_(i-1), v_i=G(z_i), and Y=T(z_1)||...||T(z_L). Take t=m^2 and interpret Y modulo 3^t in base three to obtain the forbidden trits. We have 3^t / 2^(Lb) <= n^(-A) eventually. X and v_0 vary independently of H. Uniform randomness on them is used only in the proof.

Let B(p) be the smallest maximum binary AND budget in an input-independent mixture of circuits returning child solutions with success at least p on **each robust H** at these sizes. Assume a nonempty robust domain. Let E(p) be the analogous simultaneous repair cost on these H and every X,v_0. Outputs are vertex masks. Allow free affine operations, cancellation, fan-out, arbitrary depth, retention and redesign. All input-dependent nonlinear processing counts. The supplied optimum is constant at fixed sizes. No preprocessing that reveals the deleted edges is free. The result holds also if the parent solver must handle all YES inputs or output full frame repairs, by restriction and projection.

For any 1 <= a <= t put

    alpha_a = (2/3)^a + 2 n^(-A),    D_a = Q-2a.

Then

    p > alpha_a    implies    E(p) >= D_a + B(p).

For instance p=3/4 permits a=1 for large n. With a=t the threshold tends to zero. At p=1 the minima also agree with deterministic exact minima by finiteness of the input domains. For L=floor(n/m), D_a=(1-o(1)) n^2.

### Proof

Select a circuit with q gates or fewer. Keep H and v_0 as symbolic parameters. Process gates in order as in U3777. Processed wires are affine in free matrix coordinates with slopes depending only on the chosen circuit and earlier branch bits. Their offsets may depend on H and v_0. If some operand has a nonzero slope, choose one by a fixed slope rule, branch on its value, solve for one pivot coordinate and replace the gate by zero or its other operand. If both slopes vanish keep the product as an offset gate. Even if an offset happens to vanish, do not let that affect the split rule.

Each branch is fair for every fixed H,v_0 under uniform X. Thus the path distribution is identical for every H,v_0. Let s count actual ANDs split this way. Classify the path as high when s >= D_a, low otherwise. The classification uses no values of the symbolic parameters.

**Low paths.** Take the two output bits for colors 0 and 1 in each of the first a masks. On valid masks these determine the selected color. Decode malformed pairs arbitrarily. Split additionally on these output bits whenever their free slopes are nonzero, with no charge credited for these final splits. Each refined low transcript leaves an affine matrix fiber with codimension at most

    s + 2a < Q.

Here the budget condition is on the transcript, even if q is much larger than Q. To check the conditional use of U3777, fix H, the circuit and a refined transcript. The initial vector remains uniform. Given it the matrix direction is fixed independently of it, and the chosen bits are fixed. If J is the annihilator of that direction, before evaluation j+1 the bad controls span at most

    j + floor(dim J/(n-h+1)) <= n-h

dimensions, by the outer-product quotient calculation of U3777. The first bad probability at the initial control is at most 2^(-h). Before releasing z_j the next bad span is already known. On a good prefix the image flat has dimension at least h, so the same extractor and small-bias estimates apply. With eps and delta of U3777 the conditional hybrid error averaged over v_0 is at most

    L eps + L(L+1) delta / 2 <= n^(-A).

Thus even on this transcript the joint law of v_0 and Y is within that distance of uniform independent blocks with the same v_0. No averaging over high transcripts is needed. Taking residues adds at most 3^t / 2^(Lb). A fixed decoded color tuple avoids independent uniform forbidden trits with probability (2/3)^a. Validity implies avoidance. Hence every low path has average success at most alpha_a for every fixed robust H.

**High paths.** Let g be the high mass over the original circuit and gate splits. For each robust H, average the worst-input guarantee over uniform X,v_0. With S_H the mean repair success on high paths,

    p <= g S_H + (1-g) alpha_a.

It follows that g>0 and S_H >= p for every such H. Crucially, the conditional distribution on high circuits and paths is common to all H.

Draw from this distribution and draw v_0 uniformly. Set the remaining free matrix coordinates to independent uniform constants. These choices specify a circuit on H. Each pivot reconstruction is affine in then-free coordinates and offsets from earlier surviving gates. An earlier surviving gate was independent of all then-free coordinates, so no reconstruction feeds a later gate into an earlier one. Substitution leaves at most q-s ANDs. The resulting matrix values may depend on H, which is legitimate because the original guarantee covers every matrix and the branch simulation reproduces the conditional fiber law for each H. Project the output masks to their H vertices. Whenever the parent succeeded, these are child answers. This proves B(p) <= q-D_a.

No efficient conditioning sampler is claimed. The argument is about free nonuniform mixtures and does not automatically give a uniform running-time reduction.

### Two consequences and an upper control

1. With q < D_t every path is low. For any fixed robust H and J separately budgeted predictors, one pair X,v_0 makes the probability of **any** success at most J alpha_t, even with correlated tapes. Average the union bound over the common raw input distribution. Choose A larger than the fixed list exponent for a polynomial list.
2. An explicit child term follows from [U3750](many_choices.md) at list length one. Let r >= 2 be divisible by t. Take r singleton anchors forming a clique, the color part, and r/t option parts each containing t triples. Filter i keeps the anchors and triple i in each option part. Join colors to everything outside their part. Join option vertices across distinct parts. The missing edges to the r anchors are arbitrary rows with at least one clean option in every triple. This is robust. Concatenating the t projected choices gives all r group choices on the U3750 graph with r anchors, r groups of three, k=2r and p there equal to r-1. Cross-filter edges needed in that graph are fixed constants, and the variable rows are identical. Thus B(1) >= 2r(r-1), giving E(1) >= Q-2+2r(r-1). This charges both terms against the same redesigned circuit.

A solver can compute the entire orbit once, then ask for a transversal separately with each forbidden color removed. Alternatively, on robust H it can prepare two differently colored solutions per filter and select one after seeing the trits. P=NP makes these searches polynomial. The additive term uses n^2 fresh raw matrix bits relative to H, and the explicit child example has 3r^2 row bits. Recharging those same coordinates in another application has no justification. Amplification beyond polynomial size and both oracle barriers remain open.
