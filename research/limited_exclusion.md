# One missing label, the actual history and a tape-head obstruction

24 December 2026. **The all-lists exclusion and P versus NP remain open.** Section 1 proves exclusions for specific lists without a complexity assumption. Sections 2–4 give a finite implication with all simulation costs specified and its conditional consequences. No novelty claim beyond the comparison to the preceding project note is intended.

Use [U3669 and U3671](../latex/Counterexamples/Counterexamples.tex), [U3698, Sections 1–2](../latex/History_U3671/History.tex), [U3700](history_jobs.md) and the exact [disclosed game, Section 3](timeout_game.md). The deterministic definitions and initial pins of the completed region are $G$, with the final unit omitted. The horizon is $H=2^{cn}$. Write $F$ for the unique actual record word, $z$ for the terminal bit and $W_r(b,L;K)$ for survival for $r$ rounds with guard $z=b$, extra pins $L$ and budget $K$. Initial pins are explicit data. The private proof budget and the size of each announcement are charged separately. A private fragment has at most $H^2$ positive ranks.

For two length-$k$ lists $A,B$ of record wires in $2k$ separate intervals of lengths and gaps at least $k$, the [previous target](guarded_labels.md#6-more-rounds-and-an-explicit-remaining-target) asks for some $y$ making at least one of

$$
W_r(0,A=y;k),\quad W_r(1,B=y;k),\quad
W_r(0,A\oplus B=y;k),\quad W_r(1,A\oplus B=y;k)
$$

false. Write $E(n,k,r)$ when this works for **every** legal pair. It is enough to prove $E$ on infinitely many late lengths of the eventual-timeout branch for one fixed polynomial $k\ge n$ and one fixed $r$. All games have separate strategies.

## 1. An unconditional exclusion for repeated sites

Work with ordinary one-head records. Use a bit port only when its local transition table guarantees that a change at a site requires the head there at one endpoint of the tick. A regular encoded tape-symbol bit has this property. For auxiliary tracks the local implication must be checked. We use the usual legality, single-head and unit-motion invariants, including after the latched halt. Every head after initialization must have a predecessor head within one cell. The statement applies to layouts satisfying these local checks. It makes no assumption on the running time of the simulated SAT solver.

Select $1\le p\le k$ of the pairs. Their $2p$ readings must be of such ports in one band $[s,d]$ of span $D=d-s$. Form a multigraph with one vertex per (site, port) and one edge per pair. Repeated edges and loops are allowed. For each distinct observed site $x$ delete vertices in $[x,x+D]$ and all incident edges. Write $\mu_x$ for the remaining cycle dimension, edges minus vertices plus connected components, counting isolated vertices.

**Theorem 1.** If
$$
\sum_x 2^{-\mu_x}<1,
$$
there is a parity label excluded on both guards by a historical proof from $G$ alone with description and local costs at most a fixed polynomial in $n+p$ and $O(H)$ ranks. Whenever those costs fit $k$, either parity test already loses at the initial check. The other $k-p$ labels may be chosen arbitrarily.

**Choosing a label.** Outside a candidate interval of head activity, a static bit value at each vertex gives residual edge labels by endpoint XOR. These labels have codimension $\mu_x$ since the kernel consists of componentwise constants. Even granting arbitrary values on deleted edges leaves at most $2^{p-\mu_x}$ labels for this interval. The union bound proves existence. To find a word, fix successive bits to keep the sum of conditional probabilities from increasing. The probabilities are computed by solving the residual cycle equations over $\mathbb F_2$ with the chosen prefix. The final sum is a nonnegative integer below one.

Take any completion of that word to the individual readings. Call a site changed if some one of its selected ports has two different readings. If all changed sites fit an interval of span $D$, use the leftmost changed site as $x$, or any observed site if there is no change. Outside the interval the readings are static, contradicting the choice of label. Thus every completion forces two changed sites at distance greater than $D$. The two sites may depend on the completion.

**Proof inside the historical system.** A semantic walk argument alone does not give a charged proof. The following ranks use only actual wires. A head test is the constant-size predicate on a record recognizing the head.

1. Prove record legality and pairwise head uniqueness on each layer, in chronological order. For a failed row, probe the predecessor neighborhoods of the one or two cells and all internal gate wires and choice bits of those updates. An exposed violation, an illegal predecessor, or two predecessor heads suffice. With legal records and at most one head in the union, the local table preserves these assertions. The initial pins start the induction. Every neighborhood is present since $|x|\le 2H-t$ is closed under predecessors.
2. Prove that heads at $(t,x)$ and $(u,x')$ with $t\le u$ are incompatible if $|x-x'|>u-t$. Use ranks by $u-t$, starting with uniqueness. For a later head expose its producing neighborhood. A legal update requires a head at some predecessor within distance one, reducing the gap. The same gate and legality checks apply. The completed region has no wraparound edge.
3. For each pair of selected sites at distance greater than $D$, forbid a change on each of two reading intervals in the band, even at different ticks. An interval here requires opposite values of a given port at its endpoints. Index all subintervals of the observed spans, retaining only sites valid through their last indicated time. All intermediate records then exist. For two one-tick intervals expose the full endpoint records, predecessor neighborhoods, gates and fixed choices. A change at each forces two head events ruled out in step 2. For longer intervals split one at an interior tick and probe that port. A change forces a change in one shorter interval. Rank by the sum of lengths. Empty intervals cannot change. This argument works even when the two intervals overlap in time.
4. The final row negates the conjunction of the selected parity pins in their original syntax. Probe all selected individual readings. On any consistent failing fiber, its completion determines a forbidden pair from step 3 that fails throughout the fiber. The earlier row ID may depend on these answers. No joint table of completions is supplied.

The rank counts add to $O(H)$, below $H^2$ for sufficiently large $n$. The decoder uses $O(n)$-bit time and site fields, the selected port list, local gate indexing, comparisons and rank arithmetic. The last batch contains $2p$ raw readings. Index sizes, wiring, unary bounds and the affine dependency witnesses of U3669 are polynomial in $n+p$. Repeating observations creates no extra gate variables. This proves the theorem. In particular one cannot automatically set $p=k$ and assume the result fits budget $k$.

**Four-pair example.** At times $1000k,1010k,\ldots,1070k$ read one passive port at the following sites in order, in units of $k$.

| Times in units of $k$ | Readings | Sites in units of $k$ |
|---|---|---|
| 1000, 1010, 1020, 1030 | $a_1,b_1,a_2,b_2$ | 10, 11, 11, 10 |
| 1040, 1050, 1060, 1070 | $a_3,b_3,a_4,b_4$ | 200, 201, 201, 200 |

The label $0101$ forces a change in each cluster. Their distance is at least $189k$ within $70k$ ticks. This uses the direct two-change argument. The sufficient sum bound alone is inconclusive here. For **five** clusters of two parallel edges each, all in a band shorter than the intercluster gaps, the sum is at most $10/16<1$. The direct criterion can be stronger. Extend the example by additional separated pairs anywhere with room. All four sites in either individual list are distinct, and a walk could visit them all before the first reading. Just testing initial-to-reading deadlines would miss this obstruction.

**Failure of this approach on other lists.** Choose $2k$ distinct nearby sites and widely separated late times, with horizon large enough. The graph is a matching. Every word has a static realization on the observed vertices. Even a speed-one walk allowed to write arbitrary symbols could visit all these sites before the first reading. This control concerns the relaxation only. It supplies no winning responder in the actual game.

## 2. What one missing label would buy

Call a pair **centered at the actual history** at rounds $u$ and budget $K$ if

$$
\begin{aligned}
&\forall a\in\{0,1\}^k && W_u(0,A=a,\ B=F(B);K),\\
&\forall b\in\{0,1\}^k && W_u(1,A=F(A),\ B=b;K).
\end{aligned} \tag{1}
$$

Each guard can vary an entire block while the other stays fixed at truth. In particular the false guard can coexist with the actual labels of **all** selected wires, by setting $a=F(A)$. The terminal guard is a separate pin.

**Theorem 2 (finite alternatives).** Fix $r$, a polynomial $k(n)\ge n$, and any fixed integer $p\ge 1$. Put $N=n+k$. Choose a polynomial $K\ge k$ large enough to announce any length-$k$ matching of the two lists in the original probe syntax and run subsequent size-$k$ programs. Larger fixed polynomials are allowed. There exist constants $D,C$ depending on these choices such that on every sufficiently large length with actual $z=1$, at least one holds.

1. At some length $\ell\le N^D$, SAT has no fan-in-two circuit of size at most $(\ell+2)^p$.
2. With only $z=0$ initially, a **single** disclosed adaptive program wins at budget $N^C$, including the private proof allowance. Initial rejection counts as a win.
3. A legal pair satisfies (1) at $u=r+1$ rounds and budget $K$.

No timing lower bound is a premise. The alternatives need not be exclusive. The first alternative for one exponent does not separate complexity classes.

**Consequence for the previous target.** Alternative 3 contradicts $E(n,k,r)$. For a raw test discard the other block and use fewer rounds. For any matching, choose the variable block to realize the requested XORs against the fixed block. Spend the first round asking exactly these parities. Consistency forces the answers. Project to the parity pins, leaving $r$ rounds. This extra disclosure preserves the required syntactic sublist even for private exclusions.

Thus under $\mathrm{NP}\subseteq\mathrm{P/poly}$ the following are equivalent on an infinite subsequence of true lengths, allowing polynomial changes of budget.

* The original all-lists exclusion holds for some fixed polynomial $k$ and fixed $r$.
* One polynomial-budget disclosed program per length defeats $z=0$ with no other pins.

Choose $p$ large enough for all SAT lengths. The forward direction follows from the alternatives. In reverse, take $k'$ large enough for the program and its private proofs. Ignore every extra pin and use the first test for any lists and labels. The reverse implication is unconditional. Neither direction asserts the same exponent or uniform construction of the program.

**Adaptive consequence.** On the same pair let an allowed announcement ask affine questions supported on the two blocks, with identical probe descriptions under either guard. Freeze the questions along a requested path $t$. Write the resulting answer map as $Ua\oplus Vb\oplus d$. Whenever
$$
 U a=t\oplus V F(B)\oplus d,\qquad
 V b=t\oplus U F(A)\oplus d
$$
are separately solvable, the path can be realized under either guard with survival for $r$ further rounds. Choose the corresponding point of (1) first. Each probe is then forced by the raw pins, successively along that path. Retain the realized probe strings when projecting. If both matrices have full row rank on each path, all paths work. This includes **every matching chosen after the lists**. It is an existence statement per path. It supplies no common strategy for incompatible pins.

## 3. Proof of Theorem 2

We use the finite halving, cone and interval arguments of [Separated wire labels, Sections 2–5](guarded_labels.md). We give the cost ordering and the new centering argument since the earlier theorem had separate marginal conclusions and assumed equality.

### Small tests and larger budgets

Suppose alternative 1 fails for $D$ sufficiently large. Any fixed finite collection of fixed-depth polynomial-hierarchy computations on data of sizes polynomial in $N$ then has polynomial-size circuits. Eliminate the innermost quantifier by encoding its Boolean circuit with the current parameters as a SAT instance. Complement for a universal quantifier. Repeat outwards using the preceding circuit as a subcircuit. For variable lengths use padded fixed descriptions or all relevant lengths and a multiplexer. Polynomially many steps of prefix search or deterministic oracle computation can be unrolled. At each fixed stage all sizes are polynomial in the preceding sizes with degree depending on $p$ and on the specified computation. No search for SAT circuits is used.

Set
$$
 h=\lceil\log_{4/3}(8k)\rceil,\quad q=kh,\quad
 \epsilon=1/(64q),\quad R=256k^2 .
$$
In the smaller game use $u=r+1$ rounds, budget $K$, and explicit lists of $2q$ starting pins. Its predicate has fixed hierarchy depth by [the game lemma](timeout_game.md#3-what-a-challenger-discloses), including the full charged affine fiber checks.

Bound the sizes of two copies of this predicate with address wiring and masks. Also allow a selector on input lists $U,V$ of length $q$ and a position subset $S$. It chooses the lexicographically first $c\in\{0,1\}^q$ for which
$$
 \forall a_S\ \exists a_{\bar S}\quad W_u(0,U=a,\ V=c;K). \tag{2}
$$
Return zeros if no such word exists. This takes a fixed number of further quantifier blocks and prefix search. Its circuit size is independent of the size of any larger game. Include two evaluations of the agreement test below using this selector. Bound all these one-address predictor costs by $N^e$.

Choose $M=N^m$ for a fixed exponent $m$ so large that $M^{1/3}$ dominates the cost of $O(n/\epsilon^2)$ voters of size $N^e$ with majority, and that
$$
 (R+1)(M^{1/3}+n)+(R+1)^2=o(M^{1/2}),\qquad
 k^2 n^2=o(M^{1/2}).
$$
Choose a polynomial $S_*$ sufficient for the halving program below, a second list of $q$ queries, a third of $2q$ queries, and exact embedding of later $K$-programs. Finally choose $C,D$ to pay for the policy simulation, replay and all SAT lengths needed at the preceding scales. This is a fixed sequence of polynomial enlargements. The horizon $H$ eventually exceeds every polynomial used here.

### Two hard sets of observations

If $F$ has an address circuit of size at most $M$, a chronological private proof of $z=1$ costs $\operatorname{poly}(n+M)$. Index each literal by time, position and port with its sign computed by the circuit. Internal gate values follow from the constant neighborhood. A failed literal exposes a false defining clause or an earlier wrong parent by probing the inputs. Use $O(H)$ ranks. This rejects $z=0$ at the start in alternative 2. Hence suppose $F$ has size above $M$.

If the responder loses $u+3$ rounds from $z=0$ alone at $S_*$, fixed-depth prefix search supplies a winning challenger policy by the same local SAT simulation. Inline the rounds into a single adaptive circuit. At round boundaries evaluate the policy on the earlier transcript. Pad after an already rejected prefix. Emit the **original** probe descriptions and coefficient circuits as data. An answer to this one announcement traces a legal path through the old policy, even if the responder sees all its code. Every path has a rejected prefix and its rejection persists, since observations are retained and a syntactic sublist remains available. All costs are polynomial in $N$ and fit the final budget. This too gives alternative 2.

Otherwise force a partial record function $T$ of interpolation cost greater than $M$ in the first large round. Use codes of length $l=\operatorname{poly}(n+M)$ for all size-$M$ address circuits. Predict at each address using the larger of two factor-two approximate counts among the consistent codes with a deterministic tie rule. [Stockmeyer's theorem](https://doi.org/10.1137/0214060) places the computation at fixed hierarchy depth. A selected bit has at least a fifth of the remaining support. The prediction violates a local test because initialization, transitions and the wrong terminal condition are inconsistent. Find such a test by prefix search, expose its whole neighborhood and internal gates, and filter on record replies. Each surviving step removes at least a fifth of the codes. At most $4l$ steps suffice. Include complete backward cones of radius $R$ at the challenged records as in the [finite challenge](guarded_labels.md#2-forcing-a-hard-partial-function). Fix a winning first response, including the cone data $T^+$, before sampling.

For clarity, the [interval argument](guarded_labels.md#4-finding-separated-intervals-for-partial-data) uses a dyadic time tree split above cost $M^{1/2}$. A hard singleton forces all $R$ preceding layers to cost more than $M^{1/3}$ on the extended data, since a cheaper layer and its exposed cones would predict that singleton. Early singletons use initialization instead. This supplies $8k$ separated blocks of width $k$. In the absence of hard singletons a switch joins two children with constant gate overhead. There must be $\Omega(M^{1/2})$ split nodes. Charging ancestors to minimal split nodes and grouping by level gives $\Omega(M^{1/2}/n^2)$ minimal split nodes at one level. Drop a possible interval crossing the padding boundary. Group short intervals in aligned dyadic blocks of width between $k$ and $2k$, losing a factor at most $2k$, and take alternate occupied blocks. Discard any final partial block. This leaves $8k$ hard intervals with gaps at least their common width. Apply to $T,T^+$ and to $F,F$. Pick $k$ from the shorter-width family, then discard from the other any intervals failing the required gaps. At most three are lost per choice, by the widths and gaps. Select $k$ survivors. On the false side write $f$ for the specified data, using $T^+$ when needed.

In each selected interval there is a probability law on the specified addresses such that no size-$N^e$ predictor succeeds with probability above $1/2+\epsilon$. Otherwise finite minimax gives a distribution of predictors beating this bound at each specified address. A majority of $O(n/\epsilon^2)$ independent voters can then be correct on all $2^{O(n)}$ possible addresses by the union bound, contradicting the interval cost. The laws need no efficient samplers.

### Centering both lists at once

Independently draw $h$ addresses from each of the $k$ intervals on each side using their respective laws. Call these lists $U,V$, false side first, with positions grouped by interval. Draw a fair subset $S$ of the $q$ positions independently. Use the same subset on both lists.

For every $V$, fix some winning reply $c_0(V)$ to the second larger round asking just $V$ in order after the fixed initial response. This choice is independent of $U$. Consider two families of words of length $q$,

$$
\begin{aligned}
 X &= \{a: W_u(0,U=a,\ V=c_0(V);K)\},\\
 Y &= \{b: W_u(1,U=F(U),\ V=b;K)\}.
\end{aligned}
$$

In the **third** large round ask all raw wires of $U$ followed by all of $V$ in that exact order, retaining repetitions. Consistency forces $f(U),c_0(V)$. Even if the earlier transcript queried these wires in a different order, this round is now available as an exact ordered sublist. Hence $f(U)\in X$ by projection from the larger game with $u$ rounds left. Also $F(V)\in Y$ by the real history. Projection simulates the longer conversation privately. Use canonical raw observations, retain exact descriptor strings, and embed later programs by padding. Every smaller rejection would remain a rejection of the larger transcript. Repetitions are allowed in these intermediate lists and contradictory pins reject.

In each family replace the guaranteed labels one at a time by fair independent bits. Each replacement changes expected acceptance by at most $\epsilon$. Otherwise fix all independent choices except the varying address and its replacement bit, retaining the signed advantage. In the first family $V$ and all of $c_0(V)$ are fixed as strings. In the second family $U$ and $F(U)$ are fixed. Test both labels on the varying address and predict the accepted value when unique, breaking ties fairly. Its advantage equals the acceptance drop. Reverse the prediction for the opposite sign. Some fixed tie bit suffices. This contradicts the hard law. In particular the expected rejection density is at most $q\epsilon$ in either family.

By the shattering count used in [HC65, U3610](../latex/HC65/HC65.tex), at least as many subsets are shattered as there are words. Split on the final coordinate and use the union of the sections for subsets missing it and their intersection for subsets containing it. Induction proves the inequality. Consequently the probability that $X$ or $Y$ fails to shatter $S$ is at most $2q\epsilon$.

**Change the fixed mask now.** Compute $c=c(U,V,S)$ by (2). If $X$ shatters $S$, the old $c_0(V)$ witnesses existence, so the selected $c$ still gives every $a_S$. The new mask may depend on both lists and on $S$. It is computed from addresses and $S$ alone, without the actual label vector $F(V)$. This distinction lets us center the labels using only small-game circuits.

For a proposed vector $b$, let the bad event be that some group has no position $j\in S$ with $b_j=c_j$. For fresh fair $b$ independent of everything else, even conditioned on $U,V,S$ the agreement bits are independent and fair. Averaging over $S$ bounds the event by $k(3/4)^h$. Replace $b$ by $F(V)$ one coordinate at a time. The same hybrid proof applies to this event, **recomputing** the selector on the varying address in both label tests. Its dependence on that address is allowed. Its cost was included in $N^e$ above. The bad-event probability increases by at most $q\epsilon$. We never conditioned this calculation on successful shattering.

Total failure probability is at most
$$
 3q\epsilon+k(3/4)^h \le 3/64+1/8 < 1 .
$$
Select one agreeing position of $S$ in each group. At these positions the new mask is $F(B)$, and the other family already fixes $F(A)$. Projecting the two families gives exactly (1). This proves Theorem 2.

## 4. What remains

Under $\mathrm P=\mathrm{NP}$ alternative 1 fails for sufficiently large fixed $p$. Alternative 2 would compile into a polynomial-cost Mode 2 proof by the [game compilation](timeout_game.md#4-the-false-timeout-claim), pooling valid fragments via U3700 and using the U3698 exterior ranks. This contradicts the [U3671 timing bound](../latex/Counterexamples/Counterexamples.tex) at all sufficiently large lengths. Thus (1) follows under equality. Excluding even the centered configuration on all legal lists on infinitely many late true lengths would suffice for a separation. This is a weaker demand on a future exclusion proof than ruling out the four separate marginal tests. We have proved neither universal exclusion.

The previous theorem gave all labels on one prescribed matching without fixing the other raw block. The new conclusion fixes the other block at its actual value, supports all subsequent matchings, and relates the old target to an unlabelled challenge under a nonuniform circuit assumption. To see the logical difference for abstract feasible families, take $(a,c)$ under guard zero with fixed nonzero $c$, and $(0,b)$ under guard one, and declare $(0,0)$ actual. All four marginal tests are full while (1) fails. This control concerns abstract feasible families only.

No common strategy across games follows. A short label list can be stored. The chosen positions need not be efficiently recoverable, since the proof uses the real word. The geometric criterion has no coverage theorem for arbitrary distinct-site lists. No lower bound on general SAT witness generation or either oracle-barrier escape follows. The [U3698 oracle control](../latex/History_U3671/History.tex) still applies.

[Finite checks](check_limited_exclusion.py) cover the examples, the static-site relaxation, adaptive transcripts and the subset calculation. The script checks 3,000 multigraph and span cases, 206,716 successful selection cases across all 65,536 two-bit relations, 74,752 agreement cases and 4,608 adaptive cases. The checks do not simulate the designated solver or formally verify the asymptotic claims.
