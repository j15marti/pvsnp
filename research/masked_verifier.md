# A fixed feedback wiring for each verifier length, with an additive cost under full retention

25 December 2026. [Finite checks](check_masked_verifier.js). All bits and equations are over the binary field. Results concern worst-case search. No average hardness, separation or priority claim.

## U3828. Put the verifier and shifts on the same output coordinates

[U3826](shift_feedback.md) proves hardness by varying the triples and proves a density result separately for each fixed wiring. Here the triples can be fixed uniformly per verifier input length. For **every** instance and **every** choice of two auxiliary banks the new answers are in bijection with the original accepting witnesses. The two switch layouts below always use triples of the original form $z_a z_b+z_c$.

Start with an acyclic NAND verifier on input $x$ and $w\ge1$ freely proposed bits. Include all proposed bits, even unused ones. Constants are pinned inputs. Reserve one role per input, free bit, NAND and one final test. Let $g$ count roles, $L=2g$, $8\mid R$, $R\ge4L$, $p=R+L$, $m=2p$, $n=4m$. For example take $R=4L$. Use independent data slots $A$ of length $R$ and $B$ of length $p-1$. These stand for arbitrary strings until a probability law is specified. Define

$$
 M_j=\sum_{i=0}^{R-1} A_i B_{i+j},\qquad 0\le j<L.
$$

The [U3826](shift_feedback.md) equation is $z_j=\sum_i (P_{f(z)}X)_iY_{i+j}$, with disjoint consecutive pair swaps on $X$. Start with zeros. Set $Y_{m-1}=Y_{2m-1}=1$, and copy $B$ to starts $3m$ and $3m+p$ in $Y$. Copy $A$ to start $3m$ in $X$. Keep these pairs stationary with the triple $z_0^2+z_0$. Lengths are $n$ and $n+m-1$. Indices start at zero.

For role $i$ use the two shares $u_0=z_{2i}$ and $u_1=z_{p+2i}$. Their sum represents $u$. Both positions get the identical term $M_{2i}$ from the last bank. Indeed the two copies are separated by $p$ and each needed window ends by offset $R+L-2$. No $X$ slot before $2m$ reaches the copies, and the intervening guard is zero. For either position $j$ the two unit spikes read slots $m-1-j$ and $2m-1-j$. These are odd. A pair initialized to $(1,0)$ contributes its switch, and $(0,1)$ adds one to it. The even partners affect only unused odd output indices. All other outputs are determined once the shares are known, since no switch reads those other outputs.

Use the following assignments for $h=0,1$, writing $M=M_{2i}$.

1. **Pin $x_k$.** For share zero use $(x_k,x_k)$ on one spike. Leave all other pairs of this role zero. The shares are $M+x_k,M$.
2. **Free bit.** Share zero has empty pairs, so $u_0=M$. Share one uses two switches $z_0^2+u_0$ and $z_0^2+u_1$. Thus $u_1=M+u_0+u_1$ is free. Each logical bit has exactly one lift.
3. **NAND of $a,b$.** Use the two switches $a_h b_0+z_0$ and $a_h b_1+z_0$. Complement the contribution of the first pair only for $h=0$. Then $u_h=M+a_h b+[h=0]$, giving $u=1+ab$.
4. **Test of output $o$.** With shares $t_h$, use $t_h o_0+t_h$ and $t_h o_1+o_h$ and the same single complement. This gives $t_h=M+t_h(o+1)+o_h+[h=0]$. Adding the two equations excludes $o=0$. For $o=1$ each share is uniquely fixed, and their sum is zero.

Only these listed switch pairs are activated. This proves the bijection in topological order followed by the test and evaluation of unused outputs. No guessed gate values or test bits multiply the answers. In particular, the $w$ witness roles deliver both $M_{2i}$ and $M_{2i}+u$ at prescribed positions. There is no second answer channel for the unmasked witness. All physical bank bits are constants or copies of single input bits.

