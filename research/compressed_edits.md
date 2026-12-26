# Compressed edits in one coupled clique graph

26 December 2026. [Finite checks](check_compressed_edits.py). Scoped unconditional results. No priority claim or class separation.

## U3876. Why keeping 32 controls fails, and a different layout

Use the active graph from [U3770](coupled_hidden.md), the literal checks of [U3811](robust_trace.md) and the mask convention of [U3872](mask_edits.md). Charge binary AND count with affine maps over the binary field free, unlimited depth, sharing, cancellation, retention and independent redesign per length. Search requires an exact clique membership mask on all YES inputs, with arbitrary NO outputs. Decision is total. Write $S,A,C$ for the three base minima on arbitrary active graphs at this size, respectively mask, decision, and mask with the fixed U3770 counting trace.

First compress the private bits in U3872 to affine forms of a bank $z$. Let $r_b$ be the rank of their linear parts within rectangle $b$, and $r$ their total stacked rank. The mask and decision increments are at most

$$
 \sum_b r_b \le 32r.
$$

Indeed multiply a row basis in each rectangle by its control. Constants contribute only affine terms. Thus $O(\ell\log\ell)$ independent affine data bits with these controls cannot force a quadratic increment. This applies to this editor, with a separate unrestricted base graph, not to arbitrary nonlinear encodings. Compare [U3852](scalar_query.md).

In fact as a vector, this editor itself costs exactly $\sum_b r_b$ for independent controls. The indicated bilinear terms are independent modulo affine functions by the distinct control variables and the within-group rank. One AND adds at most one dimension. For multiple layers XORed onto the same edges, each controlled by a raw bit, collect all contributions using the same bit before computing ranks. This gives an upper bound by the sum of the new ranks, also when cancellations occur. The final vector then gives sums over controls and need not expose the separate terms.

### A compressed graph with more controls

Let $t\ge 2$ be a power of two, $\ell=4t$ and $q=2\ell=8t$. Keep the arbitrary base graph $H$ on $12t$ vertices. There are $8t$ paired-bank vertices and $4t$ singles. Use $2t$ vertex pairs for edits, leaving $4t$ other paired-bank vertices. Designate $t$ singles as column vertices $b_j$, $0\le j<t$.

Use $K=\mathbb F_{2^t}$ with power basis $\beta_j=\alpha^j$. For uniform construction use the [U3855](last_bank.md) quadratic tower: starting with trace-one element 1, adjoin $u$ satisfying $u^2+u+\theta=0$ and update the trace-one element to $\theta u$. Irreducibility follows from trace zero for $x^2+x$ and the relative trace of $u$ is one. The final trace-one element $\alpha$ has full degree since every proper subfield has even extension index, so absolute trace vanishes there. Compute powers, change of basis and reduction matrix by polynomial-time binary linear algebra.

The fresh raw pins are $z=(a,b)\in K^2$ and $y\in\mathbb F_2^{2t}$, only $4t$ bits total. Label the $2t$ edited pairs by $(i,h)$ for $0\le i<t$, $h=0,1$. Define

$$
 L_j(z)=a+\beta_j b,\qquad
 E_{ihj}=y_{ih}[L_j(z)]_i,\qquad D=2t^2.
$$

Toggle **both** edges from pair $(i,h)$ to $b_j$ by $E_{ihj}$. All other edges remain unchanged. This gives $D$ products affecting $2D$ edges. The raw graph is still quadratic in $t$.

The $D$ products are independent modulo affine functions. For fixed $(i,h)$, a nonempty sum of its selected coefficient forms has $b$-part equal to coordinate $i$ of multiplication by a nonzero sum of basis elements. That map is invertible. Different controls use different bilinear monomials. Thus materializing the whole edit vector costs exactly $D$ ANDs.

### Literal frame and universality

In the two product slots controlling the incident edges of a cell use identical factors, the indicated linear coordinate and control. In the third product slot use either zero (exposed version) or the same factors again (hidden version). Set unused cells to zero. The adjacent sums are respectively $(0,E_{ihj})$ or $(0,0)$. Both frames have precisely the same legal clique masks and decision bit. The raw bits at the input of this theorem are $H,z,y$. On the legal frame image the load values recover them by affine maps: two distinct $L_j$ recover $a,b$ by subtraction and division by a fixed nonzero field element, and every control occurs. The encoder writes every transformed bit and its copies. These are not free data probes in the uniform model.

