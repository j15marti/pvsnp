# Cyclic feedback in witness-selected correlations

25 December 2026. [Reproducible checks](check_shift_feedback.js). All sums and products inside bit equations are over the binary field. No separation is claimed.

## U3826. Fixed points, positive density and a planted source

Take $8\mid n$, $m=n/4$, $q=n/8$. Let $H(Y)_{ji}=Y_{i+j}$ for $0\le j<m$, $0\le i<n$. Let $P_b$ swap disjoint consecutive pairs of the $n$ coordinates according to $n/2$ bits. Fix **any** map $f$ from $m$ bits to $n/2$ bits independently of both banks. The output is one vector $z$ satisfying

$$
 z=H(Y)P_{f(z)}X.
$$

The switch string is determined by the proposed output. This changes the relation in [U3824–25](shift_traffic.md), where switches could be chosen independently. The [affine elimination](otr5_shift.md) still applies to affine $f$. No assumption of unique solutions or convergence of fixed-point iteration is made.

**Complexity with wiring as input.** Allow one triple of indices per switch, repetitions allowed, defining $f_i(z)=z_{\alpha_i}z_{\beta_i}+z_{\gamma_i}$. The decision language with explicit banks and wiring is NP-complete and output search is FNP-complete under witness-preserving reductions. Verification is direct. For hardness take a NAND circuit with free input bits and one required true output. Choose even $m$ large enough for one pair per input, gate, a zero pair and a test pair within the first $m$ coordinates of $X$. Take $Y$ zero except at index $m-1$. Thus $z_j$ reads routed coordinate $m-1-j$. Each used pair initialized to $(0,1)$ supplies its switch bit and its complement at known output indices. The zero pair $(0,0)$ supplies zero. To realize a free bit $u$ use $u u+0=u$ on its own first slot. For NAND of $u,v$ use $uv+1$, with one obtained from a $(1,1)$ pair reserved in addition. For the test slot $t$ use $t t+\bar o$ where $o$ is the circuit output. This forces $o=1$ and leaves $t$ arbitrary. All unused pairs can be zero with zero control, as can controls on constant pairs. Any solution recovers accepting inputs, and every accepting input extends. For a general NP verifier use a clocked universal deterministic verifier with unary time and witness bounds, compile the bounded computation to the circuit and project its witness bits. This also handles polynomially balanced search by encoding witness length. This reduction concerns varying wiring. It gives no hardness claim for a particular periodic rule or random source.

**Density theorem.** For independent uniform banks $X,Y$ of lengths $n,n+m-1$, let $W$ count solutions. Write $\epsilon=(2^m-1)2^{-n/2}$. Then

$$
 \Pr[W>0]\ge (1-\epsilon)^2/2.
$$

Indeed let $R$ duplicate each of $n/2$ bits into a pair. Call $Y$ good when $H(Y)R$ has row rank $m$. Every nonzero row sum of $H$ is uniform on $n$ bits by the last selected shift, hence its disjoint pair sums are uniform. The bad probability is at most $\epsilon$.

Write $X=Ru+e(d)$ using independent uniform orientations $u$ and pair differences $d$, where $e(d)$ places each difference in the second slot. Given good $Y,d$, the term $HRu$ is uniform and common to all proposed answers since every swap fixes $Ru$. Thus each candidate works with probability $2^{-m}$. For distinct $z,z'$ to both work requires

