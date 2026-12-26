# What the last bank bit forces

26 December 2026 UTC. [Finite checks](check_last_bank.py). Unconditional results in the specified models, with no claim of priority or class separation.

## Decision and search

Use exactly [U3851–U3854](scalar_query.md). All signal arithmetic is binary. For a polynomially balanced verifier $V$, let $L(x)$ mean existence, and let $R(x,t,b)$ mean existence with $t\cdot w=b$. Assume at least one YES core input at the length considered. Use fixed-width witnesses with explicit padding. Write
$$
 F=R(x,t,b+Q),\qquad Q=J^\top B(z)(A*P).
$$
Here $A,P,J$ have lengths $n,m,k$ with $2\le m\le n$, $c=n+m-1$, and the product is unwrapped binary polynomial multiplication. The $k$ by $c$ matrix $B$ is a fixed injective linear map of $s$ physical bits. Search on every core YES pin returns a valid $w$ and $t\cdot w+Q$, without the input $b$. A fixed layout is part of the circuit specification. $M$ denotes minimum binary AND count with free affine gates and arbitrary cancellation, sharing, retention and redesign.

For the NP-complete version take the [U3828](masked_verifier.md) padded universal verifier with unary time and witness bounds and reject malformed encodings. Zero controls and $t=b=0$ recover $L$ and the query is polynomial-time verifiable. For the coupled GCR-7 and OTR-4-v2 representation compute every nontrivial layout form **inside** the verifier using XOR gates. Only the raw pins are copied. Use [U3844](shared_feedback.md) shifts on $A,J^\top B$ and the U3851 final parity check. In the [U3811](robust_trace.md) frame the binary signal parts, gate truth tables, mandatory singles and compatibility edges from [U3842](feedback_cost.md) force one consistent assignment. Conversely any such assignment supplies the clique and required sums. Physical input aliases remain affine at fixed length. Thus the lower bounds apply by wiring to the corresponding general decision circuits. The compiled graph can be much longer than the raw instance. The original existence test without the parity check ignores these banks.

## U3855. Stop elimination with one free bit

For a nonzero physical direction $h$ let $\Delta=B(h)$ and define
$$
 g_h(J,A,P)=J^\top\Delta(A*P).
$$
Let $e_h$ be the codimension of the space of periods of $g_h$ (directions with identically zero difference). Then
$$
 M(F)\ \ge\ \max\left\{s+M(R),\quad
 s-1+\min_{h\ne0}\left\lceil(1+e_h)/2\right\rceil\right\}.
$$
Use $s\ge1$. For search the same bounds hold with $M(R)$ replaced by the minimum core witness cost. The two terms are alternatives, not independent charges.

**Proof.** The first bound is U3852. For the second, restrict to a YES pin and $t=b=0$ (omit $b$ for search). The required scalar is $1+Q$ or $Q$. Apply the U3851 operand substitutions through exactly $s-1$ bank pivots. At each step set the first surviving bank-dependent operand to zero, solve for one bank bit and delete its AND. Earlier gates are bank-independent at that step. Substitutions give a control-dependent offset and a fixed injective linear direction map. The procedure cannot stop early since then the residual output would have fixed affine bank slope, whereas every nonzero bank direction has nonconstant slope. Indeed a nonzero entry of $\Delta$ is detected by unit $J,A,P$, and $J=0$ gives zero.

The remaining scalar has the form
$$
 H(u,v)=a(u)+v\,g_h(u),\qquad u=(J,A,P),
$$
for one fixed $h\ne0$ and a single bit $v$. The offset $a$ is completely unrestricted. Every translation $(d,\epsilon)$ giving a constant difference of $H$ must have $d$ a period of $g_h$, by comparing the coefficients of $v$. For each $d$ at most one $\epsilon$ works, since a translation of $v$ alone gives a nonconstant difference. Hence the space of constant-difference directions has codimension at least $1+e_h$.

