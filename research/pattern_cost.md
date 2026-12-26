# How many witness patterns must a small circuit support?

26 December 2026 UTC. [Reproducible checks](check_pattern_cost.py). All sums and ranks use the binary field. The bounds concern full outputs. No general time lower bound or priority claim.

## Setting

Keep exactly [U3844–U3846](shared_feedback.md), including arbitrary sharing, cancellation, nonuniform redesign and a witness chosen after both banks. Write
$$
 2r<n,\quad 2r\le m\le n,\quad c=n+m-1,\quad K=nc+rn,\quad r\ge1.
$$
For a nonempty YES domain let $W_x$ be the set of possible designated $r$-bit vectors in accepting core traces on pin $x$. Use $C$ for minimum core trace AND cost across all YES pins, $G$ for minimum full active OTR-5 position cost. Put $Z_h=\sum_i A_iB_{i+h}$ and let $E,O$ be the vectors of the first $r$ even and odd shifts respectively. Then $s=w+E$, $t=w+O$. We use the affine readouts
$$
 X=AB^\top,\quad Y=tA^\top,\quad T=sB^\top,\quad
 H=s\odot t+w=w\odot(E+O)+E\odot O
$$
with coordinatewise product $\odot$. The last group uses the existing $F$ gates and trace bits. No new signals. The [U3842 compiler](feedback_cost.md) and [U3811 coupled frame](robust_trace.md) expose these readouts and the core on the same instance. As in U3844, lower bounds transfer to the coupled full trace. Exact constructions refer to OTR-5 positions. The [U3828 universal verifier](masked_verifier.md) and zero-bank restriction give NP-completeness when cores vary.

Use the formal AND coefficient rank $R$ into these four groups. They vanish at zero banks, including $H$ even when $w$ varies. Thus any correct circuit with $g$ ANDs satisfies $g\ge C+R$ by [U3833](masked_diagonals.md) latest-column substitution. Equate the outputs to their known values, eliminate the latest pivot gates using only earlier labels and pins, and induct on gate order on successful inputs. This does not assume formal rank invariant under redesign, see [U3840](restart_projection.md).

## U3847. Price of missing patterns

Let $d$ be the largest number of independent linear forms on $w$ whose joint image is the whole cube on **every** $W_x$, with the same forms for all pins. In particular $d\le\min_x\lfloor\log_2 |W_x|\rfloor$. For $n\ge 2r^2+2r$,
$$
 \boxed{G\ge C+K+(r-d)(c+1).}
$$
For $n\ge4r$ alone, this bound holds with $d$ replaced by the minimum dimension of the affine hull of any $W_x$.

In particular if any YES pin lacks one pattern the extra cost is at least $c+1$ in the first range, strengthening the $c-n$ gap in U3845 there. The two ranges matter.

### Linear algebra used below

Every nonzero combination of the $2r$ shifts has matrix rank $n$ by the distinct last nonzero columns in its rows. On restricting to directions of codimensions $a,b$ in the two banks it retains rank at least $n-a-b$. Thus for $p$ independent combinations and any affine first-bank slice of codimension $a$, some fixed $A$ in it makes the $p$ forms independent on a second-bank direction space of codimension $b$ whenever $n-a-b\ge p$. Indeed a uniform $A$ in the slice kills a given combination there with probability at most $2^{-(n-a-b)}$. Union bound over $2^p-1$. For this $A$ all $p$ target values have an affine right inverse on any translate of that second space. This is an existence argument. If the union bound is at most $1/2$, independent trials give expected constant attempts and each rank check is polynomial.

### Two parts of the formal kernel

A formal dependency satisfies on successful inputs
$$
 (MA)\cdot t+(NB)\cdot s+\lambda\cdot H=P(A,B,x),
