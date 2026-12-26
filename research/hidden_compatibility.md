# Hidden compatibility edits, overlapping products and exact matching tests

26 December 2026. [Finite checks](check_hidden_compatibility.py). Scoped unconditional results. No complexity separation or priority claim.

This changes [U3890 and U3894](multicut_mask.md) in two ways. The graph determining permissible choices is itself edited by hidden products. Some of the very same products can also control the returned endpoints. We determine the exact deterministic increment, including the saving from this reuse. The randomized analysis below uses a matching of simultaneous tests instead of the one-coordinate tests in [U3874](mask_edits.md).

## U3895. A full square-order increment for hidden compatibility

Use $k\ge2$ blocks with options $0,1,2$. The base CSP has arbitrary unary domain pins $d_{ia}$ and binary tables $H_{ijab}$ for $i<j$. A witness is a one-hot option per block satisfying every domain and table. Empty domains are permitted. The answer on NO inputs is unrestricted for search. Let $C(k)$ and $A(k)$ be the respective minimum deterministic binary AND counts for this search and for total decision, with affine maps over the binary field free. The unary pins are part of both minima.

Put
$$
 {\cal E}=\{(i,j,a):i<j,\ a\in\{0,1\}\},\qquad m=|{\cal E}|=k(k-1).
$$
Supply independent bits $x_e$ and controls $y_e$. In the edited CSP the table entries for $a,b<2$ are
$$
 H'_{ijab}=H_{ijab}+x_{ija}y_{ija}.
$$
Entries incident to option 2 are unchanged. This toggles the two entries of each active row together. Neither the products nor $H'$ are outputs. Let $W(k),B(k)$ be the edited search and decision minima. Then
$$
 \boxed{W(k)=C(k)+m,\qquad B(k)=A(k)+m.}
$$
This holds even if **all** $y_e$ are copies of a single control. Arbitrary sharing, cancellation, recomputation and independent redesign per length are allowed. The search answer still has only $3k$ bits.

### Proof

Compute the products once and invoke the base solver for the upper bounds. For the lower bounds apply [U3859](deep_leaf.md) and [U3872](mask_edits.md). Keep domains, tables and controls symbolic. At the earliest AND seeing a free $x$ coordinate, set an operand involving one such coordinate to zero by solving for that coordinate. Substitute everywhere and delete the AND. Earlier gates do not see free coordinates, so this has no cycle. At termination
$$
 x=o(d,H,y)+Tv,\qquad \mathrm{output}=c(d,H,y)+Rv,
$$
where $T$ has full column rank and both matrices are constant. This follows by substituting affine forms of the free coordinates with offsets depending only on retained inputs. The number of eliminated coordinates equals the number of pivots.

At zero controls, singleton domains and all-one tables, the unique answer forces $R=0$. The same holds for decision. Suppose some row $e=(i,j,a)$ of $T$ is nonzero. Set every control to one. Give block $i$ domain $\{a\}$, block $j$ domain $\{0,1\}$ and every other block domain $\{2\}$. Set tables to ones except for the target row, whose two active entries are $(1,0)$. Other edits cannot matter since every other block uses option 2. The target answer is uniquely $b=x_e$ for **both** values of $x_e$, regardless of the origin $o$. This contradicts zero slope. For decision instead require option 0 at $j$, giving decision $1+x_e$. Thus no row survives. Restore zero controls and arbitrary domains and tables. The reduced circuit solves the base task.

All choices in elimination can be made in polynomial time in the circuit description. A stalled path supplies two explicit tests, at least one erroneous, by varying a surviving direction. This is a conditional diagnostic given a stalled path, not a general polynomial-time refuter. The neutral option and the complementary pair avoid the possible one-gate loss in U3872 on a different graph model.

### Realization in one literal GCR-7 and OTR-4-v2 frame

Use the paired-bank convention of [U3770](coupled_hidden.md), the literal gates in [U3811](robust_trace.md) and the field layout of U3894. Let $t\ge8$ be a power of two, $l=\log_2t$. Each block has $8t$ paired-bank vertices and $4t$ singles. The target is $8t$ per block. A physical pair is a slot for two edges to a single, with their internal adjacency chosen by the base graph.

