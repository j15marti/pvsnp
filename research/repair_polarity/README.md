# One failed clause, long repair paths and negative inputs in matching circuits

**Status.** Unconditional reductions and restricted lower bounds. No separation of P from NP or claim of priority. The strongest circuit conclusion here concerns the *distinct negative input literals in every accepting trace on most permutation matrices*. It applies even to circuits with sharing. There is a polynomial algorithm for that very restriction.

## 1. A fixed width encoding for all nine pairs

Fix domain size $q$ and width $k$ independently in $\{4,5,6\}$. Write residues $0,\ldots,q-1$ for values $1,\ldots,q$. A row forbids one tuple on exactly $k$ **distinct** coordinates. Each literal $x\ne a$ (residue notation) is the single numerical comparison

$$
((X+q-1-a)\bmod q)>0,\qquad X=x+1.
$$

Every false comparison misses by exactly one. The numerical residual is the minimum integer slack needed on the comparison, not the amount the variable must move. The energy $E$ is the number of violated rows. All rows are explicit. Row multiplicity counts. The density is free.

To expand a shorter nonempty row choose enough distinct unused coordinates, for example the first available ones in coordinate order. Append a forbidden pattern on them in all possible ways. A true row produces no violation. A false row produces **exactly one** violation for every assignment. This preserves the entire energy function, costs a constant for fixed $q,k$, and adds no variables. The new coordinates can already be in use elsewhere.

### Blocks and coupling

Use $p=s^2$ blocks of $q$ coordinates, with $n=pq$. The seed is all zero residues. The only allowed local words are zero and the $q$ rotations

$$
W_r[j]=(r+j)\bmod q,\quad 0\le r,j<q .
$$

Forbid each illegal pair in positions 0 and 1. For each legal pair forbid each wrong value in each later position by a ternary row with that pair. Call a block active if its first pair differs from $(0,0)$, even for malformed words. A single anchor forbids $(0,0)$ at the first block.