$$
where $M,N$ have $r$ rows and $n,c$ columns, and $P$ is a combination of $X$ and affine inputs. At zero banks its constant plus pin term vanishes on all YES pins. The right side is therefore common across those pins. Write $L$ for the image of the dependency space on $\lambda$, and $V$ for its kernel there projected to pairs $(M,N)$. Pure product dependencies are impossible by monomial independence, so
$$
 nc+r(n+c)+r-R=\dim V+\dim L .
$$

**Part 1.** For any pair in $V$, $\operatorname{im}M$ and $\operatorname{im}N$ are disjoint except at zero by U3844. Specifically, on $MA=NB=0$ the bilinear restriction of $P$ vanishes, whereas on $MA=NB=v\ne0$ it equals that of $v\cdot(E+O)$, of restricted rank at least $n-2r>0$. For each fixed $A_0,B_0$ evaluate pairs by $MA_0+NB_0$. Knowing this sum determines both terms on $V$, since a zero sum forces both zero, also for differences. Taking $c$ evaluations pairing corresponding unit vectors, padding the first bank with zero vectors after $n$, recovers every column. Thus if the maximum evaluation rank is $q$, $\dim V\le cq$.

Choose $q$ relations with independent sums at a maximizing evaluation. Freeze their two terms to those values on a product of affine slices. The total codimension is at most $rq$ since each pair has rank sum at most $r$. On the direction spaces each $P_i$ has zero bilinear part by evaluating the relation on the corresponding zero slices. So on the frozen slices the $P_i$ are affine, and we may restrict the second direction by at most $q$ more to kill their linear variation in $B$. On these slices the equations become
$$
 D w=P+U O+J E,
$$
where the rows of $U,J$ are the frozen terms and $D=U+J$ has row rank $q$. The $q$ combinations on the right are independent as combinations of the shifts. Since $n-rq-q\ge q$, fix $A$ so varying $B$ attains every right side. The same $D$ works for every pin. Hence $q\le d$.

For the smaller range $n\ge4r$, suppose a nonzero evaluated sum annihilated all differences of witnesses at one YES pin. Use its single relation and the preceding slice argument with just that one sum. The corresponding form on $w$ takes both values, impossible. Therefore every evaluation space has dimension at most the affine hull dimension at that pin.

**Part 2.** Take $p=\dim L$ independent rows $\lambda$ with lifts, forming a matrix $\Lambda$. Require all $MA=NB=0$, spending codimension at most $2rp$. As $n-2rp\ge2r$, fix $A$ and take a linear right inverse in $B$ for
$$
 E=z,\qquad O=z+v.
$$
Now $H=w\odot v+z+z\odot v$. The lifted right sides are affine in $(z,v)$. At $v=0$ they equal $\Lambda z$ for every $z$. Hence at $v=\mathbf 1$ they equal $\Lambda z$ plus a fixed constant, while $H=w$. All $\Lambda w$ are forced across these inputs. This gives $p\le d$. For $n\ge4r$, apply this reasoning to one nonzero row at a time. No nonzero row of $L$ can annihilate the witness differences on any YES pin.

Together the dimensions give the claimed bounds. No sum of separate layer costs was assumed.

### Exact examples and limits of counting exclusions

Append to an arbitrary core a fixed affine set of allowed patterns of dimension $d$ independent of the other witnesses. Use an affine checker with any conjunctions on satisfied equation flags, so its successful trace is affine in the chosen pattern. For $n\ge4r$ equality holds. Choose $d$ information coordinates with freely prescribed values, set them to their corresponding even shifts, and fill the remaining coordinates affinely. Compute $X$ once, pay $n$ on each free row and $n+c+1$ on each remaining row by U3844. At zero banks the core projection preserves the old cost and a fixed allowed vector attains it. This proves exactness even for interdependent parity conditions with no individual forced bit.

For example, $n=8,m=4,c=11,r=2$ gives increases over the original core of 104, 116 and 128 for free bits, equal bits and two fixed bits. Conversely a single parity equation forbids $2^{r-1}$ patterns yet costs only $c+1$ above the free case. A separate charge for every forbidden vector fails.

