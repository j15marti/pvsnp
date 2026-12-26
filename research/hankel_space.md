# Linear spaces of missing shifts, adaptive branching, and a cyclic control

26 December 2026 UTC. [Checks](check_hankel_space.js). All linear spaces and polynomials below are over the binary field. No unrestricted separation or literature priority is claimed.

## U3835. Mean rank weight in a linear space of Hankel matrices

Let $V$ be a $d$-dimensional **linear subspace** of $r$ by $c$ Hankel matrices, $1\le d$, $r\le c$. Write
$$
 W(V)=2^{-d}\sum_{H\in V}2^{-\operatorname{rank} H}.
$$
Let $\tau(m)$ be the largest number of monic divisors of any nonzero polynomial of degree at most $m$. Then

$$
 W(V)\le 2^{-r}+2^{-c}+2^{-d-1}\tau(r+c-2).
$$

If $r\ge2d$, a bound independent of the ambient dimensions is

$$
 W(V)\le 2^{-d}\big[1+(d+1)(2+\tau(2d-2)/2)\big].
$$

In particular for $d\le r$, even for arbitrarily wide matrices,
$$
 2^{-d}\le W(V)\le 2^{-d+O(d/\log(d+2))}.
$$
The rectangular argument below avoids truncations that might reduce the dimension of $V$.

**Product count.** Identify $H_{ij}=h_{i+j}$ with its coefficient string. For independent uniform polynomials $A,B$ of lengths $r,c$ respectively, $A^T H B$ pairs $h$ with the coefficients of $AB$. The signed mean is $2^{-\operatorname{rank}H}$ by averaging over $A$ first. Orthogonality gives $W(V)=\Pr[AB\in V^\perp]$. The zero product contributes at most $2^{-r}+2^{-c}$, and each nonzero product has at most $\tau(r+c-2)$ preimages. The orthogonal space has $2^{r+c-1-d}$ elements. This proves the first inequality, including for dimension zero.

**Short prefix.** For the second bound assume $r\ge2d$. In fact the following proof needs only $r\ge d$ and $c\ge2d$. Let $P$ denote the leading $d$ by $d$ block. Consider only matrices of rank less than $d$. Take the first row dependent on its predecessors, with zero-based index $k<d$. This gives a monic recurrence of order $k$ valid up to and including coefficient $c+k-1$. If $k=0$ take the zero continuation. Extend the recurrence indefinitely to a sequence $e$. The leading $k$ by $k$ minor is nonsingular for $k>0$: a combination of the first $k$ rows vanishing on their first $k$ entries would vanish throughout by the recurrence, contradicting independence. The matrix for $e$ has rank $k$, as does $P$ since it is contained in the known prefix. The continuation is unique given $P$ among such low-rank matrices. Indeed the difference of two candidate continuations satisfies a monic recurrence given by the product of their two recurrence polynomials, of order at most $2d-2$, and the first $2d-1$ bits agree.

If the first discrepancy between $h$ and $e$ is at index $j$, put $t=r+c-1-j$. If none, put $t=0$. Since $j\ge c+k$, the difference matrix is confined to a bottom-right $t$ by $t$ corner with $t\le r-1-k$ and has rank $t$ by its first nonzero anti-diagonal. The sum has rank exactly $k+t$: eliminate the nonsingular leading $k$ block, whose rows and columns are untouched. The recurrence matrix has zero Schur complement, leaving precisely the corner discrepancy. This also holds at $k=0$. For each given prefix there is at most one continuation with $t=0$ and at most $2^{t-1}$ with a given positive $t$. Hence the total rank weight of low-rank matrices over that prefix is at most $(d+1)2^{-\operatorname{rank}P}$.

The image of $V$ on the leading block has dimension $e_0\le d$. By the product count its unnormalized rank weight is at most $2^{e_0+1-d}+\tau(2d-2)/2$. The remaining matrices of rank at least $d$ contribute at most one to the unnormalized sum. This proves the short-prefix bound. This argument also covers the wide rectangular case $d\le r<2d\le c$. If $d\le r\le c<2d$, the first bound directly suffices.

**Divisor estimate.** For an explicit integer price $u\ge1$ one may use
$$
 \log_2\tau(m)\le m/u+\sum_{i=1}^{u-1}2^i
 \max_{0\le j\le\lfloor m/i\rfloor}(\log_2(j+1)-ji/u).
