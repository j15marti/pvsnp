# Exact cost of overlapping matching reductions with a prime remainder

Unconditional family theorem, not a separation. Uses the models of [U3743](visible_squares.md) and [U3748](matching_remainder.md). A crown in the complement consists of an independent set I whose open neighborhood matches into I. Taking I and deleting both sides is exact: a matching bounds any independent set's contribution there by |I|, and I extends every independent set outside both sides. See [crown reductions](https://web.cs.dal.ca/~nzeh/Teaching/4113/book/kernelization/crown_reduction/intro.html).

## Result

Write b=2k, k>=5, p=b+1. Let s be minimum AND count for outputting any clique of size at least k on YES graphs on b vertices. Use free affine maps, arbitrary sharing, no NO obligations. There is a fixed labeled affine family of half-clique instances on 3b+4+4p vertices with all b-vertex graphs as cores, with 2^p overlapping crowns per instance, and with minimum YES cost **exactly s+p**. This is complexity on the family, not an upper bound on unrestricted enlarged graphs. All independent parameter bits are readable from literal pins up to negation. The p+1 switch parameters are additional bits, not advice. Work in the complement, so witnesses are independent sets. Every listed edge is in this complement.

## A core without the join shortcut

Let F be the complement of the old graph. Keep its b vertices and add a clique Q of b+1 vertices. Each Q vertex sees all old vertices except a specified triple. Use all cyclic consecutive triples and one extra triple {0,2,4} on indices modulo b. Call the result C. An independent set meeting Q has size at most four. Therefore all independent sets of size at least k are entirely old.

Every nonempty independent set U in C has strictly more neighbors than members. For old-only U of size at most three, even one member sees at least b-3 new vertices. Larger old-only U sees all Q. A set meeting Q sees at least b other Q vertices. Thus no nonempty crown survives.

C is prime under modular decomposition. In its complement Q is independent with neighborhoods the distinct triples. Neither a nontrivial Q-only module nor an old-only one exists, since the cyclic triple incidences distinguish old vertices. For a mixed module with old part X, all triples touching X must belong to its Q part because outside triple vertices see no Q vertex. For each x in X the cyclic triples through x intersect only at x. Hence any old vertex outside X misses some triple vertex in the module and must miss all of them. No triple crosses X and its complement, forcing X to be the entire old set by cyclic connectivity. Then all Q vertices are included. Modules are invariant under complementation. This excludes the obvious join of U3748, not arbitrary recognition of the core.

## Overlapping reductions

Add independent anchors a_0,...,a_p and a hub h adjacent to every anchor and every core vertex. For each i=1,...,p add two disjoint edges with endpoints u_i^0,u_i^1 and v_i^0,v_i^1. Let x,y_1,...,y_p be independent bits. Add precisely these further edges:

* a_i to u_i^(1-x).
* If y_i=0, a_i to v_i^1.
* If y_i=1, u_i^0 to v_i^1 and u_i^1 to v_i^0.

With a_i taken, selecting one endpoint per edge forces labels x and x y_i. This is an affine input encoding: the product appears only in the forced witness. No other edges occur.

The order is (2b+1)+(p+1)+1+4p = 3b+4+4p. The half target is k+(p+1)+2p. For each subset S of the p indices take a_0, the anchors in S, and both selected endpoints per index in S. Its exact neighborhood consists of h and the opposite endpoints in those blocks. Match h to a_0 and each opposite endpoint to its partner. These are distinct crowns all sharing a_0 and h. The full reduction leaves exactly C with target k. After any partial reduction all remaining blocks can be completed independently. The reductions therefore coexist, even though they share a control and a matching edge.

## Exact cost under arbitrary redesign

Upper bound: take the old solver, all anchors, no hub or Q, and the indicated endpoint pairs. Only the p products x y_i cost extra.

Lower bound: use an old graph consisting of exactly one k-clique and isolated remaining vertices. The core independence number is exactly k. Every qualifying output must saturate the guard's bound of p+1 anchors plus 2p endpoints. The hub cannot occur since it excludes every anchor. All anchors are forced and all labels are forced. On this fixed core the p output coordinates for v_i^1 are x y_i. Thus their coefficient matrix on the entire circuit's AND vector has row rank p: unit squares in x,y_i give the p basis vectors after output projection.

A rank count alone cannot add p to s: the forced output equations may fail on cores with excess witnesses. Instead pivot on the y variables. Process the first remaining AND having a free y in either affine operand. Set that operand to zero by solving for one such y, substitute globally and drop the AND. All earlier products are independent of remaining free y variables, so the reconstruction is acyclic. Both x and every old bit remain literally free. The eliminated y can depend on the old graph, x, earlier products and surviving y bits. This always describes a valid member of the family.

If a free y_i remains but no AND sees any free y, the output difference under toggling y_i must be constant across backgrounds. On the fixed exact core above, the v_i^1 difference is zero at x=0 and one at x=1, regardless of reconstructed labels elsewhere. This is impossible. Thus p products are removed. Fix x arbitrarily. On every YES core the old projection is valid because the guard contributes at most p+1+2p and the core cannot use Q at target k. The remaining circuit costs at least s. This proves equality without assuming any identifiable subsolver or restricting circuit topology. The transformation is polynomial in the explicit circuit description. A stall gives four tests including an invalid answer, and any child error lifts by the saved substitutions.

## Simultaneous discrepancy accounting

On a fixed switch setting the old outputs satisfy U3743 on every planted t-residual, 2<=t<=k-2. Write D=binom(k,2)-binom(ceil(t/2),2). Its silent squares have a unique old witness and the core has independence number k there, so all guard answers are also forced and constant. Their D-2 dimensions are silent for the full output. The visible corner squares in that proof also have core independence number k, so their n_old-1=b-1 visible dimensions have zero guard projection. Finally choose an exact old k-clique containing T and vary x,y_i: the resulting p visible dimensions have zero old projection and independent v projections. Hence the combined internal rank is at least D+b-3+p on parameter squares. A parameter flip can change several adjacency pins. These are affine four-point tests, not necessarily unit squares in the enlarged adjacency encoding.

## Ceiling

All 2^p reductions admit one simultaneous solution using only p additional products. The exact rank increment in minimum AND cost depends on the number of forced products, not the number of reductions. Recursing this construction alone adds costs while increasing vertex count by more than a factor of seven at each step. Nothing here gives a superpolynomial lower bound, a uniform separation or an oracle-barrier escape.
