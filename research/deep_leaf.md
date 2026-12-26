# Keeping the whole verifier after gate deletion

26 December 2026. [Finite checks](check_deep_leaf.py). Unconditional results for specified Boolean functions and circuit costs. No class separation or priority claim.

## Setting and encoding check

Use [U3851](scalar_query.md) and [U3855–U3858](last_bank.md) with at least one YES core input at the length studied. Work over the binary field. Put
$$
 L(x)=[\exists w\,V(x,w)],\quad
 R(x,t,b)=[\exists w\, (V(x,w)\land t\cdot w=b)],\quad
 F=R(x,t,b+Q),\qquad Q=J^\top B(z)(A*P).
$$
Here $n\ge m\ge2$, $c=n+m-1$, and $*$ is unwrapped binary polynomial multiplication of lengths $n,m$. In the one-coefficient field layout, $z,J$ have length $c$ and $B(z)$ multiplies by $z$ in the field of order $2^c$ in a basis starting with one. The U3855 doubling construction is uniform for $c$ a power of two. Take sizes polynomial in the core length and a fixed layout per length. Search on a core YES input, with no $b$ supplied, returns any valid $w$ and $y=t\cdot w+Q$. Write $S$ for minimum cost of returning just a valid core witness, $G$ for the augmented task and $M$ for decision cost. Count binary AND gates with affine wiring free. All minima allow unrestricted fanout, cancellation and independent redesign.

For NP-completeness use [U3828](masked_verifier.md) with a machine description, instance, unary time and witness bounds, canonical padding and rejection of malformed strings. Every NP verifier has polynomial bounds to supply. A witness verifies the parity test in polynomial time and zero masks with $t=b=0$ recover the core. In the coupled GCR-7 and OTR-4-v2 encoding of [U3811](robust_trace.md), implement the layout and parity with internal gates. The [U3844](shared_feedback.md) equations give $X_{ij}=A_iD_j$ upon expansion for $D=J^\top B(z)$, including the controlled diagonals. The products determine their sums and hence the controls for each witness. Use direct gates for small endpoints. In [U3842](feedback_cost.md), $p$ binary parts, $a$ four-option parts and $2a$ singleton parts give $p+3a$ parts on $2(p+3a)$ vertices. Pad to even part count. With equally many mandatory outside singles, a target clique must pick one per part and every outside single. Compatibility, truth tables and pin edits enforce exactly the signal equations, and a satisfying valuation supplies a clique and the required adjacent sums. Raw pins enter by affine copies only. Thus the decision bounds transfer by wiring, and search bounds apply where the specified answers are exposed by affine readout. The frame length can be much larger. The parity test is essential to making acceptance depend on the mask.

## U3859. A deep branch with the entire core left over

Partition inputs into retained pins $u$ and removable bits $v$. Suppose one fixed retained setting forces an output bit $f(v)$ for every $v$. Let $g$ be the largest reduced denominator exponent of any nonzero normalized Walsh coefficient of $(-1)^f$. Then some sequence of at least $g$ operand deletions is valid **symbolically for every retained setting**. If a specialization of the retained pins makes a required core output independent of $v$, or makes a projection of every valid answer solve the core for every $v$, then
$$
 \text{original cost}\ \ge\ g+\text{minimum core cost}.
$$
The testing setting and the recovery specialization can differ. The specialization must expose the whole core with affine wiring. For a relation the projection must work for every legal core input and all substituted removable bits.

**Proof.** Following [U3829](masked_verifier.md) for symbolic gate removal, use the two possible replies at each [U3853](scalar_query.md) pivot. Write each AND operand as an affine expression in raw pins and earlier AND labels. At the first AND seeing a free removable coordinate, solve such an operand to zero or one for that coordinate. Delete the AND, substituting zero or its other operand. Earlier labels used in the substitution do not see any remaining free coordinate. This avoids cycles, including under reuse. Choose pivots by syntax with $u$ symbolic. Each path of depth $d$ leaves a graph $v=o(u)+Tw$ of codimension $d$ in each fixed fiber, with $T$ injective and independent of the retained values. The two children partition the fiber equally. Stop when no AND sees a free coordinate.

