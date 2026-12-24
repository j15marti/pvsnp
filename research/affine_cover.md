# Adaptive affine exclusions for the fixed timeout tableau

24 December 2026. **P versus NP remains open.** The finite search theorem and its examples are unconditional. The application gives a necessary condition under equality. It does not establish a low-dimensional cover on the designated machine.

## 1. The search theorem

Let $X$ be a nonempty affine space over $\mathbb F_2$ and let $\mathcal A$ be a finite family of affine flats covering $X$. Each flat is specified inside $X$ by at most $w$ affine equations. An input is a point of $X$. The task is to name a flat containing it, using binary parity queries.

For $x\in X$ write $I(x)=\{A\in\mathcal A:x\in A\}$. Write $d$ for the VC dimension of the family of sets $I(x)$ on the ground set $\mathcal A$ (the dual VC dimension of the cover). Thus $k$ selected flats are shattered if every one of their $2^k$ membership patterns occurs. This parameter can be much smaller than the number of flats through a point.

**Lemma 1 (private directions).** Flats $A_1,\ldots,A_k$ are shattered precisely when they have a common point $x$ and for each $i$ there is a point $x_i$ in all the others but outside $A_i$.

*Proof.* Necessity uses the all-in and the single-omission patterns. Put $v_i=x_i-x$. For a set $T$ of omissions take $x+\sum_{i\in T}v_i$. In the equations of $A_j$ every direction except $v_j$ vanishes, and $v_j$ changes at least one answer. This realizes exactly those omissions. The directions are independent by the same test. This works on any nonempty transcript flat as well. $\square$

**Theorem 2.** There is a deterministic protocol using at most $w$ adaptive batches and at most

$$
d\,w(w+1)/2
$$

binary queries on each path. Every query can be an equation from an original flat. No enumeration cost or circuit bound is asserted by this finite statement.

*Proof.* Work inside the current nonempty transcript flat $Y$. Discard flats missing $Y$. Stop if one contains $Y$. Otherwise let $r\ge1$ be the largest remaining codimension inside $Y$. For each flat of codimension $r$ use its space of normal forms on the direction space of $Y$, equivalently its linear parts modulo the forms fixed by the transcript. Greedily collect a maximal list of these spaces whose sum is direct. This requires disjointness from the **whole accumulated span** at each addition.

If there are $k$ members, their combined map of $kr$ independent forms on $Y$ is onto. Setting their respective basis values to the required values or flipping one coordinate separately in each block realizes all membership patterns. Hence $k\le d$. Query the $kr$ original basis equations in one batch. Every previous rank-$r$ space meets the queried span in positive dimension, by maximality. On each nonempty child its flat disappears or has rank at most $r-1$. Lower ranks cannot increase. Coverage persists, so summing $dr$ proves the claim. If $d=0$ a member already covers the domain. $\square$

**A stronger local version.** At a node it suffices to find at most $b$ original forms whose span modulo the transcript meets every current maximum-rank space nontrivially. This gives $bw$ queries if such batches are available throughout. The package of spaces need not have a common basis. A sufficient static bound for Theorem 2 is maximum point multiplicity, since shattering includes the all-in pattern.

## 2. What changes quantitatively

With $m=2^a$ data bits $x$ and an $a$-bit address $u$, use the flats $u=i,\ x_i=c$ for all $i,c$. These partition the input space. The width is $a+1$ and $d=1$. Asking the address and then the selected bit suffices. Any **one fixed** batch of affine queries identifying a member needs rank $m+a$. A kernel vector changing the address changes the name everywhere. A nonzero data-only kernel vector changes the name at an address of a changed bit. Thus the kernel must be zero. This separates search protocols for the specified family, not minimum proof sizes or arbitrary alternative exclusions.

