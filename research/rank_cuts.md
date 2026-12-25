# Half-clique selectors, parity and low-rank changes to circuit wiring

25 December 2026. [Finite checks](check_rank_cuts.js). Scoped unconditional results. No separation or literature priority claim.

## U3795. A lower bound on one ordinary YES witness

On a graph with $2k$ vertices, $k\ge2$, a fixed deterministic circuit must return the membership mask of **any** clique of size at least $k$ on YES inputs. Its outputs on NO inputs are completely arbitrary. Use affine gates over $\mathbb F_2$ for free and count each binary AND once. The circuit can share and cancel arbitrary expressions and can be redesigned at each size. With $m=\binom{k}{2}$ the number $q$ of ANDs satisfies

$$q\ \ge\ 3m-k.$$

For exact decision the bound is $4m-1$. These conclusions need no compulsory history, auxiliary output word, unique solution or monotonicity. They apply to one mask, not a list with a free external choice.

Compare the [anchored spokes proof](anchored_spokes.md), which gives $k^2-2$ constructively for $k\ge4$. The single-mask numerical gain here is $(k-1)(k-4)/2$ for $k>4$. We do not extract an efficient falsifying graph. [U3750](many_choices.md) covers lists and additive smaller-instance costs under its own hypotheses. We do not inherit those conclusions.

### A full-degree restriction

Fix a partition into $k$ nonempty parts of power-of-two sizes $a_i$ with sum $2k$. Edges within parts are absent. Give every cross edge its own free input bit, for

$$M=\sum_{i<j}a_i a_j.$$

The decision function $D$ is existence of a clique transversal, since every clique has at most one vertex per part. Its truth table has odd weight. Indeed let the product of cyclic groups rotating each part independently act on edge sets. This group has order a power of two. Every orbit except a singleton has even size, and acceptance is constant on orbits. In a fixed graph, each pair of parts has all or none of its cross edges, by transitivity within that pair. Exactly one fixed graph accepts, the one with all cross edges. XOR over the Boolean cube extracts the coefficient of the full squarefree monomial. Thus $\deg D=M$.

