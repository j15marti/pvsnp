# What delayed graph information costs in a single clique mask

26 December 2026. [Finite checks](check_delayed_mask.py). These are unconditional statements about specified interfaces. No separation or literature priority is claimed.

## The instance and its scope

Use [U3770](coupled_hidden.md), [U3811](robust_trace.md), [U3876–U3880](compressed_edits.md) and [U3881–U3884](live_tape.md). Put $n=2t$ for $t\ge 2$ a power of two. Write $z=(a,b)$ over the field of order $2^t$ with the uniformly constructible power basis $\beta_j=\alpha^j$ of [U3855](last_bank.md). In binary coordinates define
$$
 B_jz=(a+\beta_j b,\ a+\beta_{j+1\bmod t} b),\qquad
 X=(B_jz)\odot y .
$$
Here $\odot$ means coordinate products. Subtracting the two field evaluations determines $b$, then $a$. We consider actual static inputs, with delayed information referring only to the order of access.

On the U3877 graph $H_j$, allow the two base edges from edited pair $i$ to column vertex $j$ to be $(1+r_i,r_i)$ for any bit $r_i$. The original graph has $r=0$. Both edges are toggled by $X_i$. The $8t$ paired-bank vertices supply at most $6t$ clique members because $2t$ disjoint pairs have internal edges missing. The $4t$ singles supply at most $2t$, achieved uniquely by the $2t-1$ fillers and column vertex $j$. Other singles have no single neighbors. Fillers meet the entire paired bank, and column $j$ meets all $4t$ unedited vertices there and exactly one endpoint per edited pair. Thus every bank input has a unique clique of size $8t$. The second-endpoint labels are
$$
 W=X+r
$$
over the binary field. This is a restriction of the existing arbitrary base graph, with no additional witness requirement. With $j$ fixed the legal pins in the frame are affine functions of $z,y,r$. This fact matters for the circuit bounds.

