# Width at the output of an arbitrary signed circuit

December 23, 2026. Scoped unconditional bounds. No general running-time separation.

## 1. What changes from U3691

[U3690 and U3691, Sections 1–4](and_conflicts.md) give an exposed matching core, a maximal-NO distribution argument and a counterexample to charging an internal upward closure. Here only the final output is asserted. A refutation can reason backwards on any wires, forget assignments and reuse clauses. There is no required simulation of intermediate upward closures.

Let F be a nonconstant monotone function on m bits with minimum binary monotone size L. A fixed CNF A(x,z) represents F if for every x, some z satisfies A exactly when F(x)=1. This includes the local truth-table clauses of **any** signed fan-in-two circuit computing F together with a unit asserting its output. It also allows arbitrary nondeterministic witnesses. For a NO input y ask for a Resolution refutation of

    A(x,z) AND all units ¬x_i for which y_i=0.

The input x ranges over all subinputs of y. Monotonicity makes this formula unsatisfiable exactly on NO. If instead all x bits are pinned to y, ordinary wire evaluation already yields a width-three refutation for any such deterministic circuit. The difference is essential.

A catalogue may have many entries. More generally each entry need only have some extension satisfying its CNF on every minimal YES input. It may fail to refute some NOs. This allows different sound tests and extensions chosen after seeing y. The catalogue including the interpretation of its indices must be fixed before y. Only the zero units above are supplied automatically.

## 2. A common adversary and a quantitative bound

For large L set B=floor(sqrt(L)), epsilon=4(m+1)/B and assume epsilon<1. There is a distribution μ on maximal NOs under which **each** monotone circuit of size at most B accepting all YES rejects at most epsilon mass.

Indeed, otherwise finite minimax on rejection gives a mixture rejecting each maximal NO with probability greater than epsilon. Intersect floor(B/2) independent samples. The probability of any surviving maximal NO is at most 2^m exp(-epsilon floor(B/2)) < 1. One intersection computes F exactly by monotonicity and costs at most floor(B/2)(B+1) < L. This sharpens the constant-error choice in U3691. The distribution depends only on F.

For a CNF with at most V variables including x and a width cap w>=1, set

    Q(V,w) = (2V+1)^w,     D(V,w) = 10 Q(V,w)^4.

There are at most Q distinct clauses of width at most w by sorted padded literal lists, allowing tautologies and counting the empty clause. Initialize a bit for each clause from the fixed axioms and the missing-edge units. Run Q simultaneous rounds of closure under binary Resolution retaining only clauses within the cap. Each round ORs old bits with ANDs for applicable parent pairs. There are at most Q² pairs and V pivots per pair. Even counting all output ORs and carry bits this fits D gates over all rounds. Fixed axioms are hardwired constants. The empty-clause bit exactly detects existence of a width-w refutation, since each changing round adds a clause. This uses standard Resolution without weakening.

The detector is monotone in missing bits. Dualizing (swap AND/OR and constants and feed y) computes absence of refutation monotonically in y. It accepts every YES since a minimal YES below y supplies a model. Thus if D<=B, the chance of **any** width-w refutation is at most epsilon. Search time, proof length, reuse and the choice of inference order are unrestricted.

For entries j with different caps and sizes, if

    sum_j (D(V_j,w_j)+1) <= B,

the same epsilon bound holds for success of **any** entry by intersecting the duals. This allows arbitrary input-dependent expansion and contraction within the budget. For a fixed decoder of binary descriptions of length at most b, restrict to sound entries of at most V variables. Even noncomputable selection among these descriptions succeeds with probability at most epsilon whenever

    2^(b+1) (D(V,w)+1) <= B.

No algorithm for recognizing sound entries is used. A hash pointing into a fixed table counts as an index. If its interpretation depends on additional input-specific data the bound requires indexing that data too. It does not charge ordinary unrestricted program execution as an index.

## 3. Tight order for the clique family

Take r vertices, k=floor(r^(1/4)), m=binom(r,2). By [Błasiok and Meierhöfer](https://arxiv.org/abs/2501.09545), L >= r^(Ω(k)) since k² < r^(1-δ)/log r for δ=1/4 eventually. The fixed-exponent family is NP-complete by [U3690, Section 1](and_conflicts.md). Substituting its single-edge switches in a matching circuit gives a circuit on precisely these graph bits.

For each fixed polynomial bound V<=r^a, there is c_a>0 such that if

    b + w log2 r <= c_a k log2 r,

success probability is at most r^(-Ω(k)). In particular every fixed polynomial-size exact encoding needs width Ω(k) with probability at least 1-r^(-Ω(k)). The same μ works for every encoding, with the exceptional set allowed to depend on the encoding. For a fixed decoder one can cover all eligible widths using the largest allowed width for each description length and summing the budgets, reducing c_a if necessary. This is a joint description and width tradeoff, not a time bound.

**Matching upper bound for a fixed witness encoding.** Use k positions with variables p(i,v) selecting vertices. Require a nonempty selection per position via a binary OR tree with its root asserted and clauses ¬parent OR left OR right. For each pair of positions forbid equal choices by a binary clause and require the corresponding edge for distinct choices by a ternary clause. No uniqueness clauses are necessary. This polynomial CNF represents CLIQUE.

On a NO, for every tuple of k chosen vertices derive the clause negating that tuple by weakening a violated pair clause, resolving first with a missing-edge unit if needed. Given clauses negating each extension of a prefix of length j by one more vertex, let P be the disjunction of the j negated prefix selections. The clauses P OR ¬leaf imply P OR ¬parent by two resolutions with the tree clause, using width at most j+2. Resolve at the asserted root to obtain P. Descend from j=k-1 to zero. Width is at most k+1 for k>=3. Weakening can be removed by tracking subclauses: if a pivot is missing keep that parent's subclause, otherwise resolve the two subclauses. The empty conclusion is preserved. Hence the optimal worst-case order among fixed polynomial-size existential encodings is Θ(k), with constants depending on the polynomial budget. This upper bound need not hold for every solver circuit.

## 4. The polynomial-time control and the remaining obstruction

Apply Section 2 to perfect matching on even r vertices. [Cavalar, Göös, Riazanov, Sofronova and Sokolov](https://arxiv.org/abs/2507.16105) prove L >= 2^(r^Ω(1)). Perfect matching has deterministic polynomial-time algorithms, hence actual polynomial-size signed circuits. For some η>0 the very same output test on each such circuit needs width at least r^η except on mass at most exp(-r^η), decreasing η to absorb logarithms and constants. This holds even when the circuit itself directly solves the problem.

There is also an explicit bypass if an input-specific test can be supplied for free. On NO y use the clause requiring one edge outside y, split into a binary OR tree. It accepts all YES and refutes y by width-three propagation. Naming y takes m bits, a polynomial cost. Certifying that the clause is globally valid is a separate task.

Thus even a hard **output** refutation across almost the entire adversarial distribution coexists with efficient signed decision. No proof that every efficient decider yields narrow subinput refutations can hold for all monotone functions. The remaining question concerns computation on a fully specified input.

## 5. Scope and oracle audit

The minimax and finite closure calculations are combinatorial and remain valid for explicit CNFs regardless of who selected them. They supply no translation of an opaque oracle gate into a small explicit CNF. The monotone lower bounds concern ordinary AND/OR circuits. Neither those bounds nor this argument establishes a separation with oracle gates or an obstruction to algebraic oracle simulations. No nonrelativizing or nonalgebrizing separation follows. There is no priority claim for the saturation method. For related width games see [Atserias and Dalmau](https://www.sciencedirect.com/science/article/pii/S0022000007000876).
