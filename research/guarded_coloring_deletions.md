# Clause deletion and resolution on guarded graph coloring

**Scope.** Unconditional restricted lower bound and an exact circuit upper bound on the same deletion family. P versus NP remains open. The proof combines an existing resolution theorem with elementary restrictions. No priority claim.

## Construction and decision complexity

Fix q and k independently in {4,5,6}. Variables take values in [q]. Use vertex variables X and k−1 shared selector variables Z. For each tuple a in [q]^(k−1) choose a simple graph G_a on the same n vertices. For each edge uv in that graph include one clause

$$
(X_u\ne X_v)\ \lor\ \bigvee_{i=1}^{k-1}(Z_i\ne a_i).
$$

Width counts primitive disequalities in the finite-domain syntax. Boolean clauses below have different widths. Index clauses by the lexicographic order of (a,min(u,v),max(u,v)). A deletion mask has one presence bit per clause. There are B = q^(k−1) slices, a constant for each pair.

Setting Z=a disables all other slices. Thus SAT is exactly the OR of q-colorability over the surviving graphs. The explicit problem is NP-complete even with identical slices by replication of fixed-q graph coloring (reduce 3-coloring by adjoining a clique of q−3 universal vertices). A proposed coloring and selector can be checked in quadratic bit time by repeated scans with explicit vertex declarations. For general inputs a circuit can enumerate each selector and coloring, test active edges and OR the results. This upper bound costs O(B q^n n²) gates on adjacency bits. Nothing here requires that enumeration.

## Hard minimal instances

For each sufficiently large n there exists an uncolorable graph G with O(n) edges whose direct one-hot q-coloring CNF needs exp(Ω(n)) general resolution lines. Use [Beame et al., Theorem 1](https://homes.cs.washington.edu/~beame/papers/kcolor.pdf), with m = ceil(Dn) random edges and fixed sufficiently large D. Indeed each coloring makes at least (n/q−1)/(n−1) of vertex pairs monochromatic by Cauchy-Schwarz. For n ≥ 2q the probability that some coloring survives is at most

$$
q^n (1-1/(2q))^m=o(1)
$$

for D > 2q ln q, also for independent draws with duplicates removed. Intersect with the high probability resolution bound.

Delete edges while uncolorability persists, retaining the vertex set. The resulting H is edge-minimal. Every refutation of its direct encoding is valid for G since it only uses a subset of the axioms. Thus H retains the lower bound. This selection is existential. No efficient recognition or extraction is assumed.

Use H in every slice, or independently selected such critical graphs. Deleting any clause opens its slice to a proper coloring of the remaining edges. That coloring must violate the deleted edge. Hence the full instance is minimally UNSAT at the finite-domain clause level. Each clause has at least q(q−1) distinct witnesses violating only it, by permuting the common color of its endpoints and a second used color while keeping Z fixed.

Encode every variable by exactly-one bits with a positive domain clause and pairwise exclusions. For each displayed clause include one Boolean clause per color c,

$$
\neg x_{u,c}\lor\neg x_{v,c}\lor\bigvee_i\neg z_{i,a_i}.
$$

Fix a legal selector tuple in any resolution refutation. Satisfied clauses disappear and false literals drop out. A pivot fixed by the restriction can be bypassed using the surviving parent. For a free pivot resolve the surviving subclauses if both contain the pivot, otherwise retain the pivot-free subclause. Induction yields a refutation of the selected direct encoding with no more lines. Therefore resolution requires exp(Ω(n)) lines. For explicit binary indices the bit length N is O(n log n) at fixed q,k, giving exp(Ω(N/log N)), eventually above N^100. No Boolean clause minimality is claimed.

## Exact adversarial limit

Fix the full critical template with M clauses. On every presence vector b, including arbitrary simultaneous deletions,

$$
\operatorname{UNSAT}(b)=\bigwedge_{j=1}^M b_j .
$$

At all ones a deterministic bit-query adversary can defer any unqueried bit, so exactly M queries are necessary in the worst case. A balanced AND tree takes M−1 binary gates and depth ceil(log₂ M). Both are optimal for fan-in at most two by connectivity and the depth bound on input support. This circuit has a fixed template promise. It does not recognize arbitrary critical graphs.

Even witness generation on this promise admits polynomial nonuniform advice. Store one repair assignment per deleted clause, find the first absent bit and multiplex its assignment. With L = O((n+k) log q) witness bits this costs O(ML) advice bits and gates using prefix ANDs and one-hot selection. Report UNSAT if all bits are present. Constructing the repair table is not assumed cheap.

## Consequence for a separation attempt

Any general claim transferring this resolution bound to the deletion function fails, even for adaptive deletion orders. On variable templates, a proof must charge recognition or construction without assuming a solver explicitly performs either. Excluding polynomial resolution proofs does not exclude other proof systems. No oracle or algebraic-oracle separation follows.