* Use $2t$ primary pairs and $l$ address-copy pairs. Delete the internal edges of these pairs and enforce agreement of the first $l$ primary choices with the copies by deleting opposite-label edges as in U3890.
* From the remaining $4t-2l$ vertices use **three more physical pairs**, called mirrors. Each mirror has its internal edge, and there are no edges between distinct mirrors in the same block. Keep all other paired-bank edges. Capacity is now $6t-l-4$.
* Use $2t+l+3$ fillers forming a clique complete to the paired bank, and $t$ mutually nonadjacent columns. There is room since $l+3\le t$. All remaining singles are isolated locally. Each column meets all fillers except that one designated filler accepts only allowed domain options among columns $0,1,2$. A column of index $j<3$ meets only its own mirror among the mirrors. The three unrestricted choices meet every remaining ordinary unrestricted vertex. Column labels on the copy edges are $P\beta_j$ for $j=0,1,2$, with $P$ selecting the first $l$ power-basis coordinates and $\beta_j=\alpha^j$. These labels are distinct. Excluded columns cannot reach capacity, whatever their paired edges.
* The singles contribute at most $2t+l+4$. Attaining $8t$ forces all fillers, an allowed column, both vertices of its mirror, one endpoint per primary and copy pair and all remaining unrestricted vertices. In the basic hidden test the primary labels are the address label followed by zeros. Realize this by the U3894 settings below with all free tail pins zero.
* Start with all cross-block edges. For $i<j$, make both edges from mirror $a$ of $i$ to column $b$ of $j$ have base value $H_{ijab}$. Toggle both by the specified row product for $a,b<2$. No other cross edges are edited. Cross edges thus test exactly the selected ordered pair of options. Each attaining mask exposes the one-hot tuple and is affine in it in the basic hidden test. No block can exceed its capacity, so requiring $8kt$ vertices forces every block to attain it.

In a cell with a common toggle use three identical product slots, so both adjacent sums vanish. Use zero products otherwise. In the U3811 emitter the site count is unary, each site has five bits and thirteen bounded addresses, the registers agree, and the selector uses overlapping windows. The 00010 loads use addresses 0 and 1. The 01111 adjacent sums vanish as specified. For selected endpoints the 10000 checks forbid nonzero $(1+e)(1+u),(1+e)(1+v),euv$ for base $e$ and toggle $uv$. They hold exactly for $e+uv=1$. The mask count tree enforces the size. A legal mask extends to the trace. Check input validity by re-emission including all aliases. All variable input pins here are affine in the raw bits and can be recovered by the prescribed loads. The exact cost is for the mask on legal inputs. Validation and the complete counting trace are separate computations.

For hardness use the [U3828](masked_verifier.md) bounded universal verifier, including program, data, unary step and witness bounds, canonical padding and malformed-input rejection. Each fixed NP verifier supplies polynomial bounds. Unroll the accepting computation and express the gates and acceptance by clauses of width at most three. Repeat literals in shorter nonempty clauses, dispatch empty clauses separately and pad to at least two clauses. One block represents one clause. Its options are the literal occurrences. Allow all domains and join occurrences unless complementary. With zero controls the compatible tuples are precisely consistent choices of one literal per clause. They extend to satisfying assignments, from which the verifier witness is decoded. Conversely an accepting computation supplies such choices. Both the basic restriction and the extension below are NP-complete for decision with polynomial witness recovery. This is the usual [clause compatibility reduction](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf) embedded in a single frame. With fixed $t=8$, the independent-control family uses $\Theta(k^2)$ raw bits and $N=\Theta(k^2\log k)$ serialized bits. Thus $m=\Theta(N/\log N)$. This is larger relative to the frame than the U3894 mask increment alone.

## U3896. Exact cost when a hidden edit is also an answer coordinate

Restore the U3894 tail. Per block take a binary field element $a_i$ of degree $t$, second field element one, and $2t$ control and polarity bits $u_i,r_i$. Set $Pu_i$ to all ones and $Pr_i=Pa_i$. For chosen column $j\in\{0,1,2\}$ the primary second endpoints are
$$
 W_i=r_i+u_i\odot (a_i+\beta_j,\ a_i+\beta_{j+1}).
$$
Use the same complementary base adjacencies and identical-slot toggles as U3894. This gives the required first $l$ labels. For excluded columns use the cyclic evaluation of U3890. All $D=k(2t-l)$ remaining coordinates are called tail bits.

