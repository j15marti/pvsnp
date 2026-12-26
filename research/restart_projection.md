# Output rank under redesign and a deterministic joint input for memory and circuit tests

26 December 2026 UTC. [Finite controls](check_restart_projection.js). All linear algebra is binary. These are scoped unconditional results. No unrestricted separation or priority claim.

## Common setting

Fix a YES core of the [U3828 verifier](masked_verifier.md). Every choice of two banks $A,B$ of lengths $R,R+L-1$ gives a YES instance. Use [U3832](masked_diagonals.md) with the full witness readout, including the [U3827](shift_feedback.md) embedding in the [U3770](coupled_hidden.md) GCR-7 and OTR-4-v2 frame with [U3811](robust_trace.md) checks. For the auxiliary OTR-5 version use the binary positions specified in [U3838](tape_projection.md). The $w$ free roles have $w$ distinct first shares
$$
 y_j=\sum_{i=0}^{R-1} A_i B_{i+j},\qquad j\in J\subseteq [0,L-1].
$$
They are individual designated bits up to fixed complementation. The complete $D=2R-2+L-a$ independent bilinear readouts of U3832 also include outer shifts, where $a$ is the number of NAND roles. The decision bit alone has no such obligations.

## U3840. Exact effect of redesign on the rank test

Write the candidate's full output as $Y$, with affine extraction $f=EY+e$ of the $D$ readouts. The matrix $E$ has full row rank: otherwise some nonzero combination would be constant on all proposals, contradicting the independent bilinear parts of the valid answers on the full bank cube. Take a right inverse $H$. Include polynomially many independent random bits $r$ as additional inputs, with no conditioning on branch predicates. Compare circuits on the whole cube of $(A,B,r)$ with the core fixed.

1. Let $m$ be the dimension of the span of the coordinates of $f$ modulo affine functions of $(A,B,r)$. The minimum possible U3838 formal AND coefficient rank over equivalent XOR-AND circuits is exactly $m$.
2. Let $m_0$ use the quotient by affine functions of $(A,B)$ alone. The minimum possible U3839 joint AND and tape coefficient rank is exactly $m_0$.
3. Each minimum is attainable without more ANDs and with only polynomial additional affine wiring. In contrast, there is a uniform transformation attaining both full formal ranks $D$ with at most $2D$ extra ANDs, even for a constant wrong proposal.

**Proof.** In the two quotients, expanding the affine wiring shows respectively that the formal AND matrix $M$ and joint matrix $[M\ J_r]$ have rank at least the claimed dimension. Choose basis coordinates of $f$ in the desired quotient. Express all other coordinates as linear combinations of them plus permitted affine functions. Call the resulting circuit $f'$. It uses the basis coordinates of the original readout, so its formal coefficient rank in the selected convention is at most the basis size. Replace the entire output by
$$
 Y'=(I+HE)Y+H(f'+e).
$$
The function $Y'=Y$ on every input and tape. On formal expansion $EY'+e=f'$ because $EH=I$. This proves attainability separately for each minimum. The basis and affine corrections need not be efficiently discoverable from the given circuit.

