# Randomness as circuit input, adaptive branches and memory on one clique test

26 December 2026. [Checks](check_live_tape.py). Unconditional results for specified costs and interfaces. No class separation or priority claim.

## Setting and encoding audit

Use [U3876–U3880](compressed_edits.md) with the second evaluation shifted by one column. Write $n=2t$ for $t\ge2$ a power of two. The raw base is an arbitrary graph on $12t$ vertices, with an $8t$-clique required. The bank variables are $z=(a,b)$ over $\mathbb F_{2^t}$ and $y$ of length $n$. Use the field basis $\beta_j$ and uniform construction in [U3855](last_bank.md) and U3876. For column $j$ put
$$
 B_j z=(a+\beta_j b,\ a+\beta_{j+1\bmod t} b),\qquad
 F_j(z,y)= (B_j z)\odot y ,
$$
where the evaluation pair is read as $n$ binary coordinates and $\odot$ is componentwise AND. The difference of the two evaluations recovers $b$ up to invertible scaling, then $a$. Each output bit toggles both edges from its paired vertices to the corresponding single.

On the fixed test graph $H_j$ of U3877 the paired bank has $8t$ vertices and only the $2t$ edited pair edges missing internally. At most $6t$ paired vertices can be used. The other $4t$ vertices are singles. Only the $2t-1$ fillers together with column vertex $j$ give a clique of $2t$ singles. The fillers meet the entire paired bank. Column vertex $j$ meets every unpaired choice there and exactly one endpoint of each edited pair since its incident base bits are complementary. Hence for **all banks** a unique mask exists. Its second endpoints are exactly $F_j$. The remaining mask bits are affine in these outputs. Set $u=B_j z$ and $v=y$ to get $n$ disjoint products $f_i=u_i v_i$ in invertible linear coordinates.

[U3770](coupled_hidden.md) and [U3811](robust_trace.md) realize each edit in one GCR-7 and OTR-4-v2 frame. The 00010 load sites encode copies of bits by 0/1 addresses. With unary site count, five-bit fields, thirteen bounded addresses, equal registers and overlapping selector windows, the 01111 gadgets give sums of adjacent products. For selected endpoints of an edited edge with base $e$ and factors $x,y$, the 10000 fixed-point checks forbid $(1+e)(1+x),(1+e)(1+y),exy$ being nonzero. All vanish exactly when $e+xy=1$. The counting tree fixes the mask weight. With identical first two products and zero third product, the sums expose the table. With all three identical, both sums vanish. The decision and masks agree. All successful obstruction sites are one. Affine input loads are paid in serialization and acquisition. Validate the legal image by re-emission.

Decision on the **whole** layout is NP-complete. Use the [U3828](masked_verifier.md) verifier, data, unary time and witness bounds, canonical padding and malformed-input rejection. Unroll the bounded computation to gate constraints in 3-CNF. A clique selecting a consistent literal per clause gives a satisfying assignment and conversely. For the resulting $s$ vertices and threshold $k$, choose the next power of two $t\ge\max(2,s)$. Add $8t-k$ universal vertices joined to the original graph and fill to $12t$ with isolates. Zero controls recover this graph. Any qualifying mask projects to at least $k$ original vertices. Trivial thresholds are handled separately. Verification is polynomial. The fixed $H_j$ alone is easy and all YES.

Count binary AND gates, allowing constants and arbitrary affine wiring over the binary field for free. Allow full fanout, arbitrary depth, cancellation, retention, recomputation and independent redesign. The live circuit has independent fair **input pins** for all tape bits, and all products involving these pins are charged. In a mixture each tape can select an entirely different circuit with the same budget. A live circuit induces such a mixture by restriction, but realizing a mixture by live wiring can cost gates.

## U3881. Exact price of live randomness

For $0\le d\le n$ the optimal minimum over bank inputs of success for a live circuit with at most $n-d$ ANDs returning the mask at fixed $H_j$ is
$$
 \boxed{2^{-d}} .
$$
In the mixture model [U3880](compressed_edits.md) gives $(3/4)^d$. With fewer than $d$ fair tape bits the live optimum is zero for $d>0$.

**General rank argument.** Suppose on some restriction $D$ required bits $F$ are linearly independent modulo affine functions of the data $x$. The rank condition is on the answers, not on the implementation. Expand the proposed bits in data, tape $r$, and formal AND labels $w$ as
$$
 Mw+Jr+Lx+c .