At the testing setting every leaf output is affine in $w$. Multiplying its sign by any input character still gives an affine sign on that leaf. Its contribution to the normalized coefficient is zero or $\pm2^{-d}$. Hence the maximum depth is at least $g$. This is the affine-leaf version of the [parity decision tree granularity bound](https://arxiv.org/abs/1810.08668). The additional point here is that we can use the same replies on the recovery specialization while keeping its core pins symbolic. Fix leftover free coordinates to zero and project the answer. The resulting circuit uses at most the original cost minus the chosen depth. This proves the claim.

One supplied path is cheap to process. Finding a deep path by enumerating the tree may be exponential. This is a size bound and does not assume a uniform path finder. For a randomized circuit a deep branch might be extremely rare and need not be correct.

## U3860. Additive control cost for the original field layout

For the one-coefficient layout,
$$
 \boxed{M(F)\ge M(R)+c+n,\qquad G\ge S+2c+1.}
$$

**Decision.** Remove $(z,J,A)$ together. Keep $P$ symbolic. Test at a YES pin, $t=b=0$, $P=e_0$. The output is $1+Q$. Averaging the sign of $Q$ over $J$ gives the probability that $z=0$ or $A=0$, since both multiplications preserve nonzero products. This probability is
$$
 \frac{2^{c+n}-(2^c-1)(2^n-1)}{2^{c+n}} .
$$
The numerator is odd. Recover the **unrestricted** $R(x,t,b)$ by setting $P=0$ after the deletions. Even a substituted $z$ depending on $x,t,b$ cannot affect recovery.

**Search.** Remove all four blocks. Test the $y$ output at a YES pin and $t=0$. The U3856 sign mean has denominator $2^{c+n+m}=2^{2c+1}$ because the nonzero triples number $(2^c-1)(2^n-1)(2^m-1)$. Every answer projects to a valid core witness irrespective of the mask, so recovery needs no spare block. The lower bound is relative to witness-only $S$. It does not charge a second computation of the witness parity.

**Boundary tests.** In decision the previous bounds $c+M(R)$ and $2c+1+h_R$ still apply. The new term improves the first by $n$ and beats the second when $M(R)-h_R>m$. In particular the full conjectured increment $2c+1$ follows if $h_R=M(R)$, but the new decision argument alone falls short by $m$. A variant $R(x,t,b+eQ)$ with one additional input bit $e$ gets the full $2c+1$ by testing at one and recovering at zero. That variant changes the language. For the original problem the implication from an arbitrary deep leaf to recovery without a reset fails in general: at $t=0$ a wrong request rejects even a YES input.

For several independent masks XORed into one request, the respective increments sum by multiplication of the nonzero sign means and simultaneous reset or projection. For repeated identical masks cancellation defeats such a sum. A direct circuit computes the convolution, field product and dot product with at most $nm+c^2+c$ ANDs above $M(R)$ by bilinearity. Search also charges the witness parity. The new additions cannot force superpolynomial growth by this construction alone.

## U3861. A two-sided threshold and a counterexample

Use the [U3857](last_bank.md) model of input-independent mixtures of static circuits, cost the maximum AND count. Here $M^{\pm}_p$ requires probability of correctness at least $p$ on every input of either answer. Use the field layout on $A=P=e_0$ with uniform $J$. For $1\le d\le c$ put $\delta=2^{d-1-c}$. If $\eta=3p-2-2\delta>0$ then
$$
 M^{\pm}_p(F)\ \ge\ d+M^{\pm}_{1/2+\eta/4}(L).
$$
This is a positive-advantage transfer above two thirds. It does not preserve the original success rate.

**Proof.** Set $t=0$. The target is $L(x)[b+J\cdot z=0]$. For each tape pivot on $(b,z)$ with independent fair replies, stopping at $d$ deletions or exhaustion. Keep $J,x$ symbolic. On a path with $i$ deletions write the augmented bank as $o(x,J)+Tv$ with fixed direction matrix $T$ of codimension $i$. In a uniform bank the probability of this path is $2^{-i}$ for every $x,J$. Put $\sigma=(1,J)$. Bad paths have $\sigma T=0$. The annihilator contains at most $2^{i-1}$ vectors with first bit one (zero for $i=0$), so bad mass averaged over paths and selectors is at most $\delta$. When sampling a uniform bank conditioned on parity $j$ for $j=0,1$, each good path has unchanged probability, since exactly half its fiber qualifies. Therefore total bad mass is unchanged separately in both experiments.

For each $x$ let $a_j$ be acceptance in experiment $j$. On YES, $a_0-a_1\ge 2p-1$. Bad paths contribute at most $\delta$ to this difference. Good early paths have affine output with a fixed slope $\rho$ on $v$. Their two averages agree unless $\rho=\sigma T$, by character orthogonality. At $i<d$ the preimage of $\rho$ is an affine $i$-flat containing at most $2^i$ possibilities for $\sigma$, so this contribution is at most another $\delta$. It follows that the good paths of depth $d$ contribute at least $\alpha=2p-1-2\delta$ to $a_0$ on YES. On NO they contribute at most $\beta=1-p$.

Sample the original tape, replies and selector. Output zero unless the path is good and reaches $d$. Otherwise choose a uniform residual point of parity zero by solving one residual bit after fixing the other bits. As in U3857 the offset uses only already available labels independent of the free bits. This samples precisely that contribution using $d$ fewer gates. Positive $\alpha$ ensures the budget is at least $d$. With probability one half use this test and otherwise return an independent bit of mean $1-(\alpha+\beta)/2$. Success on both sides is at least $1/2+(\alpha-\beta)/4$. This argument uses mixtures and asserts no coin-input constructor savings.

**Why near-preservation at two thirds fails in general.** Consider the verifier with sole possible witness $0$ and core $L$ the inner product of two $r$-bit vectors, where $r=nm+c^2+c$. This is a particular polynomial verifier, not the full universal language. Then $F=L\land[b=Q]$. Choose uniformly among returning $L$, returning $[b=Q]$, and returning zero. Every input is answered correctly with probability at least $2/3$, with maximum cost at most $r$. This uses the allowed arbitrary mixture weights.

For $L$ itself every affine sign correlates under uniform inputs by absolute value $2^{-r}$, by averaging over one vector, as in the affine test in [U3831](crossing_context.md). The sign of an $l$-AND circuit has character expansion of coefficient absolute sum at most $2^l$ by the backwards AND identity in U3856. Indeed expanding a character in the last label doubles the sum at most, then iterate. Thus uniform success is at most $(1+2^{l-r})/2$ even after mixing. At any $p'>5/8$ the core needs at least $r-1$ ANDs. So a claimed universal transfer of $d\ge2$ gates at that success would require at least $r+1$, a contradiction. In particular $c\ge8$, $d=c-4$ gives $p'=2/3-\delta>5/8$. This refutes the direct two-sided analogue of U3857 for arbitrary cores. The mixture accepts some NO inputs and does not challenge the one-sided theorem.

## U3862. What the core denominator measures

Let $D=|x|$, $q=|w|$ and $H_x$ be the affine hull of the valid witnesses, empty on NO. On nonempty hulls let $r_x$ be their dimension. For binary frequencies $\xi,u$ the normalized sign coefficient of the parity request is
$$
 \widehat{(-1)^R}(\xi,u,1)
 =-2^{-D}\sum_{x:\ u\in H_x}(-1)^{\xi\cdot x}2^{-r_x}.
$$
Indeed the difference of the two sign values divided by two vanishes if neither or both parities occur. For a nonempty hull $w_0+U$ and $t\in U^\perp$ it equals $-(-1)^{t\cdot w_0}$. Averaging against the $u$ character of $t$ proves the formula.

Consequently $h_R\le D+\max_x r_x\le D+q$, taking the maximum over nonempty hulls. Equality at $D+q$ holds precisely when **an odd number of inputs have full-dimensional witness hulls**. Multiply the formula by $2^{D+q}$ and reduce modulo two. The only terms surviving have $r_x=q$ and those hulls contain every $u$. At the opposite extreme, unique witnesses only give $r_x=0$, hence $h_R\le D$ for an unambiguous verifier.

The maximum can be forced by formatting. Give inputs a two-bit prefix and witnesses a tag bit. On prefix 00 require witness tag zero and the original verifier on the suffixes. On input consisting entirely of ones accept only the all-ones witness. On prefix 01 with all-zero payload accept every witness. Reject otherwise. Require at least one payload bit and one witness bit including its tag. Exactly one input has a full-dimensional hull. This polynomial encoding retains the original language by restriction and attains the cap even for an easy base verifier. Thus even saturation need not reveal any hardness of solving the embedded problems.

## U3863. Sensitivity on all raw data coordinates

Use that tagged format with the distinguished input all ones. Fix the following explicit change of the field layout, using coordinate zero as the constant term. For $J=(j_0,j')$ set
$$
 s=j_0+\sum_i j'_i,\qquad TJ=(s,j'+s\mathbf1).
$$
The map is invertible by recovering $j'$ and then $j_0$. Replace $B(z)$ by $T^\top B(z)$, computing the changed wiring internally. This preserves AND costs in both directions by affine substitution. It changes the physical sensitivity test.

Take the all-ones distinguished core, $t=0$, $b=1$, and $J,z,A,P$ all unit vectors at index zero in their respective lengths. Then $TJ=\mathbf1$, $Q=1$, and the answer is YES. Any single core flip rejects since the two other accepting formats require at least two flips from all ones. Flipping any witness-mask bit changes the parity of the sole all-ones witness. Flipping $b$ reverses the test. Flipping any coordinate of $J$ changes $s$. Flipping any coordinate of $z,A,P$ adds one basis vector before pairing with $\mathbf1$ because the other factors equal one. Thus all
$$
 D+q+1+3c+1
$$
raw bits are sensitive, counting $D,q$ in the final tagged format and excluding fixed headers. This is one YES input of an explicitly modified representation. The construction preserves U3862's odd full-hull property.

By [U3858](last_bank.md), literal access requires every such bit on this input, or expected fractions at least $p$ one-sided and $2p-1$ two-sided by coupling each neighbor on identical tapes. Count initialization, preprocessing and copies. A wide acquisition pays for delivered bits. This does not force a second acquisition under retention or activity of every circuit gate on this input.

## Scope of the four tracks

A uniform solver covers all valid inputs and rejects malformed decision encodings. Conversely a P decision solver for the universal language finds a full accepting witness on YES by solving polynomially many witness-prefix extension instances. This uses NP membership of extension and a clock on all inputs. The augmented search answer also projects to a core witness. No one particular output among several valid answers is required.

For the same implementation use [U3817](access_phases.md), with padded time $T$ including the fixed kernel. Unroll local configuration updates into $O(T^2)$ gates, generate $O(T^2)$ records of $O(\log T)$ bits in polynomial time, and evaluate with two rows of $O(T)$ words, polynomial initialization and reset, logarithmic addressing and $O(T^2)$ word traffic. Feed the identical bounded tape for identical outputs. Count each physical action once. Building and evaluating a polynomial-time uniform polynomial-size family conversely takes polynomial time. Independently redesigned families need not have that builder. The circuit bounds concern capacity and the probe count concerns one execution. Multiplying them would need a further argument. No bound here violates every fixed polynomial or establishes either barrier crossing.
