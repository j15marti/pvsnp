# Completion on affected triples in three-dimensional matching

## Model

Three parts have side m. A binary Boolean circuit on the dense availability tensor must output the incidence vector of some perfect matching on every feasible input. Impossible inputs have unrestricted outputs. Constants, signs, wires and fan-out are free. Each binary gate, including XOR, costs one. The results also apply after restricting a parent circuit to a full smaller instance.

Delete b gates and their r other downstream gates. Include direct output uses in the reachability calculation. Let F be the set of reachable output coordinates, h its size. Unaffected output wires are kept. On a feasible input their selected triples form a partial matching P extendible using F, since the original output was a witness. Let C_occ be the extra gate cost of computing, for each vertex touched by F, the OR of its selected outside coordinates. Computing these directly costs O(m³) in total by counting incidences. P, its occupancy, and all unaffected circuitry are paid once.

## U3468. Degree-two completion

If every vertex meets at most two triples of F, the b+r gates admit replacement by C_occ+O(h) gates.

**Proof.** Give each affected triple e a bit x_e and pin it to zero if unavailable. Write o_v for outside occupancy. For a vertex of affected degree one, pin its incident bit to 1−o_v. For degree two, impose x_e XOR x_f = 1−o_v and, when o_v=1, pin both bits to zero. These conditions say exactly that every touched vertex is covered once, assuming the outside assignment is a partial matching. Untouched vertices are already covered on every feasible input by extendibility.

Make a graph on F with one labelled edge per degree-two equation. Its topology is fixed for the cut. Choose one spanning tree per component, including isolated vertices. XOR the labels along tree paths from each root using one gate per tree edge. The resulting value at e gives x_e relative to its root. Each active unary pin requests a root bit. Choose root one if any active pin requests one, and zero otherwise. There are O(h) pins and graph edges because each triple has three incidences. On every feasible input the original witness solves the equations, so pins agree and all non-tree equations hold. With no active pins either root value works. Recover every x_e by XOR with its root. This counts all three orientations jointly and reconstructs a valid witness in O(h) gates beyond occupancy. The forest and its incidence indices use O(h log(m+h+2)) description bits. QED.

## U3469. Completion after fixing k affected bits

Let B be any fixed subset of F of size k such that F minus B satisfies the degree-two hypothesis. The replacement costs C_occ+O(2^k(h+1)) gates.

**Proof.** Hardwire all 2^k assignments on B. Per branch reject a selected unavailable triple, repeated vertex or conflict with outside occupancy. Update occupancy at touched vertices. Apply U3468 to the remaining variables. Because a guessed branch can fail on a feasible input, verify the proposed local assignment directly. For every originally touched vertex, check that outside occupancy plus the selected incident bits equals one, and check availability for every selected triple. Capped-at-two addition along the fixed incidence lists takes O(h+1) gates per branch. This includes vertices left with no unassigned incident triple. On feasible inputs some branch agrees on B with the original witness and succeeds. Choose the first successful branch by prefix flags and multiplex only affected outputs in O(2^k(h+1)) gates. Unaffected outputs remain shared. Hardwiring the branches is nonuniform and all their gates are included. QED.

## U3470. Consecutive-size gate accounting

Let S(n) be minimum dense witness size and I(n)=S(n)−n³. For n≥4 force a designated triple present and every incident competitor absent, leaving m=n−1. First replace the n³−m³ incident-coordinate output gates by their forced values. After any further safe preprocessing let R be the residual gate count and d=S(n)−(n³−m³)−R. For any cut above with explicit implementation cost L, I(n)−I(m) ≥ d+max(0,b+r−L).

**Proof.** Distinct output coordinates are distinct up to complement: a tensor consisting of a single matching can contain one specified edge and omit another (complete the first edge while avoiding the second), and another matching avoids both (a random matching contains each with probability 1/n²). No coordinate is a constant or signed input. Indeed bare matching tensors distinguish its value from every other coordinate and its complement, and from constants; complement of its own availability fails there too. Its own availability fails on a matching omitting that edge with the edge added: adding one edge cannot create a second matching, since distinct matchings differ by at least two removed edges. Thus the forced outputs have distinct source gates. Replace all by signed constants, including internal uses, by induction on the feasible residual domain. All smaller feasible tensors extend by the forced triple. The cut construction gives two valid implementations of size R and R−b−r+L. Bounding S(m) by their minimum and subtracting the output counts proves the claim. QED.

No bound here forces profitable cuts in arbitrary minimum circuits. The cumulative savings conjecture SP19 remains open.
