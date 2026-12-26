# Finding one masked input against a portfolio without enumerating random tapes

26 December 2026 UTC. [Finite checks](check_tape_projection.js). All sums of bits and matrix operations use the binary field. Probabilities and estimator sums use the rationals. These are unconditional results for specified representations. No class separation or priority claim.

## Scope and inputs

Use the [U3828 verifier lift](masked_verifier.md), the [U3832 readouts and U3833 rank count](masked_diagonals.md), and [U3835–U3836](hankel_space.md). Pick any fixed YES core pin string $x$, with no need to know a witness. For an explicit planted instance one can take a verifier checking equality to a prescribed string. Every setting of the $R$ and $c=R+L-1$ independent input bits $A,B$ gives a YES instance. All physical inputs are constants or literal aliases after fixing the pins. In this note $N$ is the serialized length, fixed before varying the banks.

In the [U3770 combined GCR-7 and OTR-4-v2 frame](coupled_hidden.md) with [U3811 checks](robust_trace.md) and [U3827 embedding](shift_feedback.md), read the signal mask wires. Alternatively use the [U3821 OTR-5](OTR-5.tex) binary copy roles with their fixed position encoding. At a role having two fixed possible starts, a bit on which their binary indices differ gives the value up to complementation. Use the full witness interface. Every successful answer exposes by fixed affine readout the same vector
$$
 F(A,B)=(A^\top H_i B)_{1\le i\le D},\qquad D=2R-2+L-a,
$$
with $a$ NAND roles and independent Toeplitz matrices $H_i$. The two serializations need not coincide. No such readout is assumed for the decision bit, a projected core witness, or an arbitrary compact description of a solution.

Our input also includes explicit Boolean computations with free affine operations, binary ANDs, and independent fair coin **input wires** $r$. Each computation can be a shared DAG or have explicit terminal paths with frozen binary branch replies. Freeze replies, never coin values. Include memory, indirect addressing, preprocessing, branch selection and output conversion in the model. They must be represented by the stated operations or charged branches. Input-dependent access to coin positions must likewise be implemented. One can enumerate the stopping paths of a clocked controller with at most $b$ charged binary questions in $2^{O(b)}$ times the per-path description cost, given an efficient symbolic unrolling. Infeasible paths may be included. Ignore explicitly timed-out runs. If paths beyond a cutoff are omitted, all conclusions concern success on the included paths only. This model distinguishes a circuit acting on coin pins from a black-box distribution of circuits given by a possibly expensive map from tapes to descriptions.

## U3838. Deterministic construction with a certificate on all tape probabilities

Let $P\ge1$ count the listed paths over the entire portfolio, treating a static circuit as one path. Choose $1\le d\le D$. Suppose every listed path has at most $D-d$ ANDs. Then one can deterministically choose a common pair of banks and upper-bound the **sum over entries** of their probabilities of successful listed runs by
$$
 P\beta_R(d),\qquad
 \beta_R(d)=2^{-R}+\sum_{t=0}^{R-1}2^{-t-1}\min(1,2^{2t-d}).
$$
Any smaller applicable U3835 bound may be used too. Runtime is $2^d$ times a polynomial in total explicit description length and $N$, including bank generation, with no exponential dependence on tape length. For target $\epsilon$ with $0<\epsilon<1$ choose
$
 d=\left\lceil 2\log_2(3P/(2\epsilon))\right\rceil
$$
when $d\le\min(D,2R)$, using U3833. Equivalently choose the first integer satisfying $9P^2\le4\epsilon^2 2^d$. For polynomial $P$ and inverse-polynomial $\epsilon$ this is polynomial time. Taking $\epsilon=1/(2N)$ gives aggregate success strictly below $1/N$. This adds efficient input construction and a checkable tape bound to the averaging result of U3836.

**Eliminate shared nonlinear signals.** On a path the proposed readout has the form
$$
 Mv+U A+V B+Jr+e
$$
where $v$ lists AND labels in circuit order, used as formal variables. Constants include the selected branch replies. Reuse, fanout and cancellation are allowed. Choose $d$ independent rows of a left annihilator of $M$, assembled as $W$. Success on this path requires
$$
 G(A,B)=Cr,\qquad G=W(F+UA+VB+e),\qquad C=WJ .
$$
The resulting bilinear parts remain independent. Drop the path predicate altogether. A tape satisfying these equations may violate that predicate or fail some other output test. This relaxation goes in the upper-bound direction. At fixed banks the contribution to the estimator is exactly zero for inconsistent equations and $2^{-\operatorname{rank}C}$ otherwise. Sum the contributions, including multiple paths of an entry. No independence across entries is needed.

**Conditional means.** Start with both banks uniform. For every fixed tape the probability of these necessary equations is at most $\beta_R(d)$ by the same character and rank argument as U3833: each nonzero character has magnitude at most $2^{-\operatorname{rank}H}$ for its combined matrix $H$, and row reversal turns the matrix space into a Hankel space. Equivalently apply U3835 to its rank weight. To compute the exact expectation for a partial assignment of the banks, use
$$
 2^{-d}\sum_{\lambda\in\{0,1\}^d:\ C^\top\lambda=0}
 \mathbb E[(-1)^{\lambda^\top G(A,B)}].
$$
This is character orthogonality, first for the equations and then for the independent tape. After substitution each exponent is
$$
 u^\top H v'+s^\top u+t^\top v'+e'
