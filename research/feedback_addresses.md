# Addresses chosen by witnesses and earlier answers

26 December 2026. [Finite checks](check_feedback_addresses.py). Scoped unconditional results. No class separation or claim of priority.

The markers in [U3900–U3903](addressed_rows.md) could be decoded before any search. Here the actual address includes a chosen witness bit and earlier selected data. Even for an arbitrary multivalued core, the exact adaptive cost is determined within one unit **above the adaptive cost of the coded core**. There is a product estimate for independent cores in terms of the probability of covering an input with one fixed witness. This latter parameter can be much smaller than search complexity.

## U3904. A single frame with feedback

Work over the binary field. Use one or several independent arbitrary three-option domain and compatibility cores from [U3895](hidden_compatibility.md). Let $z$ concatenate the one-hot answers, of total bit length $s$. In the **coded core** also expose all $z_i z_j$ for $i<j$. Every answer extends uniquely. For each pair a ternary block has states $0*,10,11$ according to the two bits. Binary tables to the core choices enforce these states, including when both bits belong to one block. Its state indicators are affine in the bits and their product. This redundancy is a real part of the requested mask. It costs at most $\binom{s}{2}$ extra ANDs to implement and may itself be expensive.

Choose $t$ lookups of width $m=2^r$, $r\ge2$. Supply independent raw address words $u_j$, table bits $x_{ji}$ indexed by $r$-bit words and polarity bits $p_j$. Define
$$
 a_{j,1}=u_{j,1}+z_{1+((j-1)\bmod s)},\qquad
 a_{j,h}=u_{j,h}+w_{j-h+1}\quad(2\le h\le r),\qquad
 w_j=x_{j,a_j}+p_j ,
$$
with nonpositive subscripts zero. The address vector has the form $a=u+Lz+Hw$ with strictly earlier answer dependencies. Every core answer extends by forward evaluation. For fixed $z,x,p$ the map between $u$ and $a$ is a bijection, since the inverse reads the data at the specified addresses and adds the same shifts.

**Implementation.** For each address use a full binary tree of depth $r$, one three-option block per internal node. Options 0 and 1 mean active with that branch, option 2 means inactive. Require the root active. A parent-child table makes the child active exactly for its branch. For active nodes at level $h$ a table to the appropriate core block or earlier binary answer enforces the displayed XOR, using $u_{j,h}$ or its complement as entries. Use unary pins for missing predecessors. Thus the final parent options expose the one-hot leaf vector $P_j=e_{a_j}$ by fixed wires. For the last step use one binary target block after the tree. At each last parent the active row for leaf $i$ has base entries $(1+p_j,p_j)$ toggled by $x_{ji}\cdot1$. The inactive row accepts both options. All remaining constraints are either the stated core tables or unrestricted. Every external field is affine in raw pins. All internal tree indicators can be obtained by summing leaf indicators over subtrees.

Use the literal [U3900](addressed_rows.md) realization, [U3811](robust_trace.md) and [U3770](coupled_hidden.md). For each block the 16 primary choices, 3 copies, 2 vertices of one mirror and 20 remaining paired vertices give capacity 41. The 22 fillers and one allowed column give capacity 23. Reaching 64 in each block forces the chosen option. The mirror pair of an earlier block meets a later column precisely when its effective table bit permits it. Repeat a toggle in all three slots to cancel adjacent sums. For selected endpoints the simultaneous zero tests on $(1+e)(1+x),(1+e)(1+y),exy$ enforce $e+xy=1$. The overlapping four-bit windows, common registers, unary site count, five-bit site fields, thirteen bounded addresses, count tree, aliases and legal trace extension are unchanged. Order blocks by core, code, then each tree and its target. Validate by re-emission and reject malformed frames. Costs concern the mask on legal inputs. Validation and returning a full trace are separate polynomial computations.