$$
 H(Y)(P_{f(z)}+P_{f(z')})e(d)=z+z'.
$$

For fixed $d$ the vector multiplied by $H$ is fixed. If zero this is impossible. Otherwise the $m$ shifted dot products are uniform by triangularity using its last one. **Average this condition over unrestricted $Y$**, bounding the good-and-compatible probability by $2^{-m}$. Given compatibility and goodness the first equation still costs $2^{-m}$ over $u$. Thus for $V=W\,1_{\rm good}$, $\mathbb E V\ge1-\epsilon$ and $\mathbb E V^2\le1+2^m(2^m-1)2^{-2m}<2$. Cauchy-Schwarz proves the claim.

**A sampler with no NO cases.** Choose independent uniform $U,Y$, compute $z=H(Y)U$, publish $X=P_{f(z)}U,Y$ and discard the planted witness. Each valid $z$ corresponds to exactly one preimage $U$ given $X,Y$, since swaps are involutions. The likelihood ratio against uniform is exactly $W$. The marginal of $Y$ is unchanged. For any event of uniform probability $p$, including independent solver tapes, the planted probability is at most $\epsilon+\sqrt{2p}$ by the same second moment on good inputs. This covers success with *any* solution. It does not assert uniform sampling of YES inputs.

## U3827. One YES instance for a portfolio without a switch-count penalty

Use the exact raw-bit, labelled irrevocable output and prefix-free complete restart model of [U3824](shift_traffic.md). Include initialization and preprocessing, kernel, live buffers, input-dependent code, work stores, addresses, clocks and coin cursors needed for restart. Fix coins independently. The probe bound permits free $Y$ and wiring-dependent advice independent of $X$ given $Y$. It does not permit free summaries of $X$. Let $Q$ count actual raw $X$ probes and $s_i$ be the initial state length at $i=0$ and the state length immediately after probe $i$ otherwise. Let $S$ be their maximum. For integer $h\ge1$ the probability under uniform banks of success violating either inequality is at most $\eta=2^{-0.20n}+2^{-h}$:

$$
 m\le(\lfloor Q/q\rfloor+1)(S+h),\qquad
 qm\le q(s_0+h)+\sum_{i=1}^Q(s_i+h).
$$

By the row-weight union bound of U3824, except with probability at most $2^{-0.20n}$ all nonzero row sums of $H$ have weight greater than $q$. Fix such $Y$. From a fixed restart code of length $s$ simulate up to $q$ probes, stopping before the next probe. For any transcript with $k=s+h\le m$ distinct emitted labels, the first $k$ guesses admit only $2^{m-k}$ completions $z$. For each completion the permutation is already fixed. Deleting the queried columns of the permuted matrix preserves full row rank, so conditional on the transcript the chance of the entire equation for this $z$ is $2^{-m}$. The union costs at most $2^{-k}$. This simulation never conditions on reaching the restart code. Sum over codes by Kraft to get $2^{-h}$ for any such interval. Partition into blocks of $q$ probes with intervening emissions for the first bound. Sum the partitions starting with $1,\ldots,q$ probes respectively for the second, truncating at termination. Each positive restart index is used at most once in that sum.

**Nonlinear operations with unrestricted retention.** Separately apply the [U3825](shift_traffic.md) binary AND and affine-query model, charging all adaptive tests and resolving addressing, with no free nonlinear advice about either bank. For a static XOR/AND circuit count ANDs only. Success with at most $d_0$ operations of the specified kind has probability at most

$$
 \rho=2^{-m}+2^{m+d_0-n}.
$$

Fix a tape. Resolve each AND by querying one affine operand, obtaining at most $2^{d_0}$ cheap leaves with affine answers. For each leaf and proposed $z$, intersect the leaf with the affine equations setting its answer equal to $z$. These cells are disjoint. Expand the indicator of $H P_{f(z)}X=z$ in the $m$ output parities on that cell. Zero frequencies sum to at most $2^{-m}$ across all cells. Every nonzero frequency is rank-$n$ bilinear up to a sign by triangularity. Its correlation against an affine character is at most $2^{-n}$ by averaging over $X$ first. An affine cell indicator has Fourier coefficient absolute sum at most one by expanding independent defining equations. Each cell therefore costs at most $2^{-n}$ beyond the zero term after normalization. There are at most $2^{m+d_0}$ cells. This permits arbitrary sharing, signed cancellation and redesign.

**Joint use.** For $K$ fixed controller and faithful circuit pairs the sum of their exceptional tape probabilities on one common YES instance is at most

$$
 2K(\eta+2\rho)/(1-\epsilon)^2
$$

by conditioning uniform inputs on YES and averaging. An exception means successful output with any one of the cheap events. Include independent redesigns as separate entries. With $d_0=n/2$ and $h=\lceil\log_2 K\rceil+10$, the sum is below one for polynomial $K$ and large $n$. Thus every successful deterministic entry there obeys both probe inequalities and exceeds the nonlinear cutoff in each applicable model. Randomized entries have a bound on cheap success, not on unrestricted success. The sampler above gives a separate probability bound by applying it to the union of exceptions. For $S+h=o(n)$ the probe floor is $\Omega(n^2/(S+h))$, even with all $n/2$ switches controlled. This removes the vacuous additive $n/2$ from the earlier free-switch estimate for this constrained relation.

## Embeddings and limits

Use the [U3825](shift_traffic.md) circuit for shifts with $z$ as free inputs, compute the controls, compare all returned correlations to $z$ and force acceptance. For fixed triples the additional gate count is linear. In [U3821](OTR-5.tex) use the final forced acceptance role and distinct binary copy roles for $z$. In the [U3770](coupled_hidden.md) frame audited by [U3811](robust_trace.md), use the same signal parts, truth-table parts and mandatory singletons as U3825, disabling the reject option by a missing edge to a singleton. Mask bits read out $z$. Raw bank aliases remain literal and must be charged. With fixed wiring the respective sizes are $O(n\log^5 n)$ and $O(n^2\log^9 n)$. The latter does not imply a near-quadratic serialized bound. A decision bit alone need not emit the labels.

[Checks](check_shift_feedback.js) exhaust both banks at $n=8$ for cyclic $f_i=z_i z_{i+1}+z_{i+2}$ with indices modulo $m$, including the planted multiplicity identity. At $n=24$, low index least significant, $X=4149122,Y=488002826$ give the sole answer $36$ against predictions $0,63,21,2$ (constants, unswapped correlation and low six input bits). A hardcoded answer defeats this finite example.

Full retention permits $Q=n$ followed by exhaustive internal search. Affine feedback even permits polynomial total work. For general triples no proof forces superpolynomial internal work. In particular the planted law need not represent worst-case wiring. Compare the [earlier suffix escape](v3_suffix.md). The exact uniform simulation of [U3817](access_phases.md) remains compatible with every bound here. These results do not establish a nonrelativizing or nonalgebrizing separation.
