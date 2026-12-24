# Many choices in one half-clique list circuit

24 December 2026. Scoped unconditional theorem and a contrasting upper bound. No separation or literature priority claim. [Finite checks](check_many_choices.py).

The starting points are the [paired list proof](list_clique.md), [anchored spokes](anchored_spokes.md), and [U3747, affine errors](affine_padding.md). The paired list construction, also analyzed in the project note *One graph against a list of programs* (24 December, pp. 7–9), uses one expendable vertex per group. On $2k$ vertices its leading term $b(k-b)$ is at most $k^2/4$. The single-answer anchored result gives $k^2-2$, without the list guarantee. Here many alternatives per group give $k^2-O_d(k^{3/2})$ **even for a shared list of $L\le k^d$ answers**. The argument also charges this cost on top of arbitrary smaller half-clique list search. A polynomial list with *individual* budgets behaves differently.

## Model and statement

A fixed Boolean DAG has free constants, affine maps over $\mathbb F_2$, cancellation and fan-out. Charge all binary ANDs once. Its $L\ge1$ explicit membership masks share every wire. Grant a free final choice of any valid mask. Charge any earlier checking, branching or feedback used to produce the list. On YES at least one mask must specify a clique meeting the threshold. NO behavior is arbitrary. Write $S_L(X)$ for minimum cost on a graph family $X$ with its given threshold.

Use a clique of $r\ge2$ core vertices and $b\ge1$ groups of at least two options. Each group is independent internally and fully joined to every other group. For each option vertex, its row of $r$ pins specifies missing edges to the core. Require a zero (clean) row in each group. Let $q_i$ be initial group sizes, $k=r+b$, and $\sum_i(q_i-1)=k$. This family $P$ has $2k$ vertices. Its maximum cliques contain the entire core and one clean option per group.

Let $Q=\max q_i$, $a=\lceil\log_2(Q+1)\rceil\le r$, $p=r-a+1$ and $\rho=1/(2^a-1)$. For $2\le q\le Q$ put $z=2^{\lfloor\log_2 q\rfloor}$ and

$$ B(t)=\frac{1+(t-1)(1+(t-1)\rho)/t}{t},\qquad
\beta(q)=\min\{B(2),B(z)\},\qquad
c=\min_{2\le q\le Q}\frac{\log(1/\beta(q))}{q-1}. $$

Use the same log base for $c$ and $\log L$. Define

$$ D=p\max\{0,k-\lfloor(\log L)/c\rfloor\}. $$

**Theorem.** $D\le S_L(P)\le kr-b$. For unrestricted half-clique $X$ on $2u$ vertices ($u\ge2$) with complete join and threshold $u+k$,

$$ S_L(X\vee P)\ \ge\ S_L(X)+D . $$

A deterministic polynomial-time transformation of an explicit list circuit either finds one YES input defeating all candidates or removes at least $D$ products and returns an $X$ list circuit. Each child YES error lifts to an error of the supplied parent. Without $X$, below $D$ it always finds a common failure, even with a **unique** $k$-clique. Polynomial time is measured in the full explicit circuit, list and graph sizes. The exact constants are computable by rational powers, e.g. $\lfloor\log L/c\rfloor$ is the largest integer $j$ with $L^{q-1}\beta(q)^j\ge1$ for some $q$.

## 1. Discarding options without leaving accidental solutions

Anchor the old graph, if present, at a $u$-clique plus isolates. Keep its actual pins variable in the circuit. Start all currently available rows at zero. When a group has only one available row, fix that row permanently to zero. At every stage use the **current** circuit, including all previous substitutions.

At the anchor, linearize in all still variable rows. Visit products in order, recording the affine slope of the first operand after earlier replacements. Replace the product by its second operand times the first operand's value at the anchor with zero rows. Let $A$ stack the recorded slopes. On $\ker A$ every replacement is exact by induction. Conversely preserving every recorded first-operand value implies membership in this kernel.

If one available row in a nonsingleton group has rank at least $p$ in its columns of $A$, select $p$ independent columns there. Call those pins $C$. We remove at least $p$ products while keeping all other row pins and the old graph free. The following details are important for unrestricted sharing.