## U3848. Full requests over a wider interval

For $n\ge2r^2+2r$ and the request cost of U3845 (infinite if impossible),
$$
 K+\min(C_{\rm req},C+c+1)\le G\le K+C_{\rm req}.
$$
The finite U3844 direct upper bound also holds. If $g<C+K+c+1$, the kernel dimension exceeds $(r-1)(c+1)$, so either $p=r$ or $q=r$. In Part 2 at $v=\mathbf 1$ the invertible $\Lambda$ forces $w=z+v_0$ for a fixed vector $v_0$. Specialize $z$ affinely in the request to force $w=u$. Both $s,t$ are constant.

In Part 1 with $q=r$, retain the frozen slices and the restriction killing the variation of $P$ in $B$. Since $n-r^2-r\ge2r$, arrange all $2r$ shifts freely with fixed $A$. Set $E=O=z$. Then $Dw=P+Dz$ with constant $P$, so again $w=z+v_0$ for a fixed vector $v_0$. Choose $z$ as before. In either case all four readouts are affine in $u$. Latest-column substitution deletes $R\ge K$ gates and leaves a single accepting core circuit for all requests. This proves the lower bound. Conversely requesting the even shifts gives the upper bound by U3845. These are size statements. No efficient uniform search for a minimizing circuit or a maximizing evaluation is presumed.

The explicit $c$ unit-vector evaluations above suffice to find a full one in the small-cost case when $p<r$. With one extra unit of slack in the bank length inequality, sampling and checking $A$ then gives a randomized expected-polynomial description transformation. This alone does not give a deterministic uniform lower bound.

## U3849. Two-thirds success with multiple feedback bits

Use the [U3843](feedback_cost.md) and [U3846](shared_feedback.md) convention of input-independent mixtures of static circuits with maximum AND count and success at least $p$ on every YES input. Here assume
$$
 n\ge 8r^2+28r+54,\qquad p\ge 2/3 .
$$
Then
$$
 \boxed{G_p\ge C_p+K-r-2.}
$$
This replaces the near-perfect success requirement of U3846 at a loss of two additional gates in this range. Constants and the quadratic bank-length condition are sufficient, not asserted optimal.

### Soundness of the low-rank test

Fix any YES pin and use uniform independent banks. In this section count rank $R_0$ into just $(X,Y,T)$. A circuit with $R_0\le K-3$ succeeds with probability at most
$$
 \beta=1-(3/8-1/64)(1-1/64) <2/3.
$$
All identities for such circuits are necessary on successes only. The formal left kernel has dimension at least $rc+3$. If there are two independent pure $X$ relations, each nonzero combination has a nonzero bilinear matrix. Its absolute sign bias is at most $1/2$, by first averaging one bank. Expanding both equality indicators gives success at most $5/8$. Otherwise take a complement and project to pairs as in Part 1, giving a space $V$ of dimension at least $rc+2$ with linear lifts to relations. Here we cannot assume disjoint images.

View a pair as the linear map
$$
 L_i(A,B)=(M_iA,N_iB)\in\mathbb F_2^{2r}.
$$
Its equation is $L_i\cdot(O,E)+(M_i A+N_i B)\cdot w=P_i$. No constraints on the witness policy will be needed.

### A short list robust to arbitrary fixed offsets

Put $h=2r+6$ and $b=4r+6$. There is a list of at most $h+2$ such maps for which, for **any** fixed offsets $a_i$, writing $j$ for the rank of the columns $L_i(A,B)+a_i$ and $e=\max(0,j-r)$, we have
$$
 \mathbb E[1-2^{-e}]\ge 3/8-1/64 .
$$

Start with target space $U=\mathbb F_2^{2r}$ and all maps in $V$. Whenever a nonzero functional on $U$ sends the current map space to a space of input linear forms of dimension less than $b$, restrict to the kernel of that operation and cut $U$ to the functional's kernel. At most $2r$ cuts lose at most $2rb$ dimensions. A space of these block maps landing in $U$ has dimension at most $c\dim U$: the first and second bank columns lie in the intersections with the two separate coordinate blocks. Since $c\ge2rb$, the remaining dimension is greater than $(r-1)c$, so $k=\dim U\ge r$.

