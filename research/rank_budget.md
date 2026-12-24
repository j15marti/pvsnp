# Rank after SAT restrictions, from both directions

24 December 2026 · [Two-input increment](two_anchor.md) · [Low-degree identities](yes_kernel.md) · [Checks](check_rank_budget.py)

**Scope.** These are unconditional structure theorems and a test for further progress. The test has not been met. The lower bound on high-degree output rank holds for every satisfying-assignment selector. The interval estimates explain what a polynomial upper bound would force after arbitrary circuit-dependent restrictions. They also explain why the proved increment by itself stops at linear growth.

## 1. The cost represented by a rank

Use [fixed-slot SAT search](audit_groups.md). There are $t=2^b$ variables, $b=\lfloor\log N\rfloor$ and $M=\lfloor N/(3(b+1))\rfloor$ slots. Write $Y_N$ for the satisfiable strings. All logarithms are binary. Functions and dimensions are over $\mathbb F_2$, and all degrees refer to unique multilinear representatives on a Boolean cube. Write $\mathcal P_d(Y)$ for functions on $Y$ admitting **some** extension of degree at most $d$ to the whole input cube.

Given a circuit with $s$ binary ANDs and free affine operations, list the gate functions in topological order. Restrict an instance of size $n$ to a smaller problem of size $m$ in such a way that each new AND operand is expressible as an affine combination of smaller inputs and earlier gate values. Require that the substitution takes smaller YES inputs to larger YES inputs, and require an affine recovery of a legal smaller answer from the smaller inputs and the gate values. All these conditions need hold only on the smaller YES domain. This includes affine embeddings with affine answer recovery, and also the final triangular substitutions of the [two-anchor proof](two_anchor.md). For the latter the operand identities come from the actual topological substitutions, followed by specializing the controls. An arbitrary nonlinear instance map does not qualify for free.

Let $V$ be the span of the restricted gate values and all affine functions on the smaller YES domain. Put

$$
r=\dim V-\dim\mathcal P_1(Y_m).
$$

Apply the partial-function argument of [U3655, Theorem 1](../latex/HC69/HC69.tex) to all the outputs together. Scan the restricted gates in order. Replace a dependent gate by its affine expression in the smaller input and earlier kept gates. This leaves a correct selector with at most $r$ ANDs. In particular $s(m)\le r\le s$ for the fixed-slot problem. A minimum circuit has independent gates modulo affine functions before restriction. The argument counts actual shared values only once. For the two-anchor reduction with $j$ pivots, $r\le s-j$ because the $j$ marked gates are all affine in earlier values on the final slice.

The following splitting is useful for every $d\ge1$.

$$
r=\underbrace{\dim(V\cap\mathcal P_d)-\dim\mathcal P_1}_{\ell_d}
 +\underbrace{\dim V-\dim(V\cap\mathcal P_d)}_{h_d}.
$$

It distinguishes linear combinations of gates of low degree on the promise from genuinely higher-degree directions. The individual gates need not be low degree for their span to contain low-degree elements. The [kernel theorem](yes_kernel.md) calculates exactly which full-cube identities must be factored out at degrees below $7(b+1)$ on a fixed-slot instance of width $b$.

## 2. Many high-degree directions are mandatory

Fix an integer $1\le R<M$. Set $P=2^a$ and $k=\lfloor(M-P-R)/2\rfloor$ with $a,k\ge1$ and $t\ge P+R+k$. Let $D=ak$.

**Theorem 1.** For every selector $y$ on $Y_N$ and every nonempty set $S$ of at most $R$ output coordinates, the parity $\sum_{v\in S} y_v$ has no extension of degree below $D$. This holds for every choice of the witnesses, with no common tie-breaking convention.

**Proof.** Choose $z\in S$ and an aligned block of $P$ identifiers avoiding $z$ (there are at least two such blocks before excluding the one containing $z$). Pin its variables to a table $T$ with $T[0]=1$ and every other entry zero, using $P$ units. Pin members of $S$ outside the table other than $z$ to zero. Choose $k$ fresh variables $U_1,\ldots,U_k$ outside $S$ and the table. Put $U_{k+1}=z$. Require $U_1=1$. For each of $k$ independent $a$-bit addresses $u_i$ include the two clauses

$$
(\neg U_i\lor\neg T[u_i]\lor U_{i+1}),\qquad
(\neg z\lor T[u_i]\lor T[u_i]).
$$