Specifically U3811 uses unary site count, five bits and thirteen bounded addresses per site, with equal registers, overlapping four-bit windows and raw inputs at 00010 load sites. The 01111 sum gadget gives $xy+zw$ by its selector cases. On a selected edge with base $e$ and factors $x,y$ the 10000 fixed-point checks forbid exactly the nonzero terms among $(1+e)(1+x),(1+e)(1+y),exy$. They vanish together exactly when $e+xy=1$. The free mask sites, adder tree and final test impose size $q$. All successful check values are one. Thus a clique extends to the frame, and the mask, count trace, sums and raw pins suffice by affine wiring for all answer bits. Validate copies and layout by re-emission. Circuit counts below concern the raw function or recoverable legal image. Validation of arbitrary serialized inputs may cost more.

Both decision families are NP-complete. For [U3828](masked_verifier.md) use a verifier program, data, unary time and witness bounds, padding and malformed-input rejection. Gate constraints for a clocked simulation give 3-CNF with acceptance required. The literal-occurrence graph joins consistent choices from distinct clauses, so a clique of size the clause count is equivalent to a satisfying assignment. From $n$ vertices and nontrivial threshold $k$, choose the next power of two $t\ge\max(2,n)$, add $8t-k$ universal vertices joined to the originals and fill the $12t$ slots with isolates. Zero controls give the desired equivalence and every mask projects to at least $k$ original vertices. Trivial cases have fixed encodings. Verification is polynomial. Witness-prefix extension for the bounded verifier is again in NP.

## U3877. Single-mask lower bounds with a constructive error alternative

Let $W,M$ be the edited minima for mask and decision. Then

$$
 S+2t\le W\le S+D,\qquad A+2t\le M\le A+D.
$$

The same bounds with $C$ replacing $S$ apply to the hidden full trace.

**A forced family.** Use $2t-1$ fixed singles as fillers, disjoint from the column vertices. For a test graph $H_j$, in the paired bank make every edge present except the $2t$ edited pairs' internal edges. Make the fillers a clique complete to the paired bank. Join just $b_j$ to all fillers and the $4t$ unedited paired-bank vertices. For each edited pair, its two base edges to $b_j$ are 1 and 0 in that order. All other unspecified base edges are zero.

The paired bank supplies at most $6t$ vertices. The only clique of $2t$ singles consists of all fillers and $b_j$. The other singles have no edges to singles, even after edits. Consequently the graph always has a unique $q$-clique, and selection of the second endpoint of each pair reads out $E_{ihj}$. This works despite the other edited columns.

**Symbolic elimination.** Use [U3859](deep_leaf.md) and U3872 to pivot on $z$ only. At the earliest AND seeing a free coordinate solve such an operand to zero for one free bit, replacing the AND by zero. Earlier labels are free-coordinate independent. Keep $H,y$ symbolic. At termination, on every retained setting, the restricted input and answer have the form

$$
 z=o(H,y)+Tv,\qquad \text{answer}=c(H,y)+Rv.
$$

Here $T$ is injective, $T,R$ are constant, and each substitution deleted one gate. On $H_j$ with zero controls the unique mask forces zero slope. For decision zero controls likewise force zero slope. If a free bit survives, its nonzero direction $(a',b')$ has $a'+\beta_j b'\ne0$ for all but at most one $j$. Choose a nonzero coordinate and activate only its first control. The forced mask changes in that direction regardless of the origin.

For decision instead take a base clique of size $q$ containing $b_j$ and the first endpoint of the designated pair but excluding its twin and every other column vertex. Leave all remaining vertices isolated. Only that pair's edges to column vertices can change. An outsider has degree at most $\max(2,t)<q-1$. Existence is exactly the survival of the designated edge, again contradicting zero slope. This also supplies the decision test for every $t\ge2$.

Thus all $2t$ pivots succeed. Set $y=0$ and preserve arbitrary $H$. If elimination stalls, testing the two endpoints at zero controls or at the indicated active control gives an explicit error. This is a polynomial-description-time transformation, and saved substitutions lift any supplied child error. It does not find every error of an arbitrary circuit. Direct materialization gives all upper bounds.

## U3878. Exact exposure cost, a shared batch and a shortcut

The exposed full frame has cost exactly $C+D$. A circuit returning an arbitrary edited mask plus **all** $t$ test masks on the same banks has cost exactly $S+D$. More generally if the arbitrary mask costs $g$ and a further $u$ ANDs recover all edits from its retained labels and inputs on every YES instance, then

$$
                    g+u\ \ge\ S+D .
$$

To prove all three statements, the available answers give the whole edit table by wires. On one fixed $H_j$ every bank setting is YES, so the coefficient matrix of these extracted outputs on formal AND labels has rank $D$ by U3876. Set $z=y=0$. These outputs now vanish on every base YES graph. Row-reduce their equations with latest labels first, expressing each pivot by raw pins and earlier labels. Replacing the pivot gates preserves the correct computation on that domain, by induction. This leaves the full base task and removes $D$ gates, as in [U3833](masked_diagonals.md). Conversely generate the table once and reuse it for all the answers. On the forced tests alone the entire batch costs exactly $D$, without any base solver.

