# A sharp quadratic lower bound for finding failed SAT assignments

24 December 2026. [Finite checks](check_block_audit.py) · [Model](audit_groups.md) · [Selector bound](two_anchor.md)

An auditor reads a circuit description and supplies a satisfiable formula on which that circuit fails to return a satisfying assignment. We give a family on which the optimal auditor uses $(1/2+o(1))T^2$ binary ANDs for $T$-gate candidates. Every candidate has minimum cost for its own vector function even on satisfiable formulas. Distinct descriptions in the family give distinct functions there. The auditor may use arbitrary affine maps, cancellation and shared gates. The lower bound requires only a failing formula. The matching family-specific upper bound also returns a witness.

This is an unconditional lower bound for the stated dense representation. The description length is quadratic in $T$. No separation of complexity classes follows.

## Model and claims

Use the [fixed-slot model](audit_groups.md). All logarithms are binary. The short-support projection argument below uses the linear redundancy calculation from [U3383, Section 1](three_spine_agents/A3_cas_reusable_certificates/2026-12-17_150719Z_sparse_rank_coding_marker_mode_acquisition.md). With $b=\lfloor\log N\rfloor$, $t=2^b$ and $M=\lfloor N/(3(b+1))\rfloor$, each of $M$ clauses has three signed $b$-bit indices. Repeated literals are legal. Ignore trailing bits. A selector outputs $t$ assignment bits and must be correct on every satisfiable formula. Write $s(N)$ for its minimum number of binary ANDs, with affine operations over $\mathbb F_2$ free.

A raw description lists two affine operands per AND in topological order and then all affine outputs. Coefficients, including constants, are input bits to the auditor. The auditor is an ordinary Boolean circuit with the same cost convention. On the designated family it must always return a satisfiable $N$-bit formula whose candidate assignment fails. Its behavior elsewhere is arbitrary.

**Theorem.** At every sufficiently large $N$ there is a family as above with

$$
T<\min\{s(N),t\},\qquad T=\min\{s(N),t\}-o(N)=\Theta(N).
$$

Its minimum audit cost is $(1/2+o(1))T^2$. By the [selector bound](two_anchor.md), this is at least $(1/8-o(1))N^2$ for all large $N$ and at least $(2/9-o(1))N^2$ along powers of two. The encoding is affine in the parameters on the legal parameter set, so the lower bound also holds when the auditor is given the parameters themselves.

**Corollary for all descriptions.** For every $T=\Omega(N)$, the same asymptotic lower bound in $T$ holds for any auditor required to cover all raw $T$-gate descriptions for which a failure exists. In particular a universal auditor covering all raw descriptions below $s(N)$ needs at least $(1/2-o(1))s(N)^2$ ANDs. The unrestricted-size corollary does not require semantic minimality.

The key is that a single space of coefficient variations works for all settings of the switches. Activating two groups at a time constrains *every* off-diagonal block of this space, even when the auditor shares arbitrary computations across blocks. A single balanced pair would account for only $T^2/4$ coefficients. Many groups account for almost $T^2/2$.

## 1. A common space for all switches

Suppose the auditor receives affine encodings of a coefficient vector $C\in\mathbb F_2^L$ and controls $u$. It has $K$ ANDs and $N$ output bits. There is a single linear subspace $W\subseteq\mathbb F_2^L$ such that

$$
\operatorname{codim} W\le K+N
$$

and for every $u$ there is a translate $C_0(u)+W$ on which all challenge bits are constant.

**Proof.** Work in topological order. At the first AND with a nonzero coefficient of a remaining free entry of $C$ in an operand, solve for one such entry to set that operand to zero. Delete the gate. Earlier retained products have no free $C$ coefficients in their operands, so their values depend only on $u$. All solved entries are affine in the remaining entries with fixed linear parts and possibly nonlinear offsets in $u$. The free entries are still present as identity coordinates. Thus the pivot choices depend only on formal coefficients, and each deletion loses one dimension. At exhaustion, intersect the remaining directions with the kernel of the fixed linear part of the challenge output, losing at most $N$ dimensions. Map the directions back to the original coordinates. The offsets and challenge may vary with $u$, but the direction space is fixed. $\square$

## 2. The block count

Partition $D=Bq$ main gates into $B$ groups of size $q$. Let $C$ be strictly lower triangular in blocks, with all $L=\binom B2 q^2$ entries in blocks $C_{af}$ for $f<a$ free. First consider the behavior

$$
g_a=m_a\left(c_a+\sum_{f<a}C_{af}g_f\right).
$$

Here $m_a$ is a single control bit and $c_a$ is an arbitrary $q$-vector. Turn on just groups $f<a$, set $c_f=v$ and all other constants to zero. Thus $g_f=v$, $g_a=C_{af}v$ and the other groups vanish.

Put

$$
V_* = \sum_{i=1}^{M}\binom ti,\qquad
d=3+\lceil\log V_*\rceil=O(N\log b/b).
$$