Use polynomial parameters and a fixed uniform layout, for example $t=s^2$, $r=\max(2,\lceil\log_2 s\rceil)$, with $s\ge3$. Layout parameters can be specified by a canonical header checked against the frame. With $b=\Theta(s^2+tm)$ blocks the dense serialized length is $N=\Theta(b^2\log b)$. The [U3828](masked_verifier.md) verifier takes program and input with unary time and witness bounds and canonical padded witness encoding. Unroll the bounded verifier, use local clauses of width at most three for each gate and assert acceptance. Repeat literals to fill shorter clauses and dispatch empty clauses by a fixed contradiction. Make a core block per clause and forbid complementary literal choices. Consistent choices extend to an accepting assignment, and every accepting assignment supplies choices. Use any extra trivial cores and zero banks. Verification, extension and projection are polynomial. This proves NP-completeness for existence and FNP-completeness under witness-preserving search reductions. No restriction to unique core witnesses is needed.

## U3905. Adaptive residual extraction within one unit

Use [U3883](live_tape.md) costs, one per AND or binary control question including addressing and selection. Other on-path operations are affine. Refine each AND by asking one operand, leaving its output affine. Conversely such a parity tree can be implemented in this model. Let $D$ be minimum deterministic worst-YES depth with affine outputs for the coded core, and $D^+$ that for the full mask. No size bound on these trees is inferred. Then
$$
 D+tr-1\le D^+\le D+tr .
$$
If each YES core has a unique answer, the upper bound is exact for the corresponding restricted problem.

**Affine obstruction.** The code $G(z)=(z,(z_i z_j)_{i<j})$ has distinct sums of unordered distinct pairs, the Sidon property. Compare [U0234](bitmap_closure_agents/09_adversarial_audit/2026-12-11_1033Z_sidon_affine_cover_density_limit.md). Four different points summing to zero would have first coordinates $z,z+d,z+e,z+d+e$ with independent $d,e$. Some two columns of the matrix with rows $d,e$ are independent, giving a nonzero second difference $d_i e_j+d_j e_i$. Thus an affine subspace contained in the code has dimension at most one.

Fix a YES core and the polarities. At any reachable exact leaf the slice in $(u,x)$ is affine, every point is promised, and the projected code output is affine. Fixing $z$ costs at most one additional independent equation. On that slice the map $(u,x)\mapsto(a,x)$ is affine, since the leaf outputs $w$ are affine, and injective by the inverse formula. In the image write $d$ for the dimension of the projection onto $a$ and $V$ for the common data-direction space at fixed $a$. On $V$ the row for answer $j$ must equal the coordinate functional at every index occurring in column $j$. If $b_j$ indices occur, their differences from one reference give $b_j-1$ independent equations annihilating $V$, disjoint across columns. Since $d\le\sum_j\log_2 b_j\le\sum_j(b_j-1)$, the image dimension is at most $tm$. This forces at least $tr-1$ independent bank equations per reachable leaf, or $tr$ for unique answers.

**Extracting the core.** Fix polarities to zero. In the tree maintain the free bank bits as variables and eliminated bits as affine functions of them and the symbolic core input. Whenever a question has a free bank coefficient, choose answer zero and solve for one such bit. Otherwise ask only the resulting parity on the core. At a leaf set remaining free bits to zero and project the answer. Every YES core admits the constructed bank completion, so this is an exact core tree. The skipped questions count the rank on the bank, even when queries mixed both parts. Every reached YES leaf therefore saved at least $tr-1$ questions. Conversely run the core tree, query the $r$ actual address bits in chronological order per target and read the chosen data wire affinely. This proves the bounds. The extraction concerns tree depth, without any assertion that expanding a succinct program to its tree is cheap.

**Why the code matters.** Without the pair blocks take a core of $s/3$ independent blocks allowing options 0 and 1. Suppose $t\ge s$. Each block's first indicator controls a distinct lookup in the first cycle through $z$. Set that indicator equal to the corresponding first raw bit, and the second indicator to its complement. These choices are affine and make those $s/3$ address bits zero. Read the remaining actual address bits in order, saving $s/3$ questions. The code blocks prevent an affine leaf from making all those choices independently.