Return to the current circuit before linearization. Visit products in order. If an operand contains a free pin of $C$ with coefficient one, prefer the first such operand in operand order. Solve for one such pin so that this operand equals its value at the zero-row anchor. Substitute globally and save the reconstruction. Replace this product by zero or the other operand accordingly, applying the pivot substitution to that other operand too. Use explicit affine forms in pins and surviving gate labels, without further product simplifications. Earlier surviving products are independent of the remaining free pins of $C$, so every reconstruction is acyclic. Each pivot removes a distinct product.

To see that no selected pin survives, specialize the other pins back to the anchor, including zero for every row pin outside $C$. The zero assignment on surviving selected pins reconstructs the original anchor. For any assignment on them, each first operand at its visit was pinned or already independent of the then remaining selected pins. Its value therefore stays at the anchor value. Thus the reconstructed change lies in $\ker A$ and is supported in $C$, forcing it to be zero. A surviving literal free pin could be set to one, a contradiction.

Now set one of the $a-1\ge1$ unselected pins of this same row to one and the rest of its unselected pins to zero. **The discarded option is permanently dirty**, regardless of every reconstruction or later specialization. Simply leaving a reserved row available could allow an unintended clean answer. The surviving options are still free. Recompute the anchor execution and $A$ after each deletion. Updating affine coefficient vectors and saved output expressions takes polynomial time without expanding products into formulas.

## 2. Forcing simultaneous misses on the remaining options

Stop when no eligible row has rank $p$. For each remaining variable row there are at least $a$ independent directions supported entirely on that row in $\ker A$. Fix such a basis of $a$ directions per row. Any combination across rows lies in the same kernel. In particular the complete list at the anchor is affine in the direction coefficients. All discarded options stay dirty.

Consider a remaining group of size $q\ge2$. Retain $t=2$ or $t=z$ options attaining $\beta(q)$, where $z$ is computed for this current size. On excluded rows set a fixed nonzero direction. Label the retained options by all $\log_2 t$-bit strings. Choose the unique clean label $Y$ uniformly. On every other retained row choose an independent uniform nonzero $a$-bit coefficient vector. Use independent draws across groups. Every draw forces a unique choice in each group. For each mask, XOR the labels of its marked retained options, giving an affine prediction. Validity requires every predicted label to be correct, even if the mask also fails other tests.

For a nontrivial character of a group's correct label, multiply it by **any** linear character of that group's noise coefficients, including contributions to predictions in other groups. If the latter is nontrivial on $h$ retained rows, each such dirty row has character mean $-\rho$. When $h=0$ the mean of the product vanishes by uniformity of the label. Otherwise its absolute value is at most

$$ \frac{h\rho^{h-1}+(t-h)\rho^h}{t}
\le \frac{1+(t-1)\rho}{t}. $$