**Uniformity.** Use a single padded universal language encoding a deterministic verifier, instance, unary step bound and unary witness bound. Encode shorter witnesses with length and canonical zero padding. Reject malformed inputs. A fixed universal simulation bounded by a polynomial in the total length $d$ yields a polynomial-time uniform NAND verifier per $d$ by tabulating local configuration updates. Any fixed NP verifier reduces by supplying its polynomial bounds in unary. Witness recovery is projection and decoding. Thus even the structured family indexed by $d$ with fixed feedback triples is NP-complete for existence and FNP-complete for witness recovery. For explicit serialized frames choose strictly increasing polynomial sizes by padding the verifier with unused deterministic gates as needed. The template is checked by regenerating it and comparing aliases. One may also include $1^d$ in a wrapper. Hardness uses arbitrary pins $x$. No claim is made for the periodic example of U3826.

The [U3825](shift_traffic.md) embeddings as extended in [U3827](shift_feedback.md) apply literally. In [U3821](OTR-5.tex) force the acceptance role and mark the binary copy positions for $z$. In [U3770](coupled_hidden.md) use signal and truth-table parts, suppress the reject option by a missing edge to a mandatory singleton and read the signal mask. The [U3811](robust_trace.md) count and edge checks enforce the clique, with literal aliases for raw pins. With fixed wiring these have lengths $O(n\log^5 n)$ and $O(n^2\log^9 n)$ respectively. The bijection concerns feedback vectors, regardless of any auxiliary trace multiplicities. For the following lower bounds only affine extraction of $z$ and literal bank aliases are needed.

## U3829. Additive transfer with sharing and a simultaneous execution result

For a fixed verifier with a nonempty YES domain let $C$ be the minimum binary AND count of an XOR/AND circuit returning any accepting witness on every YES input. Affine maps are free, depth and sharing unrestricted. A circuit returning valid lifted answers for all YES pins and all banks has AND count

$$
 G\ \ge\ R+\max(C,w-1).
$$

This is a cost of a redesigned circuit, with full retention permitted. It does not assume that a circuit first solves the verifier or explicitly computes any designated intermediate products.

**Proof.** Every nonzero sum of the $w$ indicated masks is a bilinear form of matrix rank $R$ on $A,B$. In each successive row the largest selected shift introduces a distinct last column. The polar form therefore has rank $2R$. Restriction to a nonempty affine flat of codimension $t$ drops polar rank by at most $2t$ by deleting rows and columns in adapted coordinates. Thus no such sum becomes affine at $t<R$.

Eliminate the first surviving AND with an operand involving a free bank coordinate after affine simplification. Every earlier AND is bank-independent, so this operand is affine in the remaining bank variables plus a sum of constants, pins and earlier bank-independent wires. Solve it to zero by substituting for one pivot bank bit everywhere and delete that AND. The substitution uses earlier wires only where the pivot occurs in a gate operand or output. Earlier gate operands have already been simplified to have no free bank bits, so this creates no cycle. The procedure can be implemented by keeping affine forms in the inputs and earlier AND outputs. For each fixed pin input this restricts the original banks to a nonempty affine flat of one higher codimension, parametrized by the remaining free bits. All choices of the banks were legal.

Until $R$ gates have been deleted, stopping would make every output affine in the remaining banks for a fixed YES input, contradicting the masks. After $R$ deletions fix remaining free bank bits to zero. XOR each pair of shares. The residual circuit still solves the original search problem, proving $G\ge R+C$. Separately, after $R-1$ deletions and fixing YES pins, the $w$ masks are linearly independent modulo affine functions. Every output lies in the affine span of the inputs and surviving ANDs, proving $G\ge R-1+w$. Take the maximum, without adding overlapping charges. Compare [U3763](otr4_excess.md) and the [overlap counterexample](otr5_overlap.md).

### Adaptive execution and probes on the same instance