Choose $s\le\min(m,k(t-4))$ distinct edits and assign them injectively to second-evaluation positions $(i,h)$ with $4\le h<t$. At such a position **identify** $x_e=(a_i)_h$, $y_e=(u_i)_{t+h}$. For the remaining edits keep independent private factors. The assigned position returns $r_{i,t+h}+x_ey_e$ because the selected basis element has zero there. The same product can change compatibility, including whether a tuple exists. The other positions may depend on the actual selected tuple. Use an efficiently specified assignment and polynomial $t(k)$ for uniform statements.

Let $G_s(k,t)$ be deterministic AND cost for the full clique mask. Then
$$
 \boxed{G_s(k,t)=C(k)+D+m-s.}
$$
For the upper bound evaluate all $m$ edits before solving the effective CSP. Use the resulting choices to form the selected field constants by affine maps, reuse the $s$ products and compute the other $D-s$ tail products.

For the lower bound restrict all domains to option 2 and take all tables one. No edit affects that tuple. With tail polarities zero every tail coordinate has a distinct quadratic monomial in the corresponding data bit and its private control. This is true even though data bits occur twice. The formal AND-label matrix of the tail outputs therefore has row rank $D$ modulo affine inputs. Now take the recovery restriction with all field data, tail controls and tail polarities zero. Retain arbitrary domains, tables and **unassigned** edits. All tail labels are zero on success. Apply [U3882](live_tape.md) by row reducing the label equations latest first and substituting each pivot by earlier labels and affine inputs. On every previously successful input the remaining gates and answer agree by induction. Delete $D$ gates. The remaining tuple solves the hidden-edit problem with $m-s$ edits. The U3895 pivot argument applies verbatim to any subset of rows. This gives the lower bound. At zero tail pins the selected address and mirrors still encode the entire tuple.

In particular, when $t\ge k+3$ one can identify every edit with a tail product. The total extra cost is then just $D$, even though a hidden edit can change the correct witness. Counting the two uses separately would overstate the cost by $m$. The equality is for deterministic circuits. The live rank step alone does not justify applying deterministic pivots to randomized per-input success.

## U3897. Exact success on a distribution of simultaneous compatibility tests

Use the **basic hidden** frame, independent controls, even $k$, and the following distribution on YES inputs. Select a uniform perfect matching of blocks. Orient each pair $i<j$ and independently choose one fair row $a\in\{0,1\}$. Denote these $k/2$ marked rows by $M$. On a matched pair use source domain $\{a\}$ and target domain $\{0,1\}$. Set the marked active entries to $(1+r_e,r_e)$ with fresh fair polarity $r_e$. All other entries are one. All $x$ bits are uniform, marked $y$ bits are independent fair and other $y$ bits zero. The unique target option is $r_e+x_ey_e$. All inactive comparisons pass.

For a set $S\subseteq{\cal E}$ write
$$
 F(d)=\max_{|S|=d}\mathbb E_M (3/4)^{|S\cap M|}.
$$
For $0\le d\le m$ the exact maximum average probability of a correct mask with at most $m-d$ static ANDs is **$F(d)$**. This includes independently redesigned circuits, randomized mixtures and live circuits with independent fair tape pins. This is an average statement with a deterministic optimizer.

**Attainment.** Omit products in a maximizing set and compute all others. The default one-hot vector at a block is $(d_{i0},1+d_{i0},0)$ on these domains. XOR the sum of incoming computed products and the sum of incoming $1+H_{ij,a,0}$ terms over $a=0,1$ (with that block as target) into both first bits. Sources have no marked incoming row. Targets have exactly one, with $1+H_{ij,a,0}=r_e$. Complete the mask affinely. Errors occur precisely when some omitted marked product equals one. This proves the claimed value. Finding an extremal set efficiently is not assumed.

**Upper bound.** Fix a tape. Run the symbolic elimination in U3895, now retaining **both** answers to each pivot question. Under uniform $x$ each pivot reply is fair conditional on the previous replies at every fixed retained input, since a free bit has coefficient one. Hence the path distribution is independent of the matching, polarities and controls. The matrices $T,R$ depend on the path but not on those retained inputs. Conditioned on a path, the surviving coordinates are uniform. There are at least $d$ independent rows of $T$. Choose $d$ of them as $S$ before exposing $M$.

For the $b=|S\cap M|$ corresponding target bits, equality requires affine equations in the free variables with row slopes $R_{\rm target}+y_eT_e$. The targets are distinct. Conditional on the matching, their $y_e$ bits remain independent and fair. Success is bounded by two to the negative rank of this system. Make the independent $T_e$ rows coordinate rows by a column change and keep their $b$ columns. This gives a fixed square matrix plus independent fair diagonal toggles.

