# Half-clique with free padding edges and many simultaneous failures

24 December 2026. **Scoped unconditional results. P versus NP remains open.**

[U3744](visible_squares.md#u3744-defeat-bounded-common-neighborhood-tests) adds nonadjacent pairs to hide short common-neighborhood witnesses while retaining every smaller graph. Here the objective changes. How many new edges can be freely varied while preserving every smaller instance and recovering a witness by reading only the old coordinates? We obtain an exact answer for affine maps, rigidity at equality, and a constructive amplification of the [anchored-spoke adversary](anchored_spokes.md). Section 4 separates the uniform quantifier from this circuit bound.

## 1. Exact affine dimension

Use simple undirected graphs with one bit per edge. Half-clique YES search on $2k$ vertices accepts the membership vector of **any** clique of size at least $k$ and imposes no condition on NO outputs. Take $k\ge2$, $r\ge1$, $K=k+r$. Keep every old edge $X$ and add $2r$ vertices. The vector of cross edges and new internal edges is

$$
             b+L X+M y \qquad (\text{over }\mathbb F_2).
$$

The old edges are independent inputs. The noise $y$ ranges over all bit strings of its specified length, independently of $X$. Count dimension $d=\operatorname{rank}M$, so copies or redundant parameters do not help. For every $X,y$ require

1. a YES core extends to a YES graph,
2. every clique of size at least $K$ contains at least $k$ old vertices.

These conditions include NO preservation. There is no requirement to extend a particular old witness. The labels of the old vertices and the projection are fixed.

**Theorem 1.** The maximum possible dimension is
$$
             D=2kr+3\binom r2.
$$
For $k\ge3$, at equality the entire family of completions for each $X$ is, up to a fixed permutation of the new vertices, the following coordinate cube. Its description as a set is independent of $X$, even when its parametrization mixes $X$ and $y$.

* Make $r$ new anchors a clique, adjacent to every old vertex.
* Pair the anchors bijectively with the remaining $r$ new vertices. Keep the $r$ matched edges absent.
* All other new edges are free.

An old solution extends by all anchors. A clique takes at most one endpoint of each matched pair. The free edges number $2kr+r(r-1)+\binom r2=D$. U3744's fixed construction is one corner. The whole cube does not inherit its obstruction to short intersections.

### Upper bound

An information set of an affine space is a set of coordinates on which projection is bijective onto all strings of that length. Independent coordinate rows of a matrix parametrizing the space give such a set. In particular, a space on $m$ bits with all weights at least $w$ has dimension at most $m-w$, by zeroing an information set.

Order the $2k$ old vertices greedily. A cross row is its vector of $2r$ adjacencies to new vertices. At each step pick a row of maximum additional rank in the noise coefficients, modulo earlier rows. Call the increments $d_1,\ldots,d_{2k}$. They are nonincreasing since conditioning on more rows can only decrease a rank increment. After fixing attainable values of the preceding rows, the current row ranges over an affine space of dimension $d_j$. These dimensions are independent of $X$ and of the chosen values.

Every row by itself has rank at most $r$. Plant only one old $k$-clique containing that vertex, with all other old edges absent. Every clique of size at least $K$ in the extension must use all $k$ of those vertices and exactly $r$ new ones. Hence that row always has weight at least $r$. Put

$$
 \delta_j=r-d_j,\qquad s=\delta_1,\qquad
 \sigma=\sum_{j=1}^{2k}\delta_j .
$$

The deficits are nonnegative and nondecreasing. Now fix $X$ to have just the clique on the **first** $k$ rows. Keep this same graph for the rest of the upper bound.

Set an information set of the first row to zero. The resulting row's support $T$ has size $r+a$ with $0\le a\le s$. On rows $2,\ldots,k$, at least $r$ entries within $T$ must be one in every remaining completion, since the extension uses $r$ common new neighbors. Thus the dimension on $T$ in each of these rows is at most $a$. The dimension outside $T$ is at least $d_j-a$. Successively set independent outside coordinates to one, completing the row in any attainable way. At most $(r-a)-(d_j-a)=\delta_j$ outside entries and $a$ inside entries are missing. If $d_j<a$, the same bound on outside zeros is automatic. Complete the unused rows arbitrarily. The total number of missing edges from rows $2,\ldots,k$ to the new vertices is at most

$$
       Z=(k-1)s+\sum_{j=2}^k\delta_j \le \sigma .
$$

In fact $\sigma-Z=\sum_{j=k+1}^{2k}\delta_j-(k-2)s\ge2s$, and equality $Z=\sigma$ forces every deficit to vanish.

After fixing all cross rows let the remaining dimension in the $B=\binom{2r}2$ internal edges be $b_0=d-\sum_j d_j$. Let $b_T$ be the dimension projected inside $T$. Zeroing an information set inside $T$ must still permit an $r$-clique there. Thus $b_T\le\binom{|T|}2-\binom r2$.

**Use a different completion now.** Outside the induced graph on $T$, including the edges crossing its boundary, there are at least $b_0-b_T$ independent coordinates. Set them to one. This leaves at most
$$
 B-\binom{|T|}2-(b_0-b_T) \ \le\ B-\binom r2-b_0
$$
missing internal edges outside the induced graph. Inside $T$ retain one guaranteed $r$-clique, deleting the other $a$ vertices. This pays by vertices for the unknown internal edges. The two information-set choices do not have to agree.

Start with the last $k-1$ vertices of the planted clique and all $2r$ new vertices. After these $a$ deletions, delete one new endpoint per remaining missing edge. The survivors form a clique with only $k-1$ old vertices. At least $r$ new vertices in total must have been removed, since $k-1+2r-(r-1)=K$. Therefore
$$
 r\le Z+a+B-\binom r2-b_0
 \le \sigma+B-\binom r2-b_0 .
$$
Substitute $d=2kr-\sigma+b_0$ to get $d\le D$. Equality implies $\sigma=Z+a$. Since $\sigma-Z\ge2s$ and $a\le s$, this requires $s=a=0$ and hence $\sigma=0$.

There is a quantitative version. If $\tau=\sum_{j=k+1}^{2k}\delta_j$, then $\tau\ge\sigma/2$ and $\tau\ge ks$. Hence
$
 D-d\ge \sigma-Z-a\ge \tau-(k-1)s\ge\tau/k\ge\sigma/(2k).
$
This bounds lost cross rank, without asserting that every near-extremizer has a common anchor set.

## 2. Rigidity at equality

All cross rows now have rank $r$ and are jointly independent as row blocks, for any fixed core. Take any old $k$-set $S$ and put exactly its clique in the core. Zero an information set in one row of $S$. Its support has size exactly $r$. Every other row of $S$ must contain that support, and independence allows every one of its possible values in this comparison. The other rows therefore have exactly these $r$ coordinates fixed to one, and free remaining coordinates. Setting a second row to this minimum support forces the first row to have the same form.

The coordinates of zero noise slope in each row are fixed by $M$. Every pair of old vertices occurs together in an $S$. Consequently the same set $A$ of $r$ anchors works for every row. The argument holds on every old graph with a unique $k$-clique and no larger clique for the rows belonging to that clique. For $k\ge3$, a clique on $S$ alone stays unique on adding any one old edge outside its induced graph. For each row $i$ and each old edge $e$ we can choose $S$ containing $i$ but not both ends of $e$. Comparing the two graphs kills the coefficient of $e$ in every anchor entry of row $i$. Thus all old-to-anchor edges are constant one throughout.

Use the full $2kr$ remaining cross bits as independent coordinates, and independent coordinates of the internal fiber for the rest. This is an affine change of parameters after dropping redundant bits. For each of the unique-clique graphs just used, set the free cross vector to zero or any unit vector. Since $k\ge2$, only the anchors can jointly extend the old clique. This forces the entire anchor clique, for all remaining parameters. The zero and unit tests span the cross coordinates affinely. The old graphs just used span the old edge space by the single-edge comparisons. Hence the anchor clique is fixed throughout.

Set the free cross edges to one on one of these cores. The internal graph cannot contain an $(r+1)$-clique, by adjoining $k-1$ old clique vertices. The $B-\binom r2$ non-anchor-clique edges have rank $b_0=B-\binom r2-r$. Set **any** information set of this fiber to one. At most $r$ edges are missing. They must form a perfect matching, since fewer edges, or two sharing an endpoint, could be covered by at most $r-1$ vertices, leaving an $(r+1)$-clique. Each missing edge pairs an anchor with a nonanchor.

If a coordinate outside that information set had nonzero fiber slope, we could exchange it for one basis coordinate with nonzero coefficient in its expansion. This would give two perfect matchings differing by replacement of just one edge, an impossibility. Hence precisely the matched coordinates have zero fiber slope among these edges. Their positions depend only on the linear part. All other edges in this block are jointly free after conditioning on the cross edges.

Finally the matched edges remain absent on each unique-clique core when all free cross edges are one except possibly one. Otherwise set all independent internal bits to one. The anchors and the extra endpoint of a present matched edge join at least $k-1$ common old clique vertices. This is a forbidden witness. The all-one and single-flip assignments span the cross space, and the same old-edge comparisons eliminate dependence on $X$. This proves the rigidity claim. No rigidity assertion for $k=2$ is needed.

## 3. A family of errors through every padding

Use the coordinate construction of Theorem 1. Write $H(X,y)$ for the resulting graph with $D$ free padding bits. Let $C$ be a circuit on the **whole** larger input, with $t$ binary ANDs, arbitrary affine maps over $\mathbb F_2$, unlimited fan-out, and one output bit per vertex. It is required to return any large enough clique on YES inputs. No advice about its failures is given.

**Theorem 2.** For $k\ge4$ and $t<k^2-2$, for **every** specified $y_0$ we can construct in polynomial time in the explicit graph and circuit sizes

* a single YES core $X$ and a witnessing clique,
* an affine space of paddings through $y_0$, of dimension at least $\max(0,D-t-k-1)$,

such that the projected answer fails on $X$ for **every** padding in the space. In particular the full circuit fails on at least $2^D$ distinct YES graphs in the cube of extended inputs. For the count the core may depend on the padding.

**Proof.** Fix $y_0$ and keep the old outputs. The resulting circuit has at most $t$ ANDs. Apply the [anchored-spoke YES refuter](anchored_spokes.md#claim) to find an old failure with a known clique. This use requires its threshold for **any** clique of size at least $k$. Extend the known clique by the anchors.

Keep the failed core fixed. In topological order restrict the first operand of each AND to its value at $y_0$. On the current space it is affine because earlier products have become zero or an affine second operand. Each step costs at most one independent equation, preserves $y_0$, and permits unrestricted sharing. At the end the old outputs are affine. If they select fewer than $k$ old vertices, retain $k+1$ zero outputs. Otherwise retain two selected endpoints of one missing old edge. These constraints preserve failure and cost at most $k+1$ further equations. Gaussian elimination produces a basis. A valid full answer would project to a valid old one under Theorem 1, which proves the claim. Distinct $y_0$ yield distinct input graphs, regardless of coincidences between cores. The flats need not be disjoint.

For $k=r=8$ we have $K=16$, $D=212$. Through any prescribed padding, at most 61 ANDs imply at least 142 free dimensions of failure on **one** core. The entire set contains at least $2^{212}$ failed inputs among the 32-vertex graphs. This is a gain in failure multiplicity and structure. Applying the original bound directly at $K$ already forces $K^2-2$ ANDs for universal correctness, a better size threshold. No cost is multiplied by the number of errors.

## 4. A uniform test using many programs

Here is a direct way to distinguish failure of a method from failure of a general solver. It adapts the quantifier order of [U0664, CFA-4](sequential_handoffs/2026-12-06_CVE_CFA_clocked_finite_audit.md#cfa-4-finite-canonical-synthesis-converges-but-no-uniform-detection-of-convergence).

Take $r=k$. For fixed positive integers $p,c,h$ use a fixed deterministic universal interpreter. On each extended graph, run each binary program of length at most $\lfloor c\log_2 k\rfloor$ for at most $(k+2)^p$ interpreter steps. Include immutable data in the program length. Invalid answers and timeouts fail. Try every padding of weight at most $h$ and verify the full answer directly. Define a missed core to be a YES core on which every one of these runs fails.

**Proposition 3.** $\mathrm P\ne\mathrm{NP}$ if and only if for every fixed $p,c,h$ there are infinitely many $k$ admitting a missed core. Equivalently one can quantify over every fixed polynomial-time generator of a nonempty polynomial-length menu of paddings in place of the ball. Here the quantifier over menus is outside the infinitely-many-lengths quantifier. The padding menu may depend on the core.

**Proof.** There are fewer than $2k^c$ programs and at most $\sum_{j=0}^h\binom Dj$ paddings in the ball. Generating the graph, running the interpreter, checking a clique and taking its old part all cost polynomial time at these fixed exponents. If every sufficiently large YES core is covered, the common routine solves half-clique, using exhaustive search at finitely many exceptional lengths. A NO core cannot yield a verified answer. For completeness, a CLIQUE instance on $n$ vertices with target $a\ge1$ reduces to half-clique by adding $n-2a$ universal vertices forming a clique if $n\ge2a$, or $2a-n$ isolated vertices if $n<2a$. The new threshold in the two cases is $n-a$ or $a$ respectively. Trivial targets can be decided directly. Thus coverage gives $\mathrm P=\mathrm{NP}$ by [Karp's CLIQUE reduction](https://www2.seas.gwu.edu/~simhaweb/champalg/tsp/papers/KarpOriginal.pdf). Conversely under equality, prefix search for a clique supplies one fixed program handling every extended YES instance. Its code eventually fits and some fixed $p$ absorbs the time including universal simulation. The proof for a specified uniform menu is identical.

On a missed core, each candidate's Boolean success indicator as a function of $y$ is either identically zero or has multilinear degree greater than $h$. Indeed every coefficient of degree at most $h$ is the XOR of evaluations on subsets of its support, all zero. The indicator includes verification, not just the solver's raw outputs. Degree alone does not give a superpolynomial cost. Every fixed $h$ permits a polynomial list, while letting it grow invalidates this enumeration bound.

**Quantifier control.** Even on a simple promise the conclusion “every padding has some bad core” can coexist with two paddings solving every core. Take two different old graphs each consisting of one $k$-clique and isolated vertices. Label the two graphs by 0 and 1. Return the old clique and anchors if the first padding bit matches the graph label and return the empty set otherwise. Every padding has a failure and the menu with both first bits suffices. Theorem 2 alone cannot interchange these quantifiers. Proposition 3 is an equivalence, with no proof of the missing cores at arbitrary clocks.

## 5. Limits and checks

The fixed paired construction and error propagation concern ordinary adjacency bits. The maximum dimension concerns affine encodings that leave the core literal and every large witness projectable. Nonlinear embeddings and alternate decoders are outside the theorem. Even for $k=2,r=1$, besides the union of the two extremal coordinate cubes, two constant backgrounds also work. Join one new vertex to all old vertices, the other to none, and put an edge between the new vertices. The two choices account for 33 valid backgrounds versus 31 in the union. No old vertex completes that new edge to a triangle.

The counting and uniform enumeration arguments provide no nonrelativizing or nonalgebrizing separation. An arbitrary oracle operation has no binary-AND simulation guaranteed by these proofs. The equivalence in Section 4 uses ordinary half-clique completeness. Relativizing that completeness without changing the target would be unjustified. For comparison see [constructive gate elimination](https://arxiv.org/abs/2604.23958) and [Aaronson and Wigderson](https://www.scottaaronson.com/papers/alg.pdf).

[Python checks](check_affine_padding.py) enumerate all constant backgrounds at $(2,1)$ and $(2,2)$, all affine families of the former, the six extremal missing perfect matchings at $r=3$ with fixed anchors, and all 143,360 noise and candidate-set tests for the $(2,2)$ construction. A separate seeded check tests the affine restriction step on 96 shared circuits. The two constant-background counts are 33 and 25,954. These finite controls leave the general core-dependent case to the proof. No literature priority is claimed.
