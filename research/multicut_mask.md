# Several checkpoints and witness-selected columns in one clique mask

26 December 2026. [Reproducible checks](check_multicut_mask.py). Unconditional results for the specified interfaces. No priority claim or complexity class separation.

The single-cut premises are [U3885–U3889](delayed_mask.md). The new points are a self-consistency requirement inside the clique, coding many cuts of one interleaved run by two opposite replays, and a gate estimate that avoids paying for all column choices by a naive union bound. The final construction also gives a polynomial escape.

## U3890. A column selected by its own edited edges

Use [U3770](coupled_hidden.md), [U3811](robust_trace.md), [U3876–U3880](compressed_edits.md) and the cyclic evaluation in [U3881](live_tape.md). Let $t\ge2$ be a power of two, $l=\log_2 t$, $n=2t$. Write $P$ for projection onto the first $l$ coordinates in low-coefficient-first order. Use the uniformly constructible binary field basis $\beta_j=\alpha^j$ of [U3855](last_bank.md), $0\le j<t$. Label $j$ by its $l$-bit expansion. With data $D=(z,y)$ and polarity $r$, set
$$
 z=(a,b)\in\mathbb F_{2^t}^2,\qquad y,r\in\mathbb F_2^n,\qquad
 B_jz=(a+\beta_jb,\ a+\beta_{j+1\bmod t}b),\qquad
 X_j(D)=(B_jz)\odot y .
$$
Coordinates in the output of $B_j$ are binary. The product is coordinatewise. Subtraction recovers $b$ up to nonzero scaling and then $a$, so each $B_j$ is invertible.

The required second-endpoint mask $W$ must satisfy
$$
 \boxed{j=PW,\qquad W=r+X_j(D).}
$$
There is no requested column in the input. Multiple valid columns are allowed, and all estimates permit choosing any of them.

### Literal graph

In the $8t$ paired-bank vertices use $n$ primary pairs and $l$ copy pairs, leaving $4t-2l$ unrestricted vertices. Start with all paired-bank edges. Delete the internal edge of each primary and copy pair. Between copy pair $i$ and primary pair $i$ delete the two edges with opposite endpoint labels, for $i<l$. This leaves capacity $6t-l$. Among the $4t$ singles take $2t+l-1$ fillers and $t$ column vertices. There is room since $l\le t$. Make the fillers a clique complete to all paired-bank vertices and all columns. Give the columns no mutual edges. All unused singles are isolated.

Every column meets every unrestricted vertex. Column $j$ meets just the endpoint labeled $j_i$ of copy pair $i$. Its two base edges to primary pair $i$ are $(1+r_i,r_i)$, **the same polarity across columns**. Toggle both by $X_{j,i}$. No other edge changes. Singles have capacity $2t+l$. Reaching $8t$ therefore takes all fillers, one column, all unrestricted vertices and one endpoint from each primary and copy pair. Copy agreement forces $PW=j$. The edited edges force exactly $W=r+X_j$. Conversely each solution gives such a clique.

Join $k\ge1$ blocks by all cross edges. With $L=4kt$, the graph has $3L$ active vertices and target $2L$. Every block must reach its own capacity. This is one instance with $m=kn$ designated answers. No assumption requires its solver to process blocks separately or in order.

**Encoding and hardness audit.** In the U3770 frame use identical factors for the three products in an active cell, so that both adjacent sums vanish. Set all unused product slots to zero. The U3811 emitter uses unary site count, five field bits, thirteen bounded addresses, overlapping windows and three equal registers. The 00010 loads encode binary pins by 0/1 addresses. The 01111 sum sites and counting tree are those of U3770. For an edge of base value $e$ edited by $uv$, the selected-endpoint 10000 checks forbid nonzero $(1+e)(1+u),(1+e)(1+v),euv$. This is equivalent to $e+uv=1$. Valid checks equal one. Copy constraints are ordinary unedited edges. All variable input fields in this restriction are affine in the raw banks. Each read of a transformed data bit or alias belongs to its block. Charge construction, serialization and access. The bit length is $N=\Theta(L^2\log L)$.

