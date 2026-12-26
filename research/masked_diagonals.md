# Recovering the outer diagonals of the masked verifier

26 December 2026 UTC. [Checks](check_masked_diagonals.js). Binary arithmetic throughout. These are scoped unconditional results. They do not give a superpolynomial bound.

## U3832. More mandatory outputs in exactly the U3828 frame

Use the literal [U3828–29 construction](masked_verifier.md), including its zero guards, doubled second bank and full answer vector. No change to the wiring or input. There are $g$ roles including the final test, $a$ NAND roles (not counting the test), $L=2g$, $8\mid R$, $R\ge4L$, $p=R+L$, $m=2p$, $n=4m$. The first bank $A$ has length $R$ and the second $B$ length $p-1$. Define the zero-extended shifts

$$T_j=\sum_{i=0}^{R-1} A_i B_{i+j},\qquad -(R-1)\le j\le p-2,$$

using zero outside the second bank. Allow the two exterior zero shifts at $-R,p-1$ too. The inner $L$ shifts are the old masks. From any valid feedback answer $z$, fixed affine readouts recover

$$D=2R-2+L-a$$

independent bilinear forms on these same banks. Independence here means linear independence as functions, not probabilistic independence.

**Outer shifts.** For $L\le j\le p-1$, the spike positions hit only unused zero pairs in both lanes. The two copies of $B$ start $p$ apart. The two answers therefore satisfy

$$z_{p+j}=T_j,\qquad z_j+z_{p+j}=T_{j-p}.$$

Indeed the first copy contributes nothing at shift $p+j$, and the second copy contributes exactly $T_j$. At shift $j$ the copies contribute $T_j$ and $T_{j-p}$. There are $R-1$ nonzero outer shifts on each side.

**Inner shifts.** At role $i$ put $j=2i$. The spike contributions at $j$ and $j+1$ use the two members of the same routed pairs. The XOR within a pair is independent of its switch. Pin pairs have equal entries, free roles use empty pairs on share zero, and each NAND or test has two complementary pairs whose parities cancel. Thus $z_j+z_{j+1}=T_j+T_{j+1}$. Additionally recover $T_j$ for every non-NAND role. A pin uses $z_{p+j}$, a free role $z_j$, and the final test $z_j+o_0+1$, where $o_0$ is the first share of the verifier output. The last identity uses acceptance, since U3828 forces $o=1$. This gives $2g-a$ independent inner forms. The different shifts have disjoint nonempty monomial supports, proving the count.

The result requires the entire vector or these particular affine readouts. It applies to the original [U3827](shift_feedback.md) embeddings of U3828 when all $z$ coordinates are marked: signal masks in [U3770](coupled_hidden.md) with the [U3811](robust_trace.md) checks, and designated binary positions in [U3821](OTR-5.tex) via [U3825](shift_traffic.md). It does not apply to a decision bit or an interface that returns only the unmasked witness.

## U3833. Additive randomized AND bound without success loss

Write $C_s$ for minimum maximum binary AND count over input-independent distributions of circuits giving an original witness with probability at least $s$ on every YES input. Affine gates are free. Let $G_s$ be the analogous cost for the full lift on every YES pin input and every bank pair. Assume at least one YES pin input. Fixed circuits with coin pins are included by fixing the tape. Allow arbitrary sharing, retention, cancellation, depth and nonuniform redesign.

For any $1\le d\le D$ define

$$
 \beta_R(d)=2^{-R}+\sum_{t=0}^{R-1}2^{-t-1}\min(1,2^{2t-d}).
$$

Then

$$
 s>\beta_R(d)\quad\Longrightarrow\quad
 G_s\ge C_s+D-d+1.
$$

In particular $\beta_R(1)=3/4$, $\beta_R(2)=5/8$ and $\beta_R(3)=7/16$. Exact search costs at least $C_1+D$, success $2/3$ costs at least $C_{2/3}+D-1$, and success $1/2$ costs at least $C_{1/2}+D-2$. For $d\le2R$, summing the two geometric series gives $\beta_R(d)\le(3/2)2^{-d/2}$. Thus inverse-polynomial success in $R$ loses only $O(\log R)$ off the additive term. These are sufficient thresholds, not optimality claims.

