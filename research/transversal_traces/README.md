# Negative inputs on a single accepting trace of three-dimensional matching

**Status.** Unconditional circuit tradeoff, entropy estimate, promise reduction and counterexample to a proposed transfer. No P versus NP separation or priority claim. See [executable checks](check.py) and [results](checks.txt).

**Question.** U3680 counts negative inputs anywhere in the output cone. U3679 counts them in a single trace on a bipartite restriction. Can a small circuit use only a sparse set on each individual three-dimensional input, rotating among many such sets? On almost every bare matching the answer is no, up to polylogarithmic factors. Even a polynomial-time relaxation has the same trace bound.

## 1. Problem and headline

Let $D_d$ decide perfect matching in a Boolean $d$ by $d$ by $d$ tensor. An edge is a triple with one vertex in each part. A bare matching $M$ has just $d$ present edges. Uniform $M$ means $(i,\sigma(i),\tau(i))$ for two independent uniform permutations. A missing triple is **transversal to M** if its three endpoints belong to three different matching edges. There are
$D=d(d-1)(d-2)$ such triples. This excludes all three pair-sharing layers.

Use fan-in two Boolean circuits in negation normal form (NNF), arbitrary sharing. Size $S$ includes leaves. The ordinary AND/OR/NOT model can supply both polarities at constant-factor cost. On a true input a trace keeps both children of a true AND and one true child of a true OR, starting from the output. Count distinct logical input positions reached negatively. Write $Z_M$ for the subset transversal to $M$ for a chosen trace. The same lower bound holds for the full negative set. These are logical leaf labels, not distinct NOT gates or memory cells.

**Theorem A.** For polynomial $S$, every fixed $\epsilon>0$ and every fixed $B>0$, for sufficiently large $d$,
$$
\Pr_M\left[\text{some accepting trace has } |Z_M|<
\frac{D}{(\log_2 d)^{5+\epsilon}}\right]\le d^{-B}.
$$
In fact a stronger tail appears below. This holds for circuits computing $D_d$ and for circuits deciding **fractional** perfect matching. Correctness on bare matchings alone would be insufficient. The circuit must be correct on all the indicated local restrictions. The theorem is a size-versus-trace tradeoff, not an assertion that polynomial-size circuits for $D_d$ exist.

**Theorem B.** For any rule for choosing accepting traces, including a randomized one, both the Shannon entropy of $Z_M$ and the entropy of the full negative support are $\Omega(d/(\log d)^{5+\epsilon})$ bits. After conditioning away an exceptional set of inputs of superpolynomially small probability the same order holds for min-entropy. This does not assert that a small program cannot generate the sets.

**Theorem C.** The circuit bound transports to an NP-complete template where every pair extends and a fixed fractional perfect matching is supplied. It applies to the logical free input after projection. A polynomial-time control on the core meets the same lower bounds. Thus neither these measures nor the entire restricted correctness test can separate P from NP.

## 2. A linear hypergraph of switches

Here linear means that two distinct triples have at most one common endpoint. Use the disjoint switches of [U3680, Theorem 4](../repair_polarity/README.md) with **all seven** triples per switch now independently variable. For an integer $t$ with $t+3t^2\le d$, use $t$ external vertices per part. For each matrix location $(i,j)$ let $(a,b,c)$ be the external triple $(i,j,i)$. Introduce three private vertices per part, locally numbered 0,1,2. Use these two lists:
$$
\begin{aligned}
\mathrm{on}:&\quad (0,0,0),\ (a,1,1),\ (1,b,2),\ (2,2,c),\\
\mathrm{off}:&\quad (0,1,2),\ (1,2,0),\ (2,0,1).
\end{aligned}
$$
The remaining vertices have disjoint fixed filler triples. The free hypergraph $H$ has $7t^2$ edges. It is linear by inspection within a switch, and different switches share only external vertices, of which each triple uses at most one. Fillers meet no switch.

Covering all private vertices forces one complete list. If $(0,0,0)$ is absent from the chosen matching, the zero vertices force the off list. Otherwise they block the off list, forcing all links. The on switches must form a permutation matrix. Thus the minimal YES inputs on $H$ form one orbit of $t!$ local matchings under column permutations, with $3t^2+t$ free edges present. The $h=4t^2-t$ absent free edges are **all transversal** to the resulting bare matching by linearity. No fixed zero or filler position contributes to $h$.

**Exact polynomial control.** Give absent edges weight zero. For fractional feasibility impose nonnegative weights summing to one at each vertex. Within a switch every private vertex gives an equation $u+v=1$ between an on and an off weight. The graph of these equations connects the seven weights: the central on edge meets all three off edges and each link meets an off edge. Hence the four on weights equal $x_{ij}$ and all off weights equal $1-x_{ij}$. The external constraints make $x$ doubly stochastic. A missing on edge forces zero, a missing off edge forces one. The support admits a perfect matching by Hall's theorem (unit row mass requires at least as many neighboring columns), and each entry forced to one is used. Thus fractional and integral decision agree on **every** subset of $H$, with fillers fixed, under every independent relabeling of the parts. This includes subgraphs with no feasible mode at a switch.

