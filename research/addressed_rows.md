# The price of selecting hidden rows in a single clique mask

26 December 2026. [Finite checks](check_addressed_rows.py). Scoped unconditional results. No class separation or priority claim.

[U3895–U3899](hidden_compatibility.md) leave a gap between a nearly quadratic static charge and a linear adaptive charge. We change the test distribution. Sources may repeat, and a bit of an arbitrary core witness controls every selected row. We determine the exact static success curve on each fixed YES core and obtain a leading-constant adaptive bound even for inverse-polynomial success. The lower bounds charge different features of the same computation. They cannot be added.

## U3900. A witness bit shared by all addressed rows

Use $n\ge2$ core blocks forming the unrestricted domain-and-table problem of U3895, with one-hot answer $z$ and deterministic search AND minimum $C(n)$. Add $n$ binary source blocks followed by $n$ binary target blocks. Write $c=z_{1,1}$ for the indicator that core block 1 chose option 1. Binary tables force every source to equal $c$ by testing the selected option of core block 1. For each target $j$ choose one source $I_j\in[n]$. Write $y_{ij}=[I_j=i]$, supply data $x_{ij}$ and choose a polarity $r_j$. At the marked pair $(I_j,j)$ the active base entries for source option $a$ are
$$
 (1+a+r_j,\ a+r_j).
$$
All other source-target entries are one. Use the same edit $x_{ij}y_{ij}$ for both source options in a pair. Leave everything else unrestricted except the core and stated constraints. All bit operations are over $\mathbb F_2$. Thus the only possible target option is
$$
 w_j=c+r_j+x_{I_j,j}.
$$
Both $c$ and each $w_j$ are exposed by a fixed one-hot coordinate, so their XOR is observable even if the solver chooses a different core answer on every input. Each core answer extends uniquely. The raw polarity is recoverable by summing $1+H_{ij,0,0}$ over sources. Use the row entries themselves, with no input pin containing a product with $x$. Check one mark per column, the complementary entries, aliases and all constant fields. This is an explicitly restricted family, not the independent-control law of U3897.

**Encoding audit.** Use the basic hidden frame of [U3895](hidden_compatibility.md), [U3890](multicut_mask.md), [U3811](robust_trace.md) and [U3770](coupled_hidden.md), with $t=8$ and $3n$ blocks. In each block the 64 paired-bank vertices have 16 primary pairs, 3 copy pairs, 3 two-vertex mirrors and 20 remaining vertices. At most $16+3+2+20=41$ fit. Among 32 singles, at most 22 fillers and one column fit together. The target 64 forces both capacities. Only an allowed column can meet all fillers, and it selects its own mirror. Copies of the first three primary choices enforce its label. In the basic setting the remaining choices are fixed. The two mirror-to-column edges test exactly the chosen table entry. For the edits use three identical products in the affected physical cell. Both adjacent XORs vanish. For a selected pair the three forbidden bits $(1+e)(1+x),(1+e)(1+y),exy$ vanish exactly when $e+xy=1$. The literal overlapping-window loads, sums, self-checks and weight tree are those of U3811. A mask extends to a trace and projects back by wires. Re-emission checks the unary site count, five field bits, thirteen bounded addresses per site and aliases. Invalid encodings are NO. Costs here concern **mask search on legal inputs**, with affine maps and fan-out free. Full verification, trace generation and validation are separate polynomial operations. All physical mask bits are affine in the one-hot choices. The serialized length is $N=\Theta(n^2\log n)$.

For completeness take the bounded universal verifier of [U3828](masked_verifier.md) with program, data, unary time and witness limits, length-tagged padded witnesses and rejection of malformed strings. Each NP verifier supplies its own polynomial bounds. Unroll its polynomial clock, encode each Boolean gate by its local clauses of width at most three, and assert acceptance. Pad short clauses by repetition and use at least two clauses. Handle empty clauses by a fixed contradiction. Make one core block per clause with its three literal occurrences as options. Forbid complementary choices between clauses. A consistent selection extends to an assignment by filling unused bits arbitrarily, hence to a verifier witness. Conversely an accepting computation provides consistent choices. Append any legal banks above, for example first-source marks and zero data and polarities. The equivalence and polynomial witness maps prove NP-completeness for decision and completeness for polynomially balanced NP witness search under witness-preserving reductions. The address portion alone is easy.

