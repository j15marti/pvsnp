# Reusing matching inputs for an algorithm and its circuit

25 December 2026. [Finite checks](check_repeated_matching.js). These unconditional results concern specified resources. No separation of P and NP or claim of literature priority.

## U3808. Several rounds in the same blocks

Start with [U3805–U3807](monotone_chain.md). There are $h\ge2$ side-$n$ bipartite matrices with positive input bits, $N=hn^2$. A block is feasible if it has a perfect matching. On an input with exactly one feasible block the solver must mark that block alone. Answers on all-NO inputs may be arbitrary. Any successful full witness revealing those flags suffices. Let $P_j$ be the OR of the first $j$ flags, $P_0=0$. Allow any monotone prefix tests on the outputs of size at most $d$ with the same values on successful unique-block inputs, nested on all outputs. A binary index works by assigning codes in decreasing order and using monotone comparisons to constants.

**Two implementations.** Fix the coins first. Allow a binary adaptive tree with at most $L$ leaves. At each node a monotone AND/OR circuit on the original input asks a single question. The next computation can depend arbitrarily on the answer. Each leaf gives monotone output circuits on the input. Constants and fan-out are allowed. Count at most $s$ binary gates along a path, including the leaf, sharing previous values freely. A program may generate tests from prior answers. The only direct input access in this model is through the stated circuits. Individual bit inspections qualify. Arbitrary signed operations and hidden address selection do not count as free monotone tests. Compare [Power of Decision Trees with Monotone Queries](https://eccc.weizmann.ac.il/report/2022/186/) and the project's [adaptive inspections](adaptive_matching_leaf.md).

An arbitrary binary AND/OR circuit with $r$ unary NOT gates and size $s$ is covered with $L=2^r$. Query the inputs of the NOTs in topological order, hardwiring the complements of preceding answers. Keep the original DAG on any fixed path, including common subexpressions across outputs. There is no formula expansion in the path charge. This also allows an adaptive program with at most $a$ such questions followed by a different $r$-NOT circuit at each leaf, with $L\le2^{a+r}$ and the corresponding combined path cost. These simulations impose no uniformity requirement on the lower bound.

**Statement.** Choose integers $K,q\ge1$ with $Kq\le n/2$. Let $H$ be the maximum tree depth. Put $T=\lceil100(n^2+1)/\epsilon^2\rceil$ for $0<\epsilon<1$ and $S=s+d+2H+4$. For every integer $m$ from $\lceil n/2\rceil$ through $n$, require $q<m$ and monotone separator size greater than $TS+2T^2$ between side-$m$ perfect matchings and matrices of matching number less than $q$. Then a common distribution of static unique-feasible-block inputs gives average success at most

$$
\boxed{\frac1h+\frac{L-1}{hK}+\epsilon.}
$$

This holds for any input-independent mixture of allowed implementations and hence bounds worst-input success. Scalar decision on whether any block is feasible has minimum YES acceptance minus maximum NO acceptance at most $(L-1)/(hK)+\epsilon$. The scalar result works also for $h=1$.

### Constructing the distribution

For each $m$ take the two distributions from the minimax argument of [U3805](monotone_chain.md) on the promised sets. All monotone tests of size at most $S$ have YES acceptance at most NO acceptance plus $\epsilon$. In detail, failure would give a mixture of monotone tests separating every YES/NO pair in expectation by more than $\epsilon$. Sampling $T$ tests, Hoeffding and a union bound over at most $2^{n^2}$ inputs yield a sample within $\epsilon/3$ everywhere. A fixed monotone threshold on their sum separates with at most $TS+2T^2$ gates. This uses no efficient sampler assumption.

Start all blocks empty and visit $1,\ldots,h$ in order for $K$ rounds. At each visit take a maximum matching of the current block $X$ by a fixed tie rule, of size $a$. The $m=n-a$ unmatched rows and columns form an empty submatrix. Insert a matrix $Y$ there, in natural order. Exactly

$$\nu(X\cup Y)=a+\nu(Y).$$

The chosen matching and a maximum matching in $Y$ coexist, and splitting any matching into old and new edges gives the reverse inequality. For the continuing path fill with a fresh NO sample. After $i$ visits to the block its matching number is at most $i(q-1)$. The promised range of $m$ remains available and every block remains infeasible. For a probe fill with a YES sample instead and stop. The visited block alone becomes feasible. Return a uniformly random one of the $hK$ probe positions with this random prefix. Each input has exactly the original pins. Different visits can expose overlapping sets of positions. The continuing path is a proof device, independent of the solver and its coins.

### The charge

Number leaves from zero in left-to-right order, taking zero answers first. Write $A(x)$ for the leaf number. On increasing inputs the first differing question can only change from zero to one. At a common leaf all outputs are monotone. Thus $B_j=A+P_j$ is monotone in input and in $j$.

For any constant leaf number $b$, the test $[B_j>b]$ has monotone size at most $S$. Evaluate the fixed path to leaf $b$ with previous responses fixed to their target values. Start with the target leaf's $P_j$ and work back up, combining with the question by OR for a target zero and AND for a target one. At the first divergence this selects the correct comparison regardless of any later answers. With no divergence it uses the correct leaf test. For $b=L$ use zero. This is the variable-path version of the frozen comparison in U3805.

Let $x$ precede a visit to block $j$ and set $b=B_{j-1}(x)$. Success on its probe implies $B_j>b$. If $A$ rises, success gives $P_j=1$. If $A$ stays fixed, the old $P_{j-1}$ had to be zero since it is zero on success. Apply the fixed monotone test to the varying submatrix, conditioning on the prefix. For the continuing NO state $x'$ the conditional success probability is at most

$$
\Pr[B_j(x')>b\mid x]+\epsilon
\le \mathbb E[B_j(x')-B_{j-1}(x)\mid x]+\epsilon.
$$

Within one round the differences telescope. Resetting the prefix test from $P_h$ to zero costs at most one per round. The leaf number never resets. Thus the total is at most $L-1+K+hK\epsilon$. Divide by $hK$ and average over tapes. For decision with output $C$, use $[A+C>A(x)]$ instead. It dominates YES acceptance and is at most $C(x')+A(x')-A(x)$ on the continuing NO state. This removes the $K$ reset cost. Compare the exact disjoint-copy result of [Cruz](https://eccc.weizmann.ac.il/report/2026/361/). Here the extra rounds reuse each matrix.

### Parameters on the original U3806 family

Take $h=2^t$, $n=t^3$, $K=\lfloor t^{1/4}\rfloor$, $q=\lfloor n/(2K)\rfloor$ and $\epsilon=1/h$. [Rao, Theorem 1, author PDF dated September 2026](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf) gives $\exp(\Omega(q/\sqrt m))$ for the promised bipartite separation on $2m$ vertices with target matching size $m$. Uniformly this is $2^{\Omega(t^{5/4})}$. Since $T=2^{O(t)}$, the hypothesis holds for $s,d,H\le2^{ct^{5/4}}$ with sufficiently small absolute $c>0$ and large $t$.

* At $r=t$ the success bound is at most $2/h+1/K=o(1)$. U3806 excluded exact success there and half success one NOT lower. Its stronger exponent for exact success at $t$ still applies.
* At $r\le t+\lfloor\log_2 K\rfloor-2$ success is at most $2/h+1/4<1/2$ for large $t$. Thus half success requires size $2^{\Omega(t^{5/4})}$ under this larger cap. More generally use $K=\lfloor t^\delta\rfloor$ for fixed $0<\delta<1/2$, replacing $5/4$ by $3/2-\delta$.
* Scalar OR decision at the first cap has vanishing advantage. For a single matrix with $K=\lfloor n^\gamma\rfloor$, $0<\gamma<1/2$, $q=\lfloor n/(2K)\rfloor$ and $\epsilon=1/n$, constant advantage at polynomial size requires $r\ge\gamma\log_2 n-O(1)$.

By the positive layouts of [U3807](monotone_chain.md), the selection result applies to GCR-7 masks and five-bit OTR witnesses. The scalar bound applies to their feasibility. The positive projection matters. Supplying both polarities for free defeats the comparison. Full masks have a different minimum below.

## U3809. One input for a program and the circuit running it

The universal search input is an explicitly encoded Boolean verifier circuit $V$, data $x$ and a witness length $w$ in unary. Find a $w$-bit string making $V(x,\cdot)$ accept whenever one exists. Use polynomial padding for output wires, reject malformed inputs in decision, and clock the solver on every input. Every fixed polynomially balanced NP verifier reduces to this format by unrolling its known verification bound and encoding the witness length if needed. Polynomial overhead is measured in the full encoding. No single exponent for the reductions of all NP languages in their original lengths is assumed.

The algorithm is one fixed program for all encodings. Its circuit at length $M$ receives the entire $M$-bit encoding. Require the same padded answer on each input and tape. A clocked polynomial-time program yields this family by laying out its configurations for each time step. For a fixed single-tape machine with time bound $T_0\ge M$, $O(T_0^2)$ constant-locality updates suffice, with polynomial construction and evaluation time. Other standard polynomial-time machines can first be simulated with polynomial overhead. Conversely a polynomial-time builder on $1^M$ and polynomial-size circuits give a polynomial-time program by construction and evaluation. This counts building once per evaluation if necessary. Any instance-dependent compilation belongs inside the program and circuit. Arbitrary advice changes the converse. Uniform deterministic universal search exists in polynomial time iff P=NP, by prefix extension in one direction and checking returned witnesses in the other.

**Joint bound.** Fix the verifier at each scale to check one-hot flags and a matching in the indicated matrix. Its code and witness length are constants on this restriction. Only positive data bits vary. Alternatively use the full mask or frame verifiers of U3807. All encoding lengths are polynomial in $N$. Let a randomized program and its simulating circuit agree pointwise, with worst-case valid-answer probability at least $p$ on YES. On the program side ask whether the actual run can finish within $b$ adaptive monotone questions and path size $s$ in the model of U3808. The program's tests and leaf maps are fixed by length, tape and prior answers, with all input-dependent control represented. The circuit side counts whole-DAG size and NOTs, allowing a different implementation per tape. Define

$$u(b)=1/h+(2^b-1)/(hK)+\epsilon.$$

For caps $b_A,b_C$ satisfying U3808's size and depth conditions, some **single static YES input** has

$$
\Pr[\text{valid common answer and both implementations exceed their respective budgets}]
\ \ge\ p-u(b_A)-u(b_C).
$$

Indeed prune the program immediately before the first over-budget question or computation, replacing such a subtree by an invalid zero flag answer. The test and gate costs of a proposed next step are known from the prefix. Count any data-dependent choice of step as control. The pruned tree has at most $2^{b_A}$ leaves and preserves every cheap success. On the circuit side discard every tape exceeding either circuit cap, replacing it with an invalid answer. This counts all NOTs even if an evaluator skips gates. Apply U3808 twice on the **same** distribution. The union bound removes successes cheap on either side. Averaging yields one input common to the pair, without adding the two resource costs or assuming independence. For fixed circuit topology the circuit budget is a global property. The input-specific statement concerns the successful execution of the program and the joint event over tapes.

For $b_A=b_C=t$, polynomial size and half success this gives $1/2-o(1)$. Reading raw bits individually is a valid implementation but readily exceeds $t$ questions. The statement is about a specified representation of a run, not a lower bound on the shortest input-specific description of that run.

## U3810. Exact unrestricted-size NOT minimum for the full disjoint GCR-7 masks

Use precisely the graph layout of [U3807](monotone_chain.md) with $h$ disjoint copies of the [U3798](choice_walk.md) side-$n$ matching layout and the universal clique padding. Every answer chooses one block and one permutation there. Conversely each such choice fixes the entire mask. On NO there is no requirement. The deterministic minimum, with all YES inputs including those with several feasible blocks, is

$$
\left\lceil\log_2\big(h((n-1)^2+1)\big)\right\rceil.
$$

Represent a possible answer by the vector of $h$ matrices containing its chosen permutation matrix and zeros elsewhere. The convex hull is the nonnegative system in which every row and column of block $i$ sums to a common $\lambda_i$, with $\sum_i\lambda_i=1$. Indeed each positive-weight block normalizes to a doubly stochastic matrix, and [U3802](selection_chains.md) decomposes it into permutations. Each listed answer is extreme by support. In the affine hull the $h-1$ independent weights and the upper-left $(n-1)$-squares in all blocks are free locally about the positive uniform point. Hence dimension is $D=h((n-1)^2+1)-1$.

Disabling edges sets coordinates to zero. Every nonempty face is obtained in this way by retaining the union of its vertex supports. As in U3802, a point supported there extends through the average of the face vertices by a short segment within the polytope, forcing membership in the face. Starting at the full face, repeatedly pass to a facet omitting the selected vertex. Such a facet exists in positive dimension by boundedness. This gives $D$ changes of answer on a descending chain. Distinct masks are incomparable since each has the same weight. Every change forces a different NOT transcript, so $2^r\ge D+1$.

For attainment use face dimension as monotone rank, assigning zero and a zero output on NO. Choose a fixed answer per face. Comparable feasible inputs of equal dimension have the same face. Thus on each rank each bit extends monotonically by upward closure. Apply the complemented-digit construction of U3802 to route the rank, with no size limit. This proves the formula.

**Counterexample to extrapolation.** For $t=2^j$ growing, $h=2^t$ and $n=t^3$, the displayed minimum equals $t+6\log_2 t=\log_2 N$ since $n^2/2<(n-1)^2+1\le n^2$ for large $n$. Every YES has positive input weight. Use the [U3803](selection_chains.md) construction on $\max(0,|x|-1)$ to recover all complements on YES with exactly this budget and polynomial overhead. In detail, $\neg x_i$ is the comparison of the sum of the other bits against that rank plus one. Compute it by an OR of paired upper and lower threshold tests. Unroll the uniform matching algorithm, choosing a feasible block and its full mask. Dualize the gates using both input polarities. The resulting polynomial-size circuit works at the exact full-mask minimum on this subsequence. For pointwise agreement even on NO, take as program the uniform construction and evaluation of that circuit with its specified NO convention. The accuracy restriction here concerns YES answers.

Consequently the new superpolynomial bound at the **index** minimum cannot be advertised as hardness at the **full-mask** minimum. The matching restriction itself remains in P. Neither implementation bound yields a superpolynomial unrestricted time or size lower bound or overcomes the relativization and algebrization barriers.