Fractional perfect matching of arbitrary tensors has a uniform polynomial-time algorithm by [rational linear programming](https://people.orie.cornell.edu/miketodd/or630/lec_22.pdf), hence polynomial-size NNFs by Boolean simulation. It needs no description of the hidden switches. This supplies the control used below.

## 3. Local monotone conversion and random embedding

Use the monotone matching theorem of [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1](https://arxiv.org/abs/2507.16105): monotone fan-in-two size $L(t)$ of ordinary bipartite perfect matching satisfies $\log_2 L(t)\ge t^{1/3-o(1)}$. The lower bound also applies to monotone size on $H$, by leaving only central switches variable and setting the six other entries to one. We need no lower bound for *unrestricted* matching circuits.

Fix any embedding and substitute the fixed bits, retaining the original DAG with constant leaves. For a particular negative set $Z$ among the free positions, form a monotone circuit by setting negative leaves in $Z$ true, other free negative leaves false and positive leaves in $Z$ false. This [U3679 erasure](../repair_polarity/README.md) is sound: the result at $x$ is bounded by the original output after zeroing the coordinates in $Z$, and the restricted decision function is monotone. Every accepting trace with precisely this free negative set survives.

If the erased circuit accepts a fraction $f>0$ of the $t!$ minima, OR together $\lceil (1+\ln(t!))/f\rceil$ independent column relabelings of it, including their private vertices. Expected missed minima are at most $e^{-1}$. Some collection covers every minimum. By monotonicity and soundness this computes the full restricted decision function. Projecting to the central switches gives
$$
 f\le\eta=\frac{(S+1)(1+\ln(t!))+1}{L(t)} .
$$
The extra slack covers integrality and OR gates. On a uniform local minimum the probability that *any* trace has at most $r$ free negatives is at most
$$
 A_r=\eta\sum_{j=0}^r{7t^2\choose j}.
$$

Now independently relabel the three parts uniformly and sample a uniform local minimum. The resulting global bare matching $M$ is uniform. Conditional on $M$, the embedding distribution is invariant under all permutations of its $d$ matched edges applied simultaneously in the three parts. This group is transitive on ordered triples of distinct matched edges. Consequently each transversal has conditional probability exactly $h/D$ of belonging to the free missing edges. Independence between those events is unnecessary.

For each $M$ fix a trace minimizing its global transversal count $z(M)$, breaking ties before seeing the embedding. It remains a trace with fixed leaves after restriction. Its conditional expected free count is $z(M)h/D$. Markov's inequality and the preceding union bound give the finite tradeoff
$$
\boxed{\Pr_M[z(M)\le r D/(2h)]\le 2 A_r.}
$$
Indeed on every such $M$ the chosen trace has at most $r$ free negatives with conditional probability at least one half. This order of choices is essential. A different minimizing trace for each embedding would not justify the expectation.

Write $u=\log_2 d$, choose $a=\min(\epsilon/4,1/4)$, $t=\lceil u^{3+a}\rceil$ and $r=\lceil u\rceil$. There is room for the embedding for large $d$. The log of the binomial sum is $O(u\log u)$ while $\log_2 L(t)\ge u^{1+a/3-o(1)}$. For polynomial $S$, including $S\le d^{100}$ or any larger fixed polynomial, $2A_r\le 2^{-u^{1+a/5}}$ eventually. Also $r/(2h)\ge u^{-5-\epsilon}$ eventually. This proves Theorem A. The constants need not be practical. For a specific finite size use the displayed tradeoff, not an exponent with its slack discarded.

## 4. Entropy of the identities of absent triples

For any fixed forbidden set $Z$ of size $z$ let $f_Z$ be the fraction of the $(d!)^2$ bare matchings avoiding it. For $d\ge 4$,
$$
 f_Z\le \prod_{r=3}^d\left(1-\frac{z(r-1)(r-2)}{d r^2(d-1)(d-2)}\right)
 \le \exp[-z/(16d^2)] .
$$
To prove this when $f_Z>0$, choose a uniform avoiding matching and independently order the first-part rows uniformly. Reveal the matching in that order. With $r$ rows left there are $r^2$ possible pairs before excluding forbidden positions. Given the entire matching, for each forbidden triple the probability its row is current is $1/d$. Its two target coordinates are supplied by at most two other rows. The chance that both are still available given its row is current is at least $(r-1)(r-2)/((d-1)(d-2))$. This uses the independent reveal order even though the matching is conditioned on avoidance.

By the chain rule, each conditional entropy is bounded in expectation by the expected log of the surviving pair count, hence by the log of its expectation by concavity. Subtract $2\log(d!)$ and exponentiate to get the product. For $r\ge3$ the factor $(r-1)(r-2)/r^2$ is at least $2/9$, giving the looser displayed exponential. All logs here can be natural with conversion to bits at the end.

On the good inputs in Theorem A every chosen set has size at least $D/u^{5+\epsilon}$ and is avoided by the input. Each individual set therefore has conditional probability at most $\exp[-D/(16d^2u^{5+\epsilon})]/\Pr[\text{good}]$. This gives the asserted conditional min-entropy. Unconditioned Shannon entropy is at least the good-input probability times that conditional Shannon entropy. The argument works separately for the full negative set, which also avoids $M$. It does not assert that the exceptional inputs have small point probabilities.

## 5. Hard instances with a common fractional witness

For each old index $i$ make a private copy $i'$ in each part. Include
$$
(i',i',i'),\quad(i',i,i),\quad(i,i',i),\quad(i,i,i').
$$
All original triples remain independently available. Weight each of these four new triples by one half, all original triples by zero. This covers every vertex fractionally, independent of the original input. Integrally, omitting the all-private triple would force the other three to cover the private vertices, which would cover old vertices twice. So every private triple is forced and the old tensor must have an integral matching.

Next apply [U3484, F26](../../latex/F26_projection_complete_2026-12-21/F26.tex). Add weights $2,-1,-1$ on three extra vertices per part, with all prior vertices of weight zero. Include triples touching the extras exactly when their weight sum is nonnegative. Every pair has an extension. Total vertex weight zero restricts any perfect matching to zero-sum triples, so the extras match separately with pattern $(2,-1,-1)$ and its permutations. There are eight choices (two assignments of negative vertices in each part). Extend the common fractional witness with one such fixed integral choice. Side length is $2d+3$. Both integral outcomes have the same supplied fractional witness. For example the four even-parity triples on two old indices give a fractional YES and an integral NO even before padding.

By [Karp's three-dimensional matching problem](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf) and this explicit projection, the padded decision language is NP-complete. It is enough to use the canonical indexed template and reject malformed encodings. The stronger promise with extra arbitrary legal instances inherits hardness. Project a padded solver back to the old free bits first; only negative occurrences of these logical bits count. Theorems A and B now apply on the padded image of uniform bare old matchings. These need not be minimal in the larger input universe.

The [U3678–U3680 compiler](../repair_polarity/README.md) then transports this subcube to each of the nine repair formats. Length is $\Theta(d^3\log d)$, since $q,k$ are fixed. Each old presence bit controls a single complemented field bit. Compose first to measure logical polarity. A polynomial circuit in physical length stays polynomial in $d$. The old transversal count is nearly linear in the number of free tensor bits up to logarithms. No physical workspace bound follows.

## 6. Trying to close the gap

**Forward solver.** Strip fixed padding on the canonical image. For an integral decision, choose an uncovered vertex of minimum remaining incidence and branch on an incident triple, deleting the three vertices. Memoize by the three residual vertex masks. Each state is correct by partitioning completions by the covering triple. There are at most $8^d$ states. Short-circuit on a success, reject isolated vertices and optionally prune fractionally infeasible states. A fixed-order version has the smaller $O(d^2{2d\choose d})$ gate upper bound from U3680. Neither bound is a lower bound. The checker implements the dynamic counting variant.

**Backward test.** Start with any proposed polynomial-size circuit and choose the hidden embedding only after fixing the circuit. Local correctness forces both trace bounds. But the polynomial circuit for fractional feasibility on the old tensor is correct on every tested subcube, even when relabelings are adversarial. On the padded image use that circuit on the old bits, not the constant fractional answer of the padded instance. It passes every test above and fails the old parity example. Therefore correctness on this entire test collection cannot force superpolynomial circuit size. Any next test must detect genuine integrality gaps or supply another independent obstruction. The same objection applies to multiplying these separate local tests if the control remains correct throughout.

Even the full negative-set identities have at most $2\log_2(d!)$ bits of entropy under a deterministic trace rule, since the input itself has this entropy. A circuit can share gates and reconstruct a trace without explicitly storing the set. A peak-memory or repeated-transfer charge needs an additional simultaneous decoding or regeneration argument. There is no Walsh, oracle or field-extension simulation that establishes a nonrelativizing or nonalgebrizing separation here. The leaf erasure proof requires ordinary Boolean semantics. No asymptotic time bound for all SAT solvers or improved Williams exponent follows.

## Replay and provenance

Run from this directory using Python 3.10 or later with assertions enabled.

~~~sh
python3 check.py > replay.txt
diff -u checks.txt replay.txt
~~~

The finite audit checks all 256 old side-two tensors under both padding steps, exact fractional weights, all 128 local mode patterns and all 256 products of four mode sets. It checks transversality for all switch minima through side six of the embedded bipartite problem, plus every two-position forbidden set for side four in the entropy product. Hashes identify the ordered test templates only. They have no role in soundness. No finite test verifies an asymptotic bound.

The proof builds on U3484 and U3678–U3680, linked above. The [one-defect flow study](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/flow-plateau/2026-11-25_2127_FP02_one_defect_repair.md) and the December 22 certificate-rate review motivated testing the proposed obstruction against a polynomial control rather than assuming a rate gap.
