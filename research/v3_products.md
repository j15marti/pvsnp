# OTR-345-v3: exact simultaneous repair with overlapping products

[Finite checks](check_v3_products.py). Extends the disjoint-pair benchmark of the framed OTR-345-v3 specification to arbitrary overlap and subproducts. No RP separation or literature priority claim.

## Exact framed instances

Take d input bits x. Let F be a family of subsets of [d] of size at least two, closed under taking subsets of size at least two. Require the witness to give all products x_A for A in F. Include sites for 0,1, the d inputs and every required product. Add a complementary site for each of these L=2+d+|F| sites, using mandatory three-bit 011 (inequality). All m=2L choice fields are 0000. Pin constants and inputs with 000 or 001. In increasing size order write each A as B union {j}. Use five-bit 10001 with S=x_j, sources A=0,C=1 (the constant sites), B and D both the site for x_B, and second selector the zero site. This computes x_j x_B. A singleton is an input site. Addresses here denote site numbers; unused fields use 1. With h_i mandatory checks of width i use counts (L+h_3,L+h_4,h_5). The all-zero choice fails all complement checks. Exactly one witness exists, of weight L. Only the last bits of the d input-pin opcodes vary. Thus a circuit on the actual fixed-length frames restricts to a circuit on x with no nonlinear overhead. Conversely a circuit on x can output every site by wiring and free affine operations on this family.

## Exact formula

Randomness selects an arbitrary deterministic XOR-AND circuit independently of x. At most q binary ANDs per seed, arbitrary sharing, free affine gates. For H a subfamily of F write i(H) for the number of subsets of [d] containing no member of H. Then the best worst-input probability of a complete valid repair is

$$P^*(F,q)=2^{-d}\max_{Q\subseteq F,\ |Q|\le q} i(F\setminus Q).$$

One may restrict Q to downward-closed subfamilies (ignoring singletons). In fact discard every member of Q containing an omitted member. Its removal changes no counted subset.

**Upper bound.** Fix a seed. On the set T of inputs where its repair is correct, all required monomial columns restricted to T lie in the span of affine columns and the q AND-output columns. Scan all squarefree monomials by increasing degree, then lexicographic order of incidence vectors, keeping a column if independent of those earlier on T. Exactly |T| columns survive since point indicators expand in these monomials. Their index family is downward closed: if A was skipped, multiply its earlier expansion by a monomial on B disjoint from A. Each resulting union precedes A union B, because overlap lowers degree and otherwise adding the common disjoint B preserves a lexicographic comparison at equal degree. Thus A union B is skipped too.

Let Q be the retained members of F. They are independent modulo the affine columns, so |Q|<=q. No retained set contains a member of F outside Q. Hence |T|<=i(F minus Q). Average over seeds on uniform inputs; some input has success no larger than the stated maximum.

**Attainment.** Choose a maximizing downward-closed Q. On a uniform random translate y=x XOR a compute the y-products in Q in increasing degree with one AND each. Assign zero to all omitted products. These guesses are jointly correct exactly when the support of y avoids all omitted sets. Expand each desired x-product using x=y XOR a. All subproducts are available, guessed, or affine. For a fixed seed this expansion is affine in the computed values, so arbitrary fan-out and XOR suffice. The triangular expansion with unit diagonal is invertible. Hence for each x the success probability is exactly the stated fraction. This uses the manuscript's free seed selection model. It does not bound the cost of building the translated circuit uniformly.

## Examples

For a matching of k edges this recovers (3/4)^(k-q) for q<=k. A star with k edges has probability 1/2+2^(-(k-q)-1) even at q=0. For a complete graph on d>=2 vertices write q=binom(a,2)+b with 0<=b<a, q<=binom(d,2). The avoiding sets are the cliques of the computed edge graph Q including empty and singleton sets. By the clique form of Kruskal-Katona, the colex graph (a-clique, one vertex with b neighbors if available, isolates) maximizes their count. The result is

$$P^*=(2^a+2^b+d-a-1)/2^d.$$

At d>=4 the exact half-success threshold is binom(d-1,2): this budget gives 2^(d-1)+1 successful translates, one fewer gate gives 2^(d-2)+2^(d-3)+1, strictly below half for d>=4. 

Reference for the clique extremum: [Po-Shen Loh, Application of Kruskal-Katona](https://www.math.cmu.edu/~lohp/h/notes.pdf#page=76).

## Memory and scope

If s arbitrary advice bits computed from x survive a cut and select a q-AND decoder still receiving x, union over the 2^s possible advice values bounds worst-input success by min(1,2^s P*). This permits arbitrary uncharged preparation and bounds average success under uniform x as well. If the whole computation is one circuit charge all ANDs and apply the exact theorem directly with no memory penalty.

For complete pairs, s+log2(max i(F minus Q)) >= d-1 is necessary for half success. This does not bound arbitrary clocked decoding by an information argument. The forced outputs are explicit sites, so their number cannot exceed the input frame length. The family has an efficient exact solver. Superpolynomial length would be paid in the frame if all growing-degree products were required. A transfer to implicit compulsory internal values remains open.

Checks compare the rank condition on all 65536 input subsets for each of four d=4 families and check the clique formula over every graph through six vertices.