## U3906. Randomized product test with a multivalued core

Take independent uniform inputs on affine spaces of YES raw core pins. Fixed cores are allowed. Let $\rho_i$ be the maximum probability that one fixed witness works for core $i$, and $\rho=\prod_i\rho_i$. Use independent fair banks. The tape is independent of the inputs. The estimate allows arbitrary mixtures of trees. If $B$ is an adaptive path budget, $l,v\ge0$ are integers and $0\le h\le t$, then
$$
 \Pr[\text{success within }B]\le
 2^{1-l/2}+2^{-v}+2^{-h-1}
 +\rho\,2^{B+l+v-tr}\binom th(2m)^h .
$$
At inverse-polynomial success, taking $l,v,h=O(\log N)$ sufficiently large yields
$$
 B\ge tr+\sum_i\log_2(1/\rho_i)-O(\log^2 N)
$$
when $t$ is at least the required $h$. This multiplies a fixed-witness covering probability across independent copies. It does not multiply arbitrary circuit or program complexity.

**Proof.** Fix polarities. The entire input to a refined leaf is uniform on an affine slice, since every raw pin is affine and the core law is uniform on a flat. If its code output has rank $q>l$, it is uniform on $2^q$ points. At most $1+\sqrt{2^{q+1}}$ codewords can lie there by counting pair sums in the direction space. For $q\ge1$ the sharper inequality $b(b-1)/2\le 2^q-1$ implies $b\le2^{1+q/2}$. This gives the first term by conditioning on leaves. Otherwise split into at most $2^l$ affine pieces with a fixed codeword. Discard noncode outputs.

On each piece apply the affine map $(F,u,x)\mapsto(F,a,x)$ using the **predicted** answers and fixed witness, where $F$ denotes core inputs. If its kernel dimension exceeds $v$, at most one point per fiber succeeds, by the inverse formula on success. This costs at most $2^{-v}$ in aggregate. Otherwise split into at most $2^v$ parallel slices transverse to the kernel. On each image the inverse and predicted outputs are affine, and counting measure is preserved. There are at most $2^{B+l+v}$ images. Count only core inputs where the fixed witness works, of mass at most $\rho$ per image. On fixing such an $F$, the image equations in $x$ have a coefficient space $A$ of rank $d$ independent of $a$. Every feasible address has data mass $2^{-d}$ in this slice. The predicted answer slopes are fixed rows $R_j$ on $x$, by affine extension from the image.

Use the low-rank count of [U3902](addressed_rows.md) on these images. If the discrepancies $e_{j,a_j}+R_j$ modulo $A$ have rank greater than $h$, success costs at most $2^{-h-1}$ conditionally. The bound sums without a multiplicity penalty since the original preimages are disjoint and the maps on slices are injective. Otherwise guess $h$ columns spanning the discrepancies and their indices. Enlarge $A$ by those discrepancy rows. Each remaining column's possible unit vectors lie in a translate of this enlarged space. Their independent within-column differences show that at most $2^{d+h}$ tuples remain per guess. Multiply by $2^{-d}$ and divide by $m^t$. This gives the last term, including the number of images.

For instance, take each core to have $b$ independent binary singleton pins determined by fair input bits and unrestricted tables. Then $\rho_i=2^{-b}$ and $k$ such cores add $kb$ up to the stated loss. The unencoded witness is a copy of input bits. This example pinpoints why the product estimate alone cannot certify hard discovery.

## U3907. Static ANDs with full sharing and redesign

Let $C,C^+$ be minimum deterministic AND counts for the coded core and full masks respectively, with affine maps free. Then
$$
 C+t(m-1-r)\le C^+\le C+t(2m-2-r).