**A different input to the same circuit is not a simultaneous readout.** On the promise of just one $H_j$, a single length-uniform circuit handles every $j$ with at most

$$
                     2t\log_2 t+2t
$$

ANDs for the mask. Read $j$ from the one-hot filler incidences by affine wiring. To compute $\alpha^j b$, place the power-basis coefficients of $b$ in a zero-extended length-$2t$ register. For each address bit conditionally shift by its power of two, using one AND per register bit via $u+s(u+v)$. There is no overflow. Fixed reduction modulo the minimal polynomial is linear. Add $a$ and pay $2t$ products for the selected column. All other mask bits are affine or constant. The U3770 counting tree starts with each pair's XOR and AND. These are constant on the selected pairs, so on these tests the hidden full trace also has this upper bound. The other count bits are functions of a single one-hot address and can be tabulated by affine wiring.

If $p$ ANDs preprocess the banks independently of the requested column and at most $b_*$ further ANDs answer any given column, then $p+t b_*\ge D$ by simultaneous replication with shared preprocessing. This is tight at both endpoints $(D,0)$ and $(0,2t)$ for separately specialized online circuits. A single variable-address circuit must pay its own selection cost. Compare the overlap warning in [the OTR-5 note](otr5_overlap.md). No general direct-sum premise is used.

## U3879. Randomized failure on one graph and full-rank extraction

Fix the tape of a static circuit mixture, and pivot on $z$ as above with independent fair replies as in [U3853](scalar_query.md). A one reply substitutes the other operand. At each retained setting, a path of depth $s$ has mass $2^{-s}$ under uniform $z$. Its residual coordinate $v$ is uniform. Neither path mass nor direction depends on retained pins. A path that stops with dimension at least $d\ge1$ succeeds at returning the mask under uniform independent $j,y,z$ on $H_j$ with probability at most

$$
 \gamma=\tfrac14+\tfrac{3}{4t},\qquad
 \beta_d=2^{-d}+(1-2^{-d})\gamma
$$

where the upper bound is $\beta_d$.

Indeed the difference between predicted and required second-endpoint bits is affine on the leaf. Its zero fraction is at most the kernel fraction of its linear part. Average that fraction by drawing a uniform direction in the free coordinates. The zero direction contributes one. Any nonzero direction maps to a nonzero bank difference. For at most one column its field evaluation vanishes. For any other column at least one pair of independent fair control bits must equal prescribed bits to match the predicted slope. This costs probability at most $1/4$. No independence across different directions is needed.

Hence any mixture with fewer than $2t-d+1$ gates per tape has success at most $\beta_d$ on some single uniquely solvable instance, chosen before the tape. For $t\ge16$, even $d=1$ gives $\beta_1<2/3$. This improves the high-success requirement of [U3874](mask_edits.md) for this different layout.

For a mixture with per-YES success $p>\beta_d$, the probability of at least $2t-d+1$ deletions is at least $\lambda=(p-\beta_d)/(1-\beta_d)$. Sample the path and tape, returning a constant mask on short paths. Otherwise set controls to zero and sample the free coordinates uniformly. The resulting base mixture saves at least $2t-d+1$ gates and succeeds pointwise with probability at least $\max(0,p+\lambda-1)$. Conditioning on a long path instead gives at least $\max(0,1-(1-p)/\lambda)$, by bounding the mass of recovery failures. Independent rejection sampling costs at most $1/\lambda$ attempts in expectation. The first sampler has a fixed polynomial overhead given an efficient tape sampler and polynomial circuit description. These are sampled-circuit costs, not a gate bound for a multiplexer over all the samples. In particular the full-deletion probability floor alone need not give positive core success.

## U3880. Two evaluations in a single mask

Change the second copy of coordinate $i$ in column $j$ to use $L_{j+1\bmod t}$ instead of $L_j$. It still has its own control. All layout sizes are unchanged. The graph tests still work. Each row of the new editor uses a permutation of the old basis elements, preserving independence and the exact table and exposure results. U3877 still holds by testing the first copy. Use two barrel shifts, with both addresses affine in the one-hot request, for the single test shortcut.

Now for **every fixed** $j$ the forced second-endpoint vector is, up to ordering,
$
 \operatorname{diag}(y)B_j z,\qquad B_j z=(L_j(z),L_{j+1\bmod t}(z)).
$
The $2t$-square map $B_j$ is invertible: subtracting the evaluations determines $b$ and then $a$. Thus the exact deterministic mask cost on a fixed test graph with variable banks is $2t$, by independence of the $2t$ products modulo affine forms and the direct construction.