**Proof.** This extends the output substitution of [U3774](fiber_rank.md) to the outer shifts. Compare [U3759](adaptive_prefix.md), [U3775](hidden_flats.md) and [U3788](coupled_masks.md). For a fixed circuit write the $D$ decoded answers as $M v+\ell$, where $v$ is the list of all AND labels in topological order and $\ell$ is affine in the raw inputs. Expand affine wiring but keep the AND labels formal. If $M$ has rank at most $D-d$, take $d$ independent left-kernel vectors. On success their $d$ mask combinations all agree with specified affine predictions.

Fix any YES pins and sample uniform independent banks. For a nonempty sum of these tests, the target is $A^T H B$ for a Toeplitz matrix $H$ of size $R$ by $p-1$. All $2^d$ coefficient combinations give distinct matrices by U3832. Its correlation with any signed affine character is at most $2^{-\operatorname{rank}H}$ in absolute value, by averaging over $A$ first. Expanding the indicator of simultaneous agreement in all $2^d$ characters bounds success by the average of these rank weights.

Reversing rows turns Toeplitz into Hankel. By the classical finite-field Hankel count, at most $2^{2t}$ matrices in our collection have rank at most $t$ for $0\le t<R$, since this counts the entire ambient family. See [Dwivedi and Grinberg, On the rank of Hankel matrices over finite fields](https://arxiv.org/abs/2109.05415), with prefix length zero and matrix dimensions $R,p-1$. The identity

$$2^{-r}=2^{-R}+\sum_{t=r}^{R-1}2^{-t-1}$$

now gives $\beta_R(d)$. No independence of the affine prediction errors is used.

Condition the original mixture on formal rank at least $D-d+1$. This event is independent of every input. If it has probability $\alpha$, the success on uniform banks at any fixed YES pin string is at most $\alpha H_x+(1-\alpha)\beta_R(d)$, where $H_x$ is conditional success. Since the original success is at least $s>\beta_R(d)$, necessarily $\alpha>0$ and $H_x\ge s$ simultaneously for every such $x$.

Sample the conditioned circuit and the banks independently of the core input. For these fixed banks the $D$ target forms are known constants. Equate the decoded answers to them and row-reduce using latest AND columns first. Each pivot label is expressed by earlier labels and affine pin terms. Delete its gate and substitute that expression everywhere later. This cannot create a cycle. On every previously successful pin input all equations hold, so induction preserves every label value there. Nonpivot constraints need not be tested. XOR the witness shares to get a core answer. The resulting mixture has success at least $s$ and saves at least $D-d+1$ gates in every sampled circuit. At success one finite input domains permit a deterministic exact choice.

**Construction costs.** This is an AND-count comparison. Given an explicit sampled circuit, computing the readout matrix, reducing equations and rebuilding wires take polynomial time in its description and frame length. If one can efficiently sample the parent and $s-\beta_R(d)$ is inverse polynomial, rejection sampling for the syntax event takes polynomial expected time since $\alpha\ge(s-\beta_R(d))/(1-\beta_R(d))$. This does not give a worst-case time bound for exact conditional sampling. The transformed solver can change behavior on failures. It is distinct from a faithful circuit simulation on identical random tapes.

**Control.** For the four roles in the checker, $R=32,L=8,a=1,w=1$. U3829 charged $32$ beyond exact core cost. Here the exact increment is $69$, with no new inputs or output bits. One must not add the old $32$ again. The direct upper construction of U3829 still gives $G_s\le C_s+O(n\log^4 n)$ by extending a correct witness using the same sampled core circuit. The two outer blocks may also be obtained by direct polynomial scans.

## U3834. Timeout and success transfer for adaptive controllers

The static output substitution does not delete an adaptive branch which has already used the label. Instead use the bank-pivot simulation of [U3829](masked_verifier.md). Its original exact argument required valid answers at every reached YES leaf. Here errors and timeouts are permitted.

Let $P(b)$ denote the supremum, over randomized binary parity trees of depth at most $b$ with affine leaf answers, of the minimum witness success over original YES pins. Set $P(b)=0$ for $b<0$. Let $w\ge1$ be the free witness length. A controller pays one per AND or affine binary question, including resolution of control and addressing, as in U3811. Consider a finitely clocked run, with any timeout counted as failure. For $1\le k\le R$ and paid budget $T$, there is a YES pin input $x$ such that on uniform banks and independent coins

$$
 \Pr[\text{valid lift and paid cost}\le T]
 \le P(T-k)+2^{-w}+(1-2^{-w})2^{k-1-R}.
$$

In particular at $k=R-h$ the last term is at most $2^{-h-1}$. The budget is a count in this model, not the time of an unrestricted Turing machine.

**Proof.** Resolve each AND by asking for one affine operand. On a fixed path keep the original bank bits as affine expressions in free bank bits and pins. Answer each question with a nonzero remaining bank coefficient by a fresh fair coin and solve for one such bit. This is the exact conditional law under uniform banks for every fixed pin string. Questions with zero bank coefficient reduce to core parity queries. The pivot pattern is determined by the tape and transcript.

For paths ending after $t<k$ pivots, conditional on the tape, reached leaf and fixed pins, the banks are uniform on a codimension-$t$ affine flat. Every nonzero parity of the $w$ first-share masks has bilinear rank $R$ by U3829. Its polar rank on the flat is at least $2(R-t)$. A quadratic of polar rank $2r$ has bias at most $2^{-r}$ even after adding an affine term: square its signed mean and average derivatives over directions, with only radical directions contributing. Thus simultaneous agreement with affine leaf answers is at most $2^{-w}+(1-2^{-w})2^{t-R}$ by character expansion. This bounds the entire early-success probability by the stated error term, without multiplying by the number of leaves.

For paths with at least $k$ pivots and paid cost at most $T$, there are at most $T-k$ core queries. Simulate with the fair pivot tape, truncating on excess cost or core queries. At a terminal transcript sample the remaining free bits uniformly to evaluate the answer, then project by XOR. After fixing random choices this is an affine leaf. The projected response is correct on every such successful path. If $T<k$ no such path exists. Otherwise this core procedure has some YES input with success at most $P(T-k)$. Add the two contributions on that same input.

**Simultaneity.** On this fixed $x$, [U3824](shift_traffic.md) as used in U3829 bounds valid outputs violating either literal-probe inequality by $\eta=2^{-0.20R}+2^{-h'}$ for $h'\ge1$. With $q=R/8$, those inequalities are

$$
 w\le(\lfloor Q/q\rfloor+1)(S+h'),\qquad
 qw\le q(s_0+h')+\sum_{i=1}^Q(s_i+h').
$$

Charge every raw first-bank alias, initialization, resumable code, kernel, clocks, addresses and live buffers. Use irrevocable labelled outputs. By a union bound and averaging there is one bank pair on which the tape probability of valid success with either cheap paid cost **or** a probe violation is at most the displayed adaptive bound plus $\eta$. Therefore a solver with per-input success at least $s$ has probability at least $s$ minus that sum of succeeding with all three resource obligations. The assertion is useful only for a positive difference. For a faithful identical-tape circuit the U3833 bound separately applies to its static size under the required worst-input guarantee. Construction and execution are not added to these overlapping counts.

**Zero-error extension.** If all halting outputs on YES inputs are valid, an affine output leaf reached with positive probability cannot have fewer than $R$ pivots. On that flat a required first share is nonaffine. This reasoning also applies to finite successful prefixes of an almost surely terminating, expected-cost controller using independent coins. A wrong finite output transcript on any input would have positive probability. Let $E_{\rm core}$ be the infimum worst-YES expected query cost of almost surely correct randomized parity trees. The same simulation without truncation gives worst-YES expected paid cost at least $R+E_{\rm core}$. Terminal success must be determined by the transcript, with validation charged. No assertion is made for uncharged external rejection.

All these mechanisms fit the fixed uniform verifier of U3828. The exact lower bound is strengthened and the randomized scope enlarged. Every increment is linear in the auxiliary length. Full retention still allows $Q=R$, core parity queries are bounded by reading all pins, and the direct uniform simulation of [U3817](access_phases.md) remains polynomial if a polynomial witness algorithm exists. No separation or bypass of the two oracle barriers follows.
