# A single decision bit with a removable bank of inputs

26 December 2026 UTC. [Finite checks](check_scalar_query.py). All arithmetic on bits is over the binary field. Theorems concern specified Boolean functions on raw pins or their affine embeddings. No separation or priority claim.

## Which decision problem?

The unmodified [U3844 feedback](shared_feedback.md) always extends an accepting trace, for every bank choice. Its existence bit is independent of those banks. [U3850](pattern_cost.md) projects to several required outputs. Here we change the **acceptance test**. This distinction is essential.

Use a core relation $V(x,w)$ with a nonempty YES set at the length considered. Write $L(x)$ for existence and
$$
 R(x,t,b) = [\exists w:\ V(x,w)=1,\ t\cdot w=b].
$$
A designated subvector of $w$ suffices if it is used throughout. The zero mask gives $R(x,0,0)=L(x)$ and $R(x,0,1)=0$. Use a fixed padded witness length. For $2\le m\le n$, $c=n+m-1$, let $A,P,J$ have lengths $n,m,k$, with $k\ge1$. There are $k$ rows of $c$ raw bits $B_{ij}$. Set
$$
 D_j=\sum_i J_i B_{ij},\qquad
 Z_h=\sum_{a<n} A_a D_{a+h},\qquad
 Q=\sum_{h<m}P_h Z_h=\sum_{ij} B_{ij} J_i (A*P)_j ,
$$
where $*$ is ordinary binary polynomial multiplication without wraparound and indices start at zero. Study the one-bit language
$$
 F_k(x,t,b,A,P,J,B)=R(x,t,b+Q).
$$
Thus there is a single static instance and one YES/NO output. No trace, product, shift or witness is returned. Witnesses need not be unique. We also study search on core YES inputs for a pair $(w,y)$ with $V(x,w)=1$ and $y=t\cdot w+Q$, omitting input $b$.

**Encoding.** Use [U3828](masked_verifier.md) universal pins (verifier description, data, unary time and witness bounds, canonical padding, reject malformed descriptions) and polynomial-time uniform verifier wiring. One can fix a polynomially bounded schedule for the bank sizes per core length, for example $m=k=|x|+2,n=m+1$, with a self-delimiting length header. All bounds below are per fixed layout with a fixed header. Membership follows by checking one witness. The zero-mask, zero-bank restriction reduces the core language to this language. Arbitrary NP languages reduce through the universal pins. Search recovers an original witness by projection, with the ordinary polynomial-time verification and balance requirements.

To realize the test in the actual [U3811](robust_trace.md) coupled GCR-7 and OTR-4-v2 frame, compute $D$ by binary gates. Use $A,D$ in U3844, with any legal number of controls (one free bit suffices when $n>2$). The diagonal equations expand to $X_{aj}=A_aD_j$ for every choice of controls. Add gates checking the single equation $t\cdot w+Q=b$ and core acceptance. For the small $n=2$ endpoint the direct shift gates suffice. Apply the [U3842](feedback_cost.md) binary signal parts, four-choice gate parts and mandatory singletons, with inconsistent tuples blocked, consistency edges and pin edges edited by products with one. Exactly one value per part is required by the clique target. A satisfying valuation gives a clique and conversely, including for simultaneous equations. The [U3770](coupled_hidden.md) adjacent sums have their required extension. This reuses the original NP-complete frame, whose zero-product twin restriction in U3811 embeds CLIQUE. At a fixed layout every physical **input** bit of this embedding is a constant, raw pin or complement, including repeated address copies. Computed $D$ and $Q$ are internal signals, never free input advice. Thus lower bounds transfer to full frame deciders by wiring. Upper bounds here are for the raw language, without a claim that general frame instances have this form. The frame can be much longer.

## U3851. Exact removal for a scalar decision

Write $M(f)$ for minimum binary AND count with affine wiring free, arbitrary depth, fanout, cancellation, retention and independent redesign. Then
$$
 M(R)+kc\ \le\ M(F_k)\ \le\ M(R)+kc+nm+c .
$$
More precisely, for $0\le j<k$,
$$
 M(F_k)\ge M(F_j)+(k-j)c,\qquad F_0=R .
$$
Unused controls in a restriction can be fixed to constants. The same lower recurrence holds for search, taking the zero-row task to return the witness and its requested parity. This also bounds the cost relative to core witness generation alone (set $t=0$). For the upper construction with a witness-only core solver, also charge up to $|t|$ ANDs to compute the requested parity. All unrestricted binary gates can be written using at most one AND and affine terms, so these are also lower bounds on their total number. The upper counts are in the AND metric.