## U3901. Exact static curve and deterministic increment

Write $D=n(n-1)$. Fix any YES core. Choose the $I_j$ independently uniformly with replacement and all $x,r$ bits independently fair. For a static circuit with at most $D-d$ binary ANDs, $0\le d\le D$, write $d=nu+v$, $0\le v<n$. The optimal average probability of a correct mask is
$$
 F_n(d)=(1-u/(2n))^{n-v}(1-(u+1)/(2n))^v
 \ \le\ \exp(-d/(2n)).
$$
This permits arbitrary circuit redesign per length, sharing, cancellation, and independent random tapes. Attainment on a fixed core may hardwire any one valid core answer. Over **all** cores the exact deterministic AND minimum is
$$
 C(n)+D.
$$

**Upper construction.** For each column choose a reference $i_0$. The selected data bit equals
$$
 x_{i_0,j}+\sum_{i\ne i_0} y_{ij}(x_{ij}+x_{i_0,j}).
$$
Use $n-1$ ANDs and add $r_j,c$ affinely. Omit $u$ terms in each of $n-v$ columns and $u+1$ in each of the others. A column errs only when its mark hits an omitted term and the two data bits differ. This gives the product above. With no omissions, run the core solver once.

**Lower bound.** Fix the tape. Use the two-child elimination of U3897 with $x$ free and all other inputs retained. At the earliest AND whose operand sees a free bit, branch on that operand, solve for a free bit with coefficient one and replace the AND by zero or its other operand. Earlier gates are independent of the remaining free bits. Each pivot reply is fair conditional on previous replies for every fixed retained input. Along a path of $a$ pivots, write
$$
 x=o+T f,\qquad (w_j+c)_{j=1}^n=b+L f
$$
for the original data and the circuit's projected outputs. The offsets may depend on retained inputs. The matrices depend only on the path, since substitution changes linear coefficients by fixed row operations. The free vector $f$ is uniform, $T$ has rank $n^2-a$, and the path law is independent of the addresses and polarities.

Project the rows of $T$ modulo the span of all rows of $L$. The rank left is at least $n^2-a-n=D-a$. For $a\le D-d$ choose $d$ independent projected rows before seeing the marks. If $s_j$ of them belong to column $j$, the rank of the success equations with slopes $T_{I_j,j}+L_j$ is at least the number of marked hits among the chosen rows. Conditional success is at most two to the negative of that rank. Independence of the addresses gives an upper bound $\prod_j(1-s_j/(2n))$. Moving one unit from a higher count to a lower count increases this product whenever the counts differ by at least two. The balanced counts give $F_n(d)$ and fit within $n-1$ omissions per column. Average over paths and tapes.

For exact all-core search, every path must have at least $D$ pivots, since any shorter path has positive probability and conditional success strictly below one on a fixed YES core. Retain the core symbolically, follow a fixed path, fix any legal marks and polarities and set surviving free bits to zero. The substitutions give a legal extension of **every** core. Project the remaining circuit to the core choices. It has lost at least $D$ ANDs, proving the increment. This extraction does not charge a separate physical execution of the projection.

## U3902. Adaptive address cost, including errors

Use the [U3883](live_tape.md) adaptive cost $b$, one per binary AND or binary control question, including all data-dependent addressing, stopping and selection. All other data actions on a fixed path are affine. Pad to a finite clock with timeout a failure. For any fixed YES core and the law above, put $K=n^n$. For every integer $0\le h\le n$,
$$
 \Pr[\text{success and } b\le B]
 \le 2^{-(h+1)}+\frac{2^B}{K}{n\choose h} n^h 2^h .