For padding, take raw inputs $x,y$ and fresh formal gates $g_i=x y$, $h_i=x(y+1)$ for each $i$. Put $z_i=g_i+h_i+x=0$ and return $Y+Hz$. In the readout each fresh gate pair supplies a unit column. The method adds at most two ANDs per row, preserves every bit and tape, and works with uniform generation by Gaussian elimination. Even distinct products may be used with different raw pairs per row on the masked family. More economically, if the old AND rank is $D-t$, use only $t$ pairs and in place of the identity columns take a basis of a complement of the old column space. This costs $2t$ extra ANDs, with complement found by elimination. One can similarly just complete the joint rank. Simplification can undo the padding. This is precisely why raw formal rank cannot be forced deficient for **every** polynomial redesign. For a correct full readout both intrinsic ranks are themselves $D$. Compare the vector multiplicative complexity setting of [Find and Boyar](https://arxiv.org/abs/1407.6169).

**Complexity of the repair.** Given an arbitrary proposal circuit, testing $m<D$ is coNP-complete, already without coins. The same holds for $m_0$ in this case. For membership in the complement, subtract from each coordinate its affine interpolation at zero and the unit vectors. Full dimension has a certificate of $D$ input points giving an invertible residual evaluation matrix. For hardness take a Boolean formula $\phi(z)$, two fresh bits $u,v$, and enough extra independent inputs for $D-1$ distinct squarefree degree-two monomials avoiding $u,v$. Use these monomials followed by $uv\phi(z)$ as the proposed readout. One may choose polynomially large $R$ since $D=O(R)$ and the number of available monomials grows quadratically. An affine right inverse realizes any such proposed readout. If $\phi$ is unsatisfiable the final coordinate vanishes. Otherwise its mixed difference in $u,v$ is the nonzero function $\phi$, while all other coordinates and affine corrections have zero such difference. The dimension is then full. This is a reduction from UNSAT for **arbitrary proposals**, with no correctness promise. It supplies no hardness conclusion under the hypothesis P=NP.

**Working backward from P=NP.** In fact an NP oracle suffices to perform the normalization uniformly. Form the vector $g$ of interpolation residuals, retaining the tape dependencies for the second quotient by interpolating only at tape zero and using only bank unit vectors. Starting with the zero subspace, ask if some input has $g$ outside the current span. This is an NP question by direct evaluation and elimination. If yes, find such an input by prefix queries and enlarge the span. After at most $D$ enlargements, row reduction gives all linear relations on the residual functions and hence a basis of coordinate functions. The affine corrections are obtained from the interpolation values. Under P=NP this is polynomial in the explicit description and input length. Thus intrinsic normalization itself provides no contradiction even when constructor work is charged.

A stronger countercontrol is the readout $F+c$ with $F$ the true bilinear vector and $c$ a fixed nonzero vector. Both intrinsic dimensions are full, yet this proposal fails everywhere. It is polynomially computable by direct scans. A test using only these ranks can thus overlook even universal failure.

## U3841. One deterministic input for two tests, without listing every memory path

[U3838](tape_projection.md) obtained deterministic bit fixing for the circuit event and separate sampling for the joint memory event. Here a deterministic algorithm meets both tests using an extra restriction on short portions of the memory computation. This applies even to a memory controller with no formal circuit deficiency.

### Assumptions

* Let $Z(A,B)$ be the U3838 sum of tape consistency probabilities for $P$ selected circuit paths with $d$ independent eliminated directions per path. It bounds their aggregate listed success, is nonnegative and has mean at most $b=P\beta_R(d)$. Its conditional means under partial bank assignments cost $2^d$ times a polynomial. Permit $P=0$ and $Z=b=0$. When applied to the same solver, require the circuit and controller descriptions to agree on every input and tape, with listed paths interpreted as in U3838.
* Use $K$ clocked memory controllers in the [U3824](shift_traffic.md) raw-probe interface. All aliases of $A$ count, $B$ may be read freely for this memory test. Require the $w$ designated bits once each in fixed order, possibly a different prescribed permutation for each controller. On any successful run this emission order is respected. All resumable state including positions, kernel, clock, current emission index, buffers and coin indices has a prefix-free code per controller. The initial state and states just after each acquisition are covered. The same code determines continuation from the same input and tape wherever it is used. No free timing channel. Retained writable output counts as state.
* For each possible code of length $s$ the next $k=s+h$ required labels are fixed by the code, with $h\ge1$ an integer. Ignore codes with fewer than $k$ labels left. Denote the largest relevant $k$ by $k_*$. For each fixed $B$ we must be able to enumerate the codes and construct the following acyclic branching programs efficiently. From each forced code simulate until $k$ designated bits are emitted, halt or just before the $(q+1)$st further acquisition, whichever comes first, with $q=R/8$. Reject mislabelled outputs. Treat the first $k$ predictions as a leaf label, using a special symbol for incompletion. Accumulating labels can cost $2^{O(k_*)}$ in size. Unreachable restart codes may be included.
* Once $B$ has been fixed, the local programs query bits of $A$ and the independent tape. They must be syntactically read-once on each root-to-leaf path, or admit the bounded overlap expansion below. The input order may depend on previous answers. Rereads across portions of a run are unrestricted. The number of different complete computation paths may be exponential.

Let $\mathcal H$ be the union of the nonempty subsets of the possible next-label lists across these codes. It suffices to use all contiguous lists of lengths through $k_*$ in the prescribed orders, independent of $B$. Define
$$
 \Delta=|\mathcal H|2^{-R}\sum_{i=0}^q {R\choose i}.
$$
Assume $b+\Delta<1$. In particular this holds for small $b$ and sufficiently large $R$ since $|\mathcal H|\le 2^w-1$ and $w\le R/4$.

### Conclusion

One can deterministically construct the same YES input for which
$$
 Z(A,B)+\sum_{\ell=1}^{K}
 \Pr_r[\text{controller }\ell\text{ succeeds and violates either bound below}]
 \le b+\Delta+K2^{-h}.
$$
The bounds, for each actual run with $Q$ first-bank acquisitions, complete state lengths $s_i$ before the run and just after acquisition $i$, and $S=\max_i s_i$, are
$$
 w\le(\lfloor Q/q\rfloor+1)(S+h),\qquad
 qw\le q(s_0+h)+\sum_{i=1}^Q(s_i+h).
$$
For deterministic controllers and total upper bound below one, every successful one obeys both bounds. In particular $Q\ge q(w/(S+h)-1)$, of order at least $R^2/\log N$ if $w=\Theta(R)$ and $S+h=O(\log N)$, in the bank parameter. Here $N$ is total serialized length. No quadratic bound in the GCR serialization is asserted.

### Construction

**First fix $B$.** To $\mathbb E_A Z$ add the count of subsets $U\in\mathcal H$ for which the length-$R$ row $v_U(i)=\sum_{j\in U}B_{i+j}$ has weight at most $q$. For each subset the row is uniform by its largest shift. After fixing the first $m$ bits of $B$ in increasing order, the first $\max(0,\min(R,m-\max U))$ row bits are known. The remaining row is uniform conditional on this prefix, since each new equation introduces a fresh last bit. Thus the conditional mean of the count is computable by binomial tails, adjusting for the weight already fixed. Choose each bit to avoid increasing the sum. At completion the integral count must be zero and $\mathbb E_A Z\le b+\Delta$. Only the required sums need have large weight.

**Now fix $A$.** For each restart code include in an estimator the probability over its original tape of completing all $k$ correct predictions in its forced simulation. Never condition on reaching that code. With $A$ uniform the mean of this term is at most $2^{-k}$: fix the tape and leaf, so at most $q$ raw positions are fixed. Every nonzero combination on the required labels has support larger than $q$, leaving full row rank on the unseen columns. Hence the target vector is still uniform. Kraft's inequality sums these terms to at most $2^{-h}$ per controller. The estimator also includes $Z$.

For efficient conditional means under any partial $A$ assignment, enumerate the $2^k$ binary characters of the equality between the predicted and true bits. For a character indexed by $U$, weight each complete leaf by the sign of its predicted parity, and incomplete leaves by zero. Multiply by the parity sign on the corresponding raw row $v_U$ (zero for the empty row means the sign is one). This is a weighted branching program evaluation. Each free queried bit has probabilities $1/2,1/2$ and fixed bits have point masses. Multiply the branch weight by the sign of that bit's contribution. Coins have no sign factor.

For clarity, let the support of a node be the union of variable indices queried anywhere below it, including at the node. A child can omit variables queried in its sibling. Include for each such skipped variable in the parent support, except the parent query itself, its independent mean sign. Similarly include signs for variables absent at the root. At leaves use the prediction weight above. By syntactic read-once, the parent variable is absent from either child support. Induction therefore evaluates the exact expected sign once per node, even with shared descendants. Divide the character sum by $2^k$. This calculation uses no conditional independence assumption about the actual entry state. Choose each bit of $A$ to keep the combined conditional expectation from increasing.

**From forced simulations to the actual run.** If a successful run violates either inequality, some restart emitted at least $s+h$ correct designated bits within $q$ further acquisitions. Indeed, otherwise partition after each $q$ probes for the first inequality. For the second, use all $q$ partitions with initial lengths $1,\ldots,q$ and subsequent intervals of length $q$, shortening the final interval. Attach outputs after a probe and before the next probe to the earlier interval. The initial code is used at most $q$ times and each positive restart index at most once across these partitions. This gives the displayed bounds, including $Q=0$. The forced estimator covers every violating successful run by a union bound, with no extra factor for time, and adding $Z$ requires no independence. One acquisition is counted once on the physical run.

**Overlap and complexity.** At each node let the set of variables queried on some path strictly before it intersected with those queried on some path from it onward have size at most $f$. Expand by storing for each such variable its previous value or the symbol unseen. A repeated query takes the stored branch, still charging the original raw acquisition. Discard values once absent from the future. This gives at most $3^f$ copies per node and a syntactically read-once program after deterministic transitions are contracted. The syntactic past/future definition ensures no forgotten query can recur. The bound applies jointly to raw and coin variables. With $d,k_*,f=O(\log N)$, polynomial portfolios and polynomial code enumeration and program generation, the entire algorithm takes polynomial time, since $|\mathcal H|\le Kw k_* 2^{k_*}$, conditional probabilities have polynomial bit length and the two stages use only polynomially many bit choices. The controller's actual computation and the adversary's construction are distinct costs.

The programming restriction is substantive. For instance unrestricted repeated reads can evaluate a CNF by rescan and emit a constant prediction precisely on satisfying inputs. For fixed $B$ with a nonzero target row, reserving one independent first-bank coordinate in that row outside the CNF variables makes the single correct-emission probability equal to half the satisfying fraction. This example concerns unrestricted portions with enough probes for the rescan, using a larger bank if needed. Thus exact conditional counting by this route can already encode counting satisfying assignments.

### Limits

The [U3829 upper bound](masked_verifier.md) permits retaining the whole first bank once and computing all shifts in polynomial time given a core solver. The [U3817 simulation](access_phases.md) still handles identical inputs and tapes with polynomial construction, kernel, storage and traffic. U3841 does not force a deficit in U3840, and the latter explains why the literal proposed universal deficit cannot be used. These arguments establish neither a superpolynomial lower bound nor a nonrelativizing or nonalgebrizing separation.

For context see [Beame and Kornerup](https://arxiv.org/abs/2301.05680) on cumulative memory and [Chen, Jin, Santhanam and Williams](https://arxiv.org/abs/2203.14379) on constructive separations. No result of those papers is required for the bit-fixing argument.
