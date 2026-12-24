# Two reference inputs give a two-thirds increment for SAT search

24 December 2026 · [Finite checks](check_two_anchor.py) · [Previous bound](address_increment.md) · [Rank after restriction](rank_budget.md)

**Result.** One added clause can charge almost twice the width of a literal identifier in binary AND gates above the cost of a smaller search task. The method has a matching leading ceiling for arguments based solely on affine answer regions through two prescribed inputs. P versus NP remains open.

## 1. Statement

Use the [fixed-slot model](audit_groups.md). All logarithms are base two. An $N$-bit string encodes $M(N)=\lfloor N/(3(b+1))\rfloor$ three-literal clauses with $b=\lfloor\log N\rfloor$. Each literal gives a sign and a $b$-bit index. All indices are legal. Repetitions are allowed and tail bits are ignored. A selector outputs one bit per index. On every satisfiable input those bits must give a satisfying assignment. There is no obligation on other inputs. Let $s(N)$ be the minimum binary AND count with affine operations over $\mathbb F_2$ free, unrestricted sharing and cancellation.

**Theorem 1.** Uniformly for $2\le L\le N/2$ and all sufficiently large $N$,

$$
s(N)\ \ge\ s(L)+\frac{2}{3}(N-L)
             -O\!\left(\frac{N\log b}{b}\right).
$$

In particular, $s(N)\ge (2/3-o(1))N$. For the [separate capped encoding](overlap_chain.md) with $m$ slots, $4m$ legal indices and width $\lceil\log(4m)\rceil$, let $c(m)$ be the analogous minimum. Uniformly in $m\ge1$, as the number $D$ of additional slots tends to infinity,

$$
c(m+D)\ \ge\ c(m)+2D\log D-O(D\log\log D).
$$