For uniform $z,y$ on that same fixed test graph, any static circuit mixture of cost at most $2t-d$ with $0\le d\le2t$ has average success at most
$
                         (3/4)^d.
$
The bound is tight for the distribution: compute $2t-d$ of the products and guess zero on the remaining independent products. The same probability is achievable **on every bank input** by a randomized mixture. For each omitted product $uv$ choose independent fair bits $r,s$ and output $us+rv+rs$. The error equals $(u+r)(v+s)$, with probability $1/4$ independently per omitted coordinate. Complete the mask by complements and constants. For a fixed tape these are affine predictions. Consequently the optimal worst-input success at that static mixture budget is exactly $(3/4)^d$. This does not give free variable-times-random-bit multiplications to a circuit with live tape pins.

To prove the bound, repeat the U3879 path experiment at fixed $j$. On a path of residual dimension $k\ge d$, a uniform free direction $v$ can match the predicted slope with probability at most $2^{-\mathrm{wt}(B_jTv)}$ over $y$. Choose $k$ independent rows of $B_jT$. The corresponding bits are independently fair over $v$. Ignoring all other rows gives the upper bound $(3/4)^k$ on the average kernel fraction. This proves the claim including arbitrary tape-dependent redesign. In U3879's extraction argument one can thus use $\beta_d=(3/4)^d$ for the modified layout. For $p=2/3$ and $d=4$, at least $2t-3$ deletions occur with probability at least $269/525$ and the fixed sampler keeps success at least $94/525$ on each base YES. Verification and repetition are additional costs.

**One input for many implementations.** Fix $M$ implementations before choosing banks. Sum the average success inequalities over their cheap tapes, conditioning only on the independent tape, not an input-dependent gate count. There exists a single uniquely solvable instance at the chosen $j$ where the sum of probabilities of a correct answer with static cost at most $2t-d$ is at most $M(3/4)^d$. For $M\le2N$ and $d=\lceil 6\log_2 N\rceil\le 2t$, this is below $1/N$ for sufficiently large encoded length $N$. It does not bound success above that budget. The exact $2t$ solver on the fixed graph prevents extrapolation even by a logarithmic number of gates.

**Adaptive execution.** On the same distribution charge $q_*$ actual binary ANDs and $b_*$ binary control questions, including address choices and stopping decisions. Fix the independent tape and every answer along a terminal path to obtain one affine/AND calculation on the entire unconditioned bank cube. No input-dependent operations other than the charged gates and questions are allowed. Write $c=\log_2(4/3)$. A successful path with $q_*+b_*/c\le 2t-d$ has probability at most
$
 (3/4)^{2t-q_*} \le 2^{-b_*}(3/4)^d
$
by the static bound applied without conditioning on reaching that path. Sum over prefix-free terminal transcripts and average the tape. Thus adaptive cheap success also has probability at most $(3/4)^d$. For faithful paired implementations the same portfolio argument controls the union of static and adaptive cheap success with factor $2M$. Asking all $2t$ controls avoids executed products on this test, which explains the need to charge branches. This is not a unit-cost RAM lower bound.

## One execution and four accounts

In either layout, at any fixed $H_j$, set $a$ to the all-ones coordinate vector, $b=0$, $y$ all ones. Every individual flip among the $4t$ raw bank bits changes the unique mask. For $b$ use invertibility of multiplication by $\beta_j$. Thus one correct deterministic execution requires all $4t$ literal bank acquisitions including preprocessing, even with unrestricted retention. The bound is tight on bank bits. For randomized per-input success $p>1/2$ coupling the same tape before and after a flip forces at least $4t(2p-1)$ expected distinct bank probes there. This concerns raw pins, not free access to precomputed field forms.

The all-input static capacity and this traffic condition apply together without adding gate counts to probes. A fixed kernel with polynomial overhead can run a clocked solver of padded total time $T\ge N$. The [U3817](access_phases.md) simulation generates $O(T^2)$ local records of logarithmic address width, uses two $O(T)$-word rows when streamed and $O(T^2)$ word traffic, charging initialization and reset. A materialized description needs separate storage. Charge construction and evaluation once each. The circuit receives the same input and tape and reproduces every output. Uniform polynomial construction and evaluation imply a polynomial algorithm, unlike independent nonuniform minima.

The new bank is linear in $t$ but the arbitrary graph is quadratic and the literal frame has an address factor. The exact quadratic increments require simultaneous exposure. Even a quadratic hidden increment would remain polynomial. No contradiction follows for unrestricted polynomial budgets, nor is either oracle barrier overcome.
