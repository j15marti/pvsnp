# GCR-7 | Two versus three choices on the NO side

Scoped unconditional results. Use n positions and one compatibility bit per pair of values at distinct positions. Unary restrictions may also be explicit. A witness picks one allowed value per position and checks every pair. Boolean pins are exposed affinely. Count the number of affine subspaces of the input cube needed to cover all NO inputs, with no YES inside a member. Equations may mix every input. Overlap is free. This measures a cover, not circuit size.

## Two choices

Each absent compatibility gives a binary clause forbidding that pair, hence two implications. Unary exclusions give unit clauses. UNSAT is equivalent to a literal and its negation reaching one another in the implication graph. Two simple directed paths use at most 4n-2 arcs. Fixing the corresponding compatibility pins to zero certifies NO throughout a coordinate subcube. There are at most $2^{O(n\log n)}$ path pairs (use the canonical clause per arc). Thus O(n log n) bits index such a NO cover. This is a direct use of the classical [2-SAT criterion](https://www.imada.sdu.dk/u/jbj/DM209/2012lecnotes.pdf).

## Three choices

Take two chains of p positions named R and C and a copy C' of C. Use three values L,P,R with successive pairs LL, LP, PR, RR. Forbid R at the start and L at the end. Each chain has exactly one P at any desired position (take p at least two). Pin C' pointwise equal to C. Between row i and column j allow PP according to bit x_ij. Between row i and copy j use y_ij. All remaining cross pairs are allowed. For m=p² the answer is
$$
\bigvee_{i,j}(x_{ij}\land y_{ij}).
$$
This is an affine restriction of the ternary template. With no unary pins one additional position implements all unary restrictions by ignoring its own value in those pair tests. General three-choice compatibility includes graph 3-coloring by forbidding equal colors along edges.

The NO set is the m-fold product of the three allowed bit pairs 00,01,10. Every affine flat contained in it projects in each pair to an affine set of size at most two. Conversely every two-element subset of the three symbols is an affine line. Enlarging each projection to such a line and taking their product preserves soundness. Thus even arbitrary dense affine mixing yields exactly the cover number by binary boxes, equivalently total domination in the direct product of m copies of K3 (a box excludes one symbol per coordinate). See [related graph literature](https://www.sciencedirect.com/science/article/pii/S0166218X20303292).

Each member covers at most $2^m$ points. At least $(3/2)^m$ are needed. Independent uniform boxes cover any given point with probability $(2/3)^m$, so the ceiling of $(1+m\ln 3)(3/2)^m$ boxes suffices by a union bound. For uniform NO inputs, L sound flats succeed with probability at most $L(2/3)^m$. After excluding E points the same count gives a fresh uncovered NO whenever $L2^m+|E|<3^m$. An explicit list admits a constructive search by fixing one symbol at a time to retain positive uncovered count as bounded by total completions minus the sum of box completions and excluded completions. Counts are products of local sizes. This takes polynomial time in the explicit list size. A flat claiming soundness can be checked by testing each projection for 11 and lifting any violation by linear algebra.

Projection of an affine solution set with auxiliary bits is affine. Hence one affine verification system per binary advice string requires at least $m\log_2(3/2)$ advice bits. For general ternary compatibility the logarithm of the NO cover number is thus Theta(n²), by the singleton upper bound and padding. The quantitative gap versus binary concerns this certificate format.

## Recombining arbitrary retained features

Let M retained Boolean features of x include all x pins. Grant arbitrary separate functions of y, allow free affine mixing, then t additional binary ANDs. The NO matrix is the tensor power of the invertible binary matrix with rows 11 and 10. Its rank is $2^m$. The final polynomial in formal features has degree at most t+1, by replacing the first product by a fresh bit, inducting, then substituting back. Group by x monomial. Positive-degree y terms use at most t x features. Pure x terms contribute one column direction. Hence
$$
2^m\le 1+\sum_{j=0}^t\binom Mj.
$$
This holds for YES as well by free complementation. Polynomial M forces $t=\Omega(m/\log m)$. A stronger communication argument gives a linear bound regardless of M. For each AND exchange one bit for each affine operand (Alice sends her x contribution to Bob, who knows earlier gate outputs), then one final output contribution. Each transcript with Bob's final answer appended is a monochromatic rectangle. Rank gives $2t+2\ge m$. This proves Theta(m) recombination with unlimited separate preprocessing. It also applies across multiple alternating stages whenever the total number of products outside the two original local banks is charged. If a retained wire depends jointly on x and y, its production cannot be silently treated as local.

## Global circuit and error extraction

NO is $\prod_i(1+x_i y_i)$, of degree 2m, so exactly 2m-1 ANDs are necessary and sufficient with all preprocessing charged, regardless of sharing. The exponential cover is implicit in this small circuit. The affine-cover gap cannot by itself yield general circuit hardness.

Efficient error search here concerns explicit lists of affine regions. The degree lower bound for arbitrary circuits alone gives existence of an error.

No separation or oracle-barrier escape follows.
