# Canonical source closure: affine coordinate bounds and exact clocks

December 11, 2026, Pacific Time.

[Complete 12-page PDF](https://chatgpt.com/library?file_id=libfile_faad7d1915088191badd4ba7e05ff2d1&account_id=personal) · [LaTeX, bibliography, complete audit programs, results, and branch notes](https://chatgpt.com/library?file_id=libfile_3321c121b3b0819191e40c6658d9d02d&account_id=personal).

**Status:** scoped mathematical results and a refined conditional closing criterion. Canonical coverage for the final admission at the required native cost remains unproved. No P versus NP separation is claimed.

# Result and relation to the existing proof

The strongest relevant existing argument combines the canonical complementary source, PACD/CO-SACL, with adaptive batched residual verification, ABRM. It separates the cost of constructing and authenticating a certificate from the cost of the residual UNSAT questions. The present work retains that structure and the original input scale. The source audit, existing index, and original statements were read before reusing their results. [1, 2, 3]

The contributions of this iteration have different logical status.

| Statement | Status and scope |
|:--|:--|
| A compact modular permutation can require exponentially many explicit affine coordinate bits, even after an arbitrary injective change of coordinates and a change of finite field. | Unconditional representation theorem. It is not an unrestricted computational lower bound. |
| The same permutation has exact modular jump certificates and a polynomial-time test of universal identity after a binary number of iterations. | Unconditional algorithms for the stated source family. |
| Equal polynomial exponents can suffice in the diagonal comparison when the complete native cost fits the source clock. | Application of the existing accepting-branch diagonal, with a refined cost criterion. |
| Supplying the source exponent as a unary input produces a coNEXP-complete language. | Unconditional classification of the uniform source. The resulting exclusion of fixed-PH compact certificates assumes P=NP. |
| These certificates cover the final admission's actual self-prefix below its source clock. | Unproved. This is the missing statement needed for closure. |

The new mathematical arguments are given in full below. They apply elementary algebra, standard completeness arguments, and the project's established diagonal. No priority claim is made for those general methods. Exact finite implementations check the constructions and accounting identities; they are not proof-assistant formalizations or asymptotic lower-bound experiments.

## Existing dependencies

Registry U0465 supplies the canonical complementary source and its positive-density self-prefix argument. U0341 and U0342 supply authenticated adaptive batch checking on one ordinary nondeterministic multitape machine. U0028 and its original manuscript already supply the stronger accepting-branch argument without a runtime bound on unsuccessful guesses. U0051 supplies exact matrix composition once shared dependencies have been retained. U1471 and U1472 require cold, source-scoped validation of reused proof ancestors. These results are reused, not relabeled as discoveries of this iteration. [1, 2, 4, 3]

The current source audit permits separately authenticated phase-dependent charts. The lower bound below deliberately concerns one fixed chart. Its modular repair is therefore compatible with the current framework and helps identify which certificate modes deserve inclusion.

# The canonical source and its exact closing condition

Fix an ordinary finite-alphabet multitape model and a prefix-free coding of its nondeterministic programs. On an external input $x$ of length $N$, parse its initial code $p$, requiring $|p|\le\lfloor\log_2N\rfloor$. For a positive integer source clock $H(N)$, define

$$
C_H(x)=1
\quad\Longleftrightarrow\quad
M_p(x)\text{ has no accepting branch within }H(N)\text{ native steps}.
$$

The simulated program receives the entire external $x$. Malformed inputs use the fixed convention of the source. All later cylinder arguments concern valid inputs, so that convention does not affect them. The usual fixed-exponent source has $H_0(N)=N^{d-1}$ for a fixed integer $d\ge3$.

An admission is sound if $L(A)\subseteq C_H$. Its code includes the actual source parsing, certificate acquisition, inference checks, hashing or exact-ID checks, and native implementation overhead. A valid proof must establish universal rejection of the actual source. A rejecting branch, or a certificate for an unrelated replacement program, is insufficient.

**Proposition 1, existing accepting-branch diagonal.** Let $A$ be any sound nondeterministic recognizer for $C_H$, and let $p_A$ be its code in the source's model. For every eligible $N$ and every $N$-bit $x$ beginning with $p_A$,

$$
C_H(x)=1,
\qquad
\text{every accepting branch of }A(x)\text{ takes more than }H(N)\text{ steps}.
\tag{1}
$$

**Proof.** An accepting branch within $H(N)$ would be observed by the source simulating precisely $A$ on precisely $x$, making $C_H(x)=0$. Soundness of that same acceptance would give $C_H(x)=1$. Hence no such branch exists. Its absence is exactly the definition of $C_H(x)=1$. Later accepting branches remain compatible with soundness. No bound on rejected, divergent, or unfinished guesses is required. This is the accepting-branch argument of U0028, specialized to the declared horizon. [4]

The cylinder has external density $2^{-|p_A|}$ at every eligible length. Completeness is unnecessary for (1). If completeness is also assumed, all accepting branches on this cylinder must exist only after the clock.

For closure, it would therefore suffice to prove, under the proposed collapse hypothesis, that the final sound admission has one authentic accepting computation within $H(N)$ on its own eligible prefix at an arbitrarily large length. The word *final* matters: adding a new template or repairing an old missed prefix changes the machine to which (1) applies. The existing audit already records this weakest coverage target. [3]

## The ABRM cost expression

Assume $NP=coNP$ and fix an actual ordinary nondeterministic Circuit-UNSAT verifier with running time $O(L^\gamma)$ for one fixed $\gamma\ge1$. Choose this verifier before choosing the source parameter $d$.

Let $Q$ include the entire cold certificate, input handling, preprocessing, source authentication, routing, local extraction, deterministic checks, and emitted residual lengths. Let $L_i$ be the explicit lengths of the remaining residual circuits. Existing batch verification gives one ordinary accepting run with

$$
t_A\le K\left(Q+\sum_iL_i^\gamma\right)
\log^b\left(N+Q+\sum_iL_i^\gamma+2\right),
\tag{2}
$$

for fixed implementation constants $K,b$. All residuals refer to the same committed source and certificate. Available unconditional structured checks can replace some collapse-based checks. [2]

If $\sum_iL_i\le Q$ and $L_{\max}=\max(1,L_1,\ldots,L_s)$, allowing an empty residual list, then

$$
\sum_iL_i^\gamma
\le L_{\max}^{\gamma-1}\sum_iL_i
\le QL_{\max}^{\gamma-1}.
\tag{3}
$$

Consequently bounds $Q\le N^{\alpha+o(1)}$ and $L_{\max}\le N^{\lambda+o(1)}$ give the familiar sufficient strict inequality

$$
\alpha+(\gamma-1)\lambda<d-1.
\tag{4}
$$

Inequality (4) is useful only together with the independent existence of source-valid certificates on enough actual external inputs. The algebra does not prove that existence.

# A compact modular source with large fixed affine lifts

The previous source audit excludes a universal same-dimension affine conjugacy by counting fixed points. We now allow extra coordinates, a larger finite field, and an arbitrary injective nonlinear encoding. Even with those freedoms, a compact source can force exponential coordinate size.

## Construction

For $k\ge1$, put $M=2^k-1$ and $S_k=\{0,\ldots,M\}^2$. Each state $(m,t)$ occupies $2k$ bits. Define

$$
F_k(m,t)=
\begin{cases}
(m,(t+1)\bmod m),&1\le m\le M,\quad 0\le t<m,\\
(m,t),&m=0\text{ or }t\ge m.
\end{cases}
\tag{5}
$$

Comparisons, increment, and a conditional reset implement one transition with a polynomial-size Boolean circuit. Its inverse decrements with a conditional wrap. General integer division is unnecessary for one transition.

For each $m\ge1$, the valid states form a cycle of length $m$. All invalid states are fixed. Therefore the order of the *whole permutation* is

$$
L_M=\operatorname{lcm}(1,2,\ldots,M).
\tag{6}
$$

This differs from an individual orbit length, which never exceeds $M$.

## An elementary lower bound on the order

Every binomial coefficient $\binom{M}{a}$ divides $L_M$. For a prime $p$, Legendre's factorial formula gives

$$
v_p\binom{M}{a}
=\sum_{j\ge1}
\left(
\left\lfloor\frac{M}{p^j}\right\rfloor
-\left\lfloor\frac{a}{p^j}\right\rfloor
-\left\lfloor\frac{M-a}{p^j}\right\rfloor
\right).
$$

Each summand is zero or one; terms vanish when $p^j>M$. This valuation is at most $\lfloor\log_pM\rfloor$, the exponent of $p$ in $L_M$. Since the $M+1$ binomial coefficients sum to $2^M$,

$$
L_M\ge\max_a\binom{M}{a}\ge\frac{2^M}{M+1}.
\tag{7}
$$

No assumption about the distribution of primes is needed.

## The fixed affine lift theorem

**Theorem 2.** Suppose $q$ is any prime power and an injective map $\phi:S_k\to\mathbb F_q^r$ satisfies

$$
\phi(F_k(s))=A\phi(s)+b\qquad\text{for every }s\in S_k,
\tag{8}
$$

with one fixed affine map. Then

$$
\boxed{r\log_2q\ge\log_2(L_M+1)>2^k-1-k.}
\tag{9}
$$

The chart may be nonlinear, nonuniform, or expensive to compute. The ambient matrix may be singular. The hypotheses are injectivity, one fixed chart, and validity on every possible source state.

**Proof.** The state $s_0=(0,0)$ is fixed. Set $\psi(s)=\phi(s)-\phi(s_0)$. Its fixed-point equation cancels the translation in (8), so

$$
\psi(F_k(s))=A\psi(s).
$$

On $W=\operatorname{span}\{\psi(s):s\in S_k\}$, the map $A$ permutes a spanning set. Its restriction $B$ is therefore invertible. Its order is exactly $L_M$: $B^{L_M}$ fixes every generator, while $B^e=I$ implies $F_k^e(s)=s$ for every state by injectivity.

Write $u=\dim W\le r$. Cayley-Hamilton implies that the algebra $\mathbb F_q[B]$ has dimension at most $u$ and at most $q^u$ elements. The $L_M$ distinct powers of the invertible $B$ are nonzero elements of this algebra. Hence $L_M\le q^u-1\le q^r-1$. Combining with (7) proves (9). The standard matrix-order fact also appears as Proposition 3.1 in Ghorpade, Hasan, and Kumari. [5]

If a verifier materializes the complete field-coordinate vector, its coordinate storage is

$$
r\lceil\log_2q\rceil>2^k-1-k.
\tag{10}
$$

This defeats a proposed guarantee of polynomially many explicit coordinate bits for every compact source, even with a variable field and extra coordinates.

## Why coordinate size is not general computational space

There is an exact succinct representation that must be retained as a control. Let $\phi(s)=e_s$, the one-hot vector indexed by $s$, in $\mathbb F_2^{2^{2k}}$. Define the permutation matrix by

$$
P_{u,v}=\mathbf1[u=F_k(v)].
$$

Then $P e_s=e_{F_k(s)}$. A coordinate accessor for $P$ has a polynomial-size description, and the current vector can be represented by the $2k$-bit name of its single nonzero coordinate. This respects (9), because the ambient dimension is huge, but avoids materializing that ambient space.

Thus (9) is a coordinate-dimension theorem. It does not lower-bound arbitrary symbolic description length, working space, or computation time. Nor does a large dimension turn an algorithm's polynomial *upper bound* in that dimension into a matching lower bound. Only an implementation that actually writes the full vector incurs the output and storage charge in (10).

# A constructive modular repair

The same family supports an exact shortcut for every binary horizon $H\ge0$:

$$
F_k^H(m,t)=
\begin{cases}
(m,(t+H)\bmod m),&1\le m,\quad t<m,\\
(m,t),&\text{otherwise}.
\end{cases}
\tag{11}
$$

Ordinary integer arithmetic evaluates this in polynomial bit time in $k+\operatorname{bitlength}(H)$. The source invariant is $t_j\equiv t_0+j\pmod m$, with $m$ unchanged and $0\le t_j<m$; invalid states remain fixed.

Time-dependent charts $\phi_j=F_k^{-j}$ obey

$$
\phi_{j+1}\circ F_k=\phi_j.
\tag{12}
$$

Their transformed transition is the identity on $2k$ binary coordinates. The charts vary with time, so they lie outside Theorem 2. Their transition identities must be authenticated; hash equality alone does not prove them.

## An exact universal property

**Theorem 3.** The statement $F_k^H=\mathrm{id}$ on *every* state is decidable in polynomial time in $k+\operatorname{bitlength}(H)$.

**Proof.** For $H=0$, return yes. For $H>0$, put $B=\operatorname{bitlength}(H)$. By (6), universal identity is equivalent to every $m\in\{1,\ldots,M\}$ dividing $H$. Test these divisibilities in increasing order, returning the state $(m,0)$ when a divisor test fails.

There are at most $2B+1$ tests before completion or failure. If $j=2B+1\le M$ and all these integers divided $H$, then $L_j$ would divide $H$. But (7) gives

$$
L_j\ge\frac{2^{2B+1}}{2B+2}
=\frac{2^{2B}}{B+1}\ge2^B>H,
$$

because $2^B\ge B+1$ for $B\ge1$. This is impossible. Each test has polynomial bit cost, and the state space is never expanded. No prime factorization is used.

The theorem concerns this particular universal endpoint identity. It does not make arbitrary universally quantified terminal predicates easy.

## A source-specific canonical cylinder

A fixed native machine can read its full input length $N$, set $k=\max(1,\lfloor N/4\rfloor)$, guess any state in $S_k$, retain a copy, apply $F_k$ followed by $F_k^{-1}$, and accept exactly if restoration fails. Every branch rejects. A conservative fixed-tape implementation uses $O(N^2)$ work.

For fixed $d\ge4$ and all sufficiently large $N$, its code is eligible and its full work fits the actual clock $N^{d-1}$. Every input in this fixed prefix cylinder is therefore in $C_d$. A mandatory common injective chart of the register state, independent of phase and representing the forward $F_k$ update on every register state, requires exponentially many explicit coordinate bits because all states are reachable after initialization. The modular inverse identity proves the same universal rejection compactly.

The qualification about phase is essential. On the two-phase configuration space, let $G(0,s)=(1,F_k(s))$ and $G(1,t)=(0,F_k^{-1}(t))$. The single global chart $\Psi(0,s)=(0,s)$ and $\Psi(1,t)=(1,F_k^{-1}(t))$ conjugates $G$ to $(b,s)\mapsto(b\mathbin{\oplus}1,s)$, which is affine on $2k+1$ bits. Thus the theorem does not lower-bound every global chart of the full phase-tagged computation.

The cylinder belongs to this particular source program, not the final admission machine's self-code. It is a valid source-level control and a constructive addition to the template vocabulary. It does not establish the coverage required in (1).

# Critical exponents and actual clock fit

The strict exponent condition (4) hides factors that matter at equality. For the unchanged source clock $H_0=N^{d-1}$, a full native accepting cost

$$
t_A(x,w)\le K\frac{N^{d-1}}{\log^\varepsilon N},\qquad\varepsilon>0,
\tag{13}
$$

eventually fits within the clock, despite having polynomial exponent $d-1$. If the native implementation adds a factor $\log^bN$, the underlying saving must exceed that factor. An unspecified $N^{d-1+o(1)}$ bound is insufficient: its hidden factor may grow, shrink, or remain constant.

No arbitrary constant-factor speedup is assumed. Such results depend on the tape and alphabet conventions, as the literature on models without linear speedup illustrates. [7]

## A slightly longer source

Define the integer-valued factor and clock

$$
g(N)=2^{\lfloor\sqrt{\lfloor\log_2N\rfloor}\rfloor},
\qquad H_+(N)=N^{d-1}g(N).
\tag{14}
$$

For every fixed $b\ge0$ and $\varepsilon>0$,

$$
\log^bN=o(g(N)),\qquad g(N)=o(N^\varepsilon).
$$

With the project's polylogarithmic native interpretation overhead, the modified source still runs in $N^{d-1+o(1)}\subseteq O(N^d)$ for fixed $d$, and its no-acceptance language $C_+$ remains in coNP.

Suppose certificates are authenticated for this *longer* source, with explicit bounds

$$
Q\le K_QN^\alpha\log^{b_Q}N,
\qquad L_{\max}\le K_LN^\lambda\log^{b_L}N,
\qquad\sum_iL_i\le Q.
$$

Equations (2) and (3) then show that

$$
\boxed{\alpha+(\gamma-1)\lambda\le d-1}
\tag{15}
$$

is sufficient for eventual clock fit. The factor $g$ absorbs fixed polylogarithmic losses, allowing equality.

This is a conditional criterion, not a completed separation. The new clock changes the language: proving no acceptance up to $H_0$ does not prove no acceptance up to $H_+$. Existing certificates cannot simply be relabeled. Bounds with arbitrary $N^{o(1)}$ overhead do not suffice either, since $N^{d-1}g(N)^2$ has that exponent but exceeds $H_+$.

# The cost of extending a horizon

To expose dependence hidden by exponent notation, assume a bound on complete native work that holds uniformly over the relevant source horizons:

$$
B(N,H)\le K N^aH^\rho\log^b(NH+2).
\tag{16}
$$

Put $h=d-1$. On the longer horizon,

$$
\frac{B(N,H_+)}{H_+}
\le K' N^{a+(\rho-1)h}g(N)^{\rho-1}\log^bN.
\tag{17}
$$

At the critical equality $a+\rho h=h$, this becomes

$$
\boxed{\frac{B(N,H_+)}{H_+}
\le K'g(N)^{\rho-1}\log^bN.}
\tag{18}
$$

If $\rho<1$, the right side tends to zero. If $\rho=1$, extending the horizon supplies no saving through this factor. A superlinear horizon factor makes the ratio worse in (17); with $a\ge0$, it cannot satisfy the critical equality in the first place.

These statements concern the usefulness of an upper-bound envelope. Failure of an envelope to prove clock fit is not a lower bound on the actual computation. A different certificate or a sharper analysis might be cheaper.

If the intermediate cost is $W\le N^aH^\rho$ but its native implementation only satisfies $t\le K W^r\operatorname{polylog}(NH)$, then the ratio retains the polynomial factor $N^{ra+(r\rho-1)h}$ and the horizon factor $g^{r\rho-1}$. At the native critical equality $r(a+\rho h)=h$, the polynomial factor cancels and the beneficial condition is $r\rho<1$. Away from that equality both factors must be included. A field-operation calculation cannot silently set $r=1$.

For ABRM bounds

$$
Q\le N^{a_Q}H^{\rho_Q}\operatorname{polylog}(NH),
\qquad
L_{\max}\le N^{a_L}H^{\rho_L}\operatorname{polylog}(NH),
$$

the collapse-sensitive product has

$$
a=a_Q+(\gamma-1)a_L,
\qquad
\boxed{\rho=\rho_Q+(\gamma-1)\rho_L.}
\tag{19}
$$

Equation (19) is the concrete target for recursive summary and policy-compression proposals: preserve the source semantics while bounding both the complete certificate work and the largest residual's dependence on the source horizon.

For illustration only, take $h=7$, $\gamma=2$, $Q\le N^2H^{3/7}$, and $L_{\max}\le H^{2/7}$. Then $QL_{\max}\le N^2H^{5/7}$. At $H_0=N^7$ its exponent is exactly seven. At $H_+=N^7g$, its ratio to the clock is $g^{-2/7}$ before fixed logarithmic factors, which therefore vanish in the limit. No universal source compiler satisfying these illustrative bounds has been constructed.

# What PH collapse supplies, and what it does not

## Bounded canonical selection

**Proposition 4.** Let $R(x,s)$ lie in a fixed level of PH and let $p$ be a fixed polynomial. Under $P=NP$, one can return the shortest $s$ with $|s|\le p(|x|)$ satisfying $R$, breaking ties lexicographically, or report that none exists, in polynomial time.

**Proof.** Bounded existential extension of a witness prefix remains in a fixed PH level. Under collapse, decide whether a witness of length at most a proposed cap exists, find the minimum length, and then ask whether each successive zero-extended prefix has a valid completion of that exact length. There are $O(\log p(N)+p(N))$ queries.

This supplies canonical selection after a relation and size bound have been specified. It does not supply existence of the desired source certificate. It also gives no favorable exponent automatically. If the output cap is $N^b$, $b\ge1$, and the prefix-query algorithm costs $O((N+|v|)^c)$, a conservative total bound is $O(N^{b(c+1)})$. ABRM can instead guess a certificate, but must still pay its length and verification cost.

The classical Cook-Reckhow equivalence similarly says that $NP=coNP$ supplies some polynomially bounded propositional proof system. It does not guarantee short proofs in a chosen affine or signed representation, or a small exponent when the formula itself describes an expanded computation. [6]

## Making the source exponent an input

Define

$$
U=\{1^d\#x:d\ge3\text{ and }C_d(x)=1\}.
\tag{20}
$$

Its input length is $m=d+1+|x|$. This differs from fixing $d$ before $N$ tends to infinity.

**Theorem 5.** The language $U$ is coNEXP-complete under polynomial-time many-one reductions. A tagged restriction to syntactically deterministic programs is EXPTIME-complete. In particular, $U\notin P$ unconditionally.

**Membership.** On a valid input, the complement has an accepting computation witness of length at most

$$
N^{d-1}\le m^m=2^{O(m\log m)}.
$$

Universal interpretation and clock maintenance add only polynomial overhead in that time. Thus the complement is in NEXP; deterministic programs give the analogous EXPTIME membership.

**Hardness.** For $L\in coNEXP$, fix a nondeterministic decider for its complement. A fixed wrapper with code $p$ reads a self-delimiting payload $y$ from the entire external input $x$, ignores padding, and simulates that decider. There is a fixed integer $r$ such that all branches, including parsing, finish in $2^{(n+r)^r}$ steps on an $n$-bit payload.

Construct $x_y$ with that code, the payload, and enough constant padding to ensure $N_y\ge\max(2^{|p|},n+2)$. The constant depends on the fixed reduction, not on $n$. Then the actual logarithmic prefix cap holds and $|x_y|=O(n+1)$. Set $d_y=(n+r)^r+2$. Its unary encoding has polynomial length, and

$$
N_y^{d_y-1}>2^{(n+r)^r}.
$$

Every wrapper branch halts before the actual source clock. Hence

$$
y\in L\quad\Longleftrightarrow\quad1^{d_y}\#x_y\in U.
$$

For an arbitrary EXPTIME language, use a deterministic decider for its complement in the same construction. This proves EXPTIME-hardness of the deterministic restriction. The deterministic time hierarchy gives $P\subsetneq EXPTIME$, so $U\notin P$. [8]

**Corollary 6.** Assuming $P=NP$, there is no fixed polynomial $q$ and fixed relation $R\in PH$ with

$$
z\in U\quad\Longleftrightarrow\quad
\exists s\ (|s|\le q(|z|)\ \land\ R(z,s))
\tag{21}
$$

for every compact input $z$.

Indeed, the right side belongs to PH, and under the hypothesis belongs to P, contradicting Theorem 5. This is a conditional nonexistence conclusion. It is not an unconditional assertion that $U\notin PH$.

For each *fixed* $d$, collapse may still give a polynomial-time algorithm whose degree depends on $d$. Exchanging that statement for one fixed-degree algorithm handling every input $d$ would put $U$ in P. This identifies the exact quantifier change that a uniform clock-compression proposal must avoid.

## Configuration width and growing alternation

An ordinary $H$-step source can use $H$ cells. For a binary horizon, a full configuration can therefore contain exponentially many bits relative to the compact input. A polynomial-size local transition description does not make the full configuration polynomially short.

If configurations are separately restricted to polynomial width, exponential-horizon reachability instead has the familiar PSPACE characterization. Likewise, midpoint recursion can reduce a horizon while introducing a number of alternating levels that grows with its binary length. A collapse of every fixed PH level does not turn growing alternation depth into a fixed level; the classical identity $AP=PSPACE$ makes the distinction explicit. [9]

# Resource correction and the attempted final composition

The general polynomial time-space product bound used here is the golden-ratio bound $TS=\Omega(n^{\varphi-\varepsilon})$ for every fixed $\varepsilon>0$, in the paper's model. The $2\cos(\pi/7)$ threshold concerns subpolynomial-space SAT algorithms and must not be substituted for that general product exponent. These bounds require the appropriate time and space guarantees for the same algorithm. [10]

The attempted composition now has a precise outcome. Modular and time-dependent templates enlarge the source-specific classes with exact certificates. The fixed-chart theorem explains why a global explicit affine normal form cannot provide universal coverage. PH collapse can choose bounded certificates canonically once they exist, but does not prove that the chosen dictionary covers the final canonical source. The exact-clock analysis weakens the numerical target, but extending the clock also changes the source obligations.

The remaining theorem must apply to the final source-bound admission after all modes and repairs are included. After fixing the actual collapse verifier and a suitable $d$, it must establish a valid certificate on the final self-prefix, with every cold source and parent obligation paid, at a native cost within the declared source horizon. A useful sufficient bound is (4), or (13) on the unchanged source, or (15) with explicitly controlled logarithms and authenticated coverage for the longer source. None of those existence statements is proved in this iteration.

# Verification and reproducibility

Two self-contained Python programs use only the standard library. Both were executed again after mathematical review; the runs completed successfully. The complete scripts, output JSON, this manuscript, bibliography, and the longer branch notes are supplied with the source package.

| Exact finite control | Checks or scope | Result |
|:--|:--|:--|
| Modular jump versus expanded iteration | 10,040 comparisons | Passed |
| Time-dependent chart identity | 2,040 comparisons | Passed |
| Universal identity versus all states | 414 comparisons | Passed |
| Binomial coefficients divide the lcm | 527 checks | Passed |
| Matrix-order bound | All invertible matrices at $(q,r)=(2,1),(2,2),(2,3),(3,1),(3,2)$ | Passed |
| Residual moment inequality | 19,525 integer controls | Passed |
| Horizon and native-cost substitution | 1,944 exact controls, including 43 critical cases | Passed |
| Illustrative critical envelope | 400 exact controls | Passed |
| Invalid inference controls | Five, including omitted native overhead and unrestricted hidden factors | Rejected as intended |

A symbolic-state control uses $k=1000$ and $H=2^{64}$. The universal identity test returns a counterexample after testing modulus three, without expanding the $2^{2000}$ states. This checks the stated modular algorithm, not a hard-SAT benchmark.

The suites do not implement the native universal PACD interpreter, test every possible source, establish canonical coverage, or prove a complexity-class separation. The asymptotic results rest on the written mathematical arguments. The complete source package records these limits beside its results.

# References

1. P versus NP research program. [Polarity-Aligned Cylinder Diagonalization](https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), original source for U0465.
2. P versus NP research program. [Adaptive Batched Residual-Moment Admission](https://github.com/j15marti/pvsnp/blob/11dad8f080bdb8573de5a53f83233577020bfeb0/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md), original source for U0341 and U0342.
3. P versus NP research program. [Canonical Source Guarantees for Affine and Nonlinear Hash Summaries](https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_canonical_source_hash_bridge.md).
4. P versus NP research program. [Certifying a Safe Program Prefix; Authenticating Succinct Computation Tableaux](https://chatgpt.com/library?file_id=libfile_bb24725bda588191b16eeb4044274a6a&account_id=personal), original source for U0027 through U0029. The uniform unary-exponent classification below is a specific encoding variant of the bounded-source classifications in U0029.
5. Ghorpade SR, Hasan SU, Kumari M. [Primitive Polynomials, Singer Cycles, and Word-Oriented Linear Feedback Shift Registers](https://www.math.iitb.ac.in/~srg/preprints/GSM2.pdf). Author manuscript, March 28, 2010, Proposition 3.1.
6. Cook SA, Reckhow RA. [The Relative Efficiency of Propositional Proof Systems](https://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf). Journal of Symbolic Logic. 1979;44(1):36-50. DOI: 10.2307/2273702.
7. Ben-Amram AM, Christensen NH, Simonsen JG. [Computational Models with No Linear Speedup](https://cjtcs.cs.uchicago.edu/articles/2012/7/cj12-07.pdf). Chicago Journal of Theoretical Computer Science. 2012, Article 7. DOI: 10.4086/cjtcs.2012.007.
8. Hartmanis J, Stearns RE. [On the Computational Complexity of Algorithms](https://www3.risc.jku.at/people/schreine/courses/compcomp/HartmanisStearns1965.pdf). Transactions of the American Mathematical Society. 1965;117:285-306.
9. Chandra AK, Kozen DC, Stockmeyer LJ. [Alternation](https://research.ibm.com/publications/alternation). Journal of the ACM. 1981;28(1):114-133. DOI: 10.1145/322234.322243.
10. Williams R. [Alternation-Trading Proofs, Linear Programming, and Lower Bounds](https://people.csail.mit.edu/rrw/automated-lbs.pdf). Author manuscript, Theorem 4.11 and Section 4.5.
