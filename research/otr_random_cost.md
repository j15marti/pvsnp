# OTR-345 with private input shares and an exact randomized AND cost

24 December 2026. Unconditional finite-circuit theorems. P versus NP and RP versus NP remain open. [Checks](check_otr_random_cost.py).

The [OTR cycle](otr_cycle.md) gives a parsimonious circuit encoding and, separately, a private constant target. Here a fixed verifier handles arbitrary secret instance data. Its own masked data sites also carry overlapping quadratic obligations, without extra sites for their outputs. We compute the exact additional cost at every worst-case success probability in a fixed DAG with fair random inputs. We also treat a more permissive model where the tape selects the entire circuit for free.

Prior inputs include [U1202, QAF-1 and QAF-2](https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/nonrelativizing/2026-12-05_SYNTHESIS_QUADRATIC_ACCURACY_FRONTIER.md), the [cyclic prediction bound](cyclic_affine.md) and [U3750 on shared versus separate lists](many_choices.md). U1202 already gives the exact uniform agreement curve for all pair products. The new step is to remove gates **and** condition the residual coins while preserving a separate, arbitrary search obligation. No literature priority is claimed.

## 1. Exact rule for adding pair products

Let $R(\theta,x)$ be any finite search relation with a nonempty YES domain. We may restrict that domain by a promise. On every YES input a solver must produce some valid $x$ with probability at least $p$, where $0<p\le1$. No requirement on NO. Charge all binary ANDs in one fixed Boolean DAG, including those in address selection, control and output routing. Affine operations over $\mathbb F_2$, constants, fan-out, retention and independent fair input bits are free. Denote minimum cost by $B(p)$. All bounds allow arbitrary interleaving, sharing and cancellation.

For a fixed simple graph $H$ on $r$ coordinates with $D$ edges write $Q(v)=(v_i v_j)_{ij\in E(H)}$. The extended task gets $(\theta,v)$ with **every** $v\in\{0,1\}^r$ allowed at each YES input and must return $(x,Q(v))$. Independent additional parameters may be present if they can be fixed freely. Its minimum cost is exactly

$$
T(p)=\min_{0\le d\le D,\;2^d p\le1}
\left[D-d+B(2^d p)\right].
$$

In particular $T(p)=D+B(p)$ for $p>1/2$, and for $D>0$,

$$
T(1/2)=\min\{D+B(1/2),\ D-1+B(1)\}.
$$

The upper bound computes $D-d$ products, guesses the remaining $d$ by independent coins and uses disjoint coins for the base solver. All bits of $v$ can be reused.

### Lower bound and extraction

Name the $s$ AND outputs in order as a vector $G$. Every input to a product is affine in the raw data, fair coins $U$ and earlier labels. Write the product predictions as

$$
\widehat Q=A(\theta,v)+C U+M G
$$

with $A$ affine. Put $h=\operatorname{rank} M$ and $d=D-h$. Choose $L$ of row rank $d$ spanning the left nullspace of $M$. On success

$$
LC U=L(Q(v)+A(\theta,v)).
$$

**The coin equations have rank exactly $d$.** Otherwise a nonzero combination of their rows cancels all the coins. Fix any YES $\theta$. Positive success on every $v$ would force a nonempty parity of distinct squarefree quadratic monomials to equal an affine function everywhere. Uniqueness of Boolean multilinear representation rules this out. Consequently the equations hold with probability exactly $2^{-d}$ on every input, and $2^d p\le1$.

Now set $v=0$. Solve these equations for $d$ pivot coins, using only affine functions of $\theta$ and the remaining fresh fair coins. This samples the **exact conditional distribution**. Since success implies all the equations, its conditional probability is at least $2^d p$ at each YES $\theta$. The sampling uses no witness, advice, or test of overall success.

Use the remaining $h$ independent output equations with target zero. Row-reduce on gate labels in reverse topological order. Each pivot equation expresses one gate label in terms of raw inputs, coins and strictly earlier gate labels. Substitute in increasing gate order, including both operands of every surviving product and all base outputs. Delete the $h$ pivot products. No new products are needed. On any originally successful execution the substituted values agree with the originals by induction. The modification may rescue other executions. Thus

$$
s-h\ge B(2^d p).
$$

This proves the rule. The extraction is polynomial in the supplied circuit description by Gaussian elimination and coefficient-vector substitution. No semantic rank oracle or search over tapes is used. Given a uniform polynomial-size family of circuits, these rewrites are uniform in polynomial time. This does not give a lower bound on the running time of the compiler.

## 2. Realization in private OTR-345