The **full** frame language with an arbitrary base graph remains NP-complete. Apply [U3828](masked_verifier.md) to a verifier, input, unary time and witness bounds with canonical padding and malformed-input rejection. Every fixed NP verifier supplies polynomial bounds. Unroll the accepting computation, encode gate consistency by clauses of width at most three and join consistent literal occurrences across distinct clauses. A clique of clause-count size recovers a consistent satisfying choice and hence a witness. For a graph on $s$ vertices and threshold $1\le q\le s$, choose $k=1$ and a power of two $t\ge\max(2,s)$. Add $8t-q$ mutually adjacent vertices complete to the original graph and pad to $12t$ by isolates. Set all toggles to zero. A qualifying mask recovers at least $q$ original vertices and every $q$-clique extends. Trivial cases can be mapped directly. Verify by checking the layout, aliases and proposed register values in polynomial time. The feedback restriction alone is easy, as shown below.

### YES mass

Use independent uniform $z,y,r$ in each block. The following also holds with $y$ fixed. Let $Z$ count valid columns. Given the data, any column passes with probability $1/t$ over $Pr$ (here $Pr$ denotes the projected polarity). Thus $\mathbb E Z=1$. Let $v$ be the weight of $Py$. For two distinct columns $j,j'$ to pass we need
$$
 j+j'=P(X_j+X_{j'}).