Large overlap can persist without redundant flats. On $2t$ bits take all events fixing $t$ specified bits to one and all events fixing $t+1$ specified bits to zero. These cover by Hamming weight. Each is necessary, witnessed by setting exactly the specified ones or exactly the specified zeros. At all ones the multiplicity is $\binom{2t}{t}$, yet $d\le 2t$ by counting points. One can place a copy of this cover in the data block selected by an address. Distinct addresses give disjoint flats, so a shattered family lies in one block and the same dimension bound holds.

## 3. Applying the bound without a free strategy circuit

Use the deterministic alternative of [U3671, Section 9](../latex/Counterexamples/Counterexamples.tex), [historical rows, Sections 1–2](../latex/History_U3671/History.tex) and [U3700](history_jobs.md). In particular $G$ consists of the completed region's initial pins and definitions, excluding the unit $z=1$. The actual $D$, its training, proof printer, doubling loop, final SAT call, external cutoff, return and latch are unchanged. Let $H=2^{cn}$ be the physical horizon. We import the stated timing and layout results.

Take $X$ to be the **raw** wire assignments with $z=0$. Do not impose $G$ when measuring coverage or dimension.

A circuit of description length at most $s$ decodes names of at most $s$ bits into padding or a list of at most $w\le s$ affine equalities on existing wires. Include the offsets, coefficient-access circuits, address fields and unary budgets in the cost. Keep a name only if a private historical fragment from $G$ proves the negation of the conjunction within description and local-response budgets $s$ and at most $H^2$ ranks. The certified event inside $X$ is the intersection of its conjunction with $X$. Empty intersections can be ignored. Equations may include the bad guard. There is no other source of facts.

**Theorem 3 (conditional obstruction).** Assume $\mathrm P=\mathrm{NP}$. For some $\epsilon>0$ and all sufficiently large $n$, every such family covering $X$ satisfies

$$
n+s+d\ \ge\ 2^{\epsilon n}.
$$

In particular, when $s$ is subexponential, there must be exponentially many certified exclusions that can be independently switched on one affine cube of raw bad assignments. This does not assert independence on satisfying histories.

*Proof.* Checking a candidate fragment is one fixed polynomial-hierarchy predicate by the historical-row fiber test. Existence of a fragment adds one existential block. Equality of densely represented linear forms is tested universally by column. For any list of polynomially many forms, rank at least $j$ has a witness of $j$ column indices and a rank check on the resulting short matrix. Consistency uses augmented rank. Relative ranks use the difference of the stacked and transcript ranks. All these predicates have fixed quantifier complexity, with budgets supplied in unary.

Under equality we can therefore implement the following **individual** operations in polynomial time in the description and current transcript length.

1. Decide whether any certified flat contains the transcript, and if so retrieve its name and a proof by prefix search.
2. Find the highest compatible residual rank by testing candidate ranks. Find a compatible certified member of that rank adding all $r$ directions to the current span if one exists, again by prefix search. Pick basis rows by greedy rank tests.

Repeat the second operation until maximal, then query the batch. Bound the loop by $d$ additions and one final test, using a supplied upper bound on $d$. Theorem 2 justifies this bound on all real branches. There are polynomially many calls in $n+s+d$. The query to each fixed decision procedure contains the actual transcript and a list of selected forms. It never embeds the circuit computing the previous answer. This avoids iterated increases in the polynomial degree. No algorithm for finding $d$ or verifying coverage is needed. Both are hypotheses for building a witness to the existing proof test.

Here are details of the proof indexing. Pool private fragments at their original ranks by full tuples of name, proof string, rank and slot, replacing rejected tuples by true rows as in U3700. A single polynomial-size circuit suffices under equality. For each possible answer prefix at a batch boundary, replay the polynomial-time deterministic policy from its answers. Use fixed padded batch lengths with zeros in unused places. Unreachable codes, inconsistent transcripts and descendants of stopped nodes receive true rows. At a live node put the negation of its transcript, including the guard $z=0$. Process depths $w,w-1,\ldots,0$ in that order. At a leaf the transcript forces the cited private conclusion to fail. At an internal node probe the whole next batch before seeing any answer. Each nonempty failing fiber then falsifies its child's row. The root is $z=1$. Dense dependencies have the original left-kernel certificates. Replaying from a prefix costs polynomial size, and a single circuit indexes all nodes irrespective of the number of paths.