For any binary square background, the mean of $2^{-\mathrm{rank}}$ under $b$ such toggles is at most $(3/4)^b$. Delete the last row and column. If the minor has rank $r$, both completions have rank at least $r$ and at most one has rank $r$. Indeed the last column above the corner must be in the minor's column space and the last row to the left must be in its row space. In that case clearing them fixes a unique corner for rank $r$. Average and induct. Taking expectations over the matching, paths and tape proves the upper bound. This argument uses no guessed sensitivity of a fixed circuit implementation.

## U3898. Exponential deficit and randomized extraction

For even $k$ put $\mu=d/(2(k-1))$. Then
$$
 (3/4)^\mu\le F(d)\le \exp(-7\mu/32)=\exp(-7d/(64(k-1))).
$$
In particular a static circuit or mixture with worst-case success at least $p>0$ needs at least $m-(64/7)(k-1)\ln(1/p)$ ANDs in its size budget, even if only required to solve the matching tests. This is quadratic minus a linear term for fixed success.

**Proof.** Fix any set of $d$ rows and let $Z$ count its hits. Each row has probability $1/(2(k-1))$, so Jensen gives the lower bound. For $d>0$, choose a uniform member of the set and force it into the marked matching. If its pair is already present, set its mark. Otherwise replace the two pairs at its endpoints by the required pair and a pair of the former partners. Give the latter a fresh fair mark and keep all other marks. For a fixed forced row the result is uniform conditional on its presence by symmetry on the other vertices and independence of marks. Thus the new hit count $Z^*$ satisfies
$$
 \mathbb E[Zf(Z)]=\mu\mathbb E[f(Z^*)],\qquad Z^*\le Z+2 .
$$
For $g(s)=\mathbb E e^{-sZ}$ and $s\ge0$, $-g'(s)\ge\mu e^{-2s}g(s)$. Integrate from zero to $\ln(4/3)$ to obtain the bound. This uses the bounded size-bias method of [Arratia and Baxendale](https://arxiv.org/abs/1306.0157). At $d=0$ both bounds equal one.

**Transfer above base search.** Let a mixture of circuits of cost at most $Q$ have error at most $\epsilon$ on every edited YES input. For $1\le d\le m$ put $\beta=\epsilon/(1-F(d))$. If $\beta<1$, there exists a mixture for the base problem of cost at most $Q-m+d-1$ and error at most $\epsilon/(1-\beta)$, useful when the latter is below one.

Indeed sample a circuit and a pivot path as in U3897. On paths leaving at least $d$ free variables the conditional matching success is at most $F(d)$ by the same proof. Their mass is at most $\beta$. Condition on the remaining paths and set the controls to zero. Fill surviving free coordinates uniformly. Before conditioning, the pivot process reproduces uniform $x$ at every fixed recovery input. Conditioning on an event of mass at least $1-\beta$ increases the failure bound to at most $\epsilon/(1-\beta)$. Each retained path deleted at least $m-d+1$ gates. This is a mixture construction, with expected rejection-sampling overhead at most $1/(1-\beta)$ given a sampler. It is not a live-tape circuit of that cost.

For example at $\epsilon=1/3$ and $d=\lceil 16(k-1)\rceil\le m$, the base success exceeds $0.43$ by the exponential estimate. It can be amplified by independent retries and verification at additional cost. At smaller constant errors the transfer can preserve success above half without retries. No claim of exact randomized additivity follows.

## U3899. Same input for three costs, with an explicit escape

The U3897 law supports three bounds at once. Put $n=k/2$. Conditional on the matching, the unmarked $x$ bits, and the tape, the $n$ target bits expose independent products masked by independent polarities. The primary and mirror layout adds no nonlinear input pins. For an adaptive algorithm, [U3883](live_tape.md) bounds success with at most $n-b$ binary ANDs plus charged binary questions by $(3/4)^b$. Condition also on the polarities for this application. Every data-dependent address, branch and selection must be charged and all other on-path data actions affine.