**Internal elimination.** This extends the operand method of [U3829](masked_verifier.md). Treat only the last $k-j$ rows as removable variables $z$, keeping all other inputs $u$ symbolic. Write the circuit as a list of ANDs of affine forms in inputs and earlier AND labels. At the first AND with a remaining $z$ coefficient in either operand, choose such an operand and solve it to zero for a pivot bit. Substitute throughout and delete the gate. Earlier AND operands have no remaining $z$ coefficient after expansion, so no cycle is introduced. Repeat until no AND sees a residual variable. The remaining circuit has output affine in the residual variables with **fixed** linear coefficient. The resulting substitution has the form
$$
 z=z_0(u)+T v
$$
with $T$ injective and constant, since each pivot is affine in the remaining variables plus a function of $u$ alone. The chosen bank origin may depend nonlinearly on the core and controls. The direction matrix may not. Each step deletes one actual gate even if it has many consumers. Expanded coefficient bookkeeping uses polynomial description time.

If $v$ is nonempty, vary one coordinate, giving a fixed nonzero direction $\Delta$ in removed rows. At a fixed YES pin and $t=0$, the correct output difference equals
$$
 \sum_{ij}\Delta_{ij}J_i(A*P)_j .
$$
This is zero for $J=0$ and one for unit vectors selecting any nonzero entry of $\Delta$ (every column is $a+h$). The computed difference is fixed. This contradicts correctness. For search take the $y$ output with $t=0$, for which the same test applies. All $(k-j)c$ pivots are therefore deleted. Set the last selectors to zero. Whatever values the substitutions produced in the removed rows, they now have no effect on the remaining problem. This proves the recurrence. Conversely compute $D$, compute the $nm$ pair products for $A*P$, take one inner product with $D$ and feed the adjusted bit to an optimal $R$ circuit. The usual [U3825](shift_traffic.md) convolution option is available, but ordinary multiplication suffices.

**Constructive test.** Given a YES pin and a supplied circuit whose elimination stops early, the proof constructs a failure in polynomial description time. Use the fixed output slope to choose the opposite required difference, then evaluate the two residual endpoints and compare against the known answers for $t=0$. At least one fails. A decision error may be on NO. For search both endpoints are core YES. If deletion completes, the resulting smaller circuit is explicit and an error there lifts by substitution. This does not supply a refuter for the ultimate core itself.

**Scope.** At $m=k=n$ the elementary overhead is linear in the raw data size. At $k/n\to\infty$ the extra cost divided by $kc$ tends to one. One output can therefore force many internal gates without a large formal output rank. The slope depends on nonlinear control products, so this is not the rank of a single quadratic output. The earlier $nc$ charge of U3844 does not transfer through one query. For $k=1$ the shifts can also be computed at once by U3825 in $O(n\log^4 n)$ gates, followed by $m$ selector products.

## U3852. Precisely what survives reusing the input bits