$$
Let $h=D-\operatorname{rank}M$ and let the rows of $P$ be a basis of the left kernel of $M$. Correctness requires
$$
 PJr=P(F(x)+Lx+c).
$$
If $PJ$ has rank less than $h$, some nonzero combination eliminates both tape and labels. Its required affine identity fails at some input, defeating **every** tape. Otherwise the probability of consistency is $2^{-h}$ at **each** input. In either case success at least $p>0$ on every input forces
$$
 \operatorname{rank} M\ \ge\ D-\lfloor\log_2(1/p)\rfloor .
$$
This sharpens the application of joint-rank tests [U3839](tape_projection.md) and [U3840](restart_projection.md) here by keeping the fair live tape in the probability calculation. No inference of correctness from high formal rank is made.

For the fixed test, $D=n$ by the distinct monomials. If the joint rank fails, evaluate the offending identity at zero, unit vectors and pairs of units. A nonzero polynomial of degree at most two cannot vanish at all those points. Invert $B_j$ to give a concrete bank input. Otherwise even a fixed zero bank has success at most $2^{-d}$. The refuter is polynomial in the circuit description and layout. For equality compute $n-d$ products and output $d$ independent fair guesses, filling out the unique mask by complements and constants. All choices of circuit wiring are uniform given $t,d,j$.

**Quantifiers.** A refuter for each live circuit does not give the same worst input for all live circuits. Already at $n=1$ for the abstract product, the four deterministic affine predictors $us+rv+rs$ indexed by constant $r,s$ collectively have three successes on every input. Each has some input where it fails. The live optimum is a worst-input value, not an average-case upper bound.

**A simultaneous collapse check.** If P equals NP, bounded universal witness generation is in FP by asking whether each successive prefix extends. In particular a deterministic solver operates at probability one, regardless of the additional implications PH=P and RP=NP. Under that assumption, even the task of finding a failing YES input of length $N$ for a given deterministic clocked circuit, if one exists, is solvable in polynomial time in $N$ and the circuit description: guess the input and a valid witness and verify the proposed answer fails. This existential test does not force the failure to exist. Including the description length matters when trying to diagonalize. A similar test with a guessed tape certifies a single failed run, not a lower bound on failure probability.

## U3882. Success-preserving gate deletion

Write $h_p=\lfloor\log_2(1/p)\rfloor$ for $0<p\le1$. Minima below are live circuit sizes at success at least $p$ per YES, with tape length allowed to stay unchanged. For the **exposed** frame let $C_p$ be the base cost of a mask and counting trace, and $G_p$ the full cost. Then with $D=2t^2$,
$$
 C_p+\max(0,D-h_p)\le G_p\le C_p+D .
$$
The same inequality applies to the arbitrary edited mask plus all test masks at once with the corresponding base mask cost. In particular these increments are **exactly $D$ whenever $p>1/2$**. At $p=1/2$ the interval is one gate wide.

On a fixed $H_j$ every bank is YES. All $D$ table entries are required in these interfaces. They are independent modulo affine functions as in U3876: for a given control, a nonempty sum uses a nonzero sum of distinct field basis multipliers on $b$, hence a nonzero coordinate form. Other controls use disjoint monomials. U3881 forces the claimed rank on the original formal labels, since the fixed graph restriction can be made without simplifying any gates. Set banks to zero and keep the entire graph and tape symbolic. On every successful execution all these table outputs vanish. Row-reduce the resulting equations on formal labels with latest gates first, as in [U3833](masked_diagonals.md). Replace each pivot by its affine expression in earlier labels, pins and tape. Induction preserves every label value on every previously successful input-tape pair, so deletion loses no success probability. The construction is polynomial in the description. Upper bounds compute the table directly once and invoke the base solver with the same tape. This is distinct from claiming that a mask alone reveals the table.

**Mask-only alternative.** The same method removes $\max(0,n-h_p)$ gates above the live mask minimum for an arbitrary graph on $10t$ vertices with threshold $8t$. Use the fixed-test second-endpoint rank. At recovery set the banks to zero and make precisely those $n$ designated vertex positions isolates, leaving the other edges free. Those output bits vanish on success. Apply the preceding deletion. The remaining graph task is NP-complete by the same padding construction. This trades a smaller recovery graph for tape-by-tape preservation. It does not preserve the full $12t$-vertex core of the deterministic U3877 argument.

