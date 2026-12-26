# Composition with a shared selector and limits of symbolic deletion

26 December 2026. [Finite checks](check_shared_selector.py). Unconditional statements in the specified models. No priority or class separation claim.

## U3864. Exact composition rule for Walsh granularity

For a Boolean bit $f$ write $a_S$ for the normalized Fourier coefficient of its sign $(-1)^f$ at the parity on $S$. For a nonzero coefficient let $e(a)$ be its reduced denominator exponent in base two. Put $g(f)=\max_{a_S\ne0} e(a_S)$. A constant has $g=0$. These are the granularity conventions of [Chistopolskaya and Podolskii](https://arxiv.org/abs/1810.08668) and [U3859](deep_leaf.md). The [parity kill number composition theorem](https://arxiv.org/abs/1312.2143) treats a different measure.

Let $h_i$ be nonconstant Boolean bits on disjoint blocks and $f$ any outer bit. Then
$$
 g(f(h_1,\ldots,h_k))=
 \max_{S:a_S\ne0}\left(e(a_S)+\sum_{i\in S}g(h_i)\right).
$$

**Proof.** Expand the outer sign into products of inner signs. For a fixed block frequency, denominators divide the power of two given by the stated maximum. Conversely take an inclusion-maximal maximizing $S$. Each nonconstant inner sign attains its maximum exponent at a nonzero frequency. Indeed if the exponent is positive, multiply Fourier inversion at zero by that power of two. An even number of scaled coefficients must be odd, hence the constant frequency cannot be the only extremizer. At exponent zero use any nonzero frequency with nonzero coefficient. Select such extremizers on $S$ and frequency zero elsewhere. Only terms indexed by supersets of $S$ survive. The $S$ term has the maximum exponent (nonzero integral sign coefficients have magnitude one), and every strict superset has smaller exponent. After scaling the sum is odd.

For identical nonconstant inner functions $h$ and nonconstant outer $f$, with real multilinear degree $d_f$,
$$
 g(f\circ h)\ge d_f g(h)\ge (g(f)+1)g(h).
$$
Indeed $d_f$ is the maximum Fourier support size since the change of variables is affine in each bit. The ordinary 0/1 multilinear expansion of $f$ has integer coefficients by finite differences. Substituting each bit by half of one minus its sign into $1-2f$ gives $g(f)\le d_f-1$. In particular the proposed multiplicative inequality holds on disjoint blocks. Iterating AND of fan-in $k$ gives $g=k^j-1$ after $j$ levels on $k^j$ leaves. The gate lower bound grows exponentially in levels but only linearly in explicit input length. Identifying both arguments of XOR with the same hard bit instead makes the output constant. Even AND of three identical copies of a bit with positive granularity violates the general product lower bound under unrestricted overlap.

## U3865. Exact price of one common selector in the Walsh bound

Use the one-coefficient [U3855](last_bank.md) field layout with $c=n+m-1$, $n\ge m\ge2$. A polynomial schedule can use powers of two for $c$, $m=c/2$, $n=m+1$ and the U3855 field tower with a basis starting at one. Define
$$
 Q_i=J^\top B(z_i)(A_i*P_i).
$$
The $c$ selector bits $J$ are **the same bits** in every term. Private inputs $(z_i,A_i,P_i)$ of lengths $(c,n,m)$ are mutually disjoint. Here $B(z)$ multiplies by $z$ in the field of order $2^c$, and $*$ is binary polynomial convolution without truncation. For a nonconstant outer bit $f$ put $Q=f(Q_1,\ldots,Q_k)$. Then
$$
 \boxed{g(Q)=c+\max_{S:a_S\ne0}\big(e(a_S)+|S|(c+1)\big).}
$$
On the test with all $P_i$ fixed to the first unit vector the same rule holds with $n$ replacing $c+1$ inside the maximum.

**Proof.** Condition on $J\ne0$ at any particular value. For each fixed $A_i,P_i$, the sign as a function of $z_i$ is a character. Averaging against a frequency on that block yields zero or one. All remaining normalized coefficients thus have exponent at most $n+m=c+1$. At zero $z_i$ frequency the average is the indicator that $A_i=0$ or $P_i=0$, since multiplication by a nonzero product is invertible. Taking any nonzero frequency on $A_i$ and zero on $P_i$ gives exactly
$$
 2^{-n}-2^{-n-m},
$$
independent of the nonzero selector. With $P_i$ fixed at the test value this coefficient is $2^{-n}$ and the upper bound becomes $n$.

Apply U3864 conditionally. Averaging also over $J$ costs at most another $c$ denominator bits. For equality select an inclusion-maximal maximizing set, necessarily nonempty, and the frequencies just exhibited there, zero elsewhere. The conditional coefficient has the same scaled odd parity for every nonzero $J$. At $J=0$ it vanishes since the output is constant on the private inputs. There are an odd number of nonzero selectors. At zero selector frequency the final denominator therefore gains exactly $c$.

With separate selectors, a single full block has $g=2c+1$ by this formula. For XOR, OR and AND the maximizing term uses all blocks. Sharing $J$ loses exactly $(k-1)c$ in this denominator bound compared with disjoint copies. This is not a claim of equality of minimum circuit sizes.

### Core transfer and encoding

Use the [U3851](scalar_query.md) predicate
$$
 R(x,t,b)=[\exists w:\ V(x,w)=1,\ t\cdot w=b],\qquad F=R(x,t,b+Q).
$$
Assume a YES core pin at this length. Use the [U3828](masked_verifier.md) universal verifier with machine description, data, unary time and witness bounds, canonical padding and rejection of malformed inputs. For the language take polynomially bounded, uniformly generated layouts and outer gates, for example XOR or OR. A proposed witness verifies the request in polynomial time. Setting $J=t=0$ and $b=f(0,\ldots,0)$ recovers the universal core, to which every NP verifier reduces by providing its polynomial bounds. Thus this extended decision language is NP-complete.

The [U3811](robust_trace.md) coupled GCR-7 and OTR-4-v2 implementation uses the [U3842](feedback_cost.md) signal parts and mandatory singles for each gate, wired into **one** frame. For $p$ binary and $a$ four-option parts, pad to even $\ell=p+3a$ and add $2a$ internal singletons. Exactly $\ell$ part choices plus the $\ell$ outside singles are needed for the target clique. Compatibility edges and pin edits enforce the truth tables in both directions. Use [U3844](shared_feedback.md) with $D_i=J^\top B(z_i)$ per block, computed internally. Expanding the feedback corrections restores the direct products of $A_i$ and $D_i$, fixing the diagonal sums and hence the controls given the witness. This gives a lift of each accepting valuation and a projection of every clique. Repeated pins must agree and the outer bit and final parity gate are checked internally. Only affine copies of raw inputs are given. Frame length can exceed raw length. This is an extension of the scalar test, not an assertion that arbitrary original instances have this layout.

Write $M$ for minimum exact binary AND count with free affine wiring, arbitrary sharing, depth, retention, cancellation and independent redesign. Let $S$ be minimum core witness cost and $G$ the minimum cost on core YES inputs of returning any valid $w$ and $y=t\cdot w+Q$, without input $b$. Applying U3859 to the test at a YES pin with $t=b=0$ (omit $b$ for search) gives
$$
 M(F)\ge M(R)+c+\max_{S':a_{S'}\ne0}(e(a_{S'})+n|S'|),
 \qquad G\ge S+g(Q).
$$
For decision remove all but the $P_i$ among mask variables, then reset all $P_i=0$ and translate $b$ by the fixed outer value at zero. For search project the witness after removing all mask variables. These arguments require the indicated readout. They permit unrelated witness choices on different inputs.

For XOR the increments are $c+kn$ and $c+k(c+1)$. For OR or AND add $k-1$ to each by the full-set coefficient. The formulas also hold after an invertible change of selector coordinates. A direct implementation above the core takes at most $k(nm+c^2+c)$ ANDs plus the outer circuit and, for witness-only core search, the requested witness parity. Sharing may lower this upper bound.

## U3866. Uniform recovery for small blocks and a limit on iteration

For XOR and OR a $c+kn$ decision increment can be extracted deterministically in polynomial description time when $c=O(\log N)$ and the number of blocks and circuit size are polynomial in the raw length $N$. For OR this basic procedure leaves the extra $k-1$ unclaimed.

**Procedure.** Keep the common selector symbolic. Remove just $(z_i,A_i)$ of one block. Test at any fixed nonzero selector with $P_i=e_0$, make all other mask outputs zero and use a YES core with $t=b=0$. The conditional exponent is $n$ by U3865. Search the syntactic pivot tree of [U3859](deep_leaf.md) for any path of length at least $n$. There are at most $2^{c+n+1}$ nodes and no need to find or evaluate the YES pin. After substitution set $P_i=0$ to recover the rest with the selector still unrestricted. Iterate on the resulting circuit. In the last block remove $J$ too and obtain $c+n$ deletions by U3860. All retained labels can be stored as gates with affine operand coefficient vectors. Re-normalize after each stage so no formula expansion is required. This costs $k2^{O(c)}$ times a polynomial in the original description length. No exponential search through a joint $k$-block tree is needed.

For OR, groups of at most $b_0$ blocks with $b_0 c=O(\log N)$ allow the same procedure with the conditional OR exponents, including the selector on the last group. This yields $c+kn+k-\lceil k/b_0\rceil$. For scalar XOR or OR search, use these same resets before the last group and project all private bits of the last group as in U3860. This gives an additional $m$ per last-group block relative to the corresponding grouped decision guarantee. It need not recover the full search increment.

**General path selection.** With no width bound, existence of a syntactic path of at least a given depth extending prescribed replies belongs to NP by replay of at most the number of removable bits. Thus under the very hypothesis P=NP, a uniform polynomial-time branch finder follows by prefix extension. There is no contradiction here. This observation gives neither an unconditional efficient finder for wide blocks nor an algorithm for recognizing that a proposed circuit is correct.

**Ceiling.** In any sequence of U3859 substitutions on one circuit where the next pins are supplied by the remaining free pins, each pivot consumes one independent bit. A restriction or invertible reparametrization cannot restore dimension. Thus the sum of these single-pivot charges is at most the initial dimension, even if every pivot deletes a gate with many consumers. Equivalently, if an affine embedding of a residual problem needs $N'$ independent pins after starting at $N$, at most $N-N'$ of these charges can be claimed. Even nonlinear re-encoding cannot inject more strings than remain available. This excludes obtaining the desired superpolynomial recurrence solely by counting those pivots. It does not bound additional gates that may disappear per pivot, nor does it forbid reductions needing fewer independent pins than their nominal input width.

### Local gates

The same test survives arbitrary additional Boolean gates of arities $r_j$ if their cost is $\max(0,r_j-1)$ and their restricted truth functions remain allowed. At the first gate seeing a free removable coordinate, solve one input operand to a bit as in U3859, then replace the gate by its restriction on the other operands. Unary gates are affine. The charge falls by at least one per step and leaves are affine on remaining coordinates. This proves the same additive bound in that weighted model. Equivalently, with at most $q$ uncharged oracle calls of fan-in at most $r\ge2$ and ordinary binary AND cost, the guaranteed increment above the minimum core cost with the same allowance is at least $g-q(r-1)$: at most that many pivots can be spent on the extra calls. Restricted calls can be made by fixing arguments of the old calls. For $r\ge2$ this loss is sharp in general: AND on $u\ge2$ inputs has $g=u-1$ and a chain of $q$ free arity-$r$ ANDs and $u-1-q(r-1)$ binary ANDs suffices whenever that count is nonnegative, taking an empty core. No oracle truth table has to be enumerated for this size argument. For arbitrary gates the existential simplification of unary functions need not be an efficient black-box construction. One free gate of sufficient arity can compute the entire test bit. This is a quantitative locality diagnostic in the sense of [Chen et al.](https://doi.org/10.4230/LIPIcs.ITCS.2020.70), not an impossibility theorem about every magnification approach.

## U3867. One exceptional probability budget for two-sided transfer

Return to [U3857](last_bank.md) and [U3861](deep_leaf.md). Use input-independent mixtures of static circuits with maximum AND count $M^\pm_p$ and pointwise two-sided success at least $p$. Write $L(x)$ for core existence. On $t=0$ the target is $L(x)[\sigma\cdot(b,z)=0]$, with $\sigma=(1,\lambda)$ depending only on independent controls. If each fixed linear subspace of dimension at most $d$ contains $\sigma$ with probability at most $\delta$ and $3p>2+\delta$, then
$$
 \boxed{M^\pm_p(F)\ \ge\ d+ M^\pm_{p/(2-p+\delta)}(L).}
$$

Freeze the tape and eliminate syntactically on $(b,z)$ by fair operand replies until $d$ steps or exhaustion. The directions $T$ of the fibers depend only on tape and replies. After $i$ steps the annihilator $W=\{\sigma:\sigma T=0\}$ has dimension $i$. Under uniform bank sampling each terminal fiber has weight $2^{-i}$. When conditioning the bank on parity zero or one, each good fiber ($\sigma\notin W$) keeps its weight. The combined bad mass therefore keeps its weight separately in both experiments, even though the offset can depend on the core.

For a good early leaf the output is affine on the fiber with fixed slope $\rho$. Its two conditional acceptance means coincide unless $\sigma T=\rho$. The union of this exception and $W$ lies in a **single** space of dimension at most $i+1\le d$, by adjoining one preimage of $\rho$ if it exists. At depth $d$ count only $W$. Thus the total possible contribution to the acceptance difference from bad and good early paths together is at most $\delta$, by averaging over the original replies and tapes. This replaces the two separate losses of U3861.

The acceptance difference on YES is at least $2p-1$. Returning zero except on good depth-$d$ paths and sampling parity zero there gives YES acceptance at least $\alpha=2p-1-\delta$ and NO acceptance at most $\beta=1-p$. This uses the U3857 affine substitution with controls now fixed and costs $d$ fewer gates. Positive $\alpha$ guarantees sufficient original maximum size. Use that procedure with probability $1/(2-\alpha-\beta)$ and otherwise return one. Both success rates are at least $(1-\beta)/(2-\alpha-\beta)=p/(2-p+\delta)$. The mixture weight is valid since $0\le\alpha+\beta=p-\delta\le1$. No uniform sampling or coin-input gate saving is claimed.

On the one-block field slice $\delta=2^{d-1-c}$ by U3857. For the independent-row layout of U3857, a different layout from U3865, take $n=m=k=N$, $c=2N-1$, $h=\lceil\log_2 N\rceil$, $r=2h$ for sufficiently large $N$. The U3857 subspace bound using [U3833](masked_diagonals.md) gives
$$
 d=kc-(h-1)c-(k-h+1)(r-1),\quad
 \delta=2^{-h}+(1-2^{-h})\beta_m(r)=O(1/N).
$$
Indeed $\beta_m(r)=2^{-m}+\sum_{i<m}2^{-i-1}\min(1,2^{2i-r})$ by the Hankel count, and splitting at $h$ proves the estimate. Thus any fixed $p>2/3$ eventually transfers $kc-O(N\log N)$ gates with a limiting core guarantee of $p/(2-p)$. The [U3861](deep_leaf.md) mixture at two thirds still prevents a general near-preserving theorem there. This concerns two-sided error, not an RP separation.

## Same implementation and input

For odd $k$ and XOR use the tagged verifier and transformed selector $TJ$ of [U3863](deep_leaf.md). Repeat its all-unit mask assignment in each private block and use one shared unit selector. The parity is one. Each private flip changes its term only and each selector flip changes all $k$ terms, hence changes the answer. The all-ones distinguished core and witness, $t=0,b=1$, retain sensitivity of the core, request and target bits. This yields a single YES input requiring every raw non-header bit under literal acquisition, allowing preprocessing charged from the start. Even $k$ at this repeated point cancels the selector flips. A full input copy defeats any inference of repeated reads from sensitivity alone.

Under P=NP a fixed solver also finds witnesses by deciding prefix extensions with the universal verifier. For one deterministic implementation with padded time $T$ including a fixed kernel, [U3817](access_phases.md) generates $O(T^2)$ local-update records of $O(\log T)$ bits uniformly from the length. The resulting circuit matches every input and supplied bounded tape. A streaming builder and evaluator take polynomial construction and execution, $O(T)$ working words in two rows, $O(\log T)$ address bits and $O(T^2)$ word traffic including initialization and reset. Count shared physical actions once. Uniform construction plus evaluation gives a uniform algorithm, while independent nonuniform redesign need not. Capacity bounds cannot be multiplied by one execution's traffic without a further theorem. There is no violation of every polynomial budget and no nonrelativizing or nonalgebrizing separation.