Draw $h$ independent maps uniformly from the remaining space. For each nonzero functional on $U$ their input forms are independent except with probability less than $2^{h-b}$ by union over nonempty sums. Since $(2^k-1)2^{h-b}<1$, fix a list working for every functional. Project the offset columns to $U$ along any complement. For uniform banks these projections span $U$ except with probability at most $(2^k-1)2^{-h}<1/64$, regardless of the offsets. If $k>r$ this suffices.

If $k=r$, arbitrary offsets outside $U$ require care. In this case use the following stronger count for the first $h$ columns. If the offsets have nonzero quotient rank, the row space of the quotient matrix contains a fixed nonzero length-$h$ row. The projected matrix has rank $r$ and its row space avoids that row except with probability at most $2(2^r-1)2^{-h}\le1/64$ by the same functional test. Thus the contribution is at least $(1-1/64)/2$. If all first offsets lie in $U$, the first columns span $U$ except with probability at most $1/64$. In the original $V$, projection to the quotient by $U$ has dimension at least two as a space of maps, since the kernel has dimension at most $rc$. Choose two maps with independent quotient maps and append them. These two maps can be fixed before offsets are given. If their combined input rank is at least two, both offset quotient columns vanish simultaneously with probability at most $1/4$. This contributes at least $3/8$ before deducting the span failure.

If the combined input rank is one, they are two independent quotient vectors times the same fair bit. The two possible quotient matrices differ by a rank-two matrix. Their ranks sum to at least two. Thus the mean of one minus two to the negative quotient rank is at least $3/8$ (ranks zero and two give the minimum). When the initial columns span $U$, the quotient rank is exactly the excess. Deducting at most $1/64$ proves the claim in both cases.

### Choosing offsets before seeing the banks

Partition the banks into fibers by the list evaluations, without selecting a particular fiber. The common direction spaces of all fibers have total codimension at most $2r(h+2)$ since all maps are block maps. Consequently every nonzero shift combination on them has bilinear rank at least
$$
 D=n-2r(h+2)>5(h+3).
$$
For a list coefficient vector $u$ write $P_u=\sum u_iP_i$. On these directions consider pairs $(u,z)$ for which the bilinear part of $P_u+z\cdot(O,E)$ has rank at most five. This test is independent of the translate. All such pairs lie on the graph of one linear map $u\mapsto a(u)$. Indeed choose a basis of their first components and corresponding second components. Any inconsistent pair would give a nonzero shift combination as a sum of at most $h+3$ matrices of rank at most five. Extend linearly and use $a_i=a(e_i)$ as the fixed offsets.

On a fiber the list equations have at most $r$ columns of witness coefficients. Restrict list combinations to those annihilating these coefficients. The offset matrix still has image dimension at least $e$ there. Select $e$ combinations with independent offset images. Every nonzero sum of the resulting necessary equations has bilinear rank at least six on this fiber: its actual shift coefficient differs from $a(u)$. A rank-$s$ bilinear polynomial plus affine terms has absolute sign bias at most $2^{-s}$ by averaging one direction first. Expanding the $e$ equality indicators gives conditional success at most
$$
 2^{-e}+(1-2^{-e})/64 .
$$
The fiber law is uniform on a product of affine spaces. Averaging proves the asserted $\beta$, independently of the YES pin or the witness choices.

### From a test to a solver and a joint constraint

Discard the mixture components of rank at most $K-3$. Their success averaged over banks on every YES pin is strictly below $p$. Thus retention has positive probability, and its conditional mixture still has success at least $p$ averaged over banks for each pin. Independently sample banks as part of the core circuit choice. On successes the three groups at fixed banks are affine in just $r$ unknown witness bits. Annihilate those coefficients, losing at most $r$ rank, and perform latest-column substitution as in U3846. Inconsistent redundant equations on failures can be ignored. Each retained component saves at least $K-2-r$ gates. This proves the transfer with no claim of efficient uniform conditional sampling.

