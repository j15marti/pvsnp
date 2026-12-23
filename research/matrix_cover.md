# Sparse two-matrix covers with one switch per input

Unconditional reductions and restricted circuit bounds. No separation of P and NP or priority claim. [Local checks](matrix_checks.py) and [index](matrix_index.csv).

## Model

A fixed template has mandatory triples and optional triples. Its encoding has a fixed slot for each triple, including a Boolean activation bit. Disabled rows are ignored. On a triple (a,b,c) use rows a+b and b+c over GF(2), writing letters for coordinates. Their OR is NAE(a,b,c). COVER asks if the union of the active common row kernels is the entire Boolean cube. Its complement asks for a coloring. The switch convention matters for circuit bounds. A compacted list with data-dependent addresses need not be a projection.

## One-switch compilation

Take any bounded fan-in Boolean verifier of size s with q input bits and arbitrary existential certificate. Assume its existential acceptance function f is monotone increasing in the input. There is a fixed template of O(s+q) vertices and triples with q disjoint optional triples. Activating them by z gives

$$
\mathrm{COVER}(z)=1-f(\mathbf1-z).
$$

Every vertex occurs at most four times, every pair at most once, even with all switches active. In particular the entire matrix pair has no repeated XOR pair. The cost in a sparse list is O((s+q) log(s+q+2)) bits including indices. Unused witness wires may be dropped.

**Proof.** Guess input y as well as the certificate. Enforce the verifier on y by gate equivalences in CNF of width at most three and assert its output. Switch i adds the unit clause forcing y_i=0. Feasibility means some y at most 1-z is accepted, equivalent by monotonicity to f(1-z). This step works even with arbitrary internal negations.

Use a shared reference F interpreted as false by global color symmetry. For each logical bit a introduce a complement b by NAE(a,b,b). A clause of length one or two is NAE(literal,F,F) or NAE(literal,literal',F). A length-three clause (a,b,c) becomes NAE(a,b,u) and NAE(complement(u),c,F) for fresh u. If a=b=0 the first forces u=1 and hence c=1. If either is true take u=0. All occurrences, including repetitions and references, will have separate physical vertices.

Copy each logical symbol to its occurrences by a binary tree. An internal node and its children are the three terminals of a fresh Fano plane with its terminal line removed. The remaining six triples force the terminals equal. Indeed a proper coloring of all seven lines would have precisely seven same-color pairs since each pair occurs once, whereas every two-coloring has at least nine. Equal terminals extend by the opposite color on all four private vertices. Thus a symbol with h occurrences uses h-1 gadgets for h positive, with unshared leaves for every occurrence. A singleton uses just a leaf.

Each terminal costs two incidences per gadget, so an internal junction costs four, a leaf at most three and a private vertex three. Distinct gadgets meet in at most one vertex. An external triple might use two sibling leaves, but **no two terminals occur together in a retained line**. External triples are disjoint. This proves linearity and the degree bound. Unused optional leaves stay in the tree. No assumption about unique auxiliary colorings is needed.

## Two consequences

1. Take f to be perfect three-dimensional matching on a d by d by d tensor. Guess selected edges, check containment and exactly one selected edge per vertex. A prefix OR and a rejection of each collision with the preceding prefix implement each exact-one list in linear size. Total size O(d³), with d³ switches. Thus sparse COVER is coNP-complete by the complement of 3DM, and membership follows by guessing a coloring for noncoverage. This also works for ordinary lists by deleting inactive triples.
2. Take f to be k-CLIQUE on r vertices with k fixed per template. Guess vertices, forbid each selected nonedge and count to k using O(rk) unary threshold gates. Total size O(r²). With k=floor(r^(1/5)), any monotone AND/OR circuit deciding COVER on the switches has size at least r^Ω(k). Dualizing (swap AND/OR and constants) gives a monotone CLIQUE circuit. Apply [Cavalar, Kumar and Rossman, section 3](https://arxiv.org/abs/2012.03883). In terms of q switches this is exp(Ω(q^(1/10) log q)). This bound permits arbitrary sharing.

**Negative input count.** Even with arbitrary negations, normalize to fan-in two negation normal form by producing both polarities with constant overhead. For the clique template any polynomial-size circuit must use at least (r^(3/2)-r)/2 distinct switches negatively for sufficiently large r. In the dual circuit negative labels are preserved under dualization. If t labels occur negatively, regard them as edges of a graph. A random vertex ordering selects vertices earlier than all their neighbors, giving an independent set of size at least sum 1/(deg+1) ≥ r²/(2t+r) by Cauchy-Schwarz. Below the stated threshold retain floor(sqrt(r)) independent vertices and set all other graph edges to zero. The remaining circuit is monotone for CLIQUE with k about the retained dimension to the power 2/5. For this last exponent use the **Alon–Boppana** bound n^Ω(sqrt(k)) for k below n^(2/3-o(1)), as reviewed in the same paper. This contradicts polynomial size. More generally retaining floor(r^a) vertices works for each fixed 3/10 < a < 1, giving t ≥ (r^(2-a)-r)/2 for large r. For a separate template choose k=ceil((log₂ r)^2) and retain ceil((log₂ r)^4) vertices. The same Alon–Boppana bound is exp(Ω(log r log log r)), still superpolynomial in r. Thus t = Ω(q/(log q)^4). This counts global labels, not labels on one trace.

## Backward check and adversarial control

For 3DM, dualize a COVER circuit on switches. An accepting trace for a bare matching in the dual corresponds to a rejecting trace of COVER at the complementary switch assignment (both children at false OR, one false child at false AND). Negative labels stay negative. Conditional only on the [repository trace theorem A](transversal_traces/README.md), its bound therefore transfers verbatim to rejecting traces, with each negative label identifying one physical negated activation bit. No claim of an independent proof of theorem A.

The same compiler works with fractional matching feasibility, a monotone polynomial-time predicate by linear programming. Its dual has polynomial circuits and the same trace conclusion from theorem A. Hence this trace statistic alone cannot force superpolynomial size. Under P=NP the exact COVER circuit could use all q negative switch labels at linear leaf cost. Neither the global restriction nor the trace transfer bounds the cost of combining those labels beyond polynomial size. No nonrelativizing or nonalgebrizing separation follows.

The local tests exhaust the Fano extension relation and the NAE translations and check prefix logic to length seven. They do not numerically test asymptotic circuit bounds.
