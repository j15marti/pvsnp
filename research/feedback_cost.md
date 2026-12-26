# Feedback with a witness chosen after the banks

26 December 2026 UTC. [Finite controls](check_feedback_cost.py). All bit equations use the binary field. These are unconditional static circuit results for full witness generation, with a randomized extension. No separation or priority claim.

The starting construction is the 25 December research note *OTR-5 with active overlap and feedback*, sections 2–6. We restate it here. That note proves the arbitrary-core cost $C+nc$ as a lower bound and computes the optimum on a pinned one-bit example. The new points are an extra $n$ even under arbitrary witness selection, its sharpness, a forced-bit transfer from one pin input, and quantitative bounds for randomized portfolios. The argument uses the substitution method of [U3833](masked_diagonals.md) and respects the redesign issue of [U3840](restart_projection.md).

## Interface

Take $n\ge3$, $2\le m\le n$, $c=n+m-1$, $D=nc$, $k=D+n$. Use any fixed circuit verifier with a nonempty YES domain and a designated witness bit $w$. The verifier has input pins $x$, free witness bits and functional gates. Require its complete accepting signal trace, including all witness bits. For a single verifier length add arbitrary banks $A,B$ of lengths $n,c$ and impose

$$
 s=w+Z_0,\quad t=w+Z_{m-1},\quad
 U_i=A_i+s,\quad V_j=B_j+t,
$$
$$
 P_{ij}=U_iV_j,\quad D_i=U_it,\quad E_j=sV_j,\quad F=st,\qquad
 Z_l=\sum_{i<n}(P_{i,i+l}+D_i+E_{i+l}+F),\quad 0\le l<m .
$$

Include all $nc$ entries. The full answer exposes by affine readout
$$
 X_{ij}=P_{ij}+D_i+E_j+F=A_iB_j,\quad
 Y_i=D_i+F=A_i t,\quad T_j=E_j+F=s B_j,\quad F+w.
$$
Thus $Z_l=\sum_i A_i B_{i+l}$. Every accepting trace lifts uniquely and every bank pair preserves YES or NO. Put $q=Z_0+Z_{m-1}=s+t$. Its matrix has row rank $n$ by the distinct last nonzero columns. The choice of $w$ can be an arbitrary function of all pins and both banks.

**Active OTR-5 implementation.** Use [U3821 local labels](OTR-5.tex). For $g$ signals use $3g$ positions, address width $b=\lceil\log_2(3g+1)\rceil$ and label width $12+2b$. Signal indices start at one. Let $E$ encode a padded index by replacing bits 0 and 1 by 10 and 01 respectively. Use
$$
 C_i=0\,1^{10}0E(i),\quad M_{iz}=1^{10}0E(i)z,\quad J_{iz}=1^90E(i)z1.
$$
For each $i$ and then option $z=0,1$, append these records to the payload, with initial label $C_1$ and $C_{g+1}=C_1$:
$$
 C_i\, W\,\overline{M_{iz}}\,0\,u\,z\,D(a)\,0^4,\qquad
 J_{iz}\,00000\,\overline{C_{i+1}}\,0^{12+4b}.
$$
Here $u=z$ except on pins where $u$ copies the pin. In $D(a)$ prepend a zero to every bit of two mode-00 addresses, pointing to rank $3j-1$ for signal $j$ or to zero. Take $W=z0010$ for $l(1+h)$ and $W=z0110$ for XOR. Pins and free bits use the former with self and zero. The first start requires $u=z$ since the retained operands are zero. One digit later the word is 00100 or 01100, reading the intended operands with value $z$. Their labels advance through $M_{iz},J_{iz}$ to the join, which outputs zero. Only the incoming markers have runs of at least nine ones, including across boundaries. The ten-run identifies $C_i$ and its shift identifies $M_{iz}$ for the selected option. The nine-run suffix of a ten-run cannot mimic $J_{iz}$ since the second word digit is zero. Hence every selection follows the indicated triples. The two starts for an option value are distinguishable by a fixed binary digit at the corresponding rank. All output position digits are affine in the signal bits. NOT uses a pinned one and AND uses a complemented second operand. Require verifier acceptance $o=1$ by $e=(1+o)(1+e)$, which has no solution for $o=0$ and only zero for $o=1$.