For $8\mid n$, $m=n/4\ge2r$, let $u=n/8$ and use the full [U3824 probe interface](shift_traffic.md) with zero swaps and integer slack $l\ge1$. All raw first-bank aliases and preprocessing count. Complete prefix-coded resumable state includes kernel, addressing and readable output. The shifts must be irrevocably emitted with labels. Denote by $B_{\rm bad}$ a violation of either inequality
$$
 m\le(\lfloor Q/u\rfloor+1)(S+l),\qquad
 um\le u(s_0+l)+\sum_{i=1}^Q(s_i+l),
$$
where $Q$ counts actual acquisitions, $s_i$ are state lengths initially and immediately after each acquisition, and $S$ bounds them. For a faithful implementation with at most $K-3$ ANDs for each fixed tape, some single bank pair per YES pin satisfies
$$
 \Pr[\mathrm{success}]+\Pr[\mathrm{success}\cap B_{\rm bad}]
 \le \beta+2^{-0.20n}+2^{-l}.
$$
Average the sum over the same banks and tapes using U3824 and the low-rank test. This is not an addition of physical costs. An affine circuit readout by itself does not guarantee the required emission interface.

## U3850. One fixed parity per row

Consider the projected task returning the accepting core trace and one parity of each row of each of $X,Y,T$. No other feedback outputs are required. Each parity mask on an $X$ row is nonzero. The $r$ masks on $Y$ are linearly independent, as are the $r$ masks on $T$ within their own bank. A single fixed set of masks serves all inputs. Independent uniform masks meet these conditions except with probability at most
$$
 n2^{-c}+(2^r-1)(2^{-n}+2^{-c})
$$
by the union bound. All results here also hold with deterministic masks satisfying the conditions.

For all U3844 sizes this task costs at least $C+n+r$ ANDs. For $n\ge4r$, write $d_a$ for the smallest affine hull dimension of any $W_x$. The cost is at least $C+n+2r-d_a$. If only the row bits are requested, with the semantics that some common accepting trace realizes them, drop $C$.

Indeed pure product parities are independent by the disjoint row monomials. In any dependency modulo affine inputs, the image of $M$ is exactly the coordinate subspace on the participating $Y$ indices, by mask independence. Likewise the image of $N$ is the coordinate subspace on participating $T$ indices. The supports cannot overlap by U3844. Choose $A_0,B_0$ making all the masks on $Y,T$ evaluate to one. Evaluation $MA_0+NB_0$ is injective on dependencies by the disjoint images and independence of the pure product parities. This gives dimension at most $r$, and Part 1 of U3847 gives at most $d_a$ in the indicated range. Subtract from $n+2r$ readouts and use zero-bank substitution if the core is retained. For row bits alone choose any consistent trace per successful input for the dimension argument.

The dimension floor $n+r$ is attained for free bits by $w=E$, since all $T$ vanish. This is a rank statement and does not give an implementation with $n+r$ ANDs. Even after discarding the entire product matrix from the answer, keeping just the $Y,T$ parities gives the corresponding bounds with $n$ subtracted. The result still uses several outputs and applies to a projected relation, not a one-bit decision lower bound.

## Limits

A uniform clocked program is simulated with the same tapes by [U3817](access_phases.md), with construction, execution, initialization and traffic charged there. Full retention and the U3844 direct circuit still give polynomial overhead above a core solver. The added trace has order $nc$ signals. Keeping only $b$ linear output summaries caps the formal rank of those summaries at $b$ and can destroy the very dependencies used here. A projected output requires a new proof. No recurrence on a smaller hard core, general solver refutation, RP separation, or escape from relativization or algebrization follows.