For memory, use the designated second one-hot bit of each target at a specified physical label. Apply [U3891–U3892](multicut_mask.md) with one designated product per matched pair, **without** conditioning on polarities. The matching can be public to the counting decoders. For each such bit assign a checkpoint. Count each polarity answer before its own checkpoint in $h$ and each data answer after its own checkpoint in $R$. Include all restart information in one prefix-free description of length $S$ and a run-dependent schedule in a prefix-free description of length $C_0$ (zero for a predetermined schedule). Then $B=h+S+R+2C_0$. Outputs must be irrevocable or included as accessible state. A raw acquisition may be a function of one block of data or one polarity. Mixed operations are computed from acquired bits. Repeated copies are aliases. For $0<\delta<1/4$, success with $B\le n(H_2(1/4)-2\delta\log_2 3)$ has probability at most
$$
 e^{-2\delta^2 n}+2^{-\delta n\log_2(3)/2}.
$$
There is no YES conditioning factor since every test is YES. The bounds count each input acquisition at most once among $h,R$. Summing snapshots as if retained data had to be regenerated is unnecessary.

For $P$ implementations chosen before the input, let $p_i(F)$ be the probability of success with **at least one** of the memory, adaptive or static ($m-d$ ANDs) budgets above. Within a faithful implementation demand identical outputs on identical inputs and tapes. Average the union bound to obtain a single YES frame with
$$
 \sum_{i=1}^P p_i(F)\le
 P\left[e^{-7d/(64(k-1))}+(3/4)^b+
 e^{-2\delta^2 n}+2^{-\delta n\log_2(3)/2}\right].
$$
For $P\le2N$, $d=\lceil32(k-1)\ln N\rceil$, $b=\lceil 6\log_2 N\rceil$, $t=8$ and fixed $\delta$, this is below $1/N$ eventually. The static term now tests nearly $k(k-1)$ hidden gates even with only $k/2$ selected answer bits. This is not a claim that the adaptive or memory term has that scale. Each static bound allows arbitrary nonuniform redesign. The common frame covers only the preselected list.

**Escape.** A single uniform circuit solves all the matching tests using $m$ ANDs by U3897. The promise test is polynomial to recognize by inspecting domain and row patterns, checking marked disjointness, inactive controls and the frame. The matching solver can also just validate its answer. A solver for the entire problem can form all edited tables, pass them to a core solver and extend its tuple using U3896. The compatibility tests now depend on products also used by the witness. They still admit preprocessing before the tuple is known. Giving the solver full retention, cancellation, arbitrary sharing and repeated reads leads to no further compulsory cost.

### Uniformity, resource and barrier audit

The core reduction preserves the short-program test of U3894 in both directions with polynomial clock overhead. On a given edited input compute the effective core, simulate a program that solves that core and complete the mask. Conversely embed a core at zero controls, run the frame program and project. The encoding and projections are fixed algorithms and the lengths are polynomially related. No extra advice depending on the banks is supplied. The forward direction uses the **effective** core, which can differ from the base table. An unconditional separation needs every clocked uniform solver to fail on some YES input at arbitrarily large lengths. One may enumerate all programs up to $\lfloor\log_2 N\rfloor$ and verify their answers. If this covers all large YES inputs at any fixed polynomial clock, then P equals NP. The matching test above does not defeat the direct implementation at larger polynomial budgets.

If P equals NP, prefix extendibility for the padded universal verifier gives a deterministic polynomial witness solver. Include initialization, reset, validation, addressing and a fixed kernel in a single polynomial clock $T\ge N$ after bit-level simulation. On unary length a generator emits $O(T^2)$ bounded-fan-in local tableau records with logarithmic address width. A streamed evaluator uses two rows of $O(T)$ words and $O(T^2)$ word traffic. Storing the entire description costs $O(T^2\log T)$ bits. Charge construction and evaluation once each, with identical tape pins. Conversely polynomial uniform generation and evaluation give a polynomial solver. Nonuniform minimization does not supply a generator. AND counts, path work, peak storage and traffic are distinct costs.

Under the collapse to P implied by P equals NP, a polynomial search for an existing failure with an explicit clock still presupposes that a failure exists. For the algorithm-to-lower-bound direction, each legal residual after the exact deletion can be an arbitrary base compatibility solver. Nothing here makes it a restricted ACC circuit or bounds its nonlinear gates below the number of free pins by a useful margin. The hypothesis required for a transfer such as [Williams' ACC result](https://people.csail.mit.edu/rrw/acc-lbs-ccc.pdf) is missing. The current construction does not show a separation across [relativization](https://doi.org/10.1137/0204037) or [algebrization](https://www.scottaaronson.com/papers/alg.pdf).