At one reference input the first address in every link is decisive. At the other the second address is decisive. The core problem survives because gates distinguishing these two anchors can be deleted later. The case split builds on the two-point restriction in [Braulov et al., Lemma 3.4](https://arxiv.org/pdf/2612.22834). A flat fixing old inputs would not give the increment. The previous [address table](address_increment.md) charges one address per two slots. Here two separate addresses in one slot contribute to the bound.

## 2. One pivot per gate with both anchors intact

Let $x$ be the old input. Add an enable bit $e$, a control $c$ and $n$ independent address bits $a$. Encode these into the larger input by an affine substitution. Assume the following properties.

1. With $e=c=0$, every address vector extends every promised $x$ to a promised instance. A fixed affine map of $x$ and the new answer gives an old answer.
2. For some fixed promised $x_0$, the two points $(x_0,1,c,0)$ with $c=0,1$ are promised.

Flatten the circuit so each AND operand is affine in primary inputs and earlier ANDs. Keep $x,e,c$ unspecialized. Scan to the first AND with a nonzero free address coefficient in an operand. Write the operands as $A,B$ and their free coefficient rows as $u,v$. Earlier retained products are independent of the free addresses. Let $\alpha,\beta$ be the respective XORs of the operand values across the two anchors.

If some $F$ among $A,B,A+B$ has zero anchor difference and a nonzero free row, fix it to its common anchor value by solving for one free bit. The product becomes zero or an affine operand. In particular $A+B=0$ gives $AB=A$ and $A+B=1$ gives $AB=0$.

Otherwise pick an operand $A$ with $u\ne0$, interchanging the operands if needed. Then $\alpha=1$. If $v\ne0$ we have $\beta=1$ and $u=v$, since otherwise $A+B$ would have worked. Hence $v\in\{0,u\}$. Set

$$
A=A(x_0,1,0,0)+c
$$

using the current anchor at $c=0$. Solve for one free bit using this equation. Both operands now have zero free row. Retain this product temporarily. After $c=0$ it is zero or its other operand and costs no AND.

Each substitution is affine in current raw inputs and earlier products only. No wire is substituted into its own predecessors. Both anchors survive with all untouched address bits zero. After $j$ steps the original addresses have the form

$$
a=B_0w+f(x,e,c),\qquad \operatorname{rank} B_0=n-j.
$$

Here $w$ consists of the untouched bits, giving an identity minor. The offsets can use earlier retained products. The matrix $B_0$ is the same at both anchors and $f(x_0,1,c)=0$ for both values of $c$.

At exhaustion each output is affine in $w$ with the same slope row at both anchors. If we freeze $q$ chosen output bits to their respective anchor values, we therefore obtain a **single** linear space $W$ of original address directions with

$$
\dim W\ge n-j-q.
$$

These constraints are only for analysis. For the old task set $w=0$, $e=c=0$. Every old promised input survives, even when the reconstructed addresses depend nonlinearly on it. Delete all deferred products in topological order. One distinct original AND per pivot is now dispensable.

## 3. A chain with switchable identifiers

Let $r$ be the address width, $P=2^r$, and $H\subset\mathbb F_2^r$ a set meeting every affine $h$-flat. Reserve $J$ aligned blocks of $P$ fresh variables each. Call the positions indexed by $H$ holes. List all other positions as $U_1,\ldots,U_{k+1}$, where $k+1=J(P-|H|)$. Reserve one more aligned block $T$ of $P$ variables. All blocks are disjoint from the old indices. Write $Z=U_{k+1}$, which is an existing variable.

Use $P$ units to force every $T$ variable to zero. For each hole $Y$ use one clause $Z\Rightarrow\neg Y$. Require $U_1=1$ when enabled, using a repeated positive unit at $e=1$ and a tautology at $e=0$. A single literal sign flip accomplishes this. Duplicate literals to fill short clauses.

For link $i$ let $d_i$ be the low index of $U_{i+1}$ and let $X_i$ be its block. Give the link two independent addresses $a_i,b_i$ in $\mathbb F_2^r$. The following are the two settings of **one** slot.

| Control | First literal | Second literal | Third literal |
|---|---|---|---|
| $c=0$ | $X_i[d_i+a_i]$ | $T[b_i]$ | $\neg U_i$ |
| $c=1$ | $T[a_i]$ | $X_i[d_i+b_i]$ | $\neg U_i$ |

Addition of low bits means XOR. The fixed high bits interpolate between two constants. The low bits in the first field are $a_i+(1+c)d_i$ and in the second are $b_i+cd_i$. Thus all raw bits are affine in the input parameters. There are exactly

$$
P+J|H|+1+k=(J+1)P
$$

additional slots and the same number of additional variables. Use tautologies for any spare slots.

With $e=0$ all new variables zero work at every address, so the old task is preserved. At both enabled zero-address anchors the implications force every $U_i$ to one, hence every hole to zero. Use a tautological old formula for $x_0$. Apply Section 2 with $n=2kr$ and freeze just the $k+1$ chain outputs. On the promised points considered below, zero table values and zero hole values then follow from validity. No promise on all perturbations is required.

## 4. The first changed link

Filter $W$ by $W_i=\{w\in W:(a_\ell,b_\ell)=0\text{ for }\ell<i\}$ for $1\le i\le k+1$. Then $W_1=W$, $W_{k+1}=0$. The dimension drop at $i$ is the rank of the joint projection onto $(a_i,b_i)$ on $W_i$. If $\dim W>2k(h-1)$ then some drop exceeds $2(h-1)$. One of the two projections there has rank at least $h$.

Choose the control making this projection active. Translating its image by $d_i$ hits $H$. Choose a corresponding direction in $W_i$. All earlier pairs are zero. On this input the selected chain assignment still has every $U$ equal to one. If valid, it must assign every hole and every table entry zero. But then all three literals at link $i$ are false.

**Why this is a YES input.** Set $U_1,\ldots,U_i=1$ and all subsequent $U$ to zero. This makes $Z=0$, releasing the holes. Set the addressed hole to one, the table to zero, and satisfy the old formula. Earlier links point to their intended successors and every later link has a false antecedent. This works even when later addresses are arbitrary. Consequently the failed selection contradicts correctness.

Combining the dimension bounds gives

$$
2kr-j-(k+1)\le 2k(h-1),\qquad j\ge 2k(r-h)+k-1.
$$

Section 2 leaves a circuit for the entire old task with at least this many ANDs removed.

## 5. Parameters and scope

For Theorem 1 set $D=M(N)-M(L)$, $r=\lfloor\log D\rfloor-\lceil\log\log D\rceil$, $h=\lceil4\log r\rceil$ and $J=\lfloor D/P\rfloor-1$. For large $r$ there is a set $H$ as above with $|H|\le 2P/r$. Include each point with probability $1/r$. The probability of missing some affine $h$-flat is at most $2^{r(h+1)}\exp(-2^h/r)=o(1)$ by enumerating origins and ordered bases. The probability of exceeding the size cap is at most $1/2$ by Markov's inequality. Only existence is used.

We get $k=D-O(D/\log D)$ and $j\ge 2D\log D-O(D\log\log D)$. The old slots copy into the lower half by zero extension. The upper half has room for the aligned blocks because $D=O(N/b)$. Uniformly for $L\le N/2$,

$$
D=\frac{N-L}{3b}+O\!\left(\frac{N\log b}{b^2}\right).
$$

For $L<N/b^2$ use $M(L)\le L$. Otherwise its index width is $b-O(\log b)$. This gives the stated bound. In the capped model start the first block at the next multiple of $P$ at or above $4m$. Alignment wastes fewer than $P$ indices, so the additional $4D$ indices suffice even across a width change. All copied and fresh indices are legal.

For a universal auditor against every smaller selector, any circuit correct on its challenge range must cost at least $s(N)$ by self-application. An implementation using one optimal length-$L$ call must therefore pay at least the displayed increment elsewhere, including input and output processing. This does not charge shared gates twice.

## 6. A matching ceiling for the two-point test

Use the one-literal selection from [U3650](../latex/shared_selectors_2026-12-22/Selectors.tex). For any two distinct YES inputs choose a satisfying assignment at each and one true literal per clause at each. Let $\tau$ be an affine scalar taking the values zero and one respectively at the two points. On every selected field constrain all its bits to interpolate between their values at the two inputs using $\tau$. These are at most $2M(N)(b+1)$ affine equations, consistent at both inputs. Interpolate the two assignments by the same $\tau$. At either value the corresponding selected literals remain true, so this is a valid affine selector on the whole flat.

Thus excluding affine selectors through two points alone cannot certify codimension larger than $2N/3$. The construction attains this leading constant for the worst pair. Indeed, take $L$ fixed and pull any proposed flat through the two embedded anchors back to the parameter family at $x_0,e=1$. Pullback cannot increase codimension. The two anchor slices have identical address directions, of codimension at most the original codimension. The affine selector has common slopes on these slices. Freezing its chain slopes and applying Section 4 gives the same lower bound on codimension. This is a ceiling for the flat test. It gives no upper bound on $s(N)$.

Three prescribed points present a further obstacle. Consider $m$ gates $(x_i+c_1)(y_i+c_2)$ at controls $00,10,01$, with zero address anchors. Requiring a common affine slope on all three parallel slices forces the differences $y_i$ and $x_i$ to have zero slope for every $i$. Thus $m$ gates can require removing all $2m$ directions. Even one product on the three control points need not extend affinely to their span.

## 7. Oracle comparison

The scalar-oracle convention pays one per answer bit and allows polynomial-length queries with affine wiring. The small-support linear projection calculation is the Hamming-ball argument in [U3383, Section 1](three_spine_agents/A3_cas_reusable_certificates/2026-12-17_150719Z_sparse_rank_coding_marker_mode_acquisition.md). A fixed subspace of dimension $O(M\log(t/M))$ in $\mathbb F_2^t$, $t=2^b$, projects surjectively on every set of at most $M=M(N)$ coordinates. Take a random $t$ by $d$ matrix. A fixed nonzero parity on at most $M$ rows vanishes with probability $2^{-d}$. A union bound over $\sum_{i=1}^M\binom ti$ parities suffices. Matching one true literal per clause shows that some vector in the image satisfies each YES input. A fixed PSPACE-complete Boolean oracle can supply each coefficient bit of a canonical such vector with one query using the matrix and input as data. For example use a universal polynomial-space machine with a unary space cap and a fixed program for the coefficient predicate, so the wiring into the query is affine. The final matrix product is affine. This costs $o(N)$ paid bits. With $L$ fixed the ordinary inequality therefore fails in this oracle model.

For the [Aaronson and Wigderson](https://www.scottaaronson.com/papers/alg.pdf) exclusion test the relevant direction is $\mathsf{NP}^{\widetilde A}\not\subseteq\mathsf P^A$. Take $A$ PSPACE-complete with the canonical multilinear extension on standard finite fields with polynomial-size representations. Its values are computable in polynomial space by enumerating Boolean points and reusing the accumulator. Both sides of the proposed exclusion then equal PSPACE. The ordinary estimate distinguishes these gate models. The missing superpolynomial argument has not been proved or shown to overcome either barrier.

The binary identifiers are inspired by [Yianni and Allahyar](https://arxiv.org/abs/2611.30887), whose decision problem and gate measure differ. The [limits of gate elimination](https://doi.org/10.1016/j.jcss.2018.04.005) motivate the separate study of [rank beyond the paid pivots](rank_budget.md).

Run the [Python checks](check_two_anchor.py) with assertions enabled. They cover the affine identifier wiring, the disabled extension, all subspaces in an eight-bit example and all operand pairs in a small model with an earlier product.
