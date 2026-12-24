# Compressed pair products in framed OTR-345-v3

24 December 2026. Two scoped unconditional results, with a counterexample to extending the first to general polynomial budgets. [Finite checks](check_compressed_pairs.py). No complexity-class separation or literature priority claim.

The [explicit product construction](v3_products.md) requires the actual monomial values. The [same-input result](v3_same_input.md) and [U3751](otr_random_cost.md) charge output directions. The [one-bit prediction note](v3_parity.md) and the [quadratic policy analysis](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/algebraic-sat-contraction/2026-12-05_2332Z_M49_QPR_QUADRATIC_POLICY_RANK.md) cover scalar inner products. Here the requested parities can lose almost all the dimension of the original vector. We identify precisely which product parities every optimal implementation retains and calculate the exact randomized success for any binary matrix of parities. See Section 5 for the scope of the literal v3 implementation.

## 1. Two models and the target

Over the binary field let $P_i=x_i y_i$ for $n$ independent pairs, and let

$$F(x,y)=M P,\qquad M\in\mathbb F_2^{b\times n}.$$

Write $c_i$ for column $i$. Drop unused pairs so every $c_i$ is nonzero. The input domain is the entire cube. Adding an affine term to the output is free. Charge binary ANDs with affine operations, cancellation, retention and fan-out free. The retained space is the span of constants, raw pins and all product labels as functions. Coin inputs count as raw pins if present.

* In the **fixed circuit**, independent fair bits are additional inputs to one DAG. Charge all routing logic in that DAG.
* In the **mixture**, an independent seed may select an entire deterministic DAG without charge. Bound the number of ANDs on every seed. This is a relaxation. In both models the success criterion is simultaneous correctness, with probability at least $p$ on every input.

## 2. U3753. Rigidity at the minimum

For $p>1/2$ the minimum fixed-circuit cost is $n$. At that cost every successful circuit is exact on all tapes. Modulo affine functions, the intersection of the retained spaces of **all** optimal circuits is exactly

$$\operatorname{span}\left\{\sum_{i:c_i=c}x_i y_i : c\text{ a distinct column}\right\}.$$

In particular if all columns are distinct, even $b=\lceil\log_2(n+1)\rceil$ answer bits can force every one of the $n$ individual products. When all nonzero columns of length $b$ are used once each, $n-b$ independent directions are hidden modulo the answers and pins.

### Raw coefficients and effective coins

Normalize the operands of each gate into affine expressions in the data $z=(x,y)$, the coins $U$ and earlier AND labels. Stack the **raw** linear parts as $Az+BU$, with $2s$ rows for $s$ gates. If $A\delta+B\eta=0$, then executions on $(z,U)$ and $(z+\delta,U+\eta)$ have identical product labels by induction. Their output difference is a constant depending only on $(\delta,\eta)$. For each $z$ the two success events intersect under uniform $U$ since $2p>1$. Thus $F(z+\delta)+F(z)$ is constant for every $z$. Its linear coefficients are $c_i\delta_{y_i}$ and $c_i\delta_{x_i}$, forcing $\delta=0$.

Hence $A$ is injective and its image meets the image of $B$ only at zero. It follows that $s\ge n$ and $\operatorname{rank}B\le2(s-n)$. For $\eta\in\ker B$, the same coupling shows the raw output coin term vanishes on $\eta$. Thus the whole circuit's output depends on at most $2(s-n)$ independent coin parities. In particular at $s=n$ all products and answers are deterministic. The direct computation attains $n$. More generally at $s=n+e$ a worst-input error strictly below $2^{-2e}$ forces exactness on all tapes.

### Why nesting disappears at equality

At equality use the $2n$ raw operand forms as independent coordinates $u_i,v_i$, absorbing constants by translation. Each gate has the form

$$G_i=(u_i+L_i(G_{<i}))(v_i+R_i(G_{<i}))$$

