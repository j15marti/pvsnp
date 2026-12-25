# Joint recovery with shared controls and sparse OTR-4-v2 errors

[Finite checks](check_joint_rows.py). Scoped unconditional results. The main distinction is between a prescribed recovery task and the cost of obtaining any legal witness. Section 4 realizes a sparse task as a complete unique-repair problem. There is an exact linear-size solver for that family.

The starting points are [U3754, disjoint pairs](compressed_pairs.md), [U3770–U3771, the static coupling](coupled_hidden.md), [U3758, the literal encoding](otr4_matrix_prefix.md), [grouped tape errors](otr4_group_tapes.md), and [the permutation threshold](otr4_perm.md). Compare [U1202, agreement by output dimension](https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/nonrelativizing/2026-12-05_SYNTHESIS_QUADRATIC_ACCURACY_FRONTIER.md). For background see [Find and Boyar](https://arxiv.org/abs/1407.6169).

Work over the binary field. Each deterministic circuit has at most $q$ binary ANDs, with arbitrary affine wiring, constants, sharing, retention, depth and cancellation. A mixture samples the entire circuit independently of the input, with free choice of wiring. Success means all requested bits simultaneously correct, minimized over inputs. Upper bounds on success apply also to any fixed randomized DAG whose specializations obey the cap. Attainment in the mixture model need not give a fixed DAG of the same cost. Rational mixture weights may require general sampling or a supremum over finite fair tapes.

## 1. U3772. Arbitrary batches with a repeated control

For independent bits $r_i$ and independent vectors $t_i$ require the single vector
$$
F(r,t)=\sum_{i=1}^n r_i M_i t_i\in\mathbb F_2^b.
$$
Set $U_i=\operatorname{im}M_i$, $d_i=\dim U_i$, $D=\sum_i d_i$. The exact optimal worst-input mixture success is
$$
P(q)=\max_{\substack{W_i\le U_i\\ \sum_i(d_i-\dim W_i)\le q}}
2^{-b}\sum_{\lambda\in\mathbb F_2^b}
2^{-|\{i:\lambda\notin W_i^\perp\}|}.
$$
In particular exact computation takes $D$ ANDs. When $D>0$, $P(D-1)=3/4$. The formula extends the independent pair calculation of U3754 to entire subspaces of output directions with the same control. There is no assumed row-by-row computation.

### Upper bound on success

For a lower bound on cost restrict each $t_i$ by a linear section so $v_i=M_i t_i$ ranges freely over $U_i$. Use independent uniform $r$ and $v$ in the external direct sum $V=\bigoplus_i U_i$, keeping separate copies even when the subspaces overlap in the output. Write $A_r v=\sum_i r_i v_i$.

Fix the seed. On each path maintain a representation of the still-possible data as $v=v_0(r)+w$ with $w$ uniform in a fixed subspace $W\le V$ independent of uniform $r$. Each wire so far is a fixed linear form in $w$ plus an arbitrary function of $r$. Initially take $W=V$. At a gate with neither operand depending on $w$, keep its value as a function of $r$. Otherwise branch on an operand with nonzero linear part in $w$. Its two outcomes are equally likely for every $r$. In each child solve for one direction of $w$, reducing the dimension by one and absorbing the offset into $v_0(r)$. The other operand retains the stated form and the product becomes either zero or that operand. This is an analysis of the circuit. The branch labels may depend on earlier outcomes. Each leaf keeps uniform $r$ and a fixed $W$ of codimension at most $q$.

On that leaf the circuit predicts $Lw+f(r)$, with one fixed linear map $L$. For a mask $\lambda$, its error character has mean zero over $w$ unless
$$
\lambda A_r|_W=\lambda L.
$$
This linear system in $r$ is satisfied with probability at most $2^{-k_\lambda}$, where $k_\lambda$ is the rank of the map $r\mapsto\lambda A_r|_W$. Expand the all-zero error indicator in its $2^b$ binary characters. This bounds joint leaf success by the average of $2^{-k_\lambda}$.

Use the same block order for every mask. Put
$$
W_i=\operatorname{proj}_i\{w\in W:w_1=\cdots=w_{i-1}=0\}.
$$
By successive kernels $\sum_i\dim W_i=\dim W$. For each $i$ where $\lambda$ sees $W_i$, choose a vector of $W$ with earlier blocks zero and with masked value one in block $i$. Their vectors of blockwise masked values are independent by triangularity. Thus $k_\lambda$ is at least the number of those indices. This gives one feasible tuple simultaneously for every mask on this leaf. Maximizing and averaging over leaves and seeds proves the upper bound on uniform success, hence on worst-input success.

### Attainment

Choose complementary subspaces $U_i=C_i\oplus W_i$. Compute $r_i$ times the $C_i$ component of $v_i$ exactly, for $\sum_i\dim C_i$ gates. On the remaining component $w_i$ replace $r_i w_i$ by
$$
r_i e_i+s_i w_i+s_i e_i
$$
with independent uniform constant bit $s_i$ and vector $e_i\in W_i$ sampled for each row. This is affine for each seed. The error is $(r_i+s_i)(w_i+e_i)$. For each input the independent row errors have character mean one on masks annihilating $W_i$ and one half on other masks. The character expansion gives the displayed probability exactly. Any nonzero residual subspace is seen by at least half the masks, so success is at most $3/4$ until the last dimension is paid. Leaving just one direction achieves that bound.

For example, if all $U_i$ are distinct copies on disjoint output coordinates, a residual block of dimension $w_i$ contributes a factor $(1+2^{-w_i})/2$. Overlap can change this calculation. Two equal one-dimensional output spaces at zero gates give $5/8$, while two independent ones give $9/16$.

## 2. Application to the coupled GCR-7 and OTR-4-v2 frame

Use the exact frame, witness and circuit model of U3770. For a batch of diagonal parities, subtract the available adjacent sums in each cell. The batch reduces to $\sum_i M_i a_i$, where column $j$ of $M_i$ lists which parities take an odd number of products in cell $(i,j)$. The exchanged product satisfies $a_i=a'_i+r_i(a_i+b_i)$, with $b_i$ the second product vector. Thus Section 1 always gives a recovery strategy using the specified exchanged trace.

Here is a version with a matching lower bound for **every batch at once**. Use the same frame but change the implementation of U3770 Section 4 in two ways.

1. Use $r_i=x_{i1,3}$ as the exchange control. The third input pair in a cell is separate from the first two. A single raw pin suffices here. We make no assertion about the earlier conditioned dimension formula with this changed control.
2. On the permuted graph test whether the fixed set $K$ of all $v_i,w_j$ is a clique by conjoining its internal edges. When the test passes, feed the core circuit the zero graph and return the known mask of $K$ and its counting trace. Otherwise feed the actual permuted graph and use the core answer. Then undo the exchanges as before. This adds $O(\ell^2)$ gates including masking and selection. The core is an arbitrary total circuit with obligations on YES only.

On the fixed graph $H_*$ from U3770, take **all** cells at once on the following affine section, with independent $r_i,t_{ij}$:
$$
(x_1,x_2,x_3)=(1+r_i,r_i,r_i),\qquad
(y_1,y_2,y_3)=(t_{ij},t_{ij},t_{ij}).
$$
The first two exchanged products are $t_{ij},0$. Every internal edge of $K$ is one. The conjunction wires are constant, all core inputs are zero, the selected answer is fixed before undoing, and each undo AND is $r_i$. The exchange of $H_*$ is constant, the data exchange ANDs are $r_i,0$, and both mixed gates for $b+c$ vanish. Thus **every wire** in this implementation is affine on this section, even if the underlying core solver uses unrestricted high-degree computations elsewhere. This section consists of YES inputs.

After subtracting the free part, recovery on this section is exactly Section 1 with $t_i=(t_{ij})_j$. Consequently the joint success formula and exact cost $D$ hold with the entire trace available. This proves the lower bound for a fixed implementation against arbitrary redesign of the recovery circuit. It does not lower-bound the cost of arbitrary original solvers by an extra $D$. Indeed U3770's full-retention implementation has zero recovery cost.

## 3. U3773. Exact sparse error curve, including free address preprocessing

Let $r\in\mathbb F_2^n$ and independent labels $j_i\in[m]$ specify standard basis vectors $t_i=e_{j_i}$, $m\ge2$. Require all rows $r_i e_{j_i}$ simultaneously. Even granting every function of the entire address tuple $j$ for free, together with affine functions of $r$, the optimal worst-input mixture success is
$$
P_{\rm sp}(q)=\max_{\substack{0\le q_i\le m-1\\\sum q_i\le q}}
\prod_{i=1}^n\frac{m+1+q_i}{2m}.
$$
The $q_i$ are integers. Use $\min(q,n(m-1))$ in total, balanced as evenly as possible by pairwise smoothing. In particular the exact threshold is $D_s=n(m-1)$, and one gate below it the unavoidable worst-input error is $1/(2m)$.

**Proof.** Fix any seed and use uniform independent $r,j$. In the output space $Y=(\mathbb F_2^m)^n$, let $C$ be the span of the direct output columns of all added ANDs after expanding affine wiring. Its dimension is at most $q$. Modulo $C$ the prediction has form $Lr+f(j)$. For fixed $j$ let $A_j r=(r_i e_{j_i})_i$. The probability of full success is at most the kernel fraction of $A_j+L$ modulo $C$, since an affine fiber is empty or has that size. Hence the average is bounded by
$$
\Pr_{s,j}[ A_j s + Ls\in C]
$$
for a fresh uniform $s$. This is an upper bound even when all new ANDs are nonlinear mixtures of all rows.

Define $C_i$ by projecting the elements of $C$ with earlier blocks zero onto block $i$, as in Section 1. The dimensions sum to $\dim C$. Expose the blocks in order for fixed $s$. After any feasible prefix, the possible next blocks of $C$ form one coset of $C_i$. If $s_i=1$, the next proposed block is uniform on a translate of the $m$ standard basis vectors. They are affinely independent, so the conditional probability of continuing is at most $(1+q_i)/m$, where $q_i=\min(m-1,\dim C_i)$. For $s_i=0$ use one. Independence of the unexposed labels justifies multiplying the bounds, and averaging over $s$ gives the claim.

**Matching construction.** Independently in each row choose $q_i$ exact positions and one distinct pivot by a uniform random ordering. Compute $r_i t_{ij}$ at the exact positions. Predict the other nonpivot positions by $B_i t_{ij}$ for a single uniform bit $B_i$. Fill the pivot so the XOR of the row equals $r_i$. If the active position is exact or the pivot, the entire row is right. Otherwise it is right precisely when $B_i=r_i$. This attains the formula on every input. The strategy uses just the one-hot pins and control bits. For powers of two, choosing a uniform cyclic shift of a fixed ordering also works and needs only fair bits, since only the active position's inclusion probability matters.

**One common input.** If a fraction $\delta$ of all tapes has cost at most $D_s-h$, $1\le h\le D_s$, then some fixed input has failure at least
$$
\delta\big(1-P_{\rm sp}(D_s-h)\big)
\ \ge\ \delta\big(1-\exp(-h/(2m))\big).
$$
For $h=1$ the sharper first expression is $\delta/(2m)$. Average the per-tape uniform error first, then choose a single input. Every such low-cost tape is defective somewhere. No map altering tapes or advice is required. This says nothing about the frequency $\delta$ for an arbitrary polynomial-time machine.

## 4. Literal sparse unique repair and a second transfer

**Literal family.** In the five-bit OTR-4-v2 syntax of U3758 and the grouped repair note, use address zero for zero and three equal registers. Begin with a NAND seed one, then a free bit $b$ at site 2 using 01111 on zeros and a self-controlled route to 0 or 1. For each raw bit $d$ of $r$ and the one-hot vectors use 01111 on zeros with constant route to address $2d$. The common bit at this site is $bd$. The variable address bits are affine in the supplied raw bits. Use one 00010 site with selector zero and direct first two operands per product of a loaded control and a loaded row entry, with third operand and route zero. End with $u=\operatorname{NAND}(b,b)$ and $z=\operatorname{NAND}(z,u)$ using 00000 and zero route.

The supplied candidate uses $b=0$, every loaded bit and product zero, and $u=z=1$. It is independent of the data and fails exactly the last third-layer check. This is a promise family, so no extra verification of one-hotness is needed. The only solution has $b=z=1$, $u=0$, the specified data and the desired products. The full triple is affinely reconstructible from those products and pins on YES. With $M=4+n+2nm$ sites the solution and the changes each have weight $O(n)$ including all three registers. The encoding with unary count, fixed-width addresses and the supplied triple has $N=\Theta(M\log M)$ bits. The sparsity concerns active or changed sites, not all address bits.

Thus Section 3 gives the exact curve for producing a **complete** valid repair with a fixed-format output on this family. Charge all routing, decoding and preprocessing on the fixed tape. A uniform exact algorithm uses $D_s$ ANDs by computing $m-1$ entries per row and recovering the remaining entry by XOR. The promise itself is easy.

**Unmodified U3771 solver.** For $\ell\ge3$ keep the original XOR control and any original core solver. Set $n=\ell,\ m=\ell-1$. Leave cell 1 of each row all zero. In cells 2 through $\ell$ use the Section 2 test values with $(t_{ij})_{j=2}^\ell$ one-hot. Now the first two third $x$ bits are $0,r_i$, as required. The permuted graph depends only on the labels, always admits $K$, and every valid core answer takes precisely one member of each pair. The undo ANDs therefore equal the control bits. All trace wires are affine in controls plus arbitrary functions of the labels, the exact allowance of Section 3. Recovering the full diagonal products on this section is equivalent by affine transformations to recovering $r_i e_{j_i}$ in every row. The matching strategy has access to all its pins. This second transfer needs no guard or modification to the original solver, but is a recovery result on the specified section.

## 5. Checking the limits

For $n=m=16$, $D_s=240$. At zero gates the sparse worst-input optimum is $(17/32)^{16}$. At 239 gates it is $31/32$. At 240 it is one. Thus a very small success rate at low cost is compatible with exact uniform polynomial-time solution. The desired $2^{-N}$ fraction of defective tapes follows if that fraction falls below threshold. The uniform exact construction refutes imposing this premise on every solver for this restricted family. On the general sparse problem, a solver can recognize these layouts, handle them directly and use other methods elsewhere. The nearby-tape equivalence in the grouped note supplies no lower bound on this fraction.

The dense recovery cost never exceeds the number of displayed product positions. Arbitrarily many overlapping output masks remain affine combinations once those products are known. Neither conditioning on the exchanged implementation nor counting repeated use of its hidden products is justified for an unrestricted witness generator. These results supply no separation and no nonrelativization or nonalgebrization claim.

The checker compares mixed-direction bounds with the stated maxima in small dimensions, enumerates the sparse pivot strategy, and checks the literal records on small inputs. It checks field and route semantics without testing byte serialization. It does not exhaust arbitrary circuits.