Use the 8-regular Margulis–Gabber–Galil multigraph on $\mathbb Z_s^2$. Emit the four forward edges from $(a,b)$ to $(a+2b+t,b)$ and $(a,b+2a+t)$ for $t=0,1$, reducing modulo $s$. Count parallel edges and omit loops from cut tests. For each edge impose both directions of the following rule. If the source pair is zero, both target coordinates must be zero. Use a ternary forbidden tuple for each target position and nonzero value. A crossing edge contributes at least one violation. The adjacency bound $\lambda_2\le5\sqrt2$ and graph convention are in [Barak's expander notes, Construction 7.1 and Theorem 7.2](https://www.boazbarak.org/expandercourse/allnotes.pdf).

### Encoding constraints on the rotations

Forbid a tuple of at most three rotation values on distinct blocks by forbidding the all-ones tuple on the corresponding coordinates $j=(1-r)\bmod q$. Indeed $W_u[j]=1$ exactly for $u=r$. Such a constraint always passes at the seed. This encodes general domain values. In the Boolean specialization forbid all rotations other than 0 and 1 on data blocks. Forbid all nonzero rotations on any extra blocks used to round $p$ up to a square. All stated short rows are expanded as above.

**Theorem 1.** Even on these templates the decision problem is NP-complete. The seed has energy exactly 1. Every solution has Hamming distance $(q-1)p$ from it and total absolute movement $p q(q-1)/2$ in the original integer domain.

**Proof.** The anchor and connectivity force every block active. Legal active words are bijective with rotation values. Encode each clause of a Boolean 3-CNF by excluding its falsifying tuple, first discarding tautologies and collapsing repeated literals. Every Boolean solution has exactly one lift, including the pinned padding. This is a parsimonious polynomial reduction. Checking rows is polynomial. Only the anchor fails at the seed. Each rotation uses each value once. This proves the distance formulas. The Hamming radius is a mode of $\binom nh(q-1)^h$ by the consecutive-term ratio, but the number of valid words is much smaller. In particular there is no claim of uniform unit coordinate movement. In this specialization only two rotations per data block carry information. For a full $q$-valued application, equality of adjacent graph colors is excluded by $q$ binary forbidden tuples. For a reduction from 3-coloring join the source graph to a clique of size $q-3$. Every block in any colorable graph can take all $q$ rotations by globally permuting colors, provided the extra square-completion vertices are also free graph vertices. The distinct colors excluded by the clique explain the converse.

### A forward lower bound, including batched repairs

**Theorem 2.** Write $g=8-5\sqrt2$. For any trajectory from the seed to any solution changing at most $b\le p/6$ numerical coordinates per step,

$$
\max_t E(x_t)\ge 2gp/9,\qquad
\sum_t E(x_t)\ge gp^2/(27b).
$$

**Proof.** If $a$ blocks are active, apply the Laplacian quadratic form to their indicator minus its mean. The cut has at least $ga(1-a/p)$ edges, all charged even when local words are malformed. The active count goes from 0 to $p$ with jumps at most $b$. From its last visit below $p/3$ before first exceeding $2p/3$, there are at least $p/(3b)-1\ge p/(6b)$ intermediate visits to the closed middle third. Each costs at least $2gp/9$. This also bounds any repair restricted to an energy budget below that threshold. For fixed $q,k$ and linear source clause count the order is tight for paths with a known destination. Update coordinates in batches directly to that destination in $O(p/b)$ steps, each of energy $O(p)$.

The sum charges violated constraints along a path. It is **not** cumulative machine memory. An algorithm can keep only a compressed description or directly compute a target. Even the formula with no source constraints exhibits the barrier, with an immediate all-$W_0$ answer.

## 2. A decision circuit with one physical control bit per input

Use dense three-dimensional perfect matching of side $d$ with $d^3$ availability bits. [Karp, 1972](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf) gives the NP-complete source. Keep separate Boolean rotation blocks for selected triples and availability. Forbid selection without availability. Along each coordinate fiber incident to a fixed vertex (all $d^2$ triples containing that vertex), start a Boolean prefix at 0 and impose $z'=z+x$ over the integers, where $x$ is the next selection bit. Forbid inconsistent triples, specialize away the initial 0 and require the final 1. Thus exactly one incident triple is selected at each vertex. Prefix values are unique.

Take at least $k-1$ pinned blocks. For each availability bit $e$, add one full-width row forbidding $(1-e,1,\ldots,1)$ on coordinate zero of its availability block and coordinate one in each of $k-1$ different pins. At the seed all pins have zero there. In a solution they have one, forcing the availability value to equal $e$. In the fixed field encoding only the low bit of the first forbidden residue varies, with complemented polarity. This is an affine bit projection with no fan-out on the variable positions. All polarity statements below refer to **logical presence** after composing this projection.

There are $5d^3$ data blocks including prefix outputs. Round up with pins to the first square at least $5d^3+k-1$. The explicit bit length is $N=\Theta(d^3\log d)$ with fixed-width addresses. Every matching has one lift. Requiring that every cross-part pair extends to a triple still gives NP-hardness by the three-extra-vertices-per-part padding below, though this latter padding can introduce multiple matching witnesses.

**Solver and circuit.** On the known template read only the $d^3$ control fields. After assigning the first $i$ vertices of the first part, keep states $(B,C)$ of used vertices in the remaining parts, both of size $i$. Start with the empty pair. Send a state to $(B\cup\{j\},C\cup\{k\})$ if $j,k$ are free and the triple $(i,j,k)$ is present. OR incoming contributions. Induction gives the exact reachable states. The final full pair decides SAT. The circuit is monotone in logical presence and has at most $O(d^2\binom{2d}{d})$ binary gates by summing $\binom di^2$. A memoized solver can skip absent transitions, short circuit a success and keep only reachable states. This bound is an upper bound. On an arbitrary input verify the template before using the shortcut, or fall back to general search.

## 3. Working backward from a small circuit

The following arguments use [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1](https://arxiv.org/abs/2507.16105). Let $L(t)$ denote monotone fan-in-two circuit size for bipartite perfect matching on a $t$ by $t$ matrix. Their theorem gives $\log_2 L(t)\ge t^{1/3-o(1)}$. It applies to unrestricted Boolean circuits only *after* a valid monotone conversion.

Take an AND/OR/NOT circuit and propagate both polarities of every gate to obtain an NNF DAG of size $S$ with at most a constant factor increase, counting inputs too. Negations appear only at leaves. Allow all shared gates and any exact simplification. For a YES input, a trace starts at the output, keeps both successors of a true AND and chooses one true successor of a true OR. Its negative support is the set of distinct input indices reached as negative literals.

### A legal subcube, including on the pair-complete promise

On old vertices use just triples $(i,j,i)$ with availability $x_{ij}$. These implement bipartite matching. For the promise, reserve three extra vertices per part of weights $2,-1,-1$, giving old vertices weight zero. Retain the old tensor. Include any triple using a new vertex iff its weight sum is nonnegative. Any pair extends using a weight-two vertex. A perfect matching has total weight zero, so it can use only old triples or permutations of $(2,-1,-1)$. The new vertices can be covered separately by three such triples, one positive vertex per triple and the two negative vertices of each part used on its other two triples. Hence the subcube is legal on **every** matrix, and implements matching on $t=d-3$. This is the [repository U3484 (F26) padding](../../latex/F26_projection_complete_2026-12-21/F26.tex). Without the promise take $t=d$.

**Theorem 3 (trace bound and entropy).** Restrict and simplify first. For any NNF of size $S$ correct on this subcube, any prescribed set $Z$ of matrix positions, and a uniform random permutation matrix $P$,

$$
\Pr[\text{some accepting trace has negative support exactly }Z]
\le \frac{(S+1)(1+\ln(t!))+1}{L(t)}=:\eta.
$$

Consequently any rule for choosing an accepting trace has negative-support min-entropy at least $\log_2(1/\eta)$ when $\eta<1$. With polynomial $S$, for every fixed $0<\delta<1/3$, except on a fraction at most $2^{-t^{1/3-\delta}}$ for sufficiently large $t$, **every** accepting trace uses more than $t^{1/3-\delta}$ distinct negative matrix inputs. In particular this holds for size $N^{100}$.

**Proof.** For fixed $Z$, set all negative leaves in $Z$ to true and all other negative leaves to false. Set positive leaves in $Z$ to false and retain other positive inputs. The resulting monotone circuit $h_Z$ is sound. Its value is bounded by that of the original circuit at the input with all $Z$ bits erased, since remaining negative leaves were replaced by false. Matching is monotone. Every trace with negative support exactly $Z$ survives since no positive literal in that trace lies in $Z$.

If $h_Z$ accepts a fraction $f>0$ of the permutation matrices, take $\lceil(1+\ln(t!))/f\rceil$ independent column permutations of this circuit and OR the outputs. The expected number of missed permutation matrices is less than one. Some choice therefore covers all of them. Soundness and monotonicity give exact matching, as every YES contains a permutation. Counting gates proves the stated bound. The min-entropy assertion uses the largest point probability, even with randomized trace selection. Finally at most $(t^2+1)^{\lfloor t^{1/3-\delta}\rfloor}$ sets have the indicated small cardinality. The union bound and the strict exponent slack in $L(t)$ prove the tail. No random circuit or average-case decision hardness is assumed.

The distribution is on minimal YES matrices of the free subcube. Correctness is needed on the **whole** subcube. On the distribution alone a constant accepting circuit works. The entropy concerns a set defined by traces of the circuit, not a transcript that must be stored simultaneously.

## 4. An adversary choosing positions after seeing the circuit

**Theorem 4.** In any polynomial-size NNF family deciding side-$d$ three-dimensional matching, even with correctness required only on pair-complete tensors, the logical presence inputs that never appear negatively in the output cone have matching number at most $(\log d)^{6+o(1)}$. Their number is at most $3d^2(\log d)^{6+o(1)}$. This applies to a polynomial-size decision circuit for the compiled formulas by the single-field projection, with polarity taken after composition. It is a necessary condition, with no assumption that such a polynomial family exists.

**Proof.** Select a maximum disjoint set of $b$ triples with no negative occurrence. Put $t=\lfloor\sqrt{b/5}\rfloor$ and use $t^2$ selected triples as independent bits of a bipartite matching restriction. For sufficiently large $b$ there is room since $3t^2+t+3\le b\le d$. For each potential matrix edge $(i,j)$ the corresponding old external triple is $(i,j,i)$, with each index in its own part. Allocate a private set of three vertices per part numbered 0,1,2, with the chosen physical triple designated $(0,0,0)$ by independent relabeling in the three parts. External vertices are distinct from every gadget vertex.

For external endpoints $(a,b',c)$ the available internal choices are the variable $(0,0,0)$ and these six fixed triples:

$$
(a,1,1),\ (1,b',2),\ (2,2,c),\quad
(0,1,2),\ (1,2,0),\ (2,0,1).
$$

If the switch is unused, covering all three zero vertices forces the last three triples, covering every internal vertex. If used, they are blocked and the first three are mandatory. Thus the selected switches must form a bipartite perfect matching. Conversely one such matching completes every gadget. Cover unused old vertices by disjoint fixed triples, set all other old entries to zero, and reserve the final three per part for the promise padding. Every resulting tensor is legal.

Only inputs with no negative occurrence vary. Substitution gives a monotone circuit for matching, so $S\ge L(t)$ and $\log S\ge b^{1/6-o(1)}$ as $b$ grows. Polynomial $S$ yields the assertion. The $3b$ endpoints of a maximal matching hit every exceptional triple, proving the count. In contrast, every position must occur positively by embedding the single old pivotal triple there with other old vertices covered separately and the same three-vertex padding.

This counts input polarities, not distinct NOT gates. Fan-out and gate sharing remain allowed. Replacing $N^{100}$ by any fixed polynomial in Theorems 3 and 4 changes only lower order terms. A solver can dynamically simplify before the adversary chooses positions. The resulting circuit must still be correct across the promised varying inputs. Specializing separately to a known individual answer is outside this quantifier.

## 5. Attempted closure and countertests

* **A small circuit can cover the costly traces.** On the bipartite restriction alone, find a maximum matching by repeated alternating-path augmentation in polynomial time. A larger matching would give an augmenting path by symmetric difference. Unrolling the polynomial computation and keeping both gate polarities yields polynomial NNF size. Theorem 3 still holds. A tiny certificate listing just the present edges of a permutation is valid, while a *trace of a fixed small deterministic circuit correct everywhere* almost always needs many negative inputs. These are different resources.
* **Even the global polarity test has a polynomial control.** On bipartite matching itself the same disjoint-switch proof uses two private vertices per part per switch. With local labels 0,1, use the switch $(0,0)$, links $(a,1),(1,b')$, and fixed alternatives $(0,1),(1,0)$. The two zero vertices force the off pair unless the switch is used. This gives the same polylogarithmic exceptional matching number for polynomial NNFs of a problem in P.
* **Entropy is not a time multiplier.** A transcript from which the chosen negative set is decoded without further input has entropy at least the bound in Theorem 3. A self-delimiting such transcript has at least that expected bit length. A streaming generator can reread input or regenerate pieces. There is no proof that the set must occupy peak workspace, no independent charge at each nesting level, and no new SAT time-space exponent. The trace theorem does not apply to a nondeterministic witness checker substituted for a decision circuit.
* **Backward test.** For any family of allowed negative sets of cardinality $A$, their combined success probability on the permutation distribution is at most $A\eta$. Thus a polynomial-size circuit cannot use a subexponential-in-$t^{1/3-o(1)}$ catalogue (precisely, $\log A\le t^{1/3-\delta}$ suffices to exclude full coverage). A small program can implicitly generate a much larger catalogue. Bounding its size by the size of its generator would contradict the polynomial control above.
* **Scope.** The direct three-dimensional matching compiler has no SAT-to-dense-tensor near-linear claim. The proofs exploit the syntax of NNF and a concrete combinatorial restriction. Arbitrary oracle gates do not admit the erasure argument. This observation establishes neither a nonrelativizing separation nor a nonalgebrizing one. See [Aaronson and Wigderson](https://www.scottaaronson.com/papers/alg.pdf). An unrestricted circuit lower bound would be sufficient and stronger than required for a uniform separation.

## 6. Reproduction and lineage

Run with standard Python 3.10 or later, assertions enabled, in this directory.

~~~sh
python3 check.py > replay.csv
diff -u checks.csv replay.csv
python3 matching.py > replay.txt
diff -u matching.txt replay.txt
python3 matching.py --emit 2 4 4 0x81 > sample.txt
~~~

[check.py](check.py) checks every local word, all vertex cuts of sides 2 through 4, the nine physical streams in [checks.csv](checks.csv), switch signatures, all 256 side-two source tensors, their pair padding, and the bipartite routing gadget through side three. The CSV uses a nine-block two-data-block test, with bans on non-Boolean rotations and on the pair (1,1), controls (1,0), and seven zero-rotation pins. The seed fails once, the valid code passes and the deliberately invalid code (1,1) fails twice. Digest input is the ordered concatenation of byte pairs (zero-based coordinate, forbidden residue) for these small streams only. No proof uses collision resistance.

[matching.py](matching.py) emits actual dense matching templates in lexicographic order of input triples, least significant mask bit first. It checks all side-two inputs at the Boolean recurrence level, one full physical matching example, an independent polynomial solver on all bipartite inputs through side four, and a finite erasure sanity check on the exact-assignment DNF through side three. See [matching.txt](matching.txt). These finite tests do not certify the asymptotic circuit theorem.

This develops the earlier [guarded coloring](../guarded_coloring_deletions.md) and F26 tests in a different direction. Mask changes affect a single field, rather than deletions from a fixed minimally inconsistent formula. The [one-defect flow note](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/flow-plateau/2026-11-25_2127_FP02_one_defect_repair.md) motivated distinguishing uniform search from decision. The [U3677 Horn rate equivalence](../horn_certificate_rate.md) and the December 22 certificate-rate review motivated testing the proposed resource on an explicit polynomial control. No assumption of a vanishing solver rate enters these proofs.