If $w+1>H$ the desired lower bound already follows from $s\ge w$. Otherwise the extra ranks fit the $H$ final slots of the historical compiler. Pooling uses one indexed family, with polynomial address, validity and response costs. Thus $J_2(n)\le (n+s+d)^{O(1)}$ with fixed exponent. U3671 gives a lower bound on the minimum across the three modes of $2^{\delta n}$ under equality at all late lengths. This proves the claim. $\square$

## 4. A stronger obstruction on a surviving transcript

Under equality take a family as above with $s=2^{o(n)}$. Fix $K=2^{\eta n}$ rounded down for a sufficiently small constant $\eta>0$. Use the same procedure but stop successfully whenever **any** affine event of description and width at most $s$ containing the current guarded transcript has a private exclusion within budget $s$ and $H^2$ ranks. Its name need not belong to the family. In particular, a short consequence of a much longer transcript suffices. Also keep the usual containing-flat stop. This extra test is fixed-depth by guessing the event and proof and testing affine containment. Valid proofs can be pooled by event and proof string. Abort an unfinished batch if it would need more than $K$ direct summands.

Some feasible transcript must reach an abort at every sufficiently large length. Otherwise the same construction gives $J_2(n)\le(n+s+K)^{O(1)}$, contradicting the timing bound for small enough $\eta$. At that transcript even the enlarged test finds no cheap exclusion. Yet at a single maximum residual rank there are $K+1$ certified events in direct sum modulo the earlier probes. All their basis answers vary independently **inside that transcript**. The failed batch has not been queried. This is stronger than counting unrelated contradictions at the initial guard. The cost of earlier answers is at most $Kw(w+1)/2$ bits. The enlarged test charges the syntax of the proposed event, while the proof decoder pays for the longer transcript and the containment test. This does not rule out proofs whose conclusions require more than $s$ bits.

## 5. Limits and a test for the next attempt

The new sufficient target is a succinctly named, subexponential-width certified cover of subexponential dual VC dimension on infinitely many late lengths of the eventual-timeout branch. A fixed short list of affine observations whose every bad answer tuple has a short exclusion is a special case, using disjoint answer cells with the guard included. The address example shows an exponential improvement in the number of observations required to identify a specified exclusion. No comparison is claimed for unrestricted proof systems or for a moving head whose position is not already encoded by short affine observations.

Coverage alone is cheap. On a true timeout every bad assignment violates a clause of $G$. A family containing one independent pin violation per input wire can already shatter as many events as there are such wires. Similar independent violations can occur in disjoint gate neighborhoods. Thus a blanket application to the raw local clauses fails. Even low dimension is vacuous if a single event is the whole bad guard and its proof cost is ignored. The next target is to group the violations by a short, historically certified discrepancy in the unfinished trial, controlling how many group events can be switched independently. No construction establishing this is known here.

The search theorem uses linear algebra and holds for arbitrary inputs. The compiler uses fixed-depth verification and the equality hypothesis. Neither establishes a nonrelativizing or nonalgebrizing separation. The fixed-source oracle test in U3671 still applies. Query counts do not charge gates in a general SAT selector.

Related context includes [Filmus et al., Proving Unsatisfiability with Hitting Formulas](https://arxiv.org/abs/2302.06241) on disjoint falsifying regions and affine variants, and [Gavinsky, Unambiguous Parity-Query Complexity](https://doi.org/10.1002/rsa.70010) on parity-query protocols. The argument above is self-contained apart from the named project dependencies. No literature priority claim is made.

[Finite checks](affine_cover_check.py) enumerate all 1,833 covers by distinct nonempty flats on two bits, 20,825 triples on three bits, 2,120 address inputs and 2,841 candidate kernel subspaces, plus four high-overlap covers. They test the search argument and controls, not the unknown stabilized program.