with $L_i,R_i$ linear. Write the output as an affine vector plus $\sum_i d_i G_i$. The last column $d_n$ must be nonzero, since otherwise both last coordinate directions give constant output differences, which was excluded above. The derivative in $u_n$ is constant plus $d_n(v_n+R_n)$. The target has degree at most two, so $R_n$ is affine. Likewise $L_n$ is affine. No nonzero combination of earlier gates is affine, since the highest participating gate $j$ supplies the uncancelled monomial $u_jv_j$. Thus both forms vanish.

Proceed backward. Later products are already plain products of their own raw coordinates. They cannot use the current coordinates, so the same argument forces every $d_i\ne0$ and every $G_i=u_i v_i$. This derives a depth-one representation from a completely unrestricted optimal DAG.

### Which pairs can mix?

For a mask $a$, the polar form of $a^\top F$ has image in the dual input space equal to the span of the coordinate forms $x_i,y_i$ with $a^\top c_i=1$. Here polar means $f(z+w)+f(z)+f(w)+f(0)$. In the new coordinates the same image is spanned by the linear parts of $u_j,v_j$ with $a^\top d_j=1$. Fix $j$ and intersect over masks with $a^\top d_j=1$. Any column other than $d_j$ can be annihilated by some such mask. Hence the two forms for $j$ are supported only inside the block $c_i=d_j$. Raw invertibility gives a basis change within each block. Comparing the quadratic parts supported in a single block shows that its gate sum equals the original block sum modulo affine functions.

For the reverse inclusion the direct circuit already confines the intersection to the span of $P_i$ modulo affine functions. Within any equal-column pair $i,j$, replace the two gates by $(x_i+x_j)y_i$ and $x_j(y_i+y_j)$. Their sum is unchanged. A diagonal combination in the new span must have equal coefficients at $i,j$ to cancel $x_j y_i$. Applying this separately to each such pair proves the exact intersection claim.

## 3. How little excess can destroy the forced span

Take all $n=2^b-1$ nonzero distinct columns, $b\ge2$. Put $\ell=\sum_i x_i$. Compute the $n$ gates $(x_i+\ell)y_i$ and $b$ gates $\ell\sum_i M_{ji} y_i$, one for each row. XOR produces the exact answers. In the intersection of this circuit's retained span with the original product span, only the requested row space survives modulo affine functions. Indeed the coefficient of $\ell y_i$ must be zero for every $i$ by examining $x_k y_i$ for $k\ne i$. Thus the coefficients on the first $n$ gates must lie in the row space of $M$. The converse is immediate. Every nonzero row combination has weight $2^{b-1}$, so no individual product is recoverable by affine readout.

This uses only $b$ extra gates. It is an upper bound on the excess sufficient for escape. It does not assert minimal excess. Both implementations use the same data. The counterexample rules out multiplying the optimal hidden count across a computation that is allowed these additional gates.

## 4. U3754. Exact success with free seed selection

For a mask $a\in\mathbb F_2^b$ write $T_a=\{i:a^\top c_i=1\}$. For any per-seed AND cap $q$, optimal worst-input success in the mixture model is

$$
P^*(M,q)=\max_{J\subseteq[n],\ |J|\le q}
2^{-b}\sum_{a\in\mathbb F_2^b}2^{-|T_a\setminus J|}.
$$

The maximum may be expensive to find. The formula is a finite optimum, not an efficient optimizer. The key upper bound uses **one common set $J$ on each leaf for every output parity**. Bounding each parity by a separate budget generally gives a weaker estimate.

### Common pivot bound on one affine leaf

At fixed seed, branch on one operand of each AND in order. Along a path every earlier product is affine, so a nonempty leaf is an affine flat of codimension at most $q$ with affine predictions. Let $W$ be the row space of its linear constraints. Echelonize $W$ in the order

$$x_1,\ldots,x_n,y_n,\ldots,y_1.$$

Take $J$ to be the pair indices touched by pivots. Thus $|J|\le q$.

