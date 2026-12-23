# One edge, a supplied coloring, and near-maximal repair distance

**Scope.** An unconditional NP-completeness reduction and an explicit-output lower bound. No time separation or claim of historical priority. This continues the [critical-chain analysis](critical_chain.md). Here the initial graph varies and the edit is a single designated edge.

## Statement

Fix any rational 0 < ε < 2/3. A polynomial map sends a 3-CNF formula to a simple graph G with N vertices, an explicit proper 3-coloring c, and a nonedge e with equal-colored endpoints. Even after insertion the maximum degree is at most four. The graph G+e is 3-colorable exactly when the formula is satisfiable. In that event **every** proper coloring d of G+e satisfies

$$
\min_{\pi\in S_3} |\{v:c(v)\ne\pi(d(v))\}| \ge (2/3-\varepsilon)N.
$$

The number of vertices is linear in the number of variables plus clauses for fixed ε. Thus one-edge feasibility with the initial coloring supplied is NP-complete (membership by checking the two colorings and edit). The reduction has the stated additional distance guarantee on YES outputs. No recognition of that guarantee is required. The coefficient is asymptotically optimal since a uniform permutation matches N/3 vertices in expectation. The guarantee concerns the supplied coloring, not every possible starting coloring. If a repair exists, that repair is itself a valid starting coloring.

## Switch

Use a triangle F,T,B as colors 0,1,2. Every Boolean variable and its negation are adjacent to each other and to B. Include a switch s. For clause (a OR b OR c) introduce fresh Boolean u,v and require

$$
NAE(a,b,u),\quad NAE(\neg u,c,v),\quad NAE(\neg v,\neg s,F).
$$

Each NAE relation is a fresh triangle with its three vertices respectively adjacent to the three inputs. A constant input triple leaves only two colors. Otherwise give one vertex opposite an F input color T, one opposite a T input color F, and the remaining vertex B. This is the standard [NAE triangle](https://courses.cs.washington.edu/courses/cse421/23au/lectures/lecture25-more-np.pdf).

The split identity NAE(x,y,rest) iff there exists w with NAE(x,y,w) and NAE(¬w,rest) follows because unequal x,y leave w free, while equal x,y force ¬w=x. Two splits give NAE(a,b,c,¬s,F), equivalent to the gated clause. Initially choose s=F and all original variables false. Complete the constant-size gadgets by local enumeration. Inserting the edge between s and F forces s=T and activates the formula. A satisfying assignment extends locally and any repaired coloring decodes by comparison with the palette.

## Degree and distance

Add y adjacent to F and s, and t adjacent to T and ¬s. Initially choose y=T,t=F. After activation necessarily y=t=B. Reserve three ordered pairs of signals

$$
(F,T),\qquad (s,y),\qquad (t,\neg s).
$$

To keep degree bounded, replace each core vertex by a tree of equal copies with one distinct leaf per incident edge, including the future switch edge, and one dedicated leaf per reserved signal occurrence. A split from one parent to two children uses two adjacent auxiliaries both joined to all three copies. They force equality and always extend equal copies. Internal copies have degree at most four and auxiliaries degree four. Use a lone vertex for one occurrence. An ordinary leaf has at most two equality edges and one external edge. This transformation takes linear size and preserves extensions in both directions. The new edge is between the dedicated ordinary leaves of s and F. The six reserved leaves are separate from these.

Let h count all vertices except the six reserved leaves. Choose L at least 3 and at least 2h/(9ε), rounded up. For each ordered pair use the two reserved leaves as positions 0 and 1 of a sequence of L vertices. Add edges between all positions at distance one or two **except** the pair (0,1). The core already forces these colors to differ on activated inputs and they differ in the supplied initial coloring. Position 2 is adjacent to both, forcing the third color. Later positions follow by induction. With this omission position 1 has at most two path neighbors and position 0 at most one. No extra transmission vertices are needed. The argument makes no assertion about other starting colorings.

Thus the three sequences start identically as (F,T,B) repeated, and end as its three cyclic shifts relative to the repaired palette. At every index the old colors agree and the new colors are all different. For every global color permutation exactly two of three positions change. Consequently at least 2L of N=h+3L vertices change. The chosen L ensures the claimed bound. Alternatively L=h²+3 gives a single polynomial reduction with a deficit of at most (2/3)h = O(√N) vertices from the universal ceiling.

## Parallel circuit and dynamic interpretation

The transition sequences require no SAT search. On the constructed inputs the new sequence color at index j of path i is (j+i) mod 3 in the normalized palette. For explicit output, O(L) wires suffice and the colors can be hardwired. For an indexed query a constant-state remainder automaton on the index uses O(log L) gates. A phase bit chooses old or new. This is a conditional description of the sequence region, not a feasibility oracle. It also works on the switch alone with no formula, giving examples with large distance and easy decisions.

On YES inputs given a satisfying assignment, the remaining witness extension takes O(h) bounded-fan-in gates for fixed wiring by local truth tables and equality copying. A fixed formula does not model a solver for varying formulas. A uniform algorithm reads the incidence list and routes the values, with explicit polynomial cost. Conversely decoding uses only the variable and palette colors. Hence a polynomial total-time algorithm for preprocessing and the edit would imply P=NP. Arbitrary preprocessing could tabulate all O(N²) possible edits and store one coloring per feasible edit with O(N³) color symbols. Charge construction separately. The distance result forces 2L changed cells only for in-place storage of one color per vertex, with global renaming allowed. It gives no such bound for pointer changes, implicit storage or circuit size.

[Finite gadget checks](one_edge_switch_check.py) cover the triangle, Boolean switch, equality splitter and all six renamings for L from 3 through 100. They do not constitute exhaustive testing of arbitrary graphs.
