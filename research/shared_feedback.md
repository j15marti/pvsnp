# Several feedback controls on one pair of banks

26 December 2026 UTC. [Finite checks](check_shared_feedback.py). All arithmetic on signals is over the binary field. Indices start at zero. All results are unconditional for specified full-output models. No literature priority or class separation is claimed.

## U3844. Shared product cost and a constructive test

We extend [U3842](feedback_cost.md) from one bit to $r$ jointly chosen witness bits. Let
$$
 1\le r,\quad 2r<n,\quad 2r\le m\le n,\quad c=n+m-1,\quad K=nc+rn.
$$
Use the same banks $A,B$ of lengths $n,c$ for every layer. Let $x$ be the verifier pins with nonempty YES domain, and let $w=(w_j)_{0\le j<r}$ be designated witness bits. The witness may depend arbitrarily on both banks. Each row of the following equations is part of a single static instance.

Use the active overlapping OTR-5 signal compiler of [U3842](feedback_cost.md) and [U3821](OTR-5.tex). Require $X_{il}=A_i B_l$ as direct products **except** on the $2r$ selected diagonals. For $0\le h<m$ and $0\le j<r$ set
$$
 Z_h=\sum_{i<n} X_{i,i+h},\quad
 s_j=w_j+Z_{2j},\quad t_j=w_j+Z_{2j+1}.
$$
For each $j$ introduce
$$
 U_{ji}=A_i+s_j,\quad V_{jl}=B_l+t_j,\quad
 D_{ji}=U_{ji}t_j,\quad E_{jl}=s_j V_{jl},\quad F_j=s_jt_j .
$$
On the two diagonals $l-i\in\{2j,2j+1\}$ **only**, impose
$$
 P_{il}=U_{ji}V_{jl},\qquad X_{il}=P_{il}+D_{ji}+E_{jl}+F_j .
$$
Thus each cell has just one definition. Expanding proves $X_{il}=A_iB_l$ everywhere. Every accepting trace has exactly one lift and every lift projects to an accepting trace. The full answer exposes by fixed affine readouts
$$
 X,\qquad Y_{ji}=D_{ji}+F_j=A_i t_j,\qquad T_{jl}=E_{jl}+F_j=s_j B_l.
$$
As in U3842, the two options for each signal give binary positions affine in that signal and distinguishable in one position digit. Use complemented second operands for AND, and require acceptance by the final consistency equation of U3842. The designated corrections are outputs through the trace, including $E_{jl}$ for unused columns. There are $O(nc+r(n+c)+nm)=O(nc)$ additional signals, with only $n+c$ bank bits. Wiring and positions are uniform. For $g$ total signals the active OTR-5 serialization has order $g\log(g+1)$ bits, not $n+c$ bits.

For the coupled GCR-7 and OTR-4-v2 frame use the signal parts and gate truth tables of [U3825](shift_traffic.md), [U3827](shift_feedback.md) and [U3842](feedback_cost.md), with the [U3770](coupled_hidden.md) mask and [U3811](robust_trace.md) checks. A gate sees only its inputs and output, so simultaneous cycles are allowed. Binary-part mask bits expose the same readouts and physical pin bits remain literal aliases. This transfers the lower bounds, but the exact OTR-5 constructions need not supply the additional GCR trace at identical AND count. Membership follows by checking the simultaneous equations or the physical witness. With [U3828](masked_verifier.md) universal verifier pins, unary time and witness bounds and canonical padding, zero banks preserve the verifier answer. Thus varying-core decision remains NP-complete. A fixed YES core is used for testing, not hardness.

Let $C$ be minimum AND count for the complete accepting core trace on all YES pins. Let $G$ be the corresponding minimum for full OTR-5 positions on all YES pins and all banks. Use static XOR-AND circuits with free affine wiring, arbitrary depth, cancellation, fanout, retention and per-length redesign. Then
$$
 C+K\le G\le C+nc+r(n+c+1).