**GCR-7 plus OTR-4-v2.** Apply the signal and truth-table clique construction of [U3825](shift_traffic.md) and [U3827](shift_feedback.md) in the [U3770](coupled_hidden.md) frame with [U3811 checks](robust_trace.md). One binary part per signal, four options per gate, compatibility edges and mandatory singles enforce the simultaneous equations even with cycles. Suppress inconsistent tuples by a missing edge to a mandatory single. With $p$ binary and $a$ four-option parts use $\ell=p+3a$, made even by padding, and $2a$ singleton parts inside the paired bank. Along with $\ell$ outside singles this forces one vertex per part in a $2\ell$-clique. Prescribed bits edit the option edges to $(1+z,z)$ by products $z\cdot1$. Thus raw bits are aliases and the mask exposes all required signals. The subsequent lower bounds transfer. Exact upper costs for the OTR-5 positions need not equal costs for the full GCR trace.

Verification is polynomial. For arbitrary NP problems use the [U3828](masked_verifier.md) universal input with unary time and witness bounds, deterministic simulation and canonical witness padding. Fixed input length gives uniform verifier wiring. Restricting the new banks to zero preserves feasibility, proving NP-hardness for the varying-core families. A single pinned core does not give this hardness.

## U3842. Extra cost even with an arbitrary selector

Use XOR-AND circuits with free affine gates, unrestricted fanout, retention, cancellation and redesign. Let $C$ be minimum binary AND cost for a complete accepting core trace on all YES pins, with arbitrary behavior on NO. Let $G$ be the corresponding minimum for full OTR-5 positions. Then
$$
 C+D+n\le G\le C+D+n+c+1.
$$
The lower inequality also holds with $C$ replaced by the cost of witness bits alone. If **one** YES pin forces $w$ across all valid traces, the upper endpoint is exact. If $w$ is a freely appended bit unused by the original verifier, the lower endpoint is exact.

**Independence despite selection.** Fix any YES pin. The $D$ products $X$ are independent modulo affine functions. A dependency involving $Y,T$ would require
$$
 (\alpha A)t+(\beta B)s=P(A,B)
$$
with $P$ bilinear plus affine. No dependency can have both $\alpha,\beta$ nonzero. Indeed on the two slices $\alpha A=\beta B=0$ and $\alpha A=\beta B=1$ the right side must equal zero and $q$ respectively. The bilinear coefficient matrix of $P$ restricted to the two direction spaces $\ker\alpha,\ker\beta$ is identical on both translates. The restriction of $q$ has rank at least $n-2>0$, a contradiction. The linear space of dependencies therefore projects injectively into just one coordinate axis: adding two nonzero opposite pure projections would give a mixed one. Its dimension is at most $c$. This proves dimension at least $D+n$ modulo affine inputs. **A constructive sparse counterexample.** For a supplied circuit with fewer than $k$ ANDs, test just the bank pairs with **total Hamming weight at most three** at any fixed YES pin. One will fail. This takes $O((n+c)^3)$ evaluations and verifications. It may give different inputs for different circuits and fixed tapes.

To see this, suppose all these points succeed. The left kernel of the formal AND matrix into $(X,Y,T)$ has dimension at least $c+1$. Its projection onto $(\alpha,\beta)$ is injective since a nonzero pure product relation would give a nonzero bilinear-plus-affine discrepancy detected at weight at most two. The projected space has nonzero pure vectors of both types by dimension, since $c+1$ exceeds each individual bank length. Thus every nonzero first component occurs in a mixed relation, by adding a pure second component if necessary, and conversely.

Write $Q$ for the matrix of $q$, whose rows are distinct weight-two vectors. For a mixed relation and distinct $i,l$ in the support of $\alpha$, the row difference $Q_i+Q_l$ must be supported inside $\operatorname{supp}\beta$. Indeed $P(e_i,B)+P(e_l,B)=P(0,B)+P(e_i+e_l,B)$ is affine in $B$. The right expression is zero at zero and at all units outside $\beta$ by the zero slice. The left expression equals $(Q_i+Q_l)B$ for $B$ a unit inside $\beta$ or that unit plus a unit outside, by the one slice. Comparing these evaluations proves the claim using at most three ones. The transposed statement holds for two columns inside $\beta$.

Let $v\ge c+1$ be the projected dimension. Its second projection has dimension at least $v-n\ge2$. If the first has dimension one, the space is the direct sum of a line and the full second space. Its nonzero first vector cannot contain two positions, since their row difference would have to be supported in every singleton. If it is a unit, the column version applied to every pair of columns forces every row outside that unit to be constant, also impossible.