Let $D$ denote minimum worst-YES parity-tree depth with affine leaf answers for the original witness problem. Resolve paid ANDs by one operand query as in [U3811](robust_trace.md), charging all dynamic affine questions as well. Consider a finite exact controller. Its worst YES cost is at least $R+D$.

Indeed, along a path maintain independent pivot equations on the bank variables. A query with nonzero remaining bank part can take either reply, eliminating one bank bit. Any other query reduces to a parity question on $x$ alone. At a reached YES leaf at least $R$ bank pivots occurred, by the same flat argument applied to the affine leaf answer. Always choose zero at bank pivots and project the leaf shares by XOR, substituting zero for residual free coordinates. This gives a valid core parity tree with at least $R$ questions removed on each YES path. The tree may be exponentially large.

For a simultaneous bound define $D_\delta$ to be the least integer budget achieved with probability at least $1-\delta$ on **each** YES pin input by a distribution over always-correct finite core parity trees. For any $0<\delta<1$ and integer $h\ge1$ with

$$
 \eta=2^{-0.20R}+2^{-h}<\delta,
$$

there exists one YES pin string and one bank pair where the same exact controller incurs at least $R+D_\delta$ paid operations and, if it also satisfies the [U3824](shift_traffic.md) raw-probe interface, obeys

$$
 w\le(\lfloor Q/q\rfloor+1)(S+h),\qquad
 qw\le q(s_0+h)+\sum_{i=1}^Q(s_i+h),\quad q=R/8.
$$

Here $Q$ charges every acquisition of a raw $A$ bit, including aliases. The state must include all information needed to resume, including kernel, preprocessing, buffers, scheduling and addresses. Only the $w$ first shares at free roles are needed as irrevocable labelled outputs. Free access to $B$ is allowed for the probe argument alone. No nonlinear summaries are free in the paid-operation argument.

To prove simultaneity, choose independent fair replies at bank pivots. For each fixed $x$ this has exactly the path distribution of uniform banks, since each new pivot halves the remaining affine space. Fixing the reply tape gives an exact core tree as above. If $D_\delta>0$, some YES $x$ has probability greater than $\delta$ of at least $D_\delta$ core queries by minimality. For $D_\delta=0$ every YES $x$ suffices. For each fixed $x$ the probability of violating either probe inequality is at most $\eta$. Indeed the $w$ selected rows of the shift matrix have every nonzero row sum uniform over $R$ bits under uniform $B$. The union and entropy bound of U3824 applies since $w\le R/4$. Condition on good $B$. After at most $q$ raw probes all selected rows retain full rank on unseen columns. Guessing $s+h$ distinct first shares from a fixed restart code of length $s$ then costs at most $2^{-s-h}$. Sum by Kraft over codes and partition probes as in U3824. The intersection has positive probability. The same proof averages over independent coins of an always-correct bounded controller. Bounded-error controllers are outside this exact transfer. A faithful circuit for an exact implementation obeys the static bound above. These are concurrent inequalities on distinct metrics, not a sum of runtime and device size.

### Limits and reverse test

Given a core solver, compute a witness, evaluate the verifier trace, calculate the two shares at each role in order and fill all other coordinates by one shift evaluation. Direct scans cost $O(n^2)$ operations beyond the solver. The [U3825](shift_traffic.md) convolution circuit also works, using one no-swap pass for masks and one routed pass for the remaining outputs. Thus $G\le C+O(n\log^4 n)$. With full retention $Q=R$ suffices. The upper construction chooses the same witness as the core solver and works with identical tapes. A fixed kernel can construct and evaluate its uniform version under the [U3817](access_phases.md) accounting.

This is an additive transfer with a polynomial upper overhead. It requires fresh bank variables, so repeated lifts do not force superpolynomial cost in the final encoded length. $D_\delta\le D\le d$ by querying every pin. The static $C$ remains unknown for universal search. No exclusion of all polynomial budgets, nonrelativizing step or nonalgebrizing step has been established.