$$
For free appended witness bits unused elsewhere, $G=C+K$. In addition, for any fixed YES pin and supplied circuit with fewer than $K$ ANDs one can deterministically find a failure in polynomial time with total bank weight at most $2r+2$. For one bit the weight-three result of U3842 is stronger.

### The matrix step

We spell out the rectangular pivot argument in the spirit of [Meshulam, On the maximal rank in a subspace of matrices (1985)](https://doi.org/10.1093/qmath/36.2.225). It applies over the binary field. In a row-major echelon basis of a matrix space, regard leading positions as edges from rows to columns. A matching of size $p$ gives a matrix of rank at least $p$, even in any affine translate of the space.

Indeed take the matched square minor and one direction matrix per matched pivot ordered by increasing pivot row. Start with the list of their own pivot rows restricted to the minor. This matrix is invertible by triangularity when the columns are sorted by pivot column and the list reordered accordingly. Keep the list in pivot-row order for the following steps. Start the current matrix at the translating matrix. Replace the next list row by the corresponding row of the current matrix, optionally adding the current direction to the matrix first. The two possible replacement rows differ by the old list row. At least one preserves invertibility by determinant linearity. Later directions vanish on all processed rows. At the end the actual minor is invertible. This gives a polynomial algorithm. In a block with $r$ rows and $d\ge r$ columns, matching number $p$ permits at most $pd$ pivots by the bipartite matching and vertex cover theorem.

### Why all layers cannot be cancelled

Freeze a YES core pin. A dependency modulo affine functions among $(X,Y,T)$ requires
$$
 (M A)\cdot t+(N B)\cdot s=P(A,B),
$$
where $M,N$ are respectively $r$ by $n,c$ matrices and $P$ is bilinear plus affine. There is no nonzero pure $X$ dependency by monomial independence. Hence the dependencies project injectively to a linear space $V$ of pairs $(M,N)$.

For every such pair the two images have zero intersection. Otherwise take $0\ne v$ common to both. On the slice $MA=NB=0$, $P=0$. On the slice $MA=NB=v$,
$$
 P=q_v=\sum_j v_j(Z_{2j}+Z_{2j+1}).
$$
This bilinear form has rank $n$: the largest selected shift introduces a different last column in every row. Its restriction to $\ker M\times\ker N$ has rank at least $n-\operatorname{rank}M-\operatorname{rank}N\ge n-2r>0$. But the bilinear part of $P$ is identical on the two translates of those direction spaces. This proves the assertion without fixing any witness policy.

Embed $V$ as block diagonal matrices with blocks $N,M$ in that order. If the two pivot matching numbers are $p,b$, their union is a matching. The matrix step produces a pair with rank sum at least $p+b$. Disjoint images imply $p+b\le r$. Therefore
$$
 \dim V\le pc+bn\le rc.
$$
The $nc+r(n+c)$ readouts have dimension at least $K$ modulo affine functions. This is a joint proof on the same banks. Adding separate single-bit lower bounds would not justify it.

**Transfer.** Write the proposed readouts as affine functions of physical input bits and formal AND labels. The coefficient matrix into $(X,Y,T)$ has rank $R\ge K$ for any correct circuit by the dimension result. At zero banks all three groups vanish. Equate them to zero and pivot on the latest gate columns first. As in [U3833](masked_diagonals.md), substitute each pivot using the earlier nonpivots and pins. Induction preserves the computation on all YES pins and saves $R$ gates. In particular a circuit of cost $g_0$ satisfies $g_0\ge C+R$. The reasoning uses an upper bound on formal rank by gate count, compatible with [U3840](restart_projection.md).

**Attainment.** Compute $X$ once with $nc$ gates, form sums and switches, then compute $D,E,F$ with $r(n+c+1)$ gates and recover the required $P$ by XOR. Complemented operands and partial sums are affine. For free bits choose $w_j=Z_{2j}$, so all $s_j=0$ and only the $rn$ products $A_it_j$ are additional. These designs are uniform given uniform core circuits.

**Counterexample algorithm.** Use the full left kernel of the proposed formal AND matrix. If it contains a pure $X$ row, find a mismatch at weight at most two by interpolation. Otherwise the projected space has dimension greater than $rc$ when $R<K$. The pivot algorithm returns an intersecting pair and its relation, tracking linear combinations. For a common $v\ne0$ solve both systems using pivot coordinates only. Choose a kernel direction in each bank from the usual one-free-coordinate bases with nonzero pairing under $q_v$. Test the four corners generated by these directions at each of the two slice origins. The mixed differences of $P$ agree, while the required mixed differences differ. Thus at least one of these eight inputs fails. Its two supports are contained in the respective pivot positions plus one additional coordinate each. The polynomial linear algebra is charged separately from the at most eight corner evaluations in this case. A different circuit or fixed tape can require a different input.

## U3845. A near-minimum circuit must implement every witness request

Let $C_{\rm req}$ be the minimum core trace cost with an additional $r$-bit request input $u$. On **every** YES pin $x$ and **every** $u$ it must output an accepting trace with $w=u$. Set the cost to infinity if even one pair is impossible. For the full OTR-5 family,
$$
 K+\min(C_{\rm req}, C+c-n)\ \le\ G\ \le\ K+C_{\rm req}.
$$
The finite U3844 upper bound remains available. In particular if $C_{\rm req}\le C+c-n$, the exact cost is $K+C_{\rm req}$. If one YES pin excludes even one pattern, $G\ge C+K+c-n$, including the case where each individual bit can still take either value.

**Proof.** Take a correct circuit of cost $g_0<C+K+c-n$. Its formal readout rank satisfies $R<K+c-n$ by U3844 transfer. Project the formal left kernel to $(M,N)$ as before. Its dimension exceeds $rc-(c-n)$. If $p<r$ the bound $pc+(r-p)n$ contradicts this dimension. Thus $p=r$. Some pair has $N$ of full row rank and hence $M=0$. No nonzero pair with $N=0$ can exist, since adding it to this full-rank pair contradicts disjoint images. The projection onto $N$ is injective.

In fact $M$ vanishes throughout. If a particular entry of $M$ could be one, impose that affine condition. Its image on $N$ would be an affine space of dimension at least $rc-(c-n)>(r-1)c$. The affine pivot argument produces a full-rank $N$ there, impossible. Thus the formal relations give a space of second-block matrices of codimension $t_0<c-n$.

For each $j$, restrict to matrices supported on row $j$ alone and zero on the even shift columns $0,2,\ldots,2r-2$. The allowed row space has dimension at least $c-r-t_0\ge n+1-r>r$. Greedily select one such row $b_j$ per index, independent of those already selected. Each gives
$$
 (b_j B)s_j=P_j(x,A,B)
$$
where the right side is a combination of $X$ and an affine function of the inputs. At $A=e_0$, the $X$ entries are linear in $B$. At $B=0$ the right side vanishes on all YES pins, eliminating its constant and pin offset there. What remains is a fixed linear form in $B$ vanishing on $\ker b_j$. It is therefore $\sigma_j b_j B$ for a known bit $\sigma_j$, independent of $x$. This uses linear identities on the YES domain only. The coefficient is obtained from the formal relation without finding any YES input.

Solve $b_j B=1$ simultaneously using columns outside the even set, possible by independence. Keep these columns fixed. Put $B_{2j}=u_j+\sigma_j$. All $s_j=\sigma_j$, and $Z_{2j}=B_{2j}$ since $A=e_0$. Consequently $w=u$. On this **one affine family** of bank settings, the entire readout $(X,Y,T)$ is affine in $u$: $X$ is linear in $B$, $t_j=u_j+B_{2j+1}$, and $s$ is fixed. Latest-column substitution therefore saves $R\ge K$ gates while leaving one circuit for all requests. This yields $g_0\ge C_{\rm req}+K$. If the initial strict inequality fails, the alternative lower bound already holds.

Conversely compute $X$, request the even shift vector from a core request solver, and use the U3844 free-bit design. The extraction and reverse construction take polynomial description time when their input circuits satisfy the stated hypotheses. No oracle for circuit minimization or for recognizing the cost gap is needed. This does not make a request solver available without the hypothesized design.

## U3846. Error and same-input accounting

Set $\delta=2^{-r}(1-2^{-(n-2r)})/4$. For each fixed YES pin every circuit with readout rank below $K$ fails on at least a $\delta$ fraction of uniform banks. A pure product relation gives failure at least $1/4$ by bilinear character averaging. Otherwise use the intersecting pair above. The event $MA=NB$ has probability at least $2^{-r}$, and conditional on it the common value is uniform on the intersection. Pair the values $z,z+v$. Their two required discrepancies have restricted bilinear matrices with rank sum at least $n-2r$. A bilinear form of rank $j$ plus affine terms has absolute sign bias at most $2^{-j}$ by averaging one bank first. Thus the mean failure across the two slices is at least $(2-2^{-j_0}-2^{-j_1})/4\ge(1-2^{-(n-2r)})/4$. This proves the bound even when the proposed witness varies without restriction on the banks.

For input-independent mixtures of static circuits, use maximum gate count and success at least $p$ on each YES input, as in [U3843](feedback_cost.md). Then
$$
 p>1-\delta\quad\Longrightarrow\quad G_p\ge C_p+K-r .
$$
Discard components with formal rank below $K$. On each YES pin their mean success over banks is below $p$. Thus retention has positive probability and the retained conditional mixture still has mean success at least $p$ on each pin. Sample banks independently of the pin. At fixed banks, successful readouts are known affine functions of just the $r$ unknown witness bits. Annihilate their coefficients by row combinations, losing at most $r$ rank, then substitute as before on successful inputs. No efficient uniform sampling of the conditioned mixture is assumed. For one bit U3843 gives sharper constants.

For $8\mid n$ and $m=n/4\ge2r$, also use the [U3824](shift_traffic.md) interface with zero swaps, integer $h\ge 1$, $q=n/8$, actual raw first-bank acquisitions $Q$, irrevocable labelled shifts and prefix-coded complete state lengths $s_i$ of maximum $S$. Successful violation of either
$$
 m\le(\lfloor Q/q\rfloor+1)(S+h),\qquad qm\le q(s_0+h)+\sum_{i=1}^Q(s_i+h)
$$
has bank-and-tape probability at most $\eta=2^{-0.20n}+2^{-h}$. This applies to the true unswitched shifts recovered in the layout. Count all physical aliases and preprocessing, and include any readable output or kernel information needed for resumption. The probe theorem requires labelled emission. An affine readout available to a circuit does not by itself certify that a machine emits that bit without additional work. For a faithful implementation below $K$ gates, averaging gives one bank pair on which the probability of success plus the probability of a successful violation is at most $1-\delta+\eta$. Use the same tape and input. This is a sum of event probabilities, not a sum of physical work. It does not force a common bad input for all redesigned circuits.

## Limit of composition

For example $m=n$, $r=\lfloor(n-1)/2\rfloor$ gives order $n^2$ correction cost without adding bank variables per layer. It also adds order $n^2$ explicit signals. Repeating an identical shift pair with free witness bits can reuse its entire correction vector, so the independence of shift combinations is essential. Full retention still allows $Q=n$ and direct polynomial reconstruction given a core solver. [U3817](access_phases.md) supplies a uniform circuit and fixed-kernel simulation with separate construction and execution accounting. The results do not exclude all polynomial budgets, or establish a nonrelativizing or nonalgebrizing separation.