Otherwise choose a basis of the dual space consisting of $r\ge2$ first coordinates and $s\ge2$ second coordinates. This is possible since a basis can maximize either type up to its projection dimension and single-element basis exchanges interpolate the counts, with $v\ge5$. For any two chosen rows and any chosen column, prescribe both row coordinates to one, that column coordinate to zero and a different chosen column coordinate to one. The resulting relation is mixed. Thus the chosen rows agree on every chosen column. Their $r-1$ differences from the first are independent by full row rank. They are even-weight vectors supported on at most $c-s\le r-1$ remaining columns, a space of dimension at most $\max(0,r-2)$. This contradiction proves the sparse claim.

Weight two cannot suffice in general. For the free bit construction below, take $w=Z_0$. On all inputs of weight at most two, $A_iq$ equals $X_{i,i}+X_{i,i+m-1}$, since terms with two distinct first-bank indices and a second-bank variable vanish. Using this replacement everywhere costs just $D$ ANDs and is correct throughout that ball.

**Transfer.** The formal AND matrix into $(X,Y,T)$ must have rank at least $k$ or its annihilators would contradict the preceding dimension bound. Set both banks to zero. All these readouts vanish on every YES pin. Use latest-column-first elimination on the equations in formal gate labels. Each pivot is affine in pins and earlier nonpivots, so deleting the pivot gates by forward substitution preserves values on every successful input. This saves at least $k$ ANDs while leaving a core trace. This argument counts shared gates only once.

If one YES pin forces $w$, add $F+w$ to the readouts, also zero at zero banks. On this pin $F+w$ alone has the quartic $A_0A_1B_0B_m$. In the degree-three terms of $Y_i$ use $A_iA_l B_{l+m-1}$ with $l\ne i$ to isolate $i$. For $T_j$ use $A_l B_l B_j$ with $l<n$ different from $j$. The groups have distinct bidegrees. Thus all $D+n+c+1$ dimensions transfer even when other pins admit both choices.

**Matching designs.** Compute $X$ with $D$ ANDs and hence $Z,s,t$ by XOR after the core trace. Compute $D_i,E_j,F$ directly and reconstruct $P$ by XOR. All other gate values are affine in these signals, including complements and partial sums. For a completely free $w$ take $w=Z_0$. Now $s=0,t=q$, so $E_j=F=0$ and only $A_iq$ costs another $n$ ANDs. These are uniform transformations of any given uniform core design.

## U3843. Randomized transfer and its boundary

Let $n\ge6$. As in [U3833](masked_diagonals.md), minimize maximum AND cost in input-independent distributions of static circuits with success at least $p$ on every YES input, writing $G_p,C_p$ for the two tasks. Coin-pin circuits are covered by freezing coins. Then
$$
 p>3/4+3\cdot2^{-n}\quad\Longrightarrow\quad G_p\ge C_p+k,
 \qquad
 p\ge 2/3\quad\Longrightarrow\quad G_p\ge C_p+k-3 .
$$
The first implication cannot extend unchanged to $p=3/4$: on the one free bit core use the lower-endpoint construction but replace one product $x t$ by $v x+u t+uv$ with independent fair constants $u,v$. Its error is $(x+u)(t+v)$, so this saves one AND with success exactly $3/4$ on each input. This example uses a distribution of hardwired circuits. Multiplying by variable coin wires would incur additional gates.

**Averaging mixed relations.** Fix a circuit and YES pin. Let $r$ be the rank of its formal AND matrix into $(X,Y,T)$, independent of pins. In its left kernel a nonzero pure $X$ relation permits success on at most $3/4$ of uniform bank pairs by character expansion: a nonzero bilinear form with affine offset has bias at most $1/2$. Two independent pure relations give at most $(1+3/2)/4=5/8$. In general a matrix of rank $j$ gives absolute bias at most $2^{-j}$ by first averaging over one bank.

Take a subspace of annihilators projecting injectively to a $v$-dimensional space of pairs $(\alpha,\beta)$. Let the projection dimensions be $a,b$, both positive. For a mixed pair, the two diagonal slices in U3842 are equally likely, each of mass $1/4$. The two discrepancy matrices there have ranks $j_0,j_1$ with sum at least $n-2$. Thus an unavoidable contradiction on these slices occurs with probability at least
$$
 \frac{2-2^{-j_0}-2^{-j_1}}8\ \ge\ \frac{1-2^{2-n}}8 .