$$
The right side is uniform on vectors supported on the $v$ enabled positions, since multiplication by $\beta_j+\beta_{j'}$ is invertible on uniform $b$. For each $j$ there are $2^v-1$ eligible partners, each with joint success probability $2^{-v}/t$ after averaging $b,r$. Hence
$$
 \mathbb E[Z^2\mid y]=2-2^{-v},\qquad
 \Pr[Z>0\mid y]\ge (2-2^{-v})^{-1}>1/2
$$
by Cauchy-Schwarz. Write $\rho$ for the one-block YES probability in the chosen identical block law. The full YES probability is $\rho^k$. Rejection per block samples the conditioned law with fewer than two trials per block in expectation. A finite cap of $b_0$ trials per block gives abort probability at most $k2^{-b_0}$, preserving the conditional law on completion.

## U3891. A coding inequality across cuts of one execution

Use independent blocks as above, either uniform controls or all controls one. Let $p(x)$ be the law of $X_j$ at any **fixed** column. It is the same for every $j$. For uniform controls it is a product of Bernoulli $(1/4)$ laws. For all ones it is uniform. On a successful run put
$$
 I=\sum_{i=1}^k -\log_2 p(W_i+r_i).
$$
This uses the fixed-column mass evaluated at the actual selection. It does not assume the selected vector has the fixed-column distribution.

Fix a finite clock with padding after halting, and an independent tape. The machine emits each designated label once, in any order, irrevocably. Readable outputs, partial buffers, kernel state, clocks, addresses, caches and tape positions needed to resume belong to the restart state. There is no additional timing channel. Inputs are static. A probe returns one bit from a specified data block or polarity block, possibly a function of that block. Its type, block and question must be determined by the current machine and history. Count all such acquisitions including repeated probes. Mixed functions must be computed from acquired bits or accounted for separately. Internal computation, retention, cancellation and recomputation are unrestricted here.

Assign a checkpoint to each block at any step boundary. Multiple blocks can share one checkpoint. Define:

* $A$ is the number of designated labels emitted before their own checkpoint.
* $h$ counts polarity answers acquired before their own checkpoint.
* $R$ counts data answers acquired after their own checkpoint, including the first step resumed from it.
* $S$ is the length of a prefix-free **joint** description of the restart states at distinct used boundaries, in a code fixed beforehand. A concatenation of individual codes works. Identical retained material can be described once with references. No new physical transfer is presumed.
* $C=0$ for a predetermined assignment. Otherwise send the whole assignment, including needed times, using a prefix-free code of length $C$ fixed in advance. Selection may even depend on the completed run. The state code can depend on the decoded schedule.

For any event $E$ of successful completion, over the original product law and independent coins,
$$
 \mathbb E[{\bf1}_E2^{A-h-C}]\le1,\qquad
 \mathbb E[{\bf1}_E2^{I-A-S-R-C}]\le1.
$$
Consequently
$$
 \boxed{\mathbb E[{\bf1}_E2^{(I-h-S-R-2C)/2}]\le1.}
$$
Neither the state lengths nor the acquisitions need be independent. In particular $R$ is **not** the sum of all suffix read counts across all checkpoints. Every physical probe is priced at most once among $h,R$.

**Forward replay.** Fix all data and the tape. Encode the polarities on successful runs. Send the schedule if needed. Simulate from the beginning, supplying answers to each polarity probe whose block has not yet reached its checkpoint. At each checkpoint supply the missing bits of each newly due $W_i$ in fixed label order. The known early answers and these bits determine $j_i=PW_i$, hence the entire $r_i=W_i+X_{j_i}(D_i)$. Subsequent polarity probes to that block can be simulated. All data probes are known. The length is $C+h+m-A$. The decoder knows when it needs each bit and when to stop. The strings are prefix-free and recover the entire polarity vector on success. Kraft's inequality under uniform polarities gives the first bound.

**Reverse replay.** Fix all polarities and the tape. Generate candidate data using a stream of fair bits. Decode the schedule and state tuple. Process the intervals between successive distinct checkpoints in reverse chronological order, starting with the last interval through the clock. Simulate each interval **forward** from its recorded state. Data for blocks with strictly later checkpoints have already been recovered. Supply one fair bit for each data probe into any block whose checkpoint has occurred. Those are exactly the $R$ probes over disjoint intervals. Polarity probes are known. Retain the simulated late outputs for the analysis.

At the left boundary of each such interval, all outputs at or after that boundary have now been simulated. For each newly due block, supply fair bits for its missing early labels. Compute $j_i=PW_i$, then sample $D_i$ according to its original law conditioned on $X_{j_i}(D_i)=W_i+r_i$, treating that particular $j_i$ as fixed in the sampling rule. Use fresh independent sampling randomness. Reject invalid traces. The procedure needs no simulation before the earliest checkpoint.

For any original successful data tuple the probability of following its exact reconstruction path is at least
$$
 2^{-C-S-R-A}\prod_i\frac{\Pr[D_i]}{p(W_i+r_i)}.
$$
Here $\Pr[D_i]$ denotes the original point mass at the indicated data. The conditional draws remain valid even if the solver chose the mask after inspecting all blocks. The decoder outputs at most one data tuple, so summing these lower bounds proves the second inequality. Average over the fixed quantities and apply Cauchy-Schwarz for the displayed joint bound. These replays are counting arguments, with no assumption that the solver runs either decoder.

**Integer refinement.** With all controls one, $I=m$. On success with $h+S+R+2C\le m-d$, the two integer exponents sum to at least integer $d\ge0$. The sum of their powers of two is at least $2^{\lfloor d/2\rfloor}+2^{\lceil d/2\rceil}$. Thus the unconditional event probability is at most
$$
 \frac{2}{2^{\lfloor d/2\rfloor}+2^{\lceil d/2\rceil}}.
$$
This improves the geometric-mean estimate for odd deficits and also applies to [U3888](delayed_mask.md). No optimality claim for odd deficits is made.

**Why the cut description matters.** Consider a side message chosen from $2^b$ possible schedules depending on $b$ source bits. A decoder given that schedule for free has received up to $b$ bits. The theorem does not charge a fixed public schedule. For a menu of $J$ schedules a fixed code costs $\lceil\log_2 J\rceil$, including when optimizing after the execution.

## U3892. Simultaneous nonlinear work and information on the same YES input

Now take uniform controls. Write $H=H_2(1/4)$ for binary entropy and $0<\epsilon<1/4$. Set $B=h+S+R+2C$. Then
$$
 \Pr[\text{success},\ B\le m(H-2\epsilon\log_2 3)]
 \le e^{-2\epsilon^2 m}+2^{-\epsilon m\log_2(3)/2}.
$$
Indeed for each fixed column tuple the probability of consistency over the polarities given the data is $t^{-k}$. Summing over all $t^k$ tuples, the probability of **any** consistent tuple of total product weight below $(1/4-\epsilon)m$ is at most the fixed-tuple binomial tail, at most $e^{-2\epsilon^2m}$ by Hoeffding. Otherwise $I=m\log_2(4/3)+\mathrm{weight}\cdot\log_2 3\ge m(H-\epsilon\log_2 3)$. Apply U3891 on that part. This step handles biased witness selection.

For nonlinear work use [U3883](live_tape.md). Pay one per binary AND and one per binary question, including data-dependent addressing, output selection and stopping. All other data actions on a fixed path must be affine over the binary field, with unlimited sharing and arbitrary depth. Let $q,b'$ be the respective realized costs. Then
$$
 \boxed{\Pr[\text{success},\ q+b'\le m-kl-d]\le(3/4)^d.}
$$
For each fixed column tuple, fix the tape and polarities. In each block change to the independent uniform coordinates $B_jz,y$. Condition on the first $l$ bits of each of those two vectors. This decides consistency, and the remaining $m-kl$ disjoint product pairs are still independent uniform inputs. All input aliases stay affine. On the event that this tuple is returned correctly, the remaining outputs with polarities removed must equal these products. U3883 gives the stated conditional bound whenever the tuple is consistent. Integrate and sum over tuples. Their consistency probabilities sum to exactly one. This loses only the $kl$ address products, with no further multiplicative $t^k$ loss. The proof permits a different circuit at each length. For a static circuit use $b'=0$ after fixing the tape. No general unit-cost RAM instruction is equated with one affine question.

For a list of $M$ implementations fixed before the input, require each implementation's algorithm and uniform circuit to agree on identical inputs and tapes. Let $p_i(F)$ be its probability of success with at least one cheap condition, namely the above memory budget, adaptive budget, or static AND budget. There exists **one YES frame** $F$ before the coins with
$$
 \sum_{i=1}^M p_i(F)\le
 M\rho^{-k}\left[2(3/4)^d+e^{-2\epsilon^2m}
                  +2^{-\epsilon m\log_2(3)/2}\right].
$$
Apply the union bound then average over the YES law. The factor $\rho^{-k}$ is necessary in this conditioning argument. The portfolio statement permits preselected nonuniform designs but does not simultaneously quantify over all circuits. For $k=t$, fixed $\epsilon$, $M\le2N$ and $d=\lceil 4k+6\log_2 N\rceil$, the right side is below $1/N$ eventually since $\rho^{-k}\le2^k$ and $m=2t^2$. In particular the powers of $N$ in the first term after multiplying by $N$ are bounded by $N^{2-6\log_2(4/3)}$.

## U3893. Matching leading information cost and the escape under redesign

The memory threshold above has a matching leading term for average success **in the checkpoint measure**, even with witness-selected columns. At a common public cut acquire the data before it and read only $Pr_i$ from each polarity vector. Test every column against those first $l$ bits and select the first consistent one. Failure means no solution. Record the selected column indices and the concatenated selected product vector. For fixed $\delta>0$, encode vectors satisfying $I\le m(H+\delta/2)$ by rank in that set. There are at most $2^{m(H+\delta/2)}$ of them by the fixed-tuple product distribution. Use a flag and a raw escape representation otherwise. Binomial counts and ordering by weight give polynomial encoding and decoding. Erase temporary material before the fixed cut, padding to a public clock. The suffix needs only the polarity vectors to emit the masks. Counts, copy decisions and column choices are then determined. The claim concerns the designated mask task, without requiring a complete serialized trace in the same budget.

Here $h=kl$, $R=C=0$, and on the typical event $S\le m(H+\delta/2)+kl+O(\log N)$ bits including fixed control overhead. Thus $B\le m(H+\delta)$ for large $t$ with $k=t$. By the same consistency-weighted union argument for the upper tail, the atypical probability conditional on YES is at most $\rho^{-k}\exp(-2m(\delta/(2\log_2 3))^2)$, tending to zero. Conversely U3892 shows that any fixed fractional saving below $H$ gives vanishing conditional success in that scaling. Therefore the leading rate is $H$ even when optimizing over charged cut schedules. This statement prices the restart description and specified acquisitions only. Encoder runtime, scratch space before the cut and physical writes are additional resources.

**An exact solver without a cut restriction.** In each block enumerate $t$ columns, evaluating only their address coordinates initially. Choose the first consistent column and finish its remaining products, or reject if none exists. The size of the Cartesian product of choices can be $t^k$ but the solver never enumerates it. For instance take zero controls and zero polarities for a unique tuple. To obtain multiple choices it suffices that two columns satisfy the same address equation. A circuit tests all candidates and uses a priority selection network. Shared evaluation and recomputation both remain polynomial. This settles the attempted amplification on this family, even if the machine is required to reset and solve a second input. In the full language an assumed polynomial solver can recognize this template by re-emission and take the easy branch.

### Consequences for the two directions and the four tracks

For a fixed universal polynomial-overhead interpreter, let $D_a(N)$ be the maximum over length-$N$ YES frames of the minimum program length producing **any** verified witness from the frame in $N^a$ steps. Take zero at empty lengths and infinity for a missing program. A uniform polynomial solver gives a constant bound for some $a$ eventually. Conversely an eventual $c\log_2 N$ bound for some fixed $a,c$ suffices by enumerating the polynomial list of programs, simulating and verifying, and hardwiring finitely many exceptions. This applies to the full bounded verifier reduction. Consequently one needs, for each fixed $a$, arbitrarily large YES frames defeating all programs up to $\lfloor\log_2 N\rfloor$ at that clock. U3892 forces only a **budget-qualified** failure. U3893 gives a constant program at a sufficiently large exponent on the test family.

For independent fair generator bits, the conditional Shannon entropy of the challenge given the generator and length is bounded by the number of random bits consumed under a fixed cap. It can equal that cap even for a constant program copying the bits into distinct visible polarity pins with all controls zero. The number of possible outputs does not give an efficient witness decoder. If each of at most $2^s$ instances already has verified success $p>0$ under one clocked randomized solver, $b$ fresh tapes miss some instance with probability at most $2^s(1-p)^b$. This does not create the premise $p>0$ or construct a uniformly good tape list. In growing SAT with polynomially many bounded updates, a verified solver succeeding with probability at least $p$ conditionally at each still-satisfiable attempt fails all $b$ trials with probability at most $(1-p)^b$ by the chain rule. The updates must precede each fresh tape. A deterministic correct solver triggers no failure-only updates. Unbounded updates or a demand for all assignments changes the original search task.

Assume P equals NP. Prefix extension for the padded universal witness is in NP, so one algorithm supplies witnesses in polynomial time. A fixed kernel, initialization, addressing, input validation and reset can all be included in a single-tape polynomial clock $T\ge N$. Generate on unary length $O(T^2)$ local tableau records of $O(\log T)$ bits each. Stream the evaluator with two rows of $O(T)$ words, $O(T^2)$ word traffic and logarithmic address width. Retained descriptions cost extra space. Pay for generation and execution once each. The simulated computation is not an extra run. Output equality holds pointwise with the tape supplied as pins. Polynomial-time uniform generation and evaluation conversely give a polynomial solver. Independent redesign lacks this converse. No inequality above forces these polynomial resources to be exceeded.

The proof uses explicit replay and split output, not a general deterministic direct-sum conjecture. Compare [Fontes et al.](https://arxiv.org/abs/2304.00391), [Beame and Kornerup](https://arxiv.org/abs/2301.05680), [the counterexample to strong deterministic direct sum](https://arxiv.org/abs/2411.19003) and the earlier [U3824 reread analysis](shift_traffic.md). The coding argument tolerates any fixed public local computation with no extra data channel. It supplies no class-level bypass of [relativization](https://doi.org/10.1137/0204037) or [algebrization](https://www.scottaaronson.com/papers/alg.pdf).

## U3894. Coupling the choices and preserving an NP-complete core

This is a different restriction of the **same full frame language**. It removes the independent enumeration shortcut of U3893 at the level of the core. Use $k\ge2$ blocks and $t\ge4$ a power of two. Use the ordinary power basis in coefficient order $1,\alpha,\ldots,\alpha^{t-1}$ in each evaluation. Give columns distinct $l$-bit labels $\lambda_j$ with
$$
 \lambda_j=P\beta_j\quad(j=0,1,2).
$$
These are distinct even for $l=2$ since the third projection is then zero. Complete the labeling in lexicographic order. Use $\lambda_j$ instead of the binary name in the copy-pair edges. A valid column must now meet $PW=\lambda_j$.

Given an arbitrary compatibility relation between three options in each pair of blocks, retain exactly the compatible cross edges between column vertices of different blocks, removing all such edges incident to options outside $\{0,1,2\}$. Keep all non-column-to-column cross edges. No block can exceed its old capacity. All $k$ columns are required, so the extraneous options are impossible. For avoidance of doubt, only edges with **both** endpoints column vertices in different blocks are subject to the compatibility test.

In each block set $b=1$, leave $a$ arbitrary, set $Py$ to all ones and $Pr=Pa$. All other controls and polarities are free. For $j=0,1,2$,
$$
 P(r+X_j)=Pa+P(a+\beta_j)=\lambda_j .
$$
Thus **every** compatible choice tuple extends to exactly one mask, and **every** mask gives such a tuple, for every bank setting. Equations on the remaining $2t-l$ coordinates use the chosen column. Allow the solver to choose the tuple as a function of all banks.

The restricted decision language is NP-complete. A 3-CNF with $k$ clauses gives one block per clause, with its three literal occurrences as options. Repeat literals for shorter nonempty clauses and pad to at least two clauses. Empty clauses are immediate NO cases. Declare occurrences compatible unless complementary. Any assignment satisfying the formula gives a tuple, and pairwise consistency allows extension to a satisfying assignment. The U3890 bounded universal verification reduction applies, with polynomial construction and deterministic witness extraction. One can take $t$ growing, for example the next power of two at least $\max(4,k)$. Validate the restriction by recovering the pins and re-emitting. In particular $a$ is recovered from a loaded field evaluation by removing the fixed multiplier, and the polarities are visible in the base edges. This restriction is a joint search problem, not a claim that any given fixed compatibility graph is hard.

### Exact additive gate price

Let $C_p(k)$ be the minimum number of binary ANDs with free affine wiring for returning the $3k$ one-hot choice bits on every satisfiable compatibility input with probability at least $p$ per input. Use live fair tape pins as in [U3881–U3882](live_tape.md). Let $G_p(k,t)$ be the corresponding minimum for the full clique **mask** of this restricted graph on the raw legal pins. All layouts are fixed per size. Allow arbitrary fanout, cancellation, depth and independent nonuniform redesign. Put $D_*=k(2t-l)$. Then for $0<p\le1$,
$$
 C_p(k)+\max(0,D_*-\lfloor\log_2(1/p)\rfloor)
 \ \le\ G_p(k,t)\ \le\ C_p(k)+D_* .
$$
In particular
$$
 \boxed{G_p(k,t)=C_p(k)+k(2t-l)\quad\text{for }p>1/2.}
$$

**Upper bound.** Run the core circuit once. With one-hot choices the selected field constants in both evaluations and all address labels are affine readouts. Each remaining coordinate needs just one product of a shifted data bit with its own control, followed by a polarity XOR. The rest of the mask is affine. This is a uniform transformation given a uniform core circuit.

**Lower bound.** First fix compatibility edges so the only tuple is all zero options, meaning option index zero in each block. Leave data and nonaddress controls free, with tail polarities zero. Every one of the $D_*$ required tail bits has a distinct monomial $a_i y_s$ within its block because every control $y_s$ is private to its output, even when a data bit occurs twice. Hence the output functions are independent modulo affine functions. The U3881 live rank argument forces rank at least $D_*-\lfloor\log_2(1/p)\rfloor$ on the coefficients of the formal AND labels in these outputs. Keep all original labels unsimplified. Indeed each left-kernel equation requires a linear combination of tape bits to equal a function of the inputs. If the equations are dependent on the tape side, a nonzero combination fails on some input for every tape. Otherwise $h$ independent equations hold with probability $2^{-h}$.

Now change restrictions. Keep **all compatibility edges** symbolic, fix $a=0$ and all tail polarities and tail controls to zero, retaining the prescribed address controls and $b=1$. On every successful run all these tail outputs vanish for every chosen tuple. Their formal label matrix is unchanged since input specialization affects only the affine input terms. Eliminate pivots latest gate first, expressing each pivot as an affine form in earlier gates, input pins and tape. Substitute into all uses. By induction the retained labels and answer bits are unchanged on every previously successful input-tape pair. Extract the one-hot choices, obtaining a core solver with the same success guarantee and the claimed savings. The two restrictions have distinct jobs. No fixed tuple is assumed at recovery. Elimination is polynomial in the description.

This compares legal mask minima. It excludes validation, adder traces and physical XOR routing from the AND difference. Those must still be paid by a general implementation. In particular, the formula gives no lower bound on the growth of $C_p$ itself.

### A joint test on every satisfiable core

For $t>4$ in the second evaluation take coefficient indices $4,\ldots,t-1$ starting from zero. For every allowed choice, $\beta_{j+1}$ has zero coefficients there. The $s=k(t-4)$ selected coordinates are exactly disjoint products plus polarity, independent of which compatible tuple wins. Fix all other free pins except the matching $a$ bits. The address polarities $Pa$ remain prescribed and are data aliases. Give the $s$ data bits, their matching controls and polarities independent fair values. All these inputs are YES on **each** fixed satisfiable compatibility core.

U3891 applies to these designated bits with their own block sizes and with $X_i$ the ordinary coordinate products. Every other varying physical field depends solely on a data block or a polarity block. The reverse replay needs no choice information to decode these bits. U3883 and the U3892 proof therefore give the same portfolio bound with $m$ replaced by $s$, $\rho=1$, and the nonlinear budget **$s-d$**. Take $k=t$ and $d=\lceil6\log_2 N\rceil$ to make the sum below $1/N$ for $M\le2N$ eventually. The hard core can be chosen before the banks. This does not add the per-size AND minimum to a particular adaptive path cost.

### The short-program test transfers in both directions

Fix a polynomial-time choice of $t=t(k)$ as above. For a core input $x$ let $F(x,u)$ be its coupled frame with legal bank parameters $u$, and $F(x,0)$ its canonical specialization with all free parameters zero. Use the same interpreter convention as U3893. Let $K_a^R(v)$ be the shortest program producing any valid answer for relation $R$ at $v$ within $|v|^a$ steps. For each exponent $a$ there exist fixed exponents $b,c$ and fixed additive description overheads such that, on sufficiently large YES cores,
$$
 K_b^{\rm core}(x)\le K_a^{\rm mask}(F(x,0))+O_a(1),\qquad
 K_c^{\rm mask}(F(x,u))\le K_a^{\rm core}(x)+O_a(1).
$$
The first wrapper emits the canonical frame, simulates the program and extracts the tuple. The second recovers the core from any legal frame, simulates its program and completes the selected mask. A fixed wrapper takes the rest of the program as payload. Both lengths are polynomially related and simulation has polynomial overhead. No index for an arbitrary bank is built into the first wrapper. Consequently growing the bank entropy cannot by itself increase the worst-case required program length beyond that of the underlying core after polynomial clock adjustment. Likewise, a proof of unrestricted hardness on this family must address the core. This is an equivalence of targets, not a separation.

### Literature and scope

The clause compatibility reduction follows the usual [Karp clique construction](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf) in its literal-occurrence form. For background on the circuit measure see [Boyar and Find](https://arxiv.org/abs/1407.6169). The deletion used here is the success-preserving formal-label argument of U3882. The gate bound applies at a length to solvers correct at that guarantee on all YES inputs. A single fixed input can always be answered by hardwiring its mask. The outlier bound above places the solver list before the input choice.