## U3883. Exact adaptive charge for disjoint products

Use the adaptive model of U3880. For a fixed tape, pay one for each binary AND and one for each binary control question on an available bit, including address choices, stopping and implicit selections. All other actions on data must be affine on the selected path. Let $q,b$ be actual costs of these two kinds. Fix a finite clock and treat timeout as failure.

For uniform banks and independent coins,
$$
 \boxed{\mathbb E[{\bf1}_{\rm success}(4/3)^{(n-q-b)_+}]\le 1.}
$$
In particular success with $q+b\le n-d$ has probability at most $(3/4)^d$. This replaces the coefficient $1/\log_2(4/3)$ of U3880 by **one**. It is tight for mixtures using the U3880 affine predictors on omitted products. With free prior tape selection the same value is the optimal worst-input success under a pathwise budget. The upper bound covers live implementations, but the mixture construction need not be free with a live tape.

### Proof

As in [U3093](three_spine_agents/C4_cas_diagonal_magnification/2026-12-16_065500Z_self_referential_quadratic_rank_hybrid_frontier.md), refine every executed AND by splitting on its first operand and replacing its value by zero or the second operand. These analytical splits do not change the charged path. Control questions are also affine on each refined path. Thus nonempty leaves partition the cube into affine flats of codimension $k\le q+b$, with affine output on each flat. The additional point needed here is a simultaneous bound for the whole vector.

**Flat lemma.** On any affine flat of codimension $k$ in the $2n$ input bits, the uniform agreement of the product vector with any affine vector on that flat is at most $(3/4)^{(n-k)_+}$.

Choose $2n-k$ independent original coordinates as free coordinates. At least $n-k$ original pairs have both bits free. Expand the indicator of vector equality by averaging signs over all subsets of output equations. For a quadratic phase $Q$ on uniform free variables, its absolute sign average is at most $2^{-\operatorname{rank}(B_Q)/2}$, where $B_Q$ is its alternating polar matrix. Indeed square the average, change variables to a point and a difference, then average over the point. Only differences in the radical survive.

Fix all subset choices except those of the intact pairs. Their contributions to the polar matrix are independent fair toggles of disjoint symmetric off-diagonal pairs of entries. Terms from nonintact pairs may couple **all** free coordinates. They form an arbitrary fixed alternating background.

For any such background, toggling $m$ disjoint pairs gives mean rank weight at most $(3/4)^m$. To see this, condition on every toggle except the first and delete its two coordinates to get a principal block of rank $r$. Each completion has rank at least $r$, and at most one has rank $r$. To prove the latter, change basis in the principal block to split its invertible part from its radical and clear the invertible cross terms by congruence. The remaining matrix must be zero to have rank $r$. The two remainders differ in their toggled entries, since the terms cleared were identical. Alternating ranks are even, so the mean weight is at most $(2^{-r/2}+2^{-(r+2)/2})/2$. Induct on the remaining toggles in the principal block. This proves the flat lemma, including affine dependencies among eliminated inputs. Equality is possible by fixing one bit to zero in each of $k\le n$ pairs and predicting zero elsewhere.

Apply the lemma conditionally on each leaf and then average over leaves and tapes. In particular, for success event of probability $p>0$, Jensen gives $\mathbb E[q+b\mid{\rm success}]\ge n-\log_{4/3}(1/p)$. No independence of branch choices is assumed.

## U3884. A memory and later-access inequality under the same law

Use raw inputs $z,y$, with the fixed graph public, uniform independent banks and a tape independent of both. The second-endpoint output labels may be emitted in any order, once each, irrevocably. Readable output, revisable proposals, the kernel, all cursors, clocks, cached data and anything needed for continuation count in a complete restart state. There is no other timing or output channel. Compare [U3824](shift_traffic.md) and [U3819](adaptive_reentry.md).