This adapts the orbit argument of [half-clique parity](half_clique_parity.md) to different pins and an arbitrary witness. For the graph-property method see [Rivest and Vuillemin](https://doi.org/10.1016/0304-3975(76)90053-0). Their decision-tree result is not being used as a circuit lower bound.

### Paying only once for the shared circuit

Write $y_{iv}(x)$ for the bit marking vertex $v$ of part $i$. For a transversal $a=(v_1,\ldots,v_k)$ let $E_a$ be the product of its $m$ edge bits. Then

$$D(x)=\sum_a E_a(x)\prod_{i=1}^k y_{i v_i}(x) \qquad\text{over }\mathbb F_2.$$

On NO every $E_a$ vanishes, irrespective of the outputs. On YES the selected clique is exactly one transversal, and exactly its term survives. This identity does not require the selector itself to respect any symmetry.

Treat the AND outputs as formal labels. With all affine wiring flattened, the right side has degree at most $m+k$ in the raw bits and labels together. Substitute products in reverse topological order, making each polynomial squarefree at each step. Each step increases degree by at most one because the replaced variable appears at most once in any monomial and its defining product has degree at most two in the remaining variables. This is the [adaptive products](adaptive_products.md) argument applied to the entire verification polynomial. Thus

$$q\ge M-m-k.$$

For decision start with one affine output, giving $q\ge M-1$. The sum over transversals is a mathematical identity that could cost exponential time to expand. No algorithmic use of a free verifier is assumed. Two vertices per part give $M=4m$, proving the claimed bounds on ordinary half-clique by fixing the other pins. For example $k=10$ gives 125 ANDs for search and 179 for decision.

### A control, an NP-complete variant and a transfer

* On the two-per-part restriction choose a Boolean variable per part. Each absent cross edge forbids a pair of choices, giving a 2-CNF. Both decision and witness generation are polynomial time. All the above lower bounds on this restriction are compatible with this algorithm.
* For $k=3t$, use $t$ parts of size four and $2t$ singletons. Now $M=2k^2-3k$. These restricted inputs are NP-complete for decision. Given a 3-CNF with $t$ clauses of three literals, give each clause four choices by duplicating one literal. Join choices across clauses unless contradictory and join each singleton to every vertex outside itself. A transversal picks consistent true literals under some assignment exactly when the formula is satisfiable. The graph and witness transformations in both directions are polynomial. The parity proof uses the **whole** multipartite input domain, not just the reduction image.
* Apply the deterministic affine section of [U3758](otr4_matrix_prefix.md) to its five-bit OTR-4-v2 frames with child data $z=Xy$ of length $M$, $X$ having $b$ columns, and child verifier checking a clique transversal. Any exact frame solver costs at least $t'+M-m-k$ for $1\le t'$ with $2t'-1<b$ and $M-m-k>0$. Indeed, take the first $t'$ ANDs, padding if needed. Their first $t'-1$ pairs of raw matrix forms and one final form span at most $2t'-1$ dimensions. Some nonzero $y$ avoids every nonzero matrix of that span of the form $u y^T$, by counting possible row directions. Fix those forms and take one affine section of $X\mapsto Xy$ over **all** $z$. The first $t'$ products become affine or constant. Project the mask and apply the lower bound. Padding to $t'$ if the original budget was smaller would imply an impossible zero-cost child. This transfer is additive and requires the stated literal encoding.

## U3796. Lower bounds after arbitrary low-rank changes of wiring

Start with the same multipartite pins. Take any topological prefix of $p$ ANDs. As in [U3792 and U3793](path_cuts.md), split on one nonconstant affine operand of each successive gate if needed, so that the gate becomes affine on each cell. Starting at the odd-weight domain, retain the odd child at each split. This leaves a flat with $L\ge M-p$ free coordinates $x$ on which decision has degree $L$. Raw edge bits are affine there. Choosing this cell need not be efficient. It works for all the subsequent depth tests on that suffix.

Let $z$ denote the remaining AND labels. Their paired operands are

$$a(x)+Bz,$$

with $a$ affine and $B$ strictly lower block triangular in the original order (two rows per gate, one column per gate). For **any** assignment of these gates to $h\ge1$ layers, let $C$ be any matrix permitting dependence only on strictly earlier layers, even under an order different from the original one. Set $R=2^h$ and $r=\operatorname{rank}(B-C)$ over the binary field. Then

$$
\begin{aligned}
L&\le R+(R-1)r &&\text{for decision},\\
L&\le m+kR+(R-1)r &&\text{for YES search}.
\end{aligned}
$$

In particular at $h=1$ this measures the rank of the whole residual operand matrix. These bounds apply to every implementation, but the matrices themselves depend on the implementation. The resource counts linear combinations of gate labels, not the number of altered entries.

### Proof by unique consistency and parity

Factor $B-C=UV$ with inner dimension $r$. Introduce $r$ formal bits $w$ and evaluate the shallow circuit with operands $a(x)+Cz+Uw$, obtaining $z(x,w)$. Every label and projected output has degree at most $R$ in the **joint** variables. Enforce $w=Vz(x,w)$. Every input has exactly one solution. Its original gate values and their image under $V$ satisfy these equations by induction in the shallow order. Conversely any solution satisfies the original triangular circuit equations and therefore gives the original gate values by induction in the original order. This argument does not need a triangular correction matrix.

Let $P(x,w)$ be the resulting decision bit or the verification polynomial above applied to the shallow outputs. Its degree is at most $R$ or $m+kR$ respectively. Therefore

$$D(x)=\sum_{w\in\mathbb F_2^r} P(x,w)\prod_{i=1}^r(1+w_i+(Vz(x,w))_i).$$

In Boolean arithmetic the sum kills any monomial missing a $w_i$ and removes all $r$ such variables from surviving terms. This saves $r$ degrees from the product bound and proves both inequalities. For example if $p=o(k^2)$ and $R=o(k)$ the selector needs $\Omega(k^2/R)$ rank on the same cell at every such scale. These rank bounds cannot be added across scales.

A depth-$h$ vertex deletion set of size $t$ gives a special $C$ by zeroing both rows and the column of each deleted gate, at rank cost at most $3t$. The remaining vertices admit a depth layering, and isolated vertices can go anywhere. In the other direction a single shared parity of many products feeding many more can have rank one and arbitrarily large vertex deletion cost at depth one.

### Finding the minimum rank for a fixed schedule

For prescribed layers write $B_{I,J}$ for the rows of gates in $I$ and columns of gates in $J$, with indices below denoting layer ranges. The optimum over $C$ is

$$\sum_{j=1}^h \left(\operatorname{rank}B_{\le j,\ge j}
 -\operatorname{rank}B_{< j,\ge j}\right).$$

This is triangular minimum-rank completion, compare [Woerdeman (1989)](https://doi.org/10.1016/0024-3795(89)90695-2). In the difference matrix the suffix of each row in layer $j$ is prescribed from column layer $j$ onward. Previous rows already have these suffixes fixed. Projecting onto this suffix shows that the displayed increment is mandatory. Choose rows giving a basis of the new suffix directions modulo old ones and extend their free prefixes by zero. Fill each other row by the corresponding linear combination of previous and newly chosen rows. Its suffix is correct and the number of new dimensions is exactly the increment. Gaussian elimination constructs a minimizer. This does not optimize over layer assignments.

## U3797. Exact counting without a supplied structural cut

Consider any explicit affine/AND DAG with a single designated output. After $p$ prefix gates as above, now visit **all** cells. On a cell let $b=\operatorname{rank} B$ and let $t$ be the minimum vertex cover size of the simple undirected graph of residual dependencies, after affine cancellation. With a polynomial factor in the input description length suppressed, the deterministic time is at most

$$O^*\left(\sum_{\text{cells}} \min(2^b,5^t)\right)$$

with polynomial working space. The prefix and order are chosen up front. No oracle for functional identities is needed.

1. Use $C=0$ in U3796. The output and the $b$ consistency equations are quadratic jointly in $x,w$. Expand each zero equation $f=0$ using $(1+(-1)^f)/2$, including the requested output value. There are at most $2^{b+1}$ quadratic signs. Sum over both $x$ and $w$ at once. Uniqueness gives the correct ordinary integer count. For a cross term $uv$ write the phase as $uv+uA+vB'+D'$ with $A,B'$ affine in the other bits. Summing over $u,v$ leaves twice the sign of $D'+AB'$. Iterate and evaluate the affine remainder. This uses polynomial bit lengths and space by streaming, as in [U0003, section 4](https://chatgpt.com/library?file_id=libfile_77941a32189481919d4abfde7ff1232e&account_id=personal) and [U3794](path_cuts.md).
2. Leaving depth at most one means hitting every edge. Test vertex cover budgets $j=0,1,\ldots$ while $5^j\le 2^b$, by branching on the two endpoints of an uncovered edge and decreasing the remaining budget by one. The total search through budget $j$ is $O^*(2^j)$. At first success apply U3794 with the returned structural cut. Its factor per deleted product with label $v$ and substituted operands $A,B'$ follows from
   $1[v=AB']=1/2+(-1)^v(1+(-1)^A+(-1)^{B'}-(-1)^{A+B'})/4$.
   The other gates are a single layer, so all exponents are quadratic in inputs and deleted labels. The original acyclic circuit ensures unique consistent labels. If the budget search fails, use step 1. In both cases the discovery work fits the bound.

For a separation of parameters, form $j$ independent products, and feed their common XOR into one operand of each of $j$ further products with fresh other operands. Use all sinks in the output parity. This displayed circuit has $b=1$ and dependency graph $K_{j,j}$ with $t=j$. The rank method avoids an exponential structural-cut estimate. This says nothing about the optimum circuit for that function.

## What this leaves open

A prefix can consume all the free dimensions. Even before that, the exact decision bound at depth one gives $b\ge M-p-2$ on an odd cell. We get neither a universal fast counting algorithm nor the circuit-class hypotheses of [Williams](https://doi.org/10.1137/10080703X). The bound on an individual cell also does not show that the sum over cells is large. The two-choice control has polynomial algorithms despite the rank floors. Polynomial-time witness generation would yield polynomial-size uniformly constructible circuits by unrolling a clocked computation. Every bound here fits that budget. Exact parity is sensitive to one error, so no inverse-polynomial lower bound on randomized failure follows. No relativization or algebrization barrier has been overcome.