This uses at most $P+R+2k$ slots. Pad by tautologies. The raw bits depend affinely on the addresses. Every tuple is satisfiable, as seen by setting $U_{i+1}=\prod_{j\le i} T[u_j]$. At zero addresses the first clauses force $z=1$. At every other tuple a second clause forces $z=0$. All remaining members of $S$ are constants, including any that lie in the table. The output parity on this cube therefore equals a constant plus the point indicator at zero. Its degree is exactly $ak$, and an affine substitution cannot increase degree. $\square$

**Rank consequence.** Map output coefficient vectors to functions modulo $\mathcal P_{D-1}(Y_N)$, assuming $D\ge2$. The kernel has no nonzero vector of weight at most $R$. Different vectors of weight at most $\lfloor R/2\rfloor$ have different images. Thus for the gate span of any such selector, including any larger circuit restricted as in Section 1 to recover this selector,

$$
h_{D-1}\ \ge\ \log\sum_{j=0}^{\lfloor R/2\rfloor}\binom tj .
$$

For any fixed $0<\rho<1$ take $R=\lfloor\rho M\rfloor$ and $a=b-2\lceil\log b\rceil$. Then $P=o(M)$, $D=((1-\rho)/6-o(1))N$, and the high-degree rank is $\Omega_\rho(N\log b/b)$. This is linear degree on a fully satisfiable restriction, together with many independent directions modulo all lower degrees. The coding argument uses [U3383, Section 1](three_spine_agents/A3_cas_reusable_certificates/2026-12-17_150719Z_sparse_rank_coding_marker_mode_acquisition.md) and is related to [Boyar and Find](https://arxiv.org/abs/1407.6169). Here the parity obstruction is forced by a search relation on a promise.

There is a matching order ceiling on the *output* dimension alone. The small linear image in [Section 7 of the two-anchor proof](two_anchor.md) contains a witness for every YES instance. Choosing answers inside it makes all output parities span at most $O(N\log b/b)$ dimensions even before taking any quotient. This gives no inexpensive circuit for the choice. The dimension of internal gate functions can be much larger.

## 3. One distribution can detect all low-degree directions

Use the sign convention in which a literal is true when the addressed bit equals its sign. Sample an assignment $y$ uniformly. Independently sample each slot uniformly among clauses satisfied by $y$. Tail bits are fair and independent. Write $\mu$ for this distribution on $Y_N$. For each slot, this is equivalent to choosing three independent uniform addresses and one of the seven nonzero truth patterns uniformly, then setting signs accordingly.

**Theorem 2.** For all sufficiently large $b$ and $0\le d\le 2^{3b/4}$, every nonzero $f\in\mathcal P_d(Y_N)$ satisfies

$$
\Pr_{X\sim\mu}[f(X)=1]\ \ge\ 2^{-7d-1}.
$$

In particular a direction of logarithmic degree that survives the YES promise has inverse-polynomial mass under this one distribution. The bound is about nonzero restrictions. A nonzero full-cube polynomial may vanish on all YES inputs.

**Product observation.** On each of several finite sets with its own distribution, suppose every nonzero function representable by degree at most $j$ has probability at least $2^{-Cj}$ of being one, for every $j\ge0$. Then the product distribution has the same property for total degree. For the last factor take a basis adapted to the increasing degree spaces, giving each basis element its first degree $w$. Expand a total-degree-$d$ function in that basis. Its coefficient functions on the earlier factors have degrees at most $d-w$ by expanding each raw monomial. Pick the largest $w$ with a nonzero coefficient and one such coefficient. By induction it is nonzero with probability at least $2^{-C(d-w)}$. Wherever it is nonzero the last-factor function is nonzero of degree at most $w$, as required. A full Boolean cube has $C=1$ by summing over a highest-degree monomial.

**A typical assignment.** On one literal field consider the graph $G_y=\{(a,y_a):a\in\mathbb F_2^b\}$ with uniform address. Put $q=2^b$. With probability at least $1-2^{-(2^{3b/4}+1)}$ over $y$, every nonzero function of degree at most $j$ on this graph has relative weight at least $2^{-5j}$ for all $j$.

For $1\le j\le b/5$, take any nonzero multilinear polynomial of degree at most $j$ in the $b+1$ field bits. Its expected number of ones on the graph is at least $q2^{-j}$ by the cube bound. The indicator values at distinct addresses are independent, so the probability of fewer than half this expectation is at most $\exp(-q2^{-j}/8)$ by the multiplicative Chernoff bound. There are at most $2^B$ polynomials to consider with

$$
B=\sum_{i\le b/5}\binom{b+1}{i}\le 2^{0.74 b}
$$

for large $b$, using the binary entropy bound $H_2(1/5)<0.722$. A union bound over these polynomials and all such $j$ gives the claimed error since $q2^{-j}\ge2^{0.8b}$. For $j>b/5$ any function nonzero on the graph has weight at least $1/q$. Nonzero constants have weight one.

**A single slot and then all slots.** Fix a typical $y$. If a degree-$j$ function is nonzero on the satisfied clauses, choose a literal position true at one nonzero point. Conditional on that literal being true, its field is uniform on $G_y$ and the other two fields are uniform independent cubes. This event has probability $4/7$ within the satisfied clauses. The product observation gives conditional weight at least $2^{-5j}$. For $j\ge1$ the resulting weight is at least $2^{-6j}$, and degree zero is immediate. Applying the observation again over slots and the tail gives $2^{-6d}$ whenever the function is nonzero for this assignment.

**Reaching those assignments.** Fix a degree-$d$ representative and one YES point where it equals one. Choose a satisfying assignment for that point. Freeze the addresses, truth patterns and tail at their observed values. As we vary $y$, each required sign is affine in one bit of $y$. Thus the representative at these fields is a nonzero polynomial of degree at most $d$ in $y$. It is one for a fraction at least $2^{-d}$ of assignments. Removing atypical assignments leaves at least $2^{-d-1}$. Multiplication by $2^{-6d}$ proves the theorem. $\square$

**Common sample for many circuits.** Suppose a list of at most $2^B$ spaces $V$ as in Section 1, each of dimension at most $a$, is specified independently of the random samples. With probability at least $1-\eta$, the same

$$
\left\lceil 2^{7d+1}\big((B+a)\ln2+\ln(1/\eta)\big)\right\rceil
$$

samples preserve the rank of $V\cap\mathcal P_d$ for every space. Indeed there are at most $2^{B+a}$ nonzero functions to hit. Affine columns are included, so the assertion survives quotienting by them. For all circuits of at most $S$ ANDs at this length, one can take $a=N+1+S$ and $B=O(S(N+S)+1)$ by listing flattened operands and padding with zero gates. This gives polynomial sample size for polynomial $S$ and $d=O(\log N)$. Existence of one list says nothing about efficient certification that a given list works.

**Limit.** Equalities on such samples need not imply equalities for the higher-degree directions forced by Theorem 1. Even a point indicator at one specified YES string takes only $N-1$ products, and an evaluation set detecting every such indicator would have to contain all of $Y_N$. These point indicators are a control for general circuits, not a claim about gates in minimum selectors.

## 4. The exact sample threshold for a forced parity

There is a large difference between detecting a function known to have low degree and certifying that its degree must be high. Here a sample is just a set of YES inputs with the selector's values. The test asks whether those listed values admit any extension of degree below $D$. It cannot inspect the circuit or require the extension to be a correct selector elsewhere.

**Theorem 3.** Fix the parameters and any one parity from Theorem 1. Exactly $2^D$ input evaluations are necessary and sufficient to certify its degree lower bound $D$ in this model. The upper set works for every selector at once. A single set of size at most

$$
2^D \sum_{i=1}^R\binom ti
$$

suffices for all the parities simultaneously. With the fixed-$\rho$ parameters of Section 2 the base-two logarithm of the optimum joint set size lies between $D$ and $D+O_\rho(N\log b/b)=D+o(N)$.

**Proof.** The size-$2^D$ address cube of Section 2 has distinct raw strings, since all the address bits appear explicitly. The sum of the forced parity on the cube is one in $\mathbb F_2$. The sum of any lower-degree polynomial on that cube is zero. Take a union over supports for the simultaneous claim.

Conversely on any set of fewer than $2^D$ distinct inputs **every** labeling admits degree below $D$. For completeness suppose there were a linear dependence among the evaluation rows of all monomials of degree below $D$. Some nonempty subset of points then has zero sum against every such monomial. It must have at least $2^D$ points by induction on $D$. For $D=0$ this is tautological. For $D\ge1$ the constant test gives even cardinality, so a coordinate splits the subset into two nonempty parts. Multiplication by that coordinate or its complement localizes all tests of degree below $D-1$ to each part. Both parts therefore have size at least $2^{D-1}$. This proves row independence and interpolation, the usual [Reed–Muller dual distance](https://arxiv.org/abs/2002.03317) argument. $\square$

Even a fully adaptive list of fewer than $2^D$ evaluations has zero observed dimension modulo **all** degree-below-$D$ extensions, coordinate by coordinate. This does not constrain a symbolic argument about the whole cube. Indeed the proof of Theorem 1 is such an argument.

**A second limit when the quotient is just affine.** Fix any list of $K\ge1$ satisfiable inputs before selecting witnesses. There exists a selector on the full YES domain whose output span on that list has dimension at most $M+\lceil\log K\rceil+1$. As in [U3650](../latex/shared_selectors_2026-12-22/Selectors.tex), for each formula choose one true literal per slot under a satisfying assignment and record the at most $M$ required indices and their values. A random matrix with $t$ rows and $d=M+\lceil\log K\rceil+1$ columns fails to project its image onto a specified set of at most $M$ indices with probability at most $(2^M-1)2^{-d}$. The union bound over the list gives a matrix working for all of them. Match the required values using that image and extend the choices arbitrarily to all other YES inputs. This also bounds the rank after quotienting by affine functions. No claim of minimum implementation cost is made.

For polynomial $K$ this is $O(M)$, whereas Section 2 forces $\Omega(M\log b)$ output rank globally for every selector. A list that forces that order simultaneously for **all** witness choices therefore needs $2^{\Omega(M\log b)}$ points. This order in the exponent suffices for the affine quotient. Use Section 2 with $k=1$, $a=2$ and $R=\lfloor M/2\rfloor$, and take all its four-point tests. The two lower bounds have different quantifiers. Every fixed circuit's ordinary rank has a short basis of evaluation rows chosen after the circuit is known.

## 5. A finite budget across lengths

Take either $s_j=s(2^j)$ with scale $x_j=j$, or the [capped model](overlap_chain.md) with $s_j=c(j)$ and $x_j=\log j$. Choose $j_0$ large enough that the costs are positive and nondecreasing. Copying slots, extending indices and padding by tautologies supply the required embeddings. On capped inputs the old validity promise is retained. Theorems 1 and 2 used the full fixed-slot universe. The following budget argument needs only the rank inequalities of Section 1 and applies to both models.

For every $i<j$ in this range, take any minimum circuit at $j$ and an admissible restriction to $i$. Use its resulting rank $r_{ij}$ to define

$$
w_{ij}=\log(s_j/r_{ij})\ \le\ \log s_j-\log s_i .
$$

Different edges may use different circuits and restrictions, and they need not compose. For any nonnegative weights $p_{ij}$ on a finite set of edges with right endpoints at most $J$ and with $\sum_{i<k\le j}p_{ij}\le1$ at every elementary step $k$,

$$
\sum_{i<j}p_{ij}w_{ij}
\le\sum_{k=j_0+1}^{J}\log(s_k/s_{k-1})
=\log(s_J/s_{j_0}).
\tag{1}
$$

The inner sum in the capacity constraint is over all edges containing step $k$. To prove (1), telescope each edge bound and interchange the finite sums. Nonnegativity of the step costs is essential. For disjoint intervals take all weights one. For a maximum over a finite list there is no fractional advantage. If $F(j_0)=0$, the recurrence $F(j)=\max(F(j-1),\max_{i<j}(F(i)+w_{ij}))$ over available edges computes the disjoint optimum. Its increments are nonnegative and pay for every edge by telescoping, so they also bound any fractional packing.

**Simultaneous retention on most scales.** For $\lambda>0$ mark an endpoint $j$ if *some* minimum circuit and *some* admissible restriction violate

$$
r_{ij}\ \ge\ s_j\,2^{-\lambda(x_j-x_i)}.
\tag{2}
$$

Take the rightmost marked endpoint, choose a witnessing interval $(i,j]$, discard every marked endpoint it covers and repeat to the left. The resulting disjoint intervals cover every marked endpoint, hence by (1)

$$
\lambda\sum_{j\ {\rm marked},\,j\le J}(x_j-x_{j-1})
\le\log(s_J/s_{j_0}).
\tag{3}
$$

Thus if $s_J\le C2^{p x_J}$, the lower weighted density of unmarked endpoints is at least $1-p/\lambda$ for every $\lambda>p$, with weights $x_j-x_{j-1}$. This upgrades a record-subsequence test to a density statement. At a single unmarked endpoint the bound holds simultaneously for every smaller length, minimum circuit and admissible restriction. In the capped model the one-slot specialization gives $r_{j-1,j}\ge (1-1/j)^\lambda s_j$. For fixed $\lambda$ the permitted fractional loss is at most $O(\lambda/j)$ there.

**One space of surviving parities.** At an unmarked endpoint fix an optimum with $s_j$ gates. Suppose $K\ge1$ restrictions all have rank at least $R$ for an integer $R$. There is one subspace of gate coefficient vectors of dimension at least $\max(0,R-\lceil\log K\rceil)$ that remains independent modulo affine functions under every one of them. Draw that many independent uniform random rows of length $s_j$ (independence here means independent draws). Any particular nonzero row combination is uniform and lands in the kernel for one restriction with probability at most $2^{-R}$. A union bound over all nonzero combinations and all restrictions is strictly below one. This concerns parities of gates. There need not be an equally large common subset of gate indices.

For a concrete control, on the fixed-slot YES domain ask instead for every squarefree monomial of degrees $2$ through a fixed $D\ge2$. Its exact minimum is $\sum_{a=2}^D\binom Na$ for large $N$. The lower bound follows from the [absence of low-degree identities](yes_kernel.md), and one product per monomial suffices. Under any injective affine embedding of the entire smaller input cube taking YES to YES, the rank of that implementation is exactly the corresponding smaller sum. An affine left inverse gives the lower inclusion of spans and degree gives the reverse. Even arbitrarily high fixed polynomial growth can therefore coexist with strong simultaneous retention on this very domain. The assignment requirement must do additional work.

## 6. A narrower target for a uniform separation

For each size fix a raw encoding order and choose the lexicographically first minimum selector. If $\mathsf P=\mathsf{NP}$, one polynomial-time program prints these circuits from the unary size. Indeed SAT self-reduction gives a polynomial bound on the minimum. Given a unary gate bound and a description prefix, existence of a completion is a fixed second-level polynomial-hierarchy question. Guess the description and universally test every formula and proposed satisfying witness, requiring the selected assignment to satisfy whenever that witness does. Include index legality in the capped version. Under equality the polynomial hierarchy collapses to P. Increase the gate count until feasible and then choose successive bits by prefix tests. The raw description length is polynomial in the size and gate count. This proves the uniformity assertion without assuming that circuit minimization is easy unconditionally.

For a finite test, take any list of intervals up to $J$ and use only the canonical optimum at each right endpoint. If for arbitrarily large $p$ some finite list yields $F(J)>p x_J$, (1) rules out a polynomial bound on the optima. This is a sufficient nonuniform target, since polynomial-size SAT decision circuits would yield polynomial-size selectors by fixing variables successively and using the decision circuits on the restricted instances. It permits sparse lengths, losses of different sizes, and no nesting of the restricted circuits. Neither a large enough list nor a single superpolynomial drop is known.

For the weaker uniform goal one could instead use the printer's actual code to select the restrictions. To make this distinction precise, a printer with running time at most $A n^a$ in unary size $n$ has output length at most that bound under the ordinary one-symbol output convention. Use $n=2^j$ in the fixed-slot version and $n=j$ in the capped version. If its answers at the selected endpoints are correct minimum circuits, (1) forces $F(J)\le \log A+a x_J-\log s_{j_0}$. Refuting every proposed printer on a finite set of lengths would suffice. This observation gives no independent lower bound. Existence of such a polynomial printer is itself equivalent to equality, since evaluating the printed selector and checking its answer decides SAT.

**Where the forward result stops.** The two-anchor pivots force an additive loss proportional to added input length. With doubling and only a linear increment, a profile $s_j=C2^j$ for large fixed $C$ satisfies every such lower bound. Its entire logarithmic budget is just $J-j_0$. With smaller slot increments the same control is $c(j)=Cj\log(2j)$. The density and packing inequalities cannot turn this into a contradiction. Nor may a quadratic [auditor cost](block_audit.md) be substituted for selector rank. That circuit reads a different input.

The next useful test is to bound the rank left **after** the delayed substitutions. For example, if a chosen restriction has sampled rank at most $a$ modulo affine functions on a common sample from Section 3, and the high-degree quotient has dimension at most $h$, then $r\le a+h$ provided the sample preserves the low-degree part. This is an upper bound only when both estimates are justified. Section 2 shows why one cannot simply discard $h$. The current results neither control that quotient for arbitrary shared computations nor supply superpolynomial growth. The oracle comparison in [Section 7](two_anchor.md) applies to the ordinary-gate estimate. No complete nonrelativizing or nonalgebrizing proof follows.

## 7. Finite controls

Run [check_rank_budget.py](check_rank_budget.py) with assertions enabled. It checks the forced parities on small variable sets, the product distance argument on a punctured cube, sign transport, interpolation below the first possible dependence, and interval packing under two choices of scale. The checks operate on small abstract slot configurations. They do not assume those slot counts arise at small physical input lengths or certify the asymptotic claims.