Choose a deterministic cut rule on the execution given its tape, determined by the observed history, before which at most $h$ binary answers about $y$ are acquired. This may be a stopping time. Fixing $z$ and the tape must leave at most $2^h$ possible prefix transcripts to the cut. After it, allow free $y$ and charge each further binary acquisition from $z$, including first reads, repeats and aliases. For a state with at most $2^S$ possible descriptions and at most $R$ such later acquisitions let $p$ be the probability of correct completion within these budgets. A fixed prefix-free code with lengths at most $S$ on the counted event suffices. For every integer $k\ge2$,
$$
 \boxed{p^k\le 2^{S+kR+(k-1)h-n}(1+2^{1-k})^n.}
$$

**Proof.** With $z$ and tape fixed, sample $k$ independent $y$ strings. If the good mass on each prefix transcript is $p_i$, the probability of $k$ good completions through a common prefix is $\sum_i p_i^k\ge 2^{-(k-1)h}(\sum_i p_i)^k$. Average and use convexity again.

Conversely fix the tape and $k$ control strings. Describe the shared state and the $k$ post-cut data-answer transcripts, padding each to $R$ bits. The $k$ continuations can now be simulated. On any coordinate where the control strings differ, the data bit $u_i$ is determined. If its label was emitted before the cut, the answer was common and must be zero there, forcing $u_i=0$. Otherwise a continuation with $y_i=1$ gives its value. Thus if $c$ coordinates have constant control across the $k$ strings, at most $2^c$ data vectors fit each description, by invertibility of $B_j$. Each coordinate is constant with probability $2^{1-k}$ independently, so $\mathbb E2^c=(1+2^{1-k})^n$. Comparison proves the bound. The extra continuations are a counting argument only. No solver is required to run them.

**Exact endpoint.** If $h=0$ and the algorithm is correct for every input, then $S+R\ge n$ for worst-case budgets. Couple controls all zero and all one at the same $z$ and tape. Early outputs must be zero. From only the all-one continuation, fill any missing labels with zero to recover $u$. There are at most $2^{S+R}$ descriptions. More generally if the two executions each meet the success and budget condition with probability at least $p>1/2$ at every $z$, then $2^{S+R}\ge(2p-1)2^n$. This argument concerns full restart bits, not just named work registers. Storing $u$ before the cut permits zero later reads with $n$ data bits plus implementation overhead.

### One input before the tape

For $M$ faithful implementations of the fixed test, consider the union of three events, each requiring success and one of the following conditions. The conditions are a static circuit after fixing coins with at most $n-d$ ANDs, an adaptive run with $q+b\le n-d$, or a run meeting the U3884 cut budgets. The sum of these success probabilities over implementations is at most
$$
 M\left(2(3/4)^d+
 2^{(S+kR+(k-1)h-n+n\log_2(1+2^{1-k}))/k}\right)
$$
on **one common bank input**, by averaging the union bound. This formula does not substitute the separate worst-input live value for an average guarantee. For instance, take $k=4$, $S\le n/4$, $R,h\le n/32$, $d=\lceil6\log_2 N\rceil$ with serialized length $N$. The memory exponent is below $-0.09n$. For $M\le2N$ the sum is less than $1/N$ for all sufficiently large scales. This is an exclusion for the indicated budgets only.

### Closure tests

A deterministic polynomial-time algorithm for the bounded universal language also produces witnesses by prefix extension. A polynomial-time kernel, including initialization, reset and addressing, can be included in the clock $T\ge N$. A uniform circuit generator writes $O(T^2)$ local records with $O(\log T)$ address bits each. A streamed evaluator uses two $O(T)$-word rows and $O(T^2)$ word traffic, with separate storage if descriptions are retained. Charge construction and evaluation once, and match each input and tape. Uniform generation and evaluation conversely give a polynomial algorithm. The gate bounds permit independent nonuniform redesign. The branch estimate charges control that a unit-cost RAM might hide.

On the fixed graph a single uniform implementation forms $B_jz$ by linear wiring, computes $n$ products and returns the mask. It can store the transformed bank or read the data later. The graph is not an unrestricted outlier. Exposed table cost is quadratic in $t$ but the raw graph already has $\binom{12t}{2}$ bits. Neither the polynomial budget contradiction nor a nonrelativizing or nonalgebrizing step follows.

Related work includes [Boyar and Find on vector multiplicative complexity](https://arxiv.org/abs/1407.6169), [Beame and Kornerup on cumulative memory](https://arxiv.org/abs/2301.05680) and [constructive gate elimination](https://arxiv.org/abs/2604.23958). The rank refuter here only uses binary linear algebra and quadratic evaluations.