Indeed $\rho\le1/3$ and $h\rho^{h-1}\le1$. For a trivial label character use the bound one. Expand the indicator of exact prediction by averaging all binary characters of the concatenated label error. In each term independence factors the expectation over groups, even when each output mixes every group. Affine constants only affect signs. Averaging the bounds gives match probability at most $\prod_i\beta(q_i')$ for a candidate, where $q_i'$ are surviving sizes and singleton factors are one. **No independence between candidates is used.**

Write $E=\sum_i(q_i'-1)$. If $E>\log L/c$, the expected number of matching candidates is at most $L\exp(-cE)<1$ (natural logs here). Hence all candidates can be defeated on one graph. The old anchor has maximum exactly $u$, so valid joined masks must attain the maximum on both parts.

For a polynomial-time construction, use only a shortest prefix of nonsingleton groups in any fixed order whose product of factors is below $1/L$. Force unique choices in every unused group by fixed nonzero directions on all but one row. We have $B(2)\le5/6$ and $B(z)\le3/z$ since $\rho\le1/Q$. Thus $\beta(q)\le q^{-1/12}$ (use $5/6$ up to 7 and $6/q$ from 8 onward). Before the last group the product of sizes is at most $L^{12}$, so the number of character terms is at most $QL^{12}$. Fix clean labels and then dirty coefficient vectors group by group, at each move keeping the smallest conditional expected number of matching predictions on the prefix. Each choice has at most $2^a\le2(Q+1)$ options. Compute each expectation by the same character expansion with fixed factors evaluated directly and unfixed rows averaged as above, summing over a still unknown clean label if necessary. Rational bit lengths are polynomial by the common finite sample denominator. At the end the count is zero. This is a worst-case complexity bound, not a claim of practical efficiency.

## 3. The remaining case and scale

If $E\le\log L/c$, at least $k-\lfloor\log L/c\rfloor$ options were deleted, each removing $p$ products. Fix one clean row per group and force every other remaining row dirty. Restore the unrestricted old graph through the saved substitutions. Every old YES graph extends and any qualifying joined clique uses at least $u$ old vertices because the added part contributes at most $k$. Project all $L$ masks to obtain the child with the stated lifting property. This proves the additive inequality. Without an old graph the same count alone forces the lower bound for a covering list.

For the upper bound, on each group test cleanliness of the first $q_i-1$ rows with $r-1$ products each. Choose the first clean option or default to the last. Maintaining the prefix of earlier failures takes at most $q_i-2$ more products for nonsingletons, since successive prefix differences give the selected bits. This sums to $kr-b$ since each initial group has at least two options.

Distribute the $k$ extra options evenly across $b=\lceil\sqrt{k}\rceil$ groups. Then $Q=1+\lceil k/b\rceil$, $p=k-O(\sqrt{k})$ and $c\ge(\log Q)/(12(Q-1))$ by concavity of log. For each fixed $d$ and $L\le k^d$ the lower bound is $k^2-O_d(k^{3/2})$. This also holds for unrestricted list search on $2k$ vertices by restriction. The matching leading upper bound here is only on the constructed promise. For example $k=1024,b=52,r=972,Q=21,a=5,L=8192$ gives $D=968(1024-94)=900240$.

## 4. Why independent small budgets can succeed

Let $w=\lceil\log_2(4kr)\rceil$ and use the field of $2^w$ elements. Interpret each missing row as coefficients of a polynomial of degree below $r$. For each **fixed** field element $\lambda$, evaluating all rows at $\lambda$ is binary linear. Use the same priority solver on the $w$-bit evaluations. It needs at most $kw$ products per candidate. There are fewer than $8kr$ candidates. Each dirty row vanishes at at most $r-1$ field elements, and there are at most $k$ dirty rows by the promise. Hence more than three quarters of the candidates give correct masks on **every fixed input**. The list is uniform in polynomial time, e.g. enumerate degree-$w$ binary polynomials and test irreducibility by trial division, then generate the linear maps. This uses the classical univariate root bound.

Consequently a separate near-quadratic lower bound for some individual member of every covering polynomial list is false on this promise. Sampling a fixed-index circuit also differs from treating the index as an input to a single DAG. Index-dependent coefficients, selection, verification and routing must be accounted for in the latter model. The lower bound permits final verification for free only as a list success criterion.

## 5. Finite controls

The [checker](check_many_choices.py) uses exact rationals for the 900240 example and verifies the four-label character inequality on 12,288 character combinations. In 300 seeded circuits it checks 1,236 option deletions and 9,600 reconstructions with four independent background pins. A further 100 structured two-answer circuits on 18 vertices each have 12 products, three groups of four and six core vertices. Here $D=16$. The check finds a unique-witness common miss by small enumeration after deletion and verifies it on the original marker outputs, interpreting each marker as one of two designated choices. It also enumerates 1,369 promised inputs for two groups of three with two core vertices, finding at most two failures among 16 separate field-evaluation candidates per input. These checks do not constitute a formal verification or implement the large-instance conditional expectation algorithm.

## 6. Closure audit

The input has $\binom{2k}{2}$ bits. This is a linear-in-input lower bound. A fixed program solves this promise by scanning the rows. Even the additive theorem consumes new vertices and cannot force superpolynomial growth by partitioning one input into such pieces. Restricting an arbitrary polynomial-time program or an enumerated list of short programs need not put its total shared gate count below $D$. Hardness of the resulting list on unrestricted inputs remains open. A time-bounded conditional description of a witness must include the program and any private constants, with the graph available for free as input. Plain conditional description length is bounded by a fixed exhaustive search. Its running time is the relevant missing constraint. Neither the gate substitutions nor the clocked enumeration in [U3747's companion discussion](affine_padding.md) supplies a separation against relativization or algebrization. An oracle gate has no assumed cheap implementation in the charged basis.

Related background includes [Boyar and Find on vector multiplicative complexity](https://arxiv.org/abs/1407.6169), [constructive gate elimination](https://arxiv.org/abs/2604.23958), and [Aaronson and Wigderson on algebrization](https://www.scottaaronson.com/papers/alg.pdf).