$$
on the remaining free bank bits $u,v'$. Averaging over $u$ imposes $Hv'=s$. Return zero if inconsistent or if $t$ is nonzero on the kernel. Otherwise any solution $v'_0$ gives the signed mean $(-1)^{t^\top v'_0+e'}2^{-\operatorname{rank}H}$. The calculation includes empty banks and zero matrices.

Fix successive bank bits to a child with no larger conditional sum. Such a child exists by averaging. All numbers are dyadic with polynomial bit length. Gaussian elimination, character enumeration and the polynomial number of successive bit choices give the claimed time. At the final input the individual consistency checks and tape ranks certify the bound directly. One need not compute exact circuit success, sample a tape, or know a core witness. This is an application of the method of conditional expectations, with the relaxed equations supplying the computable estimator. For comparison see [Chen et al., Constructive Separations and Their Consequences](https://arxiv.org/abs/2203.14379).

## U3839. When every tape can be defeated at once

For each path use the entire matrix $[M\ J]$ of formal AND and coin coefficients. If
$$
 D-\operatorname{rank}[M\ J]\ge h,\qquad P\beta_R(h)<1,
$$
for the same $1\le h\le D$ on all paths, a deterministic $2^h\operatorname{poly}(N,\text{description length})$ construction gives **one pair on which no listed path can succeed on any tape**. Apply U3838's proof taking $h$ independent rows annihilating both blocks. Every consistency test now has integer value zero or one. Their final sum is below one, hence zero. In particular $h=O(\log(P+1))$ suffices when the dimensions permit. This rank test can apply to arbitrarily long tapes and redundant AND lists. It does not assume a bound on the number of possible coin strings.

There is also a mixed certificate. If a projected system has tape rank $\rho$, then either the path has no compatible tape or it has compatible fraction $2^{-\rho}$. A final sum bounded by $\epsilon$ simultaneously excludes every path with $2^{-\rho}>\epsilon$ on **all** tapes. On the other paths it bounds the aggregate probability. To avoid counting duplicate tests, within one entry keep just one copy of each identical necessary system, or use a verified common necessary system for a group of paths. Coverage must be justified. No efficient compression of arbitrary implicit execution trees follows.

**Example.** Take at most $2N$ static circuits with $N\ge2$ and $d=\lceil 2\log_2(6N^2)\rceil\le\min(D,2R)$. A deficiency of $d$ in the AND coefficient rank on each circuit gives aggregate success at most $1/(2N)$. The same deficiency after adjoining the coin columns rules out every tape. The AND-rank version of U3838 follows directly from the proof, since it only needs $\operatorname{rank}M\le D-d$.

**Sharp distinction.** A circuit can output a uniform random proposed full witness using coin wires alone. Every YES input then has at least one successful tape, however small its probability. For a separate quantifier check take $m$ easy instances indexed by $i$, with a known answer and an invalid output available, and a uniform tape index $j$ for power-of-two $m$. Fail only when $i=j$. Every tape fails somewhere, and every input has failure probability $1/m$. Thus tape-dependent failure does not interchange the quantifiers. An exponentially small prescribed error can permit a union bound over all length-$N$ inputs after amplification, which changes the solver and its costs.

## Simultaneous resource check and limits

For the same fixed YES core, write $Z(A,B)$ for the U3838 estimator. If $P\beta_R(d)\le\epsilon$, at least a $1-\epsilon/\alpha$ fraction of all uniform bank pairs satisfy $Z\le\alpha$ for $\alpha>0$. They are efficiently recognizable by the final rank tests. For $\epsilon<\alpha$ uniform rejection sampling has expected trial count at most $1/(1-\epsilon/\alpha)$. This is a separate sampler from deterministic bit fixing.

On this sampled distribution any event of original probability at most $\eta$ over banks and independent coins has probability at most $\eta/(1-\epsilon/\alpha)$. In particular, in the [U3824](shift_traffic.md) raw access model applied to the $w$ free-role first shares by [U3829](masked_verifier.md), put $q=R/8$ and $\eta=2^{-0.20R}+2^{-j}$ for integer $j\ge1$. The event is success with violation of either
$$
 w\le(\lfloor Q/q\rfloor+1)(S+j),\qquad
 qw\le q(s_0+j)+\sum_{i=1}^Q(s_i+j).
$$
Here $Q$ counts all raw first-bank acquisitions, $s_i$ are complete prefix-coded restart lengths with maximum $S$, and the labelled shares are emitted irrevocably. For a portfolio of $K$ such executions, some single accepted input has sum of tape probabilities of these violations on successful runs at most $K\eta/(1-\epsilon/\alpha)$. On that input the sum of probabilities of listed successful paths is at most $\alpha$. This follows by conditional averaging. If both interfaces describe the same run, a union bound applies to the two events on that run. There is no claim that the deterministic output above also has the memory property. Full retention permits $Q=R$.

For a polynomial-time uniform implementation include the generator's work to produce its explicit circuits. The adversary's own computation is separate. Given an original witness, direct shift scans and forward evaluation construct the lifted answer in polynomial time by U3829. The [U3817 simulation](access_phases.md) keeps the same input and tape across a fixed kernel, a uniform circuit and its row evaluator. Unrestricted redesign can exceed the rank threshold at polynomial cost. A nonuniform circuit can be treated as a supplied description without any uniform constructor. A decision circuit need not expose the readouts. The missing step is a restriction on all polynomial solvers after arbitrary redesign, including the cost of generating a small covering family of necessary equations. No nonrelativizing or nonalgebrizing separation follows.