**Encoding check.** In the U3811 emitter the unary site count precedes five field bits and thirteen bounded addresses per site, with equal registers and overlapping four-bit windows. The 00010 sites load bits by 0/1 addresses. The 01111 sums of adjacent products are both zero in the hidden layout because the three products coincide. For a selected endpoint pair, the 10000 fixed-point checks require $(1+e)(1+x),(1+e)(1+y'),exy'$ all zero, equivalent to $e+xy'=1$ for base edge $e$ and toggle $xy'$. With either endpoint absent the checks pass. The counting tree enforces the requested weight. Verify the image by re-emission including copies, indexing and padding. Raw access assumptions below count transformed loads and their aliases. Reading preprocessed values for free is not allowed.

**Hardness check.** The whole graph layout is NP-complete for decision. Use the bounded verifier convention of [U3828](masked_verifier.md) with program, data and unary witness and step bounds. Reject malformed inputs. For each NP language its fixed verifier and polynomial bounds give a polynomial reduction. Unroll the clock including acceptance, encode Boolean gates by clauses of width at most three, and join consistent literal occurrences from distinct clauses. A clique taking one occurrence per clause exists exactly for accepting data. With $s$ vertices and nontrivial threshold $k$, take the next power of two $t\ge\max(2,s)$, add $8t-k$ mutually adjacent vertices complete to the old graph, and pad to $12t$ with isolates. Set controls to zero. Any qualifying mask recovers at least $k$ original vertices, and conversely a $k$-clique extends. Trivial thresholds can be dispatched directly. Verification and all encoding steps are polynomial. This proof applies also to the last-column change in U3888. The forced tests themselves are easy YES instances.

## U3885. Exact restart cost with early coordinate probes

Use $r=0$, a public column, arbitrary $u=B_jz$ and $y$. The task is to emit each label of $u\odot y$ exactly once, irrevocably, in any order. Readable outputs, the kernel, cursors, timing information and all other continuation information must be included in the state. Grant the prefix all data and at most $h$ adaptive **coordinate** probes to $y$. Grant the suffix all $y$, at most $R$ further binary data answers, and one of $M$ restart states. No other channel is available. Consider exact deterministic correctness on all inputs.

Let $K(n,h)$ be the minimum number of binary centers needed so every $u$ has a center $c\le u$ coordinatewise differing from $u$ in at most $h$ positions. Then
$$
 M2^R\ge K(n,h).
$$
With no later data answers the minimum number of states in the abstract two-stage model is **exactly** $K(n,h)$.

**Proof.** Run with $y=1^n$. Any early one had to be probed at its position. Otherwise flipping just that control preserves the prefix but makes the emitted one wrong. For each realized state and padded suffix data-answer string, simulate the suffix at all ones and fill absent labels with zeros. This gives a center below the true $u$ missing at most $h$ ones. These centers cover the cube. Conversely choose a covering center below $u$ within radius $h$. Emit all positions outside its support before the cut, querying the control only on the at most $h$ omitted ones of $u$. Send the center index. The suffix copies controls on the support. No early output is reread. This works for every $y$.

Complementing bits gives the asymmetric covering number of [Cooper, Ellis and Kahng](https://arxiv.org/abs/math/0309081). Their fixed-radius estimate gives $\lceil\log_2 K(n,h)\rceil=n-h\log_2 n+O_h(1)$ for fixed $h$. U3884's endpoint is recovered at zero. This upper bound prices the state alphabet at one cut only. Finding an optimal code and encoding into it are not given polynomial-time algorithms here. The lower proof permits arbitrary data answers after the cut but requires coordinate probes before it. A single arbitrary predicate could test whether all needed controls are one.

## U3886. Withholding the column restores the full exact cost

Now allow even the whole $y$ in the prefix, but require that the prefix is independent of $j$ for fixed $z,y$. The suffix learns $j$. Under exact correctness with the same worst-case budgets,
$$
 \lceil\log_2 M\rceil+R\ge n .
$$
In fact $M2^R>2^{n-1}$. Storing $z$ suffices with $n$ data bits at the cut and no later data reads. Delaying all columns of this bank cannot force quadratic restart information.

**Proof.** Fix $y=1^n$. For a coordinate functional $\lambda_i$ on the field, the map
$$
 b\longmapsto(\lambda_i(\beta_j b))_{j<t}
$$
is invertible. A nonzero $b$ takes the basis to a basis, on which the nonzero functional cannot vanish identically. Consequently for uniform $z$, the vector $(\lambda_i(a+\beta_j b))_{j<t}$ is uniform. Its shifted copy is a permutation. The probability that some coordinate is one for every column is at most $t2^{-t}$, strictly below half for $t\ge4$. At $t=2$ the two events intersect with positive mass by taking $b=0$ and both coordinates of $a$ one. The union is again strictly below half.

Thus on more than half of all $z$, every early output among the designated labels must be zero, since it must be right for every column. Fix just one suffix column. Fill missing labels with zeros and invert its $B_j$ to recover each of these $z$ from the state and $R$ padded answers. Counting gives the result. This argument only uses a common prefix. It does not say a random-access solver must postpone reading the column.

## U3887. A two-sided count for arbitrary early emissions

Allow late polarity $r$ in the base graph. Let the data be $D$ and let $X=X(D)$ have any distribution on the binary $n$-cube. The independent $r$ is uniform. Public parameters such as $j$ can be fixed throughout. Fix an independent tape. Choose a cut by observed history. Before the cut, for fixed data, suppose the possible transcripts of polarity answers are prefix-free, with lengths $h$. After the cut grant all of $r$. For fixed tape, polarity and restart state, the later binary data transcripts through termination must also be prefix-free, with lengths $R$. These are the usual stopped binary query trees. Addresses and questions are functions of available information. Use a prefix-free restart description of length $S$ fixed in advance. Include any data-dependent program choice or tape position required to resume. Thus $h,S,R$ can all vary on actual executions.

Let $E$ be any event of complete correct output within a finite clock. Let $m$ be the number of designated labels emitted before the cut, and $I(x)=-\log_2\Pr[X=x]$ on the support. Then
$$
 \mathbb E[{\bf1}_E2^{m-h}]\le1,\qquad
 \mathbb E[{\bf1}_E2^{I(X)-m-S-R}]\le1.
$$
Hence by Cauchy-Schwarz,
$$
 \boxed{\mathbb E[{\bf1}_E2^{(I(X)-h-S-R)/2}]\le1.}
$$

**Proof.** For fixed data and tape a prefix transcript fixes the early labels and answers. They prescribe $m$ independent bits of $r$ on success, so that transcript contributes at most $2^{-m}2^{m-h}$ to the first expectation. This counts in the original uniform law, without conditioning on reaching the transcript. Sum by Kraft's inequality.

For fixed polarity and tape, a restart description and suffix transcript determine every late label and value. On success they fix $n-m$ coordinates of $X$, leaving at most $2^m$ possible vectors. The total probability of all data points with any given $X=x$, weighted by $2^{I(x)}$, is one. Hence this description contributes at most $2^{-S-R}$ to the second expectation. Sum by Kraft twice, then average the tape. The geometric mean cancels the possibly data-dependent $m$. This proof permits arbitrary nonlinear reuse and adaptive queries. It requires irreversible labeled outputs, as in the split output convention discussed by [Fontes et al.](https://eccc.weizmann.ac.il/report/2023/041/). Combining two externally held shares by a free XOR would violate the interface.

## U3888. Sharp losses, including a hidden column

Set $y=1^n$ and use uniform $z$. For every fixed $j$, $X$ is uniform. U3887 gives
$$
 \Pr[\text{success and }h+S+R\le n-d]\le 2^{-d/2}.
$$
In particular, a worst-input success probability at least $p$ within a fixed joint budget $B$ implies $B\ge n-2\log_2(1/p)$. The same bound holds for a hidden column by conditioning, provided the data distribution remains uniform. Without early emission the second expectation alone gives $2^{-d}$ under $S+R\le n-d$.

**Tight even deficits at a public column.** In the abstract two-stage model take $h=R=0$, $S=n-2l$, $0\le 2l\le n$. Send the first $S$ bits of $X$ directly. On each remaining pair $i,k$ take a fresh shared fair bit $c$ and emit $X_i+X_k+c$ at position $i$ before the cut. After the cut emit $r_i+c+r_k$ at position $k$. Both are correct exactly when $c=X_k+r_i$. The suffix also adds polarities on the retained positions. This attains $2^{-l}$ on **every** input. Shared coins are at fixed public tape indices. The upper bound counts only the fixed-stage message, with no implicit saved cursor. The construction is a polynomial circuit. For odd deficits guessing one extra bit gives $2^{-\lceil d/2\rceil}$, without claiming optimality.

**No saved data even with the column unknown.** For this matching example only, change the second evaluation in every column from $\beta_{j+1\bmod t}$ to $\alpha\beta_j$. Only the wrap column changes. This is a new layout with the same verification and hardness proof. The second multipliers still form a basis and the evaluations are distinct. Let $A=a+\beta_j b$, $B=a+\alpha\beta_j b$ and write $r=(r_0,r_1)$ in field coordinates. Before either $j$ or $r$ is known, emit
$$
 (1+\alpha^{-1})a+c
$$
for the first block, where $c$ is a uniform shared field element. After the cut emit $\alpha(r_0+c)+r_1$ for the second block. Both answers are correct exactly when $r_0+c=\alpha^{-1}B$. The success probability on every input is $2^{-t}$, attaining the bound at zero message and zero later data reads. This does not compute a full trace with zero workspace. It prices the designated output interface at the cut. The original cyclic layout retains the upper bound on success. The matching hidden-column example explicitly uses the changed layout.

## U3889. Memory and nonlinear work on one distribution

Return to the original cyclic layout. Take independent uniform $z,y,r$ at a fixed column and one independent tape. Use $D=(z,y)$. Now $X$ has independent Bernoulli $(1/4)$ coordinates. For weight $w$,
$$
 I(X)=n\log_2(4/3)+w\log_2 3,\qquad
 \mathbb E I(X)=nH_2(1/4).
$$
Let $H=H_2(1/4)$ and $0<\epsilon<1/4$. The probability of a correct answer with $h+S+R\le n(H-2\epsilon\log_2 3)$ is at most
$$
 e^{-2\epsilon^2 n}+2^{-\epsilon n\log_2(3)/2}.
$$
Indeed the event $w<(1/4-\epsilon)n$ has probability at most the first term by Hoeffding. Else the exponent in U3887 is at least $\epsilon n\log_2(3)/2$. For comparison, above $n(H+\delta)$ bits with fixed $\delta>0$, an encoder seeing both banks can send the index of a typical $X$ and a failure flag. Vectors with $I(X)\le n(H+\delta/2)$ number at most $2^{n(H+\delta/2)}$ and have probability tending to one. Rank by weight and then lexicographically by binomial counts in polynomial time. The suffix adds $r$. This matches the leading threshold for average success at a cut with no other reads. It is not a worst-case decoding claim.

For fixed $r$, adding $r$ to the answer is affine. By [U3883](live_tape.md) a correct adaptive computation using $q$ ANDs and $b'$ charged binary questions with $q+b'\le n-d$ has probability at most $(3/4)^d$. The same applies to a static circuit of at most $n-d$ ANDs after fixing the tape. As in U3883, affine actions are free on each path and every data-dependent selection must be accounted for. This does not assign unit price to an arbitrary RAM instruction.

For each of $M$ implementations fixed before the input, consider the event of success with **at least one** of the three cheap conditions above. Require the same answer for identical inputs and tapes across a faithful implementation's tracks. By a union bound and averaging there is one legal graph input, before the tape is drawn, where the sum of the $M$ probabilities is at most
$$
 M\left[2(3/4)^d+e^{-2\epsilon^2 n}+2^{-\epsilon n\log_2(3)/2}\right].
$$
No independence of the costs or of the implementations is used. For $M\le2N$, $N$ the polynomial serialized length, take $d=\lceil6\log_2 N\rceil$ and constant $\epsilon$ to make the sum below $1/N$ eventually. This covers any such preselected list, including short programs, but not all nonuniform circuits at once. The individual bounds permit independent redesign. U3881 still gives the separate worst-input live-tape bound at each fixed polarity. It cannot replace the average in this argument.

## Closure audit

The forced mask can be computed uniformly by acquiring $z,y,r,j$, forming the two field evaluations, applying $n$ products, and adding $r$. It can keep both banks or reacquire them after the cut. Storing the banks for an unknown column is linear in $t$ even with all controls variable. Choosing a cut after reading the polarities charges those reads. Choosing it at the start allows all later data reads. Neither choice forces an excessive total. Counting the same retained bits as fresh information at many cuts is invalid. The nonlinear test and memory test charge different resources and their lower bounds cannot be multiplied to infer a time lower bound.

If P equals NP, one deterministic polynomial clock suffices for the bounded universal witness problem by asking whether each successive padded prefix extends. Conversely a clocked solver correct on all YES inputs decides by verification. Include the fixed kernel, initialization, input handling, reset and bit-level simulation in a single clock $T\ge N$. A uniform generator on unary length can emit $O(T^2)$ bounded-fan-in local circuit records for the space-time tableau of a single-tape simulation, each with $O(\log T)$ description bits. A streamed evaluator uses two rows of $O(T)$ words, $O(T^2)$ word traffic and logarithmic-bit addresses. If stored, the description also costs space. Generate once and evaluate once, with the same tape pins. The simulated steps are not an additional execution. Conversely polynomial generation and evaluation give a polynomial algorithm. A nonuniform family lacks this converse without an efficient generator.

The quantifier still needed is a failing YES input for every fixed clocked program at arbitrarily large lengths. Under collapse, detecting an existing failed run is itself an NP test given the solver description and unary clock. This does not supply existence or a self-simulation inside the same clock. No oracle or algebraic-oracle separation is established. See [Baker, Gill and Solovay](https://doi.org/10.1137/0204037) and [Aaronson and Wigderson](https://www.scottaaronson.com/papers/alg.pdf). For a different resource see [Beame and Kornerup on cumulative memory](https://arxiv.org/abs/2301.05680).