$$
At tree level $i$ starting at zero, split the $2^i$ current indicators by the next address bit with $2^i-1$ ANDs. The last product is the bit XOR all earlier products, since the indicators sum to one. This takes $m-1-r$ gates. Compute the selected value by the [U3901](addressed_rows.md) reference trick with $m-1$ more. Evaluate sequentially, reusing the answers.

For the lower bound restrict to singleton core choices and zero data and polarities. Each address is then its own independent raw word up to translation. The leaf indicators span every function of that word, hence have rank $m-1-r$ modulo affine inputs. The ranks add on independent words by fixing all others. For the all-core problem subtract from every leaf indicator its value at zero banks, affine in the single controlling bit of $z$ since earlier answers are then zero. The formal AND-label coefficient matrix of these adjusted outputs still has rank at least $t(m-1-r)$, by the singleton restriction. At zero banks and arbitrary core the adjusted outputs must vanish. Use [U3882](live_tape.md) to eliminate that many gates, pivoting on latest labels first. The equations express each pivot by earlier labels and affine inputs. On all successful executions induction preserves actual label values, leaving a coded core solver. This proof assumes access to the tree indicators in the mask.

**Randomized circuits on the same distribution as U3906.** Fix any YES core, and let $W$ be its number of valid witnesses. Put $J=\lceil8\ln(4m)\rceil$. With $Q$ static ANDs, even allowing a mixture of independently redesigned circuits,
$$
 \Pr[\text{success}]\le
 \min\{1,\ W\exp(-(tm-Q-tJ)_+/(4m))\}.
$$
Fix tape and polarity. The $tm$ output indicators are affine in the inputs and $Q$ formal product labels. A subspace $E$ of dimension at least $tm-Q$ of their linear combinations annihilates all those labels. For a fixed valid witness, change variables from $(u,x)$ to $(a,x)$ by the bijection of U3904 using correct answers. The indicators on success are the unit vectors indexed by $a$. Each annihilating combination $\lambda$ therefore imposes
$$
 \sum_j\lambda_{j,a_j}=b+\nu\cdot a+\gamma\cdot x+\eta\cdot (x_{j,a_j})_j
$$
with coefficients depending on $\lambda$ and the fixed parameters. The probability all equations hold equals the average over uniform $\lambda\in E$ of the expected sign of the discrepancy, by binary character orthogonality. This bounds success using the fixed witness from above. For each $\lambda$ average over uniform data first. In column $j$ with $\eta_j=1$ cancellation over data requires $\gamma_j$ to be precisely the selected unit vector, giving absolute expectation at most $1/m$. With $\eta_j=0$ the absolute expectation is at most the largest normalized Walsh coefficient of the sign table $(-1)^{\lambda_j}$. That maximum is at least $1/\sqrt m$ by Parseval. Independence thus bounds the absolute expectation by the product of the column maxima.