$$
An irreducible factor of degree $i$ and multiplicity $j$ contributes $\log_2(j+1)$, and there are at most $2^i$ monic irreducibles of that degree. Degrees at least $u$ cost at most the baseline $ji/u$. Taking $u$ about half $\log_2 m$ proves the claimed order, since the extra sum is at most $2^u\log_2(m+1)$. The lower bound on $W$ uses the zero matrix. For example, allowing only the first $d$ coefficients to vary gives $(1+d/2)2^{-d}$ by the last nonzero anti-diagonal. For background see [Berman and Roth](https://arxiv.org/abs/2004.03058) on polynomial factorizations and [Dwivedi and Grinberg](https://arxiv.org/abs/2109.05415) on the ambient Hankel count. No divisor asymptotic is assumed.

## U3836. Aggregate success and branching in the masked verifier

Use [U3828](masked_verifier.md) with the full [U3832](masked_diagonals.md) readouts. The two independent uniform banks have lengths $R,c=R+L-1$; there are $D=2R-2+L-a$ independent bilinear readouts for $a$ NAND roles. Fix any YES core input. These assumptions permit any correct logical witness. For $1\le d\le D$ let $B(d)$ be the minimum of one, the [U3833](masked_diagonals.md) ambient bound $\beta_R(d)$, and the applicable U3835 bounds for $r=R$. For a nonmonotone explicit divisor estimate we always apply the stated bound to exactly $d$ independent equations.

For a static circuit with at most $D-d$ binary ANDs and free affine gates, success averaged over the banks is at most $B(d)$. Indeed affine expansion in formal AND labels gives at least $d$ independent combinations of the readouts predicted by affine functions. Their coefficient matrices are independent Toeplitz matrices, Hankel after reversing rows. Character expansion of joint agreement bounds it by $W(V)$ for their span: each signed affine offset has correlation at most $2^{-\operatorname{rank} H}$ by averaging over the first bank. This remains true after fixing an independent tape. The improvement over U3833 is using the whole linear space, rather than just the number of low-rank matrices in the ambient family. No new bank bits are needed.

**Adaptive paths.** Permit unrestricted sharing, cancellation, retention, recomputation and free affine operations. The controller may branch on binary affine questions of available wires, with all control flow, addressing decisions and any input-dependent halting resolved by charged questions or explicit gates. For a fixed coin tape, freeze the answers on a terminal path with $b$ questions and $q$ ANDs. The path then gives a static circuit on the unconditioned banks. Success *and following that path* is a subset of circuit success. Do not condition the bank law on the transcript.

For $0<\epsilon<1$, the probability of success on any path admitting a $d$ with
$$
 q\le D-d,\qquad 2^b B(d)\le\epsilon
$$
is at most $\epsilon$. Choose one qualifying $d$ per path, and sum $\epsilon 2^{-b}$ by prefix-freeness of terminal answer strings. Then average over tapes. Timeouts do not count as success. This permits variable resource tradeoffs across paths. For fixed caps $q\le D-d,b\le b_0$ the bound is $\min(1,2^{b_0}B(d))$. No other multiplicative cost for the number of program counters is justified.

**One input.** Let $N$ be the fixed serialized input length and $K<2\sqrt N$ the number of preselected randomized entries. For each count the probability of verified success on qualifying paths. Set $\epsilon=1/(16N^2)$. On one common bank pair the sum of these tape probabilities is at most $K\epsilon<1/(8N^{3/2})$. Thus each such probability has negative base-two logarithm at least $1.5\log_2 N+3$, with zero probability interpreted as infinite. This is a bound on the event with the resource restriction. It bounds total success only for controllers wholly within the restriction. A portfolio of all binary programs of length at most $\lfloor(\log_2 N)/2\rfloor$ has the stated size. Independent circuit redesigns count separately. Correlation among their errors is immaterial.

For fixed $b_0$ or $b_0=O(\log N)$ and $R\gg\log N$, a deficit $d=b_0+2\log_2 N+O(\log N/\log\log N)$ with sufficiently large positive slack suffices. The prior ambient estimate alone needed roughly twice the leading deficit. For a finite example $R\ge1024,d=512$, the price bound with $u=7$ gives $\log_2\tau(1022)\le186$, hence $B(d)\le2^{-317}$. Even $180$ binary questions then leave at most $2^{-137}$ success on these paths, sufficient for $N\le2^{64}$. The [checker](check_hankel_space.js) reports conservative integer exponents.

For literal probes also apply [U3824](shift_traffic.md) as in [U3834](masked_diagonals.md). On the same fixed core input, success violating either raw-probe inequality has probability at most $\eta=2^{-0.20R}+2^{-h}$. One common bank pair therefore bounds the sum of probabilities of the union of cheap-path success and probe-violating success by $K(\epsilon+\eta)$. When $\eta\le\epsilon$ this still gives the requested $1.5\log_2 N+2$ threshold for each union event. Include the complete restart state, initialization, all raw aliases, addresses, buffers and kernel state. The probe model requires irrevocable labelled first shares. No raw probe penalty is assumed for a freely broadcast static circuit. The [U3770](coupled_hidden.md) frame audited in [U3811](robust_trace.md) and [U3827](shift_feedback.md) embeddings transfer the result when the full vector is affinely readable. The same core with a unique witness gives a unique feedback vector.

**Transfer back to core search.** In the free input-independent mixture model of U3833, $s>B(d)$ implies $G_s\ge C_s+D-d+1$. The U3833 rank conditioning and [U3774](fiber_rank.md) reverse substitution proof applies unchanged: low formal rank circuits have success at most $B(d)$ above each fixed YES pin, and conditioning on rank at least $D-d+1$ preserves at least $s$ success simultaneously. Fix independent banks and substitute pivot ANDs from latest to earliest using the known readouts. For a controller with at most $b_0$ questions and $q$ ANDs, guess all question replies with independent fair bits and freeze the resulting path, using a dummy output on invalid paths. Require a finite clock and truncate guessed paths at the caps. Every successful real execution is simulated with probability at least $2^{-b_0}$. Hence if $s2^{-b_0}>B(d)$ then
$$q\ge C_{s2^{-b_0}}+D-d+1.$$
This is a separate circuit mixture, not a tape-faithful execution of the original solver.

**Countertest.** On fixed easy pins, read the $R$ bits of the first bank by branching and retain them. With a known logical witness all verifier values are constants. Every shift is affine in the second bank. Each role share is affine as the NAND rule multiplies a share by a fixed logical bit. The spike contributions at odd partners differ by fixed pair parities, their mask terms are affine too, and the outer slots are shifts. So zero ANDs and $R$ questions suffice in the free tree model. Explicitly writing this tree can cost exponentially many nodes. The polynomial scan of U3829 also solves the lift given a core solver. Neither the question factor nor construction costs can be discarded. The unconditional result does not cover all polynomial budgets.

## U3837. A separate escape for misaligned cyclic Construction C

Here the precise standalone relation, distinct from the mask banks, is
$$
 c_i=a_{i+P}b_{i+S},\quad
 a_i+c_{i+H}b_{i+T}=u_i,\quad
 b_i+c_{i+J}a_{i+U}=v_i
$$
on $s$ cyclic indices, with six arbitrary translations. All offsets and targets are given, and one consistent triple is requested. No other constraints are assumed. Even with nonzero misalignments, uniform search or rejection costs $2^{O(s^{3/4})}\operatorname{poly}(s)$, and is polynomial for logarithmic width as specified below.

Relabel $A_i=a_{i+P}, B_i=b_{i+S}$. Now $c_i=A_iB_i$. At indices $i+P$ and $i+S$ in the target equations the remaining offsets from $i$ are
$$P+H,\quad P+T-S,\quad S+J,\quad S+U-P.$$
The constraints are local to the center and these translated sites. Divide by the gcd of the four offsets and $s$, solving each residue independently on a cycle of size $m$ with generating offsets $d_1,\ldots,d_4$. A singleton is immediate.

Let $Q=\lfloor(m-1)^{1/4}\rfloor$. Among the $Q^4+1$ points $(k d_i\bmod m)_{i=1}^4$ for $0\le k\le Q^4$, two lie in one of $Q^4$ boxes of side $m/Q$. Their index difference $k$ is positive and less than $m$, and each multiplied step has circular distance below $m/Q$. Put $e=\gcd(k,m)$. The steps cannot all map to zero since they generate the cycle. Every nonzero image has distance at least $e$, so $e<m/Q$. This addresses noninvertible multipliers on composite lengths.

Order the sites by $ki\bmod m$, with ties arbitrary. Each occupied bucket has $e$ sites, spaced every $e$ labels. Thus center-to-neighbor distance in this circular order is at most $W=\lceil m/Q\rceil+2e=O(m^{3/4})$. The order is computable in polynomial time by enumeration. More generally use the measured maximum circular distance for any available order. If $W\ge m/4$ enumerate the component. Otherwise fix the first $2W$ sites, scan the remaining sites retaining the last $2W$ and the fixed boundary, and check each constraint when its last site appears. A nonwrapping scope fits an interval of length $2W$; a wrapping scope fits the two boundary strips. Merge identical frontier assignments and retain predecessors to recover a witness. This costs $2^{O(W)}\operatorname{poly}(m)$ including reconstruction. In particular $W=O(\log s)$ gives polynomial search even if the offsets look long in the original order. Compare [Zabih on bandwidth and constraint satisfaction](https://cse.unl.edu/~choueiry/Documents/Zabih-AAAI90-007.pdf).

The [finite checks](check_hankel_space.js) compare relabelled equations for all shift choices and assignments through size four and test the multiplier bound on composite and prime lengths. Arbitrary permutations need not have this structure. Adding an unrelated verifier may destroy the width bound. Neither this upper bound nor the masked lower bound produces an unrestricted outlier for those cases.