Expand each operand of the remaining $l$ ANDs as an affine function of the raw input and earlier AND labels. A direction annihilating the $2l$ raw linear parts preserves all labels by induction and changes the scalar only by a constant. Thus $2l\ge1+e_h$. This uses the actual residual gates even when their outputs have arbitrary fanout. Compare [U3514](../latex/F30_selectable_restrictions_2026-12-21/F30.tex) for slope elimination and [Braulov et al., Lemma 3.3](https://arxiv.org/abs/2612.22834) for the two-operand count. No directional disperser assumption is used.

**Evaluating the bound.** For a trilinear form the period space is the product of the three individual contraction kernels. The three bidegrees in a difference are distinct, so all three contractions must vanish. Conversely that suffices by multilinearity. The $J$ contraction has rank $\operatorname{rank}\Delta$ because the products span all columns. If $\operatorname{rank}\Delta\ge n$ then both other contractions have full rank. Indeed for fixed nonzero $A$, the products with all $P$ span dimension $m$ and cannot fit inside a kernel of dimension at most $m-1$. Interchange $A,P$ for the other contraction. Thus
$$
 e_h=\operatorname{rank}\Delta+n+m
 \quad\text{when }\operatorname{rank}\Delta\ge n .
$$

**Uniform high-rank layouts.** Set $k=c$ and identify $c$ bits with an element of a field of order $2^c$. Take $s=ac$, $1\le a\le m$. Use as $B(z)$ the matrix of
$$
 y\longmapsto \sum_{i=0}^{a-1}z_i y^{2^i}
$$
in a fixed binary basis, with independent field elements $z_i$. These are the classical [Gabidulin linearized-polynomial maps](https://mathworld.wolfram.com/GabidulinCode.html). The matrix entries are linear in the physical bits. For a nonzero coefficient tuple the root bound gives kernel dimension at most $a-1$, proving injectivity and minimum rank at least $c-a+1\ge n$. Consequently
$$
 M(F)\ge s+\max\{M(R),\, c+1-\lceil a/2\rceil\}.
$$
For a direct uniform construction choose $c$ a power of two, $m=c/2$, $n=m+1$. Start with binary arithmetic, trace-one element 1, and double by adjoining a root $u$ of $u^2+u+\theta$ for the current trace-one element $\theta$. The map $x\mapsto x^2+x$ has trace zero, so the polynomial is irreducible. The relative trace of $u$ is one, making $\theta u$ the next absolute trace-one element. The tower basis begins with one. Construct matrices by evaluating on basis elements using polynomially many bit operations. The schedules can round up to powers of two. No table of advice is required.

## U3856. Shared controls and exact composition tests

First take $a=1$ in U3855. For the scalar slice above, even with the last-bit estimate, one more gate can be forced. This uses the [U3272 Walsh denominator argument](https://github.com/j15marti/pvsnp/blob/836c7457d3ee6ed548218c91945cc779cccd1831/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-17_075613Z_adaptive_gate_field_trace_affine_retention.md). For clarity, a normalized Walsh coefficient of the sign of a function with $l$ ANDs has denominator dividing $2^l$. Eliminate AND labels backwards in the character expansion using
$$
 (-1)^{uv}=(1+(-1)^u+(-1)^v-(-1)^{u+v})/2 .
$$
Each final affine character has integral mean.

Averaging $(-1)^Q$ over $J$ gives the probability that $z=0$, $A=0$ or $P=0$, since neither polynomial nor field multiplication has zero divisors. Of the $2^{c+n+m}$ triples, exactly $(2^c-1)(2^n-1)(2^m-1)$ avoid that event, an odd number. The denominator in lowest terms is $2^{2c+1}$. Thus the scalar slice costs at least $2c+1$ ANDs. For the same parameter lengths and stacked rank $c$, the layout with $B_{i0}=z_i$ and all other entries zero costs at most $c+2$ on this slice by computing $(J\cdot z)A_0P_0$. This gives two explicit uniform layouts. U3852 obtained a larger gap by nonconstructive counting. It does not reach a superlinear bound.

More generally let $h_R$ be the largest log base two denominator in lowest terms among nonzero normalized sign coefficients of $R$ using the $b$ frequency one. Such a coefficient exists since $R$ depends on $b$. Changing variables $b'=b+Q$ multiplies any such coefficient at zero bank and control frequencies by the mean sign of $Q$. Hence
$$
 M(F)\ge 2c+1+h_R.
$$
For several independent masks XORed into the same request, the increments $2c_i+1$ add by independence. This is a bound in terms of $h_R$, which can be much smaller than $M(R)$.

**Direct-sum test suggested by the external review.** For disjoint nonaffine quadratic Boolean bits $q_i$ of polar ranks $2r_i$, the exact cost of their XOR is $\sum_i r_i$. This is the classical [Mirwald–Schnorr quadratic case](https://doi.org/10.1016/0304-3975(92)90235-8). The costs of returning all bits together are identical by taking their XOR for free. More generally a quadratic bit is affine plus $r_i$ products on independent linear coordinates by symplectic elimination. Its sign has a coefficient of magnitude $2^{-r_i}$ at a nonzero frequency, by the two-bit character transform of AND and the affine shift of frequencies.

For any outer bit $f$ with nonzero full-set sign coefficient of denominator $2^h$, the cost of $f(q_1,\ldots,q_l)$ is at least $\sum r_i+h$. Expand the outer sign in characters and take a nonzero frequency as above in each block. Every proper subset vanishes on some block, so only the full-set term survives. In particular AND and OR cost **exactly** $\sum r_i+l-1$, by their full-set coefficient and the matching circuit. XOR of independently enabled terms $u_i q_i$ costs exactly $\sum (r_i+1)$: each fresh enable bit halves the chosen coefficient and costs one gate. This last argument applies on the product of the chosen frequencies, using zero frequency at the enables. Repeated inputs invalidate the product argument. Even two equal terms cancel under XOR. No general direct-sum principle for arbitrary circuits is invoked.

## U3857. Keep almost all the one-sided success

The earlier U3853 transfer went from $p$ to $p/2$. Here we charge a tunable number of gates. Assume both YES and NO core pins at this length. Use an input-independent mixture of static circuits, cost the maximum AND count, and impose zero acceptance on every NO instance. Since the domain at one length is finite, almost every tape is simultaneously sound. We will restrict $t=0$, so the correct decision is
$$
 L(x)[b+\lambda\cdot z=0],
$$
where $\lambda$ is the control-dependent slope of $Q$ on $z$. Choose any input-independent law of the controls. Fix an integer $1\le d\le s$, and let $\delta$ bound the probability of $(1,\lambda)$ lying in **any** fixed subspace of dimension at most $d$ in the dual of the augmented bank $(b,z)$. Write $M^+_p$ for the minimum maximum AND count for one-sided acceptance at least $p$ on each YES input. Then for $p>\delta$,
$$
 \boxed{M^+_p(F)\ge d+M^+_{p-\delta}(L).}
$$

**Random elimination.** Freeze a tape and perform [U3853](scalar_query.md) random operand deletion on the augmented bank, not just $z$. Stop at $d$ deletions or when no AND sees the remaining variables. At each step solve the first available bank-dependent operand to a fair bit. Replace the gate by zero or the other operand. Use purely syntactic pivot choices. Keep every control and core pin symbolic. The residual parametrization is
$$
 (b,z)=o(x,\text{controls})+Tv .
$$
The direction $T$ and the number of deletions depend only on the circuit and replies. The offset uses only inputs and earlier surviving labels that see no residual variable. Each pivot halves the remaining space. Thus for each fixed core and controls the path probabilities are exactly the volumes of disjoint uniform-bank fibers, including when the process stops early. A path is bad if $(1,\lambda)T=0$. The annihilator of the direction has dimension at most $d$, so the joint probability of bad paths under independent replies and controls is at most $\delta$.

**Conditioning.** Sample controls, then a uniform augmented bank satisfying $b+\lambda\cdot z=0$. For each fixed $x$ the mean acceptance on this experiment is at least $p$ when $L(x)=1$. On every good path exactly half the original fiber satisfies this equation, so the path probability in this experiment is precisely its original probability. Individual bad paths can change weight, but the good paths have precisely the same total probability. By subtraction the bad paths also have the same total probability, so they account for at most $\delta$ of successful mass. This argument never assumes that the bank origin is independent of the core.

A good path stopping early has output affine in $v$ with fixed slope. On a NO core it is zero on the entire fiber, so the fixed slope vanishes. On every YES core half of this fiber is still NO by the parity test. Thus the constant-in-$v$ decision on the fiber must also be zero. No successful mass is lost by discarding these early paths.

**Building the core circuit.** Sample the original tapes, fair replies and controls independently. Output zero on bad or early paths. On every remaining path solve the single nonconstant affine constraint for one residual bit and fill the others with independent coins. With controls now fixed, this last substitution uses only free affine operations on earlier labels and inputs. It cannot create a cycle: each offset label was processed before the corresponding pivot and is independent of all remaining free bits. The other gates are still available. This gives exactly the good-path contribution in the conditioned experiment, with at least $d$ gates removed. Soundness on NO is automatic. The positive success bound also ensures that the original maximum cost is at least $d$. One can further condition the construction on good paths only, independent of the core input. For actual bad mass $e\le\delta$ this yields at least $(p-e)/(1-e)\ge(p-\delta)/(1-\delta)$ success in the nonuniform mixture model. If supplied a uniform tape circuit, syntactic elimination and the substituted descriptions take polynomial construction time. This does not assert saving the same number of gates in a single coin-input implementation of the constructor.

**Explicit schedules.**

* For the $a=1$ field layout choose $A=P=e_0$ and $J$ uniform. Since the basis starts with one, $Q=J\cdot z$ and $(1,\lambda)=(1,J)$. A $d$-space contains at most $2^{d-1}$ such points. Thus for $0\le l<c$ and $p>2^{-l-1}$ the bound is
$$
 M^+_p(F)\ge c-l+M^+_{p-2^{-l-1}}(L).
$$
This particular randomized bound uses an inner-product slice. It also applies to a cheap layout with that slice. It is distinct from the deterministic control cost.

* For the original $k$ independent rows, $s=kc$, take independent uniform $A,P,J$. Choose integers $1\le h\le k$, $1\le r\le m$, and
$$
 d=kc-(h-1)c-(k-h+1)(r-1).
$$
Use $d\ge1$. A target $d$-space either misses first coordinate one entirely or cuts out slope constraints of codimension at least $s-d+1$ in matrix coordinates. Write $W$ for a space of that many independent linear checks. With $W_J=\{J^\top D:D\in W\}$, selectors with $\dim W_J<r$ span at most $k-h$ dimensions: otherwise project on $k-h+1$ independent such selectors and complete to a basis, giving total dimension at most $(k-h+1)(r-1)+(h-1)c$. Bad selectors therefore have mass at most $2^{-h}$. On other selectors use $r$ independent prescribed pairings with $A*P$. By [U3833](masked_diagonals.md) and [U3835](hankel_space.md), via [Dwivedi and Grinberg](https://arxiv.org/abs/2109.05415), the probability is at most
$$
 \beta_m(r)=2^{-m}+\sum_{i=0}^{m-1}2^{-i-1}\min(1,2^{2i-r}).
$$
Indeed each nonempty character has bias $2^{-\operatorname{rank}H}$ for its Hankel matrix, and at most $2^{2i}$ matrices have rank at most $i<m$. Take $\delta=2^{-h}+(1-2^{-h})\beta_m(r)$. At $n=m=k=N$ and $h=\lceil\log_2 N\rceil$, $r=2h$ for sufficiently large $N$, this saves $kc-O(N\log N)$ gates with $O(1/N)$ success loss.

* **Exact preservation under a path restriction.** If the union over almost all tapes and paths of their bad control sets misses a common control choice, use that choice and obtain $p$ itself. For instance fewer than $2^{c-d+1}$ distinct annihilators suffice on the uniform field slice by union bound. This is a size result. Finding the choice is separate. Arbitrary redesign does not guarantee a small union. An abstract family of subspaces can cover all slopes if one takes the lines generated by every $(1,J)$, so the individual measure estimate alone does not justify the union step.

For search, ordinary bank pivots suffice. On the field slice, stop at $d$ or exhaustion. A path stopping before $d$ has fixed output slope on the free coordinates. Its agreement probability over $J$ is at most $2^{-(c-d+1)}$, so success averaged over $J,z$ is at most $(1+2^{-(c-d+1)})/2$. For $p$ above this cap, discard early paths and condition on the others as in U3853. Indeed early status is independent of the core input and controls. For every YES core the average on the remaining paths must therefore be at least $p$. Fix controls and free coordinates as part of the random tape and return only the core witness. Writing $G_p$ for minimum maximum AND cost of the indicated randomized search task, this yields $G_p\ge S_p+d$ for core witness cost $S_p$. In particular $d=c-1$ works at two-thirds. Conditioning gives no efficient sampler guarantee.

## U3858. One input charges both controls and data

On that same $a=1$ slice take $J=z=\mathbf 1$, a YES core, $t=0$, $b=c\bmod 2$. This is YES, and flipping any of the $2c$ bits of $J,z$ alone changes it to NO. Literal input access therefore needs $2c$ acquisitions on this single YES input for exact computation, at least $2cp$ in expectation for one-sided success $p$, or $2c(2p-1)$ for two-sided success $p\ge1/2$. Couple identical tapes across each neighbor as in [U3854](scalar_query.md). Count all copies and precomputation. A wide read is charged for delivered bits. Free nonlinear summaries are excluded. The decision circuit bound concerns capacity at this length, not gate activity on this particular input.

## Limits and reverse construction

Even arbitrarily many identical fixed masks in one XOR can cancel in pairs. More generally every polynomially generated layout here can be computed directly above an $R$ solver: form the field matrices by linear wiring, multiply by $J$ and the convolution using polynomially many gates, and feed the adjusted bit to the solver. Computing one column at a time or retaining the whole matrix both suffice. The field matrix and its wiring cannot be charged as independent hard problems. A single uniform solver and fixed polynomial-overhead kernel have the [U3817](access_phases.md) length-only simulation with identical tape behavior, polynomial construction and execution, initialization, address size, reset, peak space and traffic. No second execution is charged for the simulated program. The size lower bounds allow arbitrary nonuniform redesign. Neither simultaneous resources nor direct-sum tests give a violation of every polynomial budget. There is no nonrelativizing or nonalgebrizing separation here.