$$
For exact success within budget, $B\ge\log_2 K$. At inverse-polynomial success in $N$ the bound is $B\ge n\log_2 n-O(\log^2 N)$. If the address law is instead a uniform permutation, the same bounds hold with $K=n!$. This version does not need independent address columns.

**Proof.** Fix the tape and polarities. Refine each AND into a binary question about one operand, after which its value is affine on that path. Thus there are at most $2^B$ terminal paths of cost at most $B$. On one path the equations in $x$ have coefficient space $A$ of rank $s$, and the projected answers $w_j+c$ have rows $L_j$ on $x$. These are fixed independently of which addresses reach the path. For each address tuple the path has mass zero or $2^{-s}$ over $x$. Conditional on reaching it, correct answers have probability at most $2^{-q}$ where
$$
 q=\dim\operatorname{span}\{e_{I_j,j}+L_j\bmod A:1\le j\le n\}
$$
and $e_{i,j}$ is a coordinate vector. All paths with $q>h$ contribute at most $2^{-(h+1)}$ in total by conditioning on the path and addresses.

For $q\le h$ choose $h$ columns containing a spanning subset and guess their addresses. There are at most $\binom nh n^h$ choices. Enlarge $A$ by their discrepancy rows to $A'$ of dimension at most $s+h$. In each remaining column all possible coordinate vectors must lie in $L_j+A'$. If there are $a_j>0$ possibilities, differences from one reference provide $a_j-1$ independent vectors in $A'$. These differences have disjoint supports across columns. Hence
$$
 \prod_j a_j\le 2^{\sum_j(a_j-1)}\le 2^{s+h}.
$$
An empty column contributes no tuples. Ignoring permutation constraints only increases the count. Multiplying by path mass $2^{-s}$ cancels the cost of allowing mixed parity questions about the data. Sum over paths and divide by $K$. For an exact solver all reachable paths have $q=0$, so the high-rank term is absent. For success $p$ take $h=\lceil\log_2(1/p)\rceil$ when at most $n$, making that term at most $p/2$.

**Sharpness.** With a known core answer, query the parity of the marks of each half of the candidate set to locate each source by bisection, then use the selected wire on that path. This uses at most $n\lceil\log_2 n\rceil$ binary questions with replacement, exact for powers of two. With a permutation remove each used source, costing at most $\sum_{i=1}^n\lceil\log_2 i\rceil$. The free affine work can require a full scan. The bound prices control and nonlinear actions, not all instructions. For a variable core the core solver must also run. No adaptive direct sum with its cost is assumed.