The estimate follows from $\sum_{i\le M}\binom ti\le (et/M)^M$. Suppose the output in this mode, at the auditor's fixed challenge, is a fixed offset plus $J A g$. The fixed $t$-row matrix $J$ has every set of at most $M$ rows independent. The matrix $A$ is a control. We allow an additional legality test on $A$ whose failure probability under independent uniform entries is at most $1/2$. The offset may depend on $A$ and the challenge but must be constant on the translate. These hypotheses need hold only on possible failures.

Let $W_{af}$ be the projection of the common $W$ to block $af$. We claim

$$
\dim(W_{af}v)<d\quad\text{for every }v.
$$

Otherwise the variations of $g_a$ span a fixed space of dimension at least $d$. For each nonempty XOR of at most $M$ assignment rows, the corresponding XOR of rows of $J$ is nonzero. Its product with the random columns of $A$ for group $a$ annihilates that space with probability at most $2^{-d}$. By a union bound, with failure probability at most $1/8$, the output variations project onto every set of at most $M$ coordinates. A legal $A$ achieving this exists. Now take the translate for these controls. Its constant challenge is satisfiable. Use [U3650](../latex/shared_selectors_2026-12-22/Selectors.tex) to choose one true literal per clause under a satisfying assignment. At most $M$ variable values suffice to make them all true. Some candidate on the translate matches all those values, contradicting failure.

A matrix is determined by its values on the $q$ basis vectors. Hence $\dim W_{af}\le q(d-1)$. The map to the collection of all block projections is injective, regardless of correlations. This gives the finite bound

$$
\boxed{K\ge\binom B2 q(q-d+1)-N.}
$$

In particular there is no summation of the costs of separately restricted auditors.

**Raw corollary.** Take $B=\lfloor b^{1/3}\rfloor$, $q=\lfloor T/B\rfloor$ and pad to $T$ gates if needed. Use the displayed recurrence directly, with output $A g$ and no legality test. Every candidate computes a constant assignment and therefore has a failure. Here $J=I_t$, $D\sim T$ and $d=o(q)$. The finite bound proves the corollary. Evaluating the recurrence and one assignment bit costs at most $L+2D$ ANDs, enough to force the opposite unit with tautologies elsewhere. This upper bound is for the constant family alone.

## 3. Making every gate necessary

We now construct the family in the theorem. Put $h=\lceil\log b\rceil$, $p=t/2^h$, $F=M(h+1)$ and $B=\lfloor b^{1/3}\rfloor$. Take the largest positive integer $R$ such that, with $q=R^2$ and $D=Bq$,

$$
T=D+(F-1)+2BR+2p<\min\{s(N),t\}.
$$

The [selector bound](two_anchor.md) implies $s(N)\ge (2/3-o(1))N$. Thus $R=\Theta(\sqrt{N/B})$, consecutive choices of $T$ differ by $O(\sqrt{NB})$, $T-D=o(N)$ and $d=o(q)$. This is a nonuniform existence choice. Computing $s(N)$ is unnecessary for the lower bound.

Form the guard $H$ as the conjunction that in every slot the first literal is positive and its index starts with $h$ zero bits. The $F$ factors are distinct raw bits or complements. Take prefix products in a fixed order starting with the first sign test, using $F-1$ gates. When $H=1$, setting all $p$ variables with prefix $0^h$ to one satisfies the formula. Call those coordinates protected and list them last in output matrices.

Choose distinct further raw bits $x_{ai}, y_{aj}$ for $1\le a\le B$, $1\le i,j\le R$, and $r_\ell,s_\ell$ for $1\le\ell\le p$. These may all be taken from the low index bits of first literals outside the first two slots, since $2BR+2p=o(N)$ and $(M-2)(b-h)=\Theta(N)$. Prepare

$$
U_{ai}=H x_{ai},\qquad V_{aj}=H y_{aj},\qquad Q_\ell=r_\ell s_\ell.
$$

Let $P_0$ denote the column of prefix products starting at length two, followed by $U,V,Q$. In group $a$, gate $ij$ is

$$
g_{a,ij}=\left(c_{a,ij}+U_{ai}+\sum_{f<a} C_{a,ij;f,*}g_f\right)(m_a+V_{aj}).
$$

Fix a $p\times(t-p)$ matrix $P$ such that the stack $J$ of $I_{t-p}$ over $P$ has any at most $M$ rows independent. A random $P$ works with positive probability since each possible short nonempty dependence involving a protected row has probability $2^{-(t-p)}$, and there are at most $V_*$ candidates. The identity rows alone have no dependence.

Fix a $(t-p)$-row matrix $A_0$ with independent columns, one per entry of $P_0$. Let $A$ be any $(t-p)\times D$ matrix such that $[A_0\ A]$ has full column rank. A random $A$ fails with probability at most $2^{T-t}\le 1/2$ by the union bound over nonzero column relations involving $A$. The number of columns of the combined matrix is $T-p$.