Generate $\lambda$ one column at a time. Conditional on the preceding columns each column is uniform on an affine space of fixed dimension $d_j$, and $\sum d_j=\dim E$. On an information set of $d_j$ coordinates the bits are fair and independent. For $d_j\ge J$, [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound give probability at most $2m e^{-d_j/8}\le1/2$ of distance less than $d_j/4$ from any affine truth table on this set. Otherwise the maximum normalized Walsh coefficient is at most $1-d_j/(2m)$, since both signs are included. Its conditional expectation is at most $1-d_j/(4m)$. Iterate these bounds, losing at most $tJ$ dimensions in small columns. Sum over witnesses and average over tapes and polarities. The proof permits dependence of the chosen witness on all data and every random bit.

## U3908. One input for all three tests

Take one checkpoint, possibly run-dependent. With the [U3891](multicut_mask.md) conventions count early polarity answers $h_0$, prefix-free restart bits $S$, late data answers $R$ and prefix-free checkpoint description $C_0$ (zero if fixed). Include all state needed to resume, kernel, addresses, timing, caches and any readable output. Each raw bit acquisition is of one type. Compute mixed functions from acquired bits. Assume irrevocable output for each designated $w_j$ or charge the readable state. Set $M=h_0+S+R+2C_0$. For any fixed YES core
$$
 \Pr[\text{success and }M\le t-g]\le W2^{-g/2}.
$$
Fix tape, raw addresses and one candidate witness. Restrict the event to successes using it, keeping the original uniform data and polarity measure. If $A$ labels are emitted early, forward replay given data sends the checkpoint, early polarity answers and missing labels. From the full $w$ recover $a$ and then $p$. Reverse replay given polarities sends checkpoint, restart state, late data answers and early labels. From the full $w$ recover $a$, hence all $t$ selected data bits. Send the remaining $tm-t$ bits in a fixed order. The decoders parse without extra delimiters by the checkpoint and restart codes, the finite clock and the simulated probe and output schedule. The two prefix lengths are $C_0+h_0+t-A$ and $C_0+S+R+A+tm-t$. Kraft and Cauchy-Schwarz give the bound for one witness, then sum. This single-cut proof avoids assuming the feedback indices are known at intermediate replay steps.

For any preselected list of $P$ implementations use the same input law for U3906, U3907 and the memory estimate. Bound $W$ by $2^s$. The sum over implementations of their probabilities of success within **any** applicable small budget is on some single input at most $P$ times the sum of the three bounds. This is averaging, with no independence of costs required. For fixed cores, take $\rho=1$. For the affine product law one obtains an input in its support. Require identical outputs on identical inputs and tapes within each simulation. For example take $P\le2N$, $d=\lceil 6\log_2 N\rceil$, $l=2d+2$, $v=h=d$ and
$$
 B=\left\lfloor tr+\log_2(1/\rho)-l-v-d-\log_2\left(\binom td(2m)^d\right)\right\rfloor ,
$$
$$
 Q=\lfloor tm-tJ-4m(s+d)\rfloor,\qquad g=2(s+d).
$$
For the polynomial parameters in U3904 these are eventually in range. Each of the four adaptive terms is at most $2^{-d}$, as are the static and memory bounds. The sum is below $1/N$ eventually. The three prices concern different features and are never added as work.

### Why recursive composition still fails to separate classes

Search the cores once, form their code, then evaluate the lookups in order. More generally, for any explicitly listed acyclic network of such lookups with previously computed bits as controls, evaluate each node once in topological order, retaining its answer. Even with shared descendants, the additional work is polynomial in the explicit network size, including scans, bit addressing and output. Imposing a cycle can invalidate unique extension. For instance the one-bit rule $a=w$, $w=x_a$ has no solution for $(x_0,x_1)=(1,0)$ and two for $(0,1)$. Such a change requires a fresh proof of the promise and recovery properties.

Under P equals NP the complete decision solver answers padded universal witness-prefix extension queries after polynomial reduction. This gives one deterministic search program. Put initialization, validation, bit-level memory access, reset and the fixed kernel into one clock $T(N)\ge N$. The unary-length generator writes $O(T^2)$ local tableau records of logarithmic address width in polynomial time, with shared tape pins and halting padding. Evaluation uses $O(T^2)$ updates and word traffic and two $O(T)$-word rows, plus $O(T^2\log T)$ bits if the whole description is retained. Charge construction and execution once each. The simulated kernel is already inside the tableau. Conversely polynomial uniform generation and evaluation give an algorithm. Small nonuniform circuits alone do not. No measured bound contradicts this simulation.

[Parity-tree direct sums](https://arxiv.org/abs/2412.06552) and [lifting to randomized parity trees](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2025.55) address different models. Our projected outputs can be affine and the chosen witness may vary. No transfer from a tree size bound to shared circuit size is assumed. The product test cannot exceed the information in its explicitly represented inputs by a superpolynomial factor. Neither oracle barrier is crossed.
