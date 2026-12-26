# A common unique-witness test for two-cut parity replay

26 December 2026 UTC. [Finite checks](check_crossing_context.js). A limitation on replacing a parity calculation by existential acceptance. No general lower bound on solving the test is claimed.

**Source.** Section 3 of [Williams, A Simpler Superlinear Circuit Lower Bound for Linear Space, Dec 13, 2026](https://people.csail.mit.edu/rrw/ai-findings/superlinear-circuits-simpler.pdf) splits crossing equalities across two different cuts. The author's note flags the manuscript as an AI artifact. We use only the elementary crossing identity and give a self-contained derivation below. No dependence on the main circuit claim. The positive rectangle observation is the usual equality fooling-set argument. The result below counts false tuples left even **after** all cancellations internal to each cut, and gives a common choice of external constraints for a menu of decompositions.

## U3830. A support bound after internal cancellation

All four strings $x,y,u,v$ have length $b\ge1$. Let $N=2^{2b}$ and let $E=[x=v][y=u]$. Over any field let

$$E=A(x,y;u,v)+C(x,u;y,v),$$

where the semicolons specify the matrix flattenings of ranks $r,s$ respectively. Allow completely arbitrary entries, including signed sums and cancellation. A length-$L$ binary label separating two local factors gives rank at most $2^L$ by summing their outer products. Internal cost and sharing within either side are unrestricted.

A pin $p=(a,d)$ selects the external condition

$$H_p=[x=a]\ \land\ ((y=d)\lor(u=d)).$$

There is exactly one solution to $H_p\land E$, namely $(a,d,d,a)$. The OR is an ordinary Boolean test evaluated once. The branches overlap. This context can also be implemented as the union of two tests using local pins.

Let $F(p)$ count distinct tuples satisfying $H_p$ with $E=0$ and $A,C$ **both nonzero**. Necessarily $A=-C$ there. For every integer $t\ge1$,

$$
 |\{p:F(p)<t\}|\ \le\ (r+s)t.
$$

**Proof.** In the row flattening put the columns in order $(u,v)=(d,a)$ indexed by $(a,d)$, and in the column flattening put $(y,v)=(d,a)$ in that order. Then each crossing solution is diagonal in both. At each pin assign its diagonal to one summand with nonzero diagonal entry, which exists because their sum is one. For an assigned row of $A$ every nonzero off-diagonal entry satisfies $x=a,y=d$ and violates $E$, hence contributes to $F(p)$. For $C$ the analogous conditions are $x=a,u=d$. Thus pins with $F(p)<t$ assigned to $A$ have rows of support at most $t$. Choose a row basis from just those rows. The union of its supports has size at most $rt$, contains the supports of every one of these rows and therefore contains all their distinct diagonal indices. The other assignment contributes at most $st$. This proof does not sum ranks across incompatible flattenings.

**Consequences.**

* For any fixed menu of $K$ decompositions with rank sums $M_i$, at least $N-t\sum_i M_i$ pins have $\ge t$ false tuples **for each** decomposition. The tuples need not be the same. This permits choosing a menu entry after seeing the pin. Fully pin-specific factors outside the charged menu are excluded. For exact decompositions chosen with independent coins the mean probability of fewer than $t$ false tuples over uniform pins is at most $t\,\mathbb E(r+s)/N$. The same averaging works for the sum of failure probabilities of several randomized implementations.
* Suppose an existential simulation accepts when either of the internally aggregated cut values is nonzero. Soundness on all tuples forces $r+s\ge N$ by $t=1$. With two $L$-bit labels this requires $L\ge 2b-1$. This is tight by partitioning the crossing solutions into equal halves and using a singleton rectangle per solution on its assigned cut. For ordinary positive covers without internal cancellation each accepting rectangle must itself be a singleton on the crossing relation. A zero-false-acceptance randomized simulation with diagonal completeness $c$ likewise needs expected rank sum at least $cN$, by counting accepted diagonals on each tape.
* For every pin with $F(p)>0$, add the veto excluding $(a,d,d,a)$. The exact relation now has no solution, but existential nonzero testing of either side still accepts. Both contexts are external to the fixed decomposition. With a pin-dependent redesign one can compare the tuple directly to the unique solution.
* The one-sided test is essential. A joint test of $A+C$ is exact. The result charges neither a necessary enumeration nor the size of a general circuit evaluating or comparing the two values.

### Explicit compression and finite example

Over the binary field one bit satisfies $E=F+G$ for $F=[x=y][u=v]$ and $G=[x\ne u][y\ne v]$. If $x=y$, $G$ removes the wrong equal pair. Otherwise $G$ tests the unique required pair. Expand the product across bits. Group terms having at most $\lfloor b/2\rfloor$ factors $G$ as $A$, and all others as $C$. On rows $F$ has rank one and on columns $G$ has rank one. Extend the respective nonzero first-side vector to a basis of four vectors by adding three coordinate vectors. Each tensor term uses non-cheap basis vectors only at the expensive positions. Thus

$$
 r\le\sum_{i=0}^{\lfloor b/2\rfloor}\binom bi3^i,\quad
 s\le\sum_{i=0}^{\lfloor(b-1)/2\rfloor}\binom bi3^i.
$$

Each sum is at most $2^b3^{b/2}\le 2^{1.8b}$. The coefficient of a fixed basis word is obtained by multiplying degree-one polynomials in an indeterminate marking expensive factors and summing coefficients up to the cutoff. This computes one label term in polynomial time. For a polynomial-size menu of decompositions satisfying the same rank bounds, $t=\lfloor 2^{b/5}/(4K)\rfloor$ works for at least half the pins once $t\ge1$.

For $b=8$, $a=d=0$, consider $x=y=0,u=v$ with $h$ ones in $u$. The aggregated row value is $\sum_{i\le4}\binom hi\bmod 2$, nonzero for $h=0,5,6,7,8$. This gives $56+28+8+1=93$ false tuples in this slice. Each also has aggregated column value one. There are no false tuples of the slice at weight zero. The [checker](check_crossing_context.js) independently evaluates the compressed factors, verifies all 4,368 four-string assignments for widths one through three, and tests the slice at width eight. The ranks are upper bounds, not necessarily minimal.

**Cancellation shortcut.** In the ungrouped expansion, on a fixed tuple, if any bit has neither local term the product vanishes. Otherwise when both are available at some bit, flipping the first such choice pairs the expansion terms without fixed points. When exactly one is available everywhere there is a unique term. Thus counting many false tuples cannot charge their individual inspection. This involution acts on the original expansion with access to the tuple. It does not automatically preserve the compressed cut or pair arbitrary network conversations.

## U3831. Same static input with masked verifier resource bounds

Use the verifier $H_p\land E$ with the four strings as its $w=4b$ witness bits. Choose a common pin as above before sampling banks. Apply [U3828](masked_verifier.md) with $R$ a multiple of eight at least four times the role span $L$ there. The lifted vector is unique for every bank pair. The crossing alternatives are **rejected proposals** for the logical witness. They are not solutions of the true masked verifier. The ambiguity result concerns use of the fixed crossing decomposition inside this verification. It does not require a solver to implement that decomposition.

For the same pin one can simultaneously test a fixed list of $J$ deterministic controllers with their faithful circuits, plus independent redesigned circuits as separate entries. Under the [U3824–25](shift_traffic.md) interfaces define

$$
 \eta=2^{-0.20R}+2^{-h},\qquad \rho=2^{-w}+2^{d_0-R}.
$$

For $h\ge1$ and integer $0\le d_0<R$, if $J(\eta+2\rho)<1$, there is one common bank pair on which every successful entry satisfies the applicable inequalities

$$
 w\le(\lfloor Q/q\rfloor+1)(S+h),\quad
 qw\le q(s_0+h)+\sum_{i=1}^Q(s_i+h),\qquad q=R/8,
$$

and exceeds $d_0$ in each applicable nonlinear count. The probe result requires raw first-bank bit acquisition, prefix-free complete restart state, all preprocessing and irrevocable labelled answers. Count aliases, kernel, addressing, copies and buffers as in [U3829](masked_verifier.md). The adaptive nonlinear model pays for ANDs and affine questions including dynamic control. The static model counts binary ANDs with affine gates free. No nonlinear bank advice. Full retention is allowed in both nonlinear counts. These are simultaneous constraints and are not added as separate physical expenses.

**Proof.** Fix the pin. The first shares of the $w$ free roles are compulsory shifted correlations on independent uniform banks. The probe exception is bounded by $\eta$ by the fixed-pin argument of U3829. Even an incorrect solver must get every such share right to succeed. For clarity, resolve each AND by querying an affine operand on the current path. The at most $2^{d_0}$ cheap leaves have affine answers. Expand equality with the masks in its $2^w$ signed parity characters. Zero frequency contributes at most $2^{-w}$ in total. Every nonempty parity has bilinear rank $R$ by the last selected shift, giving correlation at most $2^{-R}$ against any affine sign by averaging the first bank. An affine leaf indicator is a signed character expansion of absolute coefficient sum at most one, by expanding independent defining tests. Thus nonzero frequencies after normalization cost at most $2^{-R}$ per leaf. This gives $\rho$ for either nonlinear model. Union bound over the entries, with no independence assumption between implementations. For independent-of-input random tapes, averaging instead yields one bank pair with total exceptional tape probability at most $J(\eta+2\rho)$. This bounds cheap success only. For polynomial $J$, take $R=\Theta(b)$ for a linear-size pin verifier, $d_0=R/2$ and $h=\lceil\log_2 J\rceil+4$ at large lengths.

The fixed pin may also be conjoined with an arbitrary universal verifier on separate pins and witness bits. This preserves the original witnesses bijectively by appending the uniquely forced crossing. In this version apply U3829 at the fixed pin to the combined verifier. Its core circuit minimum is at least the original one by projection. Its parity-tree quantile is also at least the original one. Hence the static $R+C_{\rm core}$ lower bound and the single-controller simultaneous $R+D_{\delta,\rm core}$ and probe bounds survive. The hard core input in the latter claim may depend on the controller. No unique-witness promise is asserted for that version.

The [U3770](coupled_hidden.md) GCR-7 and OTR-4-v2 encoding checked in [U3811](robust_trace.md) and the [U3827](shift_feedback.md) embeddings expose the feedback bits by affine readout. For the prescribed labelled interface charge their literal delivery. The simple pin task alone has a direct solver writing $(a,d,d,a)$ and computing its shares in polynomial time. The universal variant adds only polynomial overhead above the original search solver by U3829. The [U3817](access_phases.md) uniform implementation still fits polynomial joint resources if such a solver exists. The exponential count is a limitation of replacing cancellation by existence at a fixed interface. It gives no superpolynomial running time, barrier bypass or separation.