Replace the rows by $B_i=L_i z$, for fixed binary $c$ by $s$ matrices on one shared string of $s$ bits. Write $d_j$ for the rank of the stacked first $j$ matrices, $d_0=0$, and denote these decisions by $F'_j$. Then
$$
 M(F'_k)\ge M(F'_j)+d_k-d_j,\qquad
 M(F'_k)\le M(R)+nm+c+\min(kc,kd_k,cd_k) .
$$
Choose a basis of the first $j$ row spaces combined and extend it to a basis for all rows combined. The basis evaluations on $z$ are independent coordinates. Both conversion directions cost affine wiring, using a linear section for the reverse. Eliminate only the added coordinates. Any nonzero remaining direction affects some cell by injectivity, so the unit selector argument still applies. Deactivating later selectors preserves all earlier rows. For the upper bound, $D$ is a bilinear map on the $k$ selectors and $d_k$ coordinates into $c$ outputs. Compute all cross-products, or multiply each selector by the corresponding linear row entries, or multiply each coordinate by its vector of linear coefficients in $J$. These cost at most $kd_k,kc,cd_k$ respectively. In particular, one cannot freely multiply a bit by a vector for the price of one AND.

The guaranteed increments telescope to $d_k\le s$. If all rows are identical, replacing the selectors by their XOR gives exactly the one-row problem (the reverse restriction uses one selector). Thus the number of uses cannot replace the rank. This is a limit of the elimination argument, not a universal linear upper bound in $s$.

**A contrasting family.** Take $k=n=s=N$, $m=2$, $P=e_0$, a fixed YES pin and $t=b=0$. The first $N$ columns of each row $L_i z$ are arbitrary forms in $z$. The answer restricted to these pins is
$$
 1+\sum_{i,a,l<N} T_{ial}J_i A_a z_l
$$
for an arbitrary binary table $T$. Set the unused last column to zero. These $2^{N^3}$ functions are distinct by tests at three unit vectors. Following the classical [multiplicative circuit counting method](https://www.sciencedirect.com/science/article/pii/S0304397599001826), circuits on $v=3N$ bits with at most $g$ ANDs have at most
$$
 2^{2\sum_{i=0}^{g-1}(v+i+1)+v+g+1}
 =2^{g^2+(2v+2)g+v+1}
$$
descriptions after affine expansion and padding. For every fixed $0<\epsilon<1$ take $g=\lfloor(1-\epsilon)N^{3/2}\rfloor$. A uniform random table requires more than $g$ ANDs except with probability $2^{-\Omega_\epsilon(N^3)}$. Its stacked rank is $N$ except with probability at most $(2^N-1)2^{-N^2}$ by testing nonzero kernel vectors. The repeated-identity example also has stacked rank $N$ and needs only $O(N)$ gates on this slice. Thus the same rank permits radically different costs under redesign.

This is an existence comparison of fixed layouts, **not** a uniform hard family or a superlinear lower bound in the full description. The table has $N^3$ bits. If supplied as input it must be read and charged, and if hardwired it need not have a polynomial-time uniform constructor. Even the hard layouts have the elementary quadratic upper bound in the free variables. No counting step here supplies an explicit hard table.

## U3853. Error on one decision bit under arbitrary sharing

Return to independent physical rows, $n\ge m\ge4$. Define a deletion threshold $a$ and collision bound $\gamma$ by
$$
 (a,\gamma)=
 \begin{cases}
 (c-4,15/64), & k=1,\\
 (kc-c-7(k-1),653/2048), & k\ge2 .
 \end{cases}
$$
Put $\beta=(1+\gamma)/2<2/3$. For a fixed YES core pin, $t=0$, and independent uniform $A,P,J,B,b$, any decision circuit with fewer than $a$ ANDs has success at most $\beta$. For $k=1$ take $J=1$ deterministically throughout this probability test. Search has the same bound without $b$. No correctness promise is made about other inputs to the candidate circuit.

**Random pivot accounting.** Use all $kc$ bank entries. As in U3851, solve a pivot operand to a bit, this time an independent fair reply. Replace its AND by zero or the other operand according to that bit. Repeat with affine expansion. Use fixed syntactic choices and never simplify coefficients using pin values. The number of pivots, direction matrix and final output slope depend on the replies and the circuit alone. For any fixed other inputs each reply halves the remaining affine fiber, so the random procedure followed by uniform residual bits simulates uniform $B$ exactly. This includes paths of varying lengths. Retained ANDs involve no residual variables. The intercept can depend arbitrarily on the other inputs.

On any path with fewer than $a$ deletions let $W$ be its residual bank direction space. The computed output is affine on that fiber. The correct slope is the restriction to $W$ of the matrix $J(A*P)^\top$. If that slope differs from the computed one, conditional success on the fiber is exactly half for decision and at most half for search, regardless of intercept.

**Bounding slope agreement.** For fixed $J$ project $W$ to
$$
 W_J=\{J^\top\Delta:\Delta\in W\}\subseteq\mathbb F_2^c.
$$
Agreement requires prescribed pairings of $A*P$ with all of $W_J$ (or is inconsistent). For any $d$ independent tests in it, the probability is at most the mean of $2^{-\operatorname{rank}H}$ over their $2^d$ Hankel matrices $H_{ah}=v_{a+h}$. Indeed expand the equality indicators in characters and average first over $A$ as in [U3833](masked_diagonals.md) and [U3835](hankel_space.md). By [Dwivedi and Grinberg](https://arxiv.org/abs/2109.05415) at most $2^{2l}$ ambient matrices have rank at most $l< m$. For $d=5$ the mean is at most
$$
 (1+3/2+12/4+16/8)/32=15/64.
$$
For $d=8$ it is at most
$$
 (1+3/2+12/4+48/8+192/16)/256=47/512 .
$$
These follow by filling the smallest ranks first. For $k=1$, $\dim W\ge5$ and the first bound suffices. For $k\ge2$, $\dim W>c+7(k-1)$. The selectors with $\dim W_J\le7$ span at most $k-2$ dimensions. Otherwise take $k-1$ independent such selectors and complete them to a basis. Their joint projections recover $W$ but have total dimension at most $7(k-1)+c$, a contradiction.  Hence bad selectors have mass at most $1/4$. Agreement probability is at most $1/4+(3/4)(47/512)=653/2048$. The threshold is vacuous at $c=7,k\ge2$. No independence between separate Hankel tests was assumed.

**Three consequences.** In each case measure the maximum gate count in an input-independent mixture of static circuits. Fixing the random tape of a circuit gives such components. Let $p\ge2/3$.

1. A two-sided decision mixture of cost below $a$ fails the $p$ guarantee on some single input by averaging over the same input law for all tapes. This does not interchange a tape-dependent input with a common one.
2. For search let $S_p$ be the core witness cost and $G_p$ the cost returning the witness and one bit. Then $G_p\ge S_p+a$. Set $t=0$. Condition the mixture of circuit choices and pivot replies on at least $a$ deletions. Discarded paths have average success at most $\beta<p$ on every YES pin. Thus retention has positive mass and retained average success is at least $p$ on each YES pin. Fix the remaining random parameters and free residual bits by sampling independently of the core. Keep the witness. At least $a$ gates are saved.
3. For one-sided decision write $M^+_p$ for acceptance at least $p$ on YES and zero on NO. Then
$$
 M^+_p(F_k)\ge M^+_{p/2}(L)+a .
$$
At $t=0$ and each YES pin, uniform $b$ makes the correct answer YES half the time, hence mean acceptance at least $p/2$. For a fixed tape and reply path, acceptance can occur only when the correct slope on the fiber is zero or matches the computed slope. In fact slope mismatch with **nonzero** correct slope allows no acceptance: two distinct nonconstant slopes have intersecting accept and reject halves, and a constant one would accept a NO. If the correct slope vanishes it must be included separately. The following balancing observation handles both cases.

If the computed slope is zero, acceptance is possible only for zero correct slope, probability at most $\gamma$. If the computed slope is nonzero, the two possibilities each have probability at most $\gamma$ and acceptance on either fiber has mass one half. Thus the discarded mean acceptance is at most $\gamma<1/3\le p/2$. Retain paths just as for search. On every NO pin the answer is always NO at $t=0$, so soundness is preserved. All these conditionings concern nonuniform size. Efficient uniform conditional sampling is not inferred. The one-sided transfer explicitly loses a factor of two in success.

## U3854. A common decision input and literal traffic

Choose $n=m+1$ so $c=2m$, $A=1+z^m$, $P=1+z+\cdots+z^{m-1}$ in polynomial notation and every selector one. Their product has every coefficient one. Take any YES core, $t=0$, $b=0$, $B=0$. This is a YES input, and flipping any one raw bank bit makes it NO.

An exact algorithm must acquire every one of these $kc$ bits on this input. With worst-case success $p$ on every input, couple tapes between this input and each neighbor. A change in answer requires reading that bit, so expected acquisitions are at least $(2p-1)kc$. For one-sided error every accepting tape must read all bits up to a null set, giving $pkc$. This uses actual literal input access including initialization, all aliases and preprocessing. Charge the raw bits delivered by wider reads. Free aggregate accesses or free precomputed summaries invalidate the claim. In a static exact circuit implementing that algorithm the size bound of U3851 holds at the same length and the traffic statement applies on the displayed input. Circuit size is not the gate activity of an adaptive execution.

The traffic bound is tight on the bank alone: accumulate one row parity per column on a scan, compute $Q$ from the retained controls, and invoke the core parity-request solver. Even the $D$ array needs only $c$ bits and each bank entry can be read once. With row-major streaming accumulate $D$ first. Retaining or recomputing the control products costs polynomial time. The construction does not require independent state for the many hypothetical queries.

## Four-track and barrier audit

A uniform decision algorithm for the general problem would solve these instances after polynomial-time encoding. Conversely polynomial-time decision for a universal verifier yields witnesses by prefix extension, charging each call. One polynomial-time kernel may run the fixed program, including initialization, addressing, output and reset. As in [U3817](access_phases.md), padded time $T$ including that overhead gives a length-only local unrolling with $O(T^2)$ gates, $O(T^2\log T)$ bits of construction records, and streamed execution with $O(T^2)$ word operations and traffic and $O(T)$ words of peak working memory with logarithmic addresses. Tape bits are identical inputs throughout. Charge production and consumption separately and each physical action once. Arbitrary per-length redesign has no uniform construction guarantee.

The removable bank dimension gives an additive recurrence and a matching order of growth on wide independent banks. On reused banks the guaranteed increments telescope. For general overlaps, going beyond this rank measure would require an explicit new hardness argument. A cost for an NP-complete decision variant does not transfer at the same numerical scale through arbitrary polynomial reductions. The slope argument depends on an affine expansion of actual gate operands and provides no class separation, nonrelativization theorem or nonalgebrization theorem.