For any $T\subseteq[n]$, project the direction space of the leaf to the coordinates of pairs in $T$, obtaining $H$. Its ordinary annihilator is $W_T$, the constraints in $W$ supported entirely on those coordinates. On the $2|T|$-dimensional space put the standard alternating form pairing $x_i$ with $y_i$. Write $c=\dim W_T$ and let $2t$ be the rank of that form on $W_T$.

The rank on $H$ is $2|T|-2(c-t)$. Indeed $H$ is the symplectic orthogonal complement of the coordinate-swapped $W_T$. Swapping preserves the form. The two orthogonal spaces have the same radical of dimension $c-2t$, and $\dim H=2|T|-c$.

Inside $W_T$ a totally isotropic subspace has maximum dimension $c-t$, by taking the radical and one vector from each symplectic pair in a basis. Its echelon pivots are among the pivots of $W$, because the leading position of any nonzero element of $W$ is a pivot of $W$. They cannot include both members of the same pair. In the indicated reversed order, two rows leading at complementary positions have pairing one, since a later position of the first row pairs only with an earlier position of the second. Hence $c-t\le |T\cap J|$.

The quadratic $\sum_{i\in T}x_i y_i$ restricted to the leaf has polar rank at least $2|T\setminus J|$. Pullback by the projection to $H$ preserves rank because the projection is onto. An affine perturbation cannot change polar rank. The absolute uniform sign bias of a quadratic of polar rank $2h$ is at most $2^{-h}$: square the bias, average first over the starting point in each direction, and only radical directions contribute.

### Upper bound and attainment

Expand the indicator of zero vector error in its $2^b$ characters. The preceding bound applies at once to every $T_a$ on that leaf. This bounds conditional success by the displayed expression for its own $J$, hence by the maximum. Average over leaves and seeds on a uniform input. Some input has success no greater.

Conversely take a maximizing $J$ and translate all pins by independent uniform constants chosen by the seed. Compute the translated products in $J$ and replace the rest by zero. Correct back by the affine difference of the original and translated quadratic maps. For each fixed input the translated pairs are independent uniform, so the error parity for $a$ has sign mean exactly $2^{-|T_a\setminus J|}$. This attains the bound on every input.

For $M=I$ the formula is $(3/4)^{(n-q)_+}$. For one all-ones row it is $(1+2^{-(n-q)_+})/2$. When $M$ contains each nonzero $b$-bit column exactly once and $q=0$ it is $2^{-b}(1+(2^b-1)2^{-2^{b-1}})$. For distinct columns and $m=n-q>0$ put $Z$ equal to the $m$ omitted product bits in the attaining strategy. They are independent Bernoulli variables of parameter $1/4$. The error is zero iff $Z$ is a word in the kernel of the omitted matrix. Distinct nonzero columns imply minimum distance at least three between different kernel words. Their radius-one balls are disjoint, and each neighbor has probability at least one third that of its center. Consequently

$$P^*(M,q)\le (1+m/3)^{-1}.$$

At success $1/2$ the exact minimum is $\max(0,n-2)$. Omitting two gives $9/16$ for two distinct nonzero columns. Omitting three gives $27/64$ if independent and $7/16$ if dependent, by the formula. Further omissions cannot help. Above $3/4$ every column must be computed in the budget sense $q\ge n$.

## 5. Literal v3 frames, compact projections and joins

For a matrix whose rows each have weight two, make a framed OTR-345-v3 instance with sites for zero, all $2n$ input bits and one answer per row. Pin zero and the inputs by width-three 000/001. For row $\{i,j\}$ use the single addressed five-bit opcode **10110** (XOR of the two selected operands). In address order $(I,A,B,C,D,S,R)$ use

$$
(\text{answer},0_{\rm site},0_{\rm site},y_i,y_j,x_i,x_j).
$$