Use unprotected outputs $A_0 P_0+A g$. The last $p$ gates and outputs are

$$
w_\ell=(1+H)\left(Q_\ell+(P A g)_\ell\right),\qquad
\text{output}_\ell=H+w_\ell.
$$

The parameters $c,m,C,A$ have dedicated entries in the main gate operands and unprotected output rows, so an auditor reading the raw code can access them. They enter the raw description affinely, including the coefficients $PA$ because $P$ is fixed. On every possible failure $H=0$. Then the recurrence of Section 2 is exact and the output is $J A g$ plus an offset depending only on the formula. Hence the finite lower bound applies.

**Matching upper bound.** Use a tautological first clause with negative first literal. All guard prefix products vanish. Set the auxiliary low bits to zero and make every slot other than the second tautological by using opposite literals in positions two and three. The second slot is a unit on a fixed unprotected index. Its sign cannot affect the prepared values. Evaluate the recurrence and that output bit using at most $L+2D$ ANDs and force its complement by the unit. An assignment satisfying the unit is also available by affine wiring. Since $L\sim T^2/2$ and $d=o(q)$, the bounds agree to leading order.

## 4. Semantic minimality and injectivity

On the subcube where the second and third literals of every slot are fixed opposites, every formula is satisfiable and all chosen first-literal bits are free. Regard guard factors as independent coordinates. We work with the unique multilinear polynomials of Boolean functions on this cube.

**Minimum cost.** In any dependence of all $T$ gate functions modulo affine functions, consider the coefficient of $r_\ell s_\ell$ first at $H=1$ and then at $H=0$. Only $Q_\ell$ and $w_\ell$ can contribute. Both coefficients in the dependence must vanish. At $H=1$, the matrix of coefficients of $x_{ai}y_{aj}$ in the main gates is triangular with diagonal one. Indeed each such term is introduced in its own gate and reaches later groups through the constant switches when no new marker is present. All other remaining preparation gates are constant or affine there. Thus all main coefficients in the dependence vanish. The remaining preparation functions on the full cube are distinct monomials of degree at least two. This proves independence. A left inverse of $[A_0\ A]$ recovers $P_0,g$ from the outputs, and the protected outputs then recover $w$. The output span modulo affine functions has dimension $T$. Any circuit computing these outputs on satisfiable inputs needs at least $T$ ANDs.

**Recovering parameters.** Continue on the same cube with $H=1$. Subtract the known $A_0P_0$ from the unprotected outputs. Write $D_m,D_y$ for diagonal matrices repeating $m_a,y_{aj}$ at gate $a,ij$, and $x$ for the column repeating $x_{ai}$. Then

$$
g=(D_m+D_y)(c+x+Cg),\qquad
z=(I+D_m C)g=D_m(c+x)+D_y(c+x+Ez),
\quad E=C(I+D_m C)^{-1}.
$$

Both $C$ and $E$ are strictly lower triangular in blocks. In $z$ the coefficient vector of $x_{ai}y_{aj}$ is the corresponding unit vector. A later group would have to introduce its own additional $y$ variable to receive this term. Consequently the coefficient columns of those mixed monomials in $Ag$ give $A'=A(I+D_m C)^{-1}$, which has full column rank. Recover $z$ by a left inverse of $A'$.

In $z_{a,ij}$ the coefficient of $x_{ai}$ gives $m_a$. For $f<a$ the coefficient of $x_{fk}y_{fl}y_{aj}$ gives $E_{a,ij;f,kl}$. The coefficient of $y_{aj}$ alone gives $c_{a,ij}+(Ez(0))_{a,ij}$, where $z(0)$ is evaluated with all markers zero. This determines $c$. Finally

$$
C=(I+E D_m)^{-1} E,\qquad A=A'(I+D_m C).
$$

Thus equality of the functions on satisfiable inputs determines every parameter. $\square$

## 5. What the estimate measures

The semantic family excludes redundant gates and duplicate functions. Its audit cost still measures work on a dense description. The $L$ free block coefficients alone already occupy $(1/2-o(1))T^2$ bits. The upper bound exploits a chosen easy challenge and does not give a universal auditor for general selectors.

For comparison, if an arbitrary-length SAT query returning one bit costs one gate, the family-specific audit costs exactly one such gate for large $N$. Encode the fixed evaluation for the chosen output bit by a fixed Boolean circuit, translate its gates to clauses, require output one, and pin each description bit by a unit whose sign is affine in the input. The oracle answer determines the opposite unit. Zero paid gates are impossible by the ordinary lower bound. This contrast locates an oracle-sensitive step in this model. It provides no superpolynomial lower bound or full barrier argument.

Run the [finite checks](check_block_audit.py) with Python 3. They exercise the common-space lemma, block projections, independence and coefficient recovery at small dimensions. They do not verify the asymptotic theorem.