$$
The mixed fraction is $f=1-2^{-a}-2^{-b}+2^{-v}$. For fixed banks, a contradiction is counted only where $\alpha A+\beta B=0$ and $P+(\alpha A)q=1$. Both expressions are linear in the relation, choosing the formal linear lift of the projected subspace. Unless the first functional vanishes identically, at most a quarter of the subspace can satisfy both conditions. In the exceptional case at most half can. The exceptional bank probability is $2^{-v}$ by independence of the $v$ linear functionals. Since contradictions imply failure, averaging gives
$$
 \Pr[\mathrm{failure}]\ \ge\ f(1-2^{2-n})/2-2^{-v}. \tag{1}
$$

**High success.** Discard circuits with a pure $X$ relation. Also discard those with $r\le k$ and a mixed projection in their kernel. In the latter case without a pure relation the kernel dimension $v$ is at least $c$. Since $a+b\ge v$ and $a,b\ge1$, $f\ge1/2-2^{-v}$. Equation (1) gives success at most $3/4+2^{-n}+(3/2)2^{-c}$ under uniform banks. Use banks conditioned on $B\ne0$ for this whole argument. Dividing the uniform upper bound by $1-2^{-c}$ still gives at most $3/4+3\cdot2^{-n}$, since $c\ge n+1$. Thus every discarded circuit has average success strictly below $p$ on each YES pin under the same bank law.

For each retained circuit, specialize banks to a draw from that law. On success the readouts $(X,Y,T)$ are known constants plus the one common unknown $w$ times $(0,A,B)$. Eliminating the unknown by row combinations loses at most one rank, saving $k$ if $r\ge k+1$. Otherwise the kernel projects injectively onto the entire pure $\beta$ axis since its dimension is at least $c>n$ and it has no mixed vector. As $B\ne0$, a kernel row has nonzero pairing with $(0,A,B)$. Add this row as needed to eliminate $w$ without losing any formal rank. Here $r=k$, so again save $k$.

**Two-thirds success.** Use uniform banks and discard only circuits with $r\le k-3$. If there are two pure relations apply the $5/8$ bound. Otherwise the kernel has dimension at least $c+3$, and a complement to the pure relations projects injectively with dimension at least $c+2$. Restrict to dimension $v=c+2$. Then $a\ge2,b\ge2$ and $a+b\ge v$, so $f\ge3/4-2^{-c}$ by maximizing $2^{-a}+2^{-b}$ at an endpoint. Equation (1) gives failure at least $3/8-(3/2)2^{-n}-(3/2)2^{-c}>1/3$ for $n\ge6$. Each retained circuit saves at least $r-1\ge k-3$.

In both cases condition the original mixture on retention, an input-independent event. It has positive mass and success averaged over the specified banks is at least $p$ for **each** YES pin. Sample banks independently of the pins. Apply the U3842 latest-column substitution on the specialized equations after eliminating $w$. On previously successful pairs all equations hold, so the core mixture keeps success at least $p$. This proves both transfers. No efficient uniform sampler for an arbitrary conditioned nonuniform distribution is assumed.

## Same-input consequence and limits

For $8\mid n$, $m=n/4$, a mixture with fewer than $k$ ANDs has average success at most $3/4+2^{-n}+(3/2)2^{-c}$ under uniform banks by the high-success proof (a pure-axis kernel alone cannot fit). On the same uniform banks the [U3824](shift_traffic.md) proof applies to the $m$ labelled shifts, with no swaps. Except with probability $\eta=2^{-0.20n}+2^{-h}$, any successful controller obeys both
$$
 m\le(\lfloor Q/u\rfloor+1)(S+h),\qquad
 um\le u(s_0+h)+\sum_{i=1}^{Q}(s_i+h),\qquad u=n/8 .
$$
Use the raw first-bank interface with all aliases charged, prefix-coded complete restart state and irrevocable labelled outputs. For a faithful implementation, averaging the **sum** on one pair gives tape probability of success plus tape probability of a successful probe-bound violation at most $3/4+2^{-n}+(3/2)2^{-c}+\eta$. No runtime and gate counts are added. This restricted statistical conclusion does not imply joint high-probability hardness for every member of a portfolio.

Full retention permits $Q=n$ with direct evaluation given a core solver. The OTR-5 addition already uses order $nc$ signals and logarithmic addressing. The clique embedding can use quadratic space in the signal count up to log factors. The [U3817 simulation](access_phases.md) remains polynomial for the same algorithm, circuit, kernel and memory. The result gives an additive price and no multiplicative recurrence, nonrelativizing step or nonalgebrizing separation.