Thus the check forces $x_i y_i+x_j y_j$. No site is required for either product. Add a complement for each original site with a three-bit 011 inequality check. With $L=1+2n+b$ original sites, use $2L$ choice fields 0000, $h_3=1+2n+L$, $h_4=0$, $h_5=b$, and counts $(L+h_3,L,b)$. All addresses are one-based, unused ones equal one. The unique valid witness and the parity answers given the frame convert into each other affinely. The frame itself is affine in the inputs with a fixed layout. Thus both theorems hold for **entire witness generation** on these instances.

For each group of three pairs request the two adjacent XORs. The three columns in a group are 10, 11, 01 in its own two rows. All columns are distinct across disjoint groups. With $n$ divisible by three, every optimal circuit recovers $n/3$ hidden independent directions beyond the $2n/3$ nonlinear answers. A single three-pair frame has per-seed success curve $7/16,9/16,3/4,1$.

For a dense $M$ with $b=\lceil\log_2(n+1)\rceil$ the compact target is a **projection**. It can be requested from the explicit v3 product family or from the GCR-7 [cyclic graph](cyclic_affine.md) by applying $M$ to the decoded products. The cyclic construction requires $3\nmid n$ and threshold two thirds. Its membership answers affinely decode all products. The projected cost lower bound applies to full solvers by composition. The projected upper bound and optimal hidden-span characterization do not automatically transfer to those longer full outputs. A literal logarithmic-output full v3 construction is not asserted.

### Deterministic residual computation

For an arbitrary additional search relation on independent data with deterministic cost $B$, the joint exact cost is $n+B$. To prove the lower bound, regard the $2n$ pair pins as free while keeping the old data and the surviving gate names formal. In gate order, if a free pair pin occurs in either operand, solve that operand to zero for one such pin. Substitute everywhere, save the reconstruction, and remove the product. Earlier surviving labels have no remaining free pin in their definitions. Thus this does not create cycles. Stop after the scan. Every remaining gate is independent of the remaining free pins.

Fix any old YES input. Reconstruction parametrizes an affine flat of codimension the number of pivots in the pair inputs, since surviving labels are now constants and free coordinates remain literal. All predictions are affine there. For each output parity the rank in Section 4 must therefore vanish. All nonzero columns are touched by the common pivot set, forcing at least $n$ deletions. Setting remaining free pins to zero gives the old solver. The opposite inequality is immediate. This covers a separately encoded GCR-7 witness task combined with the three-pair challenges. Independence of the fresh domain is essential to this argument. Conditioning on a seed that happens to succeed only on some inputs would not justify it.

## 6. Closure checks

* The exact success curve concerns a specified vector function. For a distribution choosing among multiple valid witnesses it applies when all valid answers affinely decode the same required vector.
* Retaining the whole circuit is allowed. The hidden-space statement is about functions across an input family, not independent bits stored at one input. Computing a product does not force computation of its hypothetical responses to all later substitutions.
* The method is basis sensitive. If arbitrary four-input gates each cost one, the literal three-pair example has a two-gate solver by directly computing the two requested functions, with no internal pair products. More generally raw operand counting with fan-in $k$ gives only $ks\ge2n$ in the fixed model. This does not prove either oracle barrier has been overcome.
* A fixed program evaluates all products and applies the matrix in polynomial time. There is no uniform superpolynomial bound. The exact construction attains the cost, and reusing these same products for further matrices requires only affine operations. No magnification implication is supplied.

[Finite controls](check_compressed_pairs.py) enumerate all 2,825 constraint spaces on six bits and all eight supports, compare formula and translation counts in 108 cases, test 576 two-gate normal forms, check the excess construction for $2\le b\le6$, and encode, parse and exhaustively test 64 three-pair v3 frames with complementary sites enforced. These are controls, not formal certification.

Background: [Boyar and Find](https://arxiv.org/abs/1407.6169), [constructive gate elimination](https://arxiv.org/abs/2604.23958), [U1202](https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/nonrelativizing/2026-12-05_SYNTHESIS_QUADRATIC_ACCURACY_FRONTIER.md), [locality in hardness magnification](https://arxiv.org/abs/1911.08297). No claim of priority over the literature.