The comparison with [randomized parity decision tree direct sums](https://arxiv.org/abs/2412.06552) is methodological. Here leaves can return arbitrary affine answers, and address choices can be dependent. The counting argument above is self-contained.

## U3903. Same input with memory, helper and implementation accounting

On a fixed YES core and the independent address law, condition on the addresses, all unmarked data and the tape. The remaining $n$ marked data bits and $n$ polarity bits are independent and fair. The addresses may be public for this memory bound only. Count the second one-hot target labels as the designated outputs. With [U3891](multicut_mask.md) checkpoints define
$$
 M=h_0+S+R+2C_0.
$$
Here $h_0$ counts polarity answers before their own checkpoints, $R$ counts data answers after their own checkpoints, $S$ is a prefix-free joint description length for all distinct restart states, and $C_0$ is a prefix-free schedule length, zero for a fixed schedule. Count every raw acquisition at most once across these two probe totals. A raw acquisition is from one data or polarity block. Compute mixed functions from acquired bits. Charge all resumption information including kernel state, timing, addresses, readable outputs and caches. Emitted labels are irrevocable unless included in accessible state. Then
$$
 \Pr[\text{success and } M\le n-g]\le 2^{1-g/2}.
$$

Indeed split successful runs by the actual core bit $c$. For each fixed value use designated labels $w_j+c$, with that bit built into both replay decoders. Do **not** condition the input distribution on the solver choosing that value. On this event the labels are marked data XOR polarity. With $A$ early labels, forward replay sends schedule, early polarity answers and missing labels to recover all polarities given the data, length $C_0+h_0+n-A$. Reverse replay sends schedule and restart states, then replays the intervals in reverse order, each internally forward. Late data probes and missing early labels suffice to recover each due data bit given its polarity, length $C_0+S+R+A$. These are prefix-free by the fixed decoding rules of U3891. Kraft gives event-weighted moments at most one with exponents $A-h_0-C_0$ and $n-A-S-R-C_0$. Cauchy-Schwarz gives the exponent $(n-M)/2$. Sum over the two possible core bits. This avoids assuming that the solver's witness is independent of the banks. This measure is neither peak storage nor total physical traffic.

Let $P_0$ be the size of any preselected portfolio of implementations. For each count the probability of a correct answer with **any** applicable small budget, static ANDs at most $D-d$, adaptive cost at most $B$, or $M\le n-g$. Within a simulation require identical answers for a fixed input and tape. For every YES core there is one legal extension where the sum of these probabilities is at most
$$
 P_0\left(F_n(d)+2^{-h-1}+2^B {n\choose h}(2n)^h/n^n+2^{1-g/2}\right).
$$
This follows by averaging a union bound, without independence between costs. Static circuits have a fixed size for a fixed tape. The argument also covers separately redesigned circuits in the preselected list. For $P_0\le2N$ take $h=\lceil5\log_2 N\rceil$, $g=2h+2$, $d=\lceil10n\ln N\rceil$ and
$$
 B=\left\lfloor\log_2(n^n)-\log_2\left({n\choose h}(2n)^h\right)-h\right\rfloor .
$$
Eventually these are in range and the sum is below $1/N$. Any protocol with at most $L$ bits of helper replies, including all helper-dependent signals, can be covered by $2^L$ padded reply scripts when the remaining machine is fixed. Count those scripts in the portfolio. This does not charge an unbounded transcript as a short hint.

### Testing the escape and the two uniformity directions

Computing all the address products, or scanning the marks and retaining one wire per column, needs only polynomial resources. For the full family, remove the address blocks, solve the original core, then extend. Conversely use zero data, fixed first-source marks and zero polarities and project. Neither direction fixes a witness in advance. This makes the search equivalence uniform and isolates exactly what the cheap portfolio misses. One may even replace the appended portion by a fixed direct implementation after any circuit redesign.

Assume one deterministic polynomial-time decider for the complete problem. The prefix-extension language of the universal verifier is in NP, so the same decider after reduction recovers witnesses one bit at a time. Rechecking the answer also converts witness search to decision. The exponent is in the full encoding length. Include a fixed kernel, initialization, address manipulation, I/O and reset for the next input in a bit-machine clock $T(N)\ge N$. A unary-length generator writes $O(T^2)$ bounded-fan-in records by local tableau simulation with halting padding. The full description uses $O(T^2\log T)$ bits. Construction takes polynomial bit time. A two-row evaluator executes $O(T^2)$ local updates with $O(T)$ live words and $O(T^2)$ word traffic, including constant passes for initialization and clearing. Words have $O(\log T)$ bits. Store the full description separately if retained. Fixed tape pins reproduce identical outputs for each tape. Count generator and evaluator work once each, with the simulated machine and kernel already inside the tableau. Conversely polynomial uniform construction and evaluation yield a polynomial algorithm. No independent nonuniform design supplies a generator automatically.

The exact residual $C(n)$ can be arbitrary. Even an adaptive address bound for every fixed core does not prove any lower bound on discovering a core witness above every polynomial. The controls are preprocessable. The sizes here do not violate the direct simulation and establish neither a nonrelativizing nor a nonalgebrizing separation.