Fix a fan-in-two Boolean verifier $V(\theta,w)$ with public topology. Its instance data occupy $r+D$ sites, one for each vertex and each edge of $H$. Additional unused-by-the-mask data sites are allowed. Data are part of the problem, not extra witness guesses. For a concrete GCR-7 family take an $n$-vertex graph with $n$ even, $H=K_{n-1}$, using the $n-1$ edges at one vertex as the first sites and all remaining edges as the pair sites. Then $r+D=\binom n2$ exactly. The verifier can test an exact half-clique membership mask.

In the cost formula let $R$ require the **completed base record** $x$. It consists of the data $\theta$, witness $w$, all uniquely determined verifier gate values and two latch bits. Write $o$ for the output, and impose $t=(1+o)(1+s)$ and $s=t$. When $o=1$ both bits must vanish. When $o=0$ there is no extension. Each nondata equation has the form $x_i=f_i(x_j,x_k)$, with identity at a free witness site. Constants and unary gates may ignore ports. If $B_{\rm wit}$ charges only the original witness, then $B_{\rm wit}(p)\le B(p)\le B_{\rm wit}(p)+g_V$ where $g_V$ suffices for a forward verifier evaluation. We do not credit that evaluation as a lower bound.

Use $m$ total sites, each with nine consecutive bits

$$
x_i,\ p_i,\ 0,\ y_i,\ q_i,\ 0,\ z_i,\ 0,\ 0 .
$$

Draw independent uniform data strings $a,b$ and set $c=\theta+a+b$. Each mask has the number of data sites as its width. For each length 3, 4 and 5 individually enforce the same copies. At an edge site $e=ij$ copy $p_e=y_i,\ q_e=y_j$. At a vertex or other ordinary data site copy $p_i=q_i=x_i$. At a nondata site copy the two source $x$ bits of its base equation. Each copy equality fits in a same-length pair by choosing windows containing the endpoints, with any second window if they coincide. As in the cycle construction every table tests the marker zeros in its windows. Conjoin tests on a common table. Every single length enforces markers and copies, without limiting $x,y,z$.

Write $J_e=p_e q_e$ at edge sites and $J=0$ everywhere else. On nondata sites set $a_i=b_i=0$. Impose just the following cross tests, with starts counted from one in a site.

| Family | Windows (length, start) | Test |
|---|---|---|
| 34 | (3,1), (4,4) | $y_i=x_i+a_i+J_i$ |
| 45 | (4,2), (5,5) | $z_i=y_i+b_i+J_i$ |
| 35 | (3,5), (5,1) | $z_i=c_i$ on data, $z_i=f_i(p_i,q_i)$ elsewhere |

In particular the first 45 window contains both copies and the second contains $z_i$. The lengths are unchanged. Local cells have constant size. Each table entry is a constant, one mask bit or its complement, because $J$ at that cell is evaluated on the **local word**, independently of the instance. Conversely each data mask bit is recovered by reading its designated cross cell at zero local payload and zero markers, possibly complementing. Table cells respect window overlaps. The dense input has $\Theta(m^2)$ bits. All cross rules have both accepting and rejecting realizable cells. Same-length tables admit zero and reject a marker violation.

### Ambiguity, privacy and unique recovery

After layout alone there are $2^{3m}$ strings. A single cross family leaves $2^{2m}$. For 34 first determine vertex $y$ from $x$ and then the remaining $y$. For 45 use $x,y$ freely and solve for $z$. For 35 use $x,y$ freely and solve for $z$.

Any two cross families admit **exactly one completion of each $x$**. With 34 solve for $y$ and then $z$ by the other family. Without 34 first determine $z$ from 35, then vertex $y$ from 45, then all remaining $y$. Thus two cross families leave $2^m$ strings. Two length layers contain only one cross family and leave $2^{2m}$ strings. For any fixed verifier layout any two cross families, even with all same-length tables, have identical distributions for every $\theta$ because any two of $a,b,c$ are independent uniform. This hides the data from that view, not the public layout or an input-dependent choice of verifier.

With all three, the two copies of $J$ cancel, so data satisfy $x_i=\theta_i$ and all other sites meet their base equations. Every accepted witness has exactly one lift. In particular uniqueness is preserved, without promising uniqueness on arbitrary inputs.

### Cost identity

Normalize the data inputs to $(\theta,v,b,a_{\rm rest})$ where $v_i=\theta_i+a_i$ on the $r$ vertex sites and $a_{\rm rest}$ is the other portion of $a$. This is an invertible affine change of input parameters. At any solution the vertex $y$ equals $v$. Each required product is recovered as $y_e+x_e+a_e$. Conversely $x$ and $Q(v)$ generate the entire OTR witness affinely, including copy and marker bits. All extra parameters are freely variable. Therefore Section 1 gives the **exact** fixed-DAG cost for every legal sharing of every promised YES input. Taking a worst case over the masks is essential here.

For GCR-7 this adds $\binom{n-1}2$ ANDs above the base record cost at $p>1/2$. The same statement holds for a uniquely satisfiable subpromise with a nonempty YES domain. For $n=128$ the charge is 8,001. It is linear in the original graph's dense encoding length and at most linear in the OTR site count.

