# GCR-7 | Witness tags, one-sided separators and a tight-budget obstruction

24 December 2026. Unconditional results on exposed Boolean inputs. No separation or priority claim.

## A cut with many positive cores

Let a circuit have free input features F(x), including raw core bits, and t independent tag bits v. XOR and constants are free. Count binary ANDs with unrestricted sharing. On a specified negative set Z every tag must give zero. On a chosen core a outside Z exactly one tag b must give one. There may be arbitrarily many other positive cores with arbitrary tag behavior. A retained baseline can be XORed back for free. These are decision tests. They need no UNSAT witness when Z consists of visibly incomplete subgraphs of one clique.

Write p(a,Z) for the minimum extra ANDs over F to output one at a and zero on Z, unrestricted elsewhere. For nonempty Z every correct circuit costs at least
$$t+p(a,Z).$$
In fact the minimum on the listed tests alone is exactly this amount. Restrict the core domain to Z together with a and apply [point extension](point_extension.md). The upper bound multiplies the optimal separator by the tag literals. This argument can use a different b for each a. It never computes a global witness selector.

More generally let B be the other accepted tags above a. If an affine flat through b avoids B at codimension c, substitute its affine parametrization and charge t-c+p(a,Z). For q total accepted tags at a one can take c at most floor(log2 q). Choose linear equations through b on the differences from b. Each nonzero difference is removed by half the forms. When there are competitors, the zero form removes none, so some form removes strictly more than half. The total count including b thus drops to at most floor(q/2) each step. For an explicit competitor list, conditional expectations over successive coefficient bits implement the greedy choice in polynomial time (or use the uniform nonzero form conditional on each prefix). Implicit enumeration may be expensive.

For a prefix with tag-dependent products one may first perform the [parallel-flat pivots](parallel_flats.md) through (a,b). Deduct the actual number of lost directions and use the resulting core features. If the lifted row at a is in the span of the negative rows through degree h+1, the point-extension algorithm extracts an actual error from any remaining circuit with at most live dimension plus h products. This is a sufficient test on a supplied cut.

## Working backward on half-clique

Use all graphs on n vertices, k=n/2 at least three and m=binom(k,2). For each k-set A let G_A consist of exactly its clique edges E_A. Let Z be all graphs without a k-clique. With raw graph bits only,
$$p(G_A,Z)=m-1.$$
The product of those m edge bits suffices. On subgraphs of G_A only the full graph accepts, giving degree m and hence the lower bound. Thus for any positive graph a, verifying one contained clique already upper bounds p(a,Z) by m-1. Degree-m lifted rows can never force a dependence of a positive row on negative rows, even with more free features. The clique product itself separates them. This rules out increasing the slack of this particular cut test past the witness cost.

**Rigidity at equality.** A single one-sided separator zero on Z with at most m-1 products can accept at most one G_A. If it accepts one, it is exactly the corresponding clique product everywhere.

Proof. Every coefficient of the multilinear polynomial indexed by a nonclique-containing edge set vanishes by subset inversion, since every subgraph is negative. Degree is at most m. Thus only degree-m clique monomials remain, with coefficients equal to the answers on the minimal graphs.

In the square-zero graded algebra over GF(2) (variables square to zero), the top degree m part of a circuit with m-1 products has a nonzero linear annihilator if the part is nonzero. Replace its first product by a formal input y. The remaining m-2 products give degree at most m-1. Only terms y times degree m-2 can reach m on substitution. The top part is therefore divisible in the graded algebra by the linear part of the first operand. That part is nonzero and squares to zero. This graded calculation is valid because repeated Boolean variables lower total degree on multilinear reduction. The degree bound itself follows by the same first-product induction starting with affine circuits.

For two different cliques their edge sets differ by at least k-1 edges in each direction. Hence adding one missing edge to each cannot give the same monomial. A linear annihilator must be supported inside every selected clique. This alone allows shared edges. To finish, factor out the intersection using the following stronger fact.

**Top-degree factorization.** For s products the homogeneous part of degree s+1 is zero or a product of s+1 linear forms in the square-zero algebra. Induct on s, starting with degree one. After replacing the first product by y, the degree-s part factors by induction. If no factor involves y the desired part is zero. Otherwise add a factor containing y to each other factor containing y. This preserves the product because the chosen factor squares to zero. The coefficient of y is now a product of s-1 forms. Substitute the two linear parts of the first AND to finish. Any nonzero product of m forms requires m independent forms (a dependence makes the product zero), all annihilating the product. The common edge intersection of two distinct cliques has dimension less than m, a contradiction. This proves rigidity.

**Sharing across many outputs.** If a single DAG exports L one-sided separators whose evaluation matrix on minimal graphs has rank L, it uses at least m-2+L products. Restrict the outputs to the degree-m coefficient layer, where their rank is L by subset inversion even for higher degree. The first m-2 gates contribute zero to this layer. Each later gate contributes at most one dimension. The premise requires simultaneous outputs. An OR decision alone has only one row.

## A compact witness-dependent decision with no late-input assumption

Let v be t tag bits and label every k-set A with a public t-bit string b(A). Ask whether some clique A has v=b(A). Labels can be computed from the witness, e.g. its incidence vector or a projection. Use polynomially computable labels for polynomial verification. GCR-7 can express these tests by Boolean menus and gate constraints with affine exposed inputs. This variant need not be NP-complete for every label map.

Every exact circuit for this single decision on all graph and tag inputs needs at least **m+t ANDs**, including arbitrary early mixing. Indeed all coefficients with fewer than m graph edges vanish by the negative-subgraph argument, for every tag monomial. For graph degree m, each clique contributes its tag point indicator, whose full tag coefficient is one. If total degree exceeds m+t the ordinary degree bound suffices. Otherwise a circuit with m+t-1 products would have factored top form. Extracting the coefficient of all t tags preserves factorization by the same one-variable elimination above. It gives the sum of all clique monomials, impossible by rigidity. This includes t=0. Equivalently, if a proposed small circuit agrees on all negatives and all minimal graph fibers, the same contradiction follows, regardless of its answers on larger positive graphs.

This is a linear lower bound in the exposed input count. Enormous simultaneous rank can coexist with easy indexed evaluation. With full incidence labels the verifier checks tag weight and the selected edges directly in O(n²) Boolean gates. Constant labels retain NP-completeness and cost at most the ordinary decision plus t products. Repeated tags therefore supply no multiplicative recurrence. An unrestricted transfer must control sharing across implicit witnesses without demanding all separator outputs. The algebraic proof establishes no oracle or algebrization escape.

Checks: all 241 unordered pairs of triangles on 3 through 6 vertices had disjoint single-edge extension sets. This small combinatorial check is supplementary. Background: [Find and Boyar](https://arxiv.org/abs/1407.6169), [gate elimination limits](https://doi.org/10.1016/j.jcss.2018.04.005), [previous reversible edits](reversible_guard.md).