## 3. Free choice of an entire circuit by public randomness

Now let a distribution select any deterministic DAG independently of the input. Charge the maximum AND count across its support, with arbitrary tape-specific routing **free**. Use $B_*(p),T_*(p)$ for these minima over finite mixtures. The following bounds also hold if the lifted solver need only succeed on average over uniform masks at each fixed YES instance, with the same proof.

For $H=K_r$, $r\ge2$, define $\beta_r(D)=1$. At $0\le j<D$ write $j=\binom u2+w$ with $0\le w<u$ and let

$$
\beta_r(j)=(2^u+2^w+r-u-1)/2^r,\qquad
j_p=\min\{j:\beta_r(j)\ge p\}.
$$

Then
$$
B_*(p)+j_p\le T_*(p)\le B_*(p)+D .
$$

Indeed, for one tape let $h$ be the rank of the AND-label matrix of the decoded product predictions. For fixed $\theta$ and all other masks except $v$, they are affine functions of $v$ plus at most $h$ shared functions. By [U1202, QAF-1/2](https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/nonrelativizing/2026-12-05_SYNTHESIS_QUADRATIC_ACCURACY_FRONTIER.md) the success averaged over $v$ is at most $\beta_r(h)$. The cited argument uses independent quadratic leading terms of vanishing relations and the classical colex clique bound. It requires only the span bound, regardless of how those functions were computed.

Discard tapes with $h<j_p$. Every discarded tape has average success strictly below $p$ at **each** YES $\theta$. If $j_p>0$ at least one tape remains, and renormalizing the retained tapes preserves average success at least $p$ for every such $\theta$. The retained set does not depend on $\theta$. Sample all masks in normalized coordinates independently of $\theta$. Each $Q(v)$ is now a tape constant. Substitute away $h$ gates as in Section 1, this time using the known constant targets. This yields a base mixture losing at least $j_p$ gates while keeping success at least $p$. The upper bound computes every product. Conditioning a finite mixture is a statement about circuit distributions. It need not be a worst-case efficient sampler for implicitly generated tapes.

For $p>3/4$ this is equality with the full additive $D$ because $\beta_r(D-1)=3/4$. For $p=1/2$ and $r\ge4$, $j_p=\binom{r-1}2$ by substitution in the two neighboring terms. At $p=3/4$ the full additive conclusion can fail. On a trivial base, omit one pair and guess its product by a uniformly translated affine approximation. Explicitly choose uniform fixed bits $s,t$ and output $s v_j+t v_i+st$, wrong exactly when $(v_i+s)(v_j+t)=1$. This costs zero ANDs for that pair on each tape. In one fixed DAG with live fair-bit inputs, the coefficients are no longer free constants. More generally the colex circuit of U1202 translated by a uniform shift of $v$ attains $j_p$ for the trivial base, since $Q(v+u)+Q(v)$ is affine in $v$ for fixed $u$.

## 4. Limits, verification and references

The fixed-DAG construction uses data and mask variables recoverable from the entire input. No step assumes independent errors across sites. Yet after all three tables arrive one can read the shares, recover $\theta$ affinely and run any base solver. The only additional work is explicitly achievable. Even arbitrarily many quadratic corrections of the **same** $r$ bits after affine reparametrization lie in the span of the original pair products and affine terms. Repeatedly charging a full copy of this cost is unsound.

SAT verification can be the fixed public verifier at a given input length. A fixed program that solves all these lifted instances solves the source by choosing its own masks. A source solver lifts by a polynomial forward computation. For a unique-YES guarantee the randomized reduction through [Valiant and Vazirani](https://ics.uci.edu/~vazirani/ValVaz.pdf) from the cycle note continues to apply, with verification of all outputs. The gate count measures finite DAGs. An RP program uses polynomial time and may amplify by independent verified repetitions, with their costs charged. Neither the fixed-DAG nor the mixture bound excludes polynomial clocks. An arbitrary oracle need not have these gate equations, and the argument supplies neither a nonrelativizing nor a nonalgebrizing separation.

[Finite controls](check_otr_random_cost.py) test all 512 small share triples and the one- and two-family counts, verify a one-witness latch example, test 51,200 executions for conditioning and pivot substitution, and check the two randomization models and 97 half-success cutoffs. A three-site control also evaluates 1,308,672 window pairs on all copy- and marker-valid words for one mask triple, checking copies separately. The tests do not enumerate all possible dense inputs or constitute a machine-checked proof.

Related context includes [Boyar and Find](https://arxiv.org/abs/1407.6169), [Cutler and Radcliffe](https://doi.org/10.37236/656) and [Aaronson and Wigderson](https://www.scottaaronson.com/papers/alg.pdf).
