# Removing many gates with one selector in ordinary half-clique search

26 December 2026. [Finite checks](check_routed_clique.py). Exact results for the stated interfaces. No priority claim or complexity class separation.

Use binary AND count with affine wiring over the binary field free. Permit arbitrary depth, fanout, cancellation, retained values and independent nonuniform redesign. A deterministic search circuit returns any qualifying membership mask on YES and may output any mask on NO. Write $S_k$ for minimum cost on all graphs on $2k$ vertices with threshold $k$, $S_k^{\mathrm{exact}}$ when the mask must have size exactly $k$, and $D_k$ for decision. Use $k\ge2$. Subscripts on these three quantities are half the vertex count.

## U3868. A routed graph with an exact witness cost

Let $L=2^a$, $a\ge1$. The independent inputs are the edges of an arbitrary graph $X$ on $2k$ vertices and an $a$-bit address $j$. Form $L$ copies of $X$, with no edges between copies. Add a clique of $b=2k(L-1)$ anchors. For each address bit reserve a disjoint set of $k+1$ anchors, possible since $a(k+1)\le b$. An anchor in that set joins every vertex of copy $i$ precisely when the corresponding bits of $i$ and $j$ agree. Remaining anchors join every copy. The graph on $2K$ vertices has threshold
$$
 K=b+k=(2L-1)k.
$$
All edge pins are constants, copies of input bits or complements. Labels are fixed and the map is uniform. The size is polynomial for polynomial $L$. By a circuit on the routed family we mean a circuit on these independent pins. Equivalently it can take the labelled expanded graph under the image promise, since $X,j$ can be read back by wires.

Every qualifying clique uses some copy, uses at most one, and uses at least $k$ vertices there. A wrong copy misses at least $k+1$ anchors, so it supplies at most $2k+b-k-1=K-1$ vertices even if complete. A core clique extends by using the addressed copy and all anchors. Decision on the family therefore has cost exactly $D_k$. The solver can project the active copy's mask on every YES input.

Let $W_{k,L}$ be the minimum cost for ordinary threshold search on this routed family. Then
$$
 \boxed{S_k+(L-1)(2k-1)\ \le W_{k,L}\le S_k+(L-1)2k.}
$$
In particular the lower bound applies to $S_K$. No product array or computation history is requested.

**Exact fixed-anchor version.** The following distinction matters. Require exactly $k$ vertices from the addressed copy and all anchors in the answer. Its cost is
$$
 \boxed{S_k^{\mathrm{exact}}+(L-1)(2k-1)+(k\bmod 2)(L-1-a).}
$$
A mask of size $K$ alone could omit some anchors. We do not impose the fixed-anchor condition on a general half-clique solver.

**Proof of the lower bounds.** Keep address zero for recovery. Collect the outputs in copies other than zero. Write these outputs as affine forms of the raw inputs and all formal AND labels. Their coefficient matrix on labels must have rank at least $(L-1)(2k-1)$.

For each $k$-set $T$ take the graph $X_T$ with precisely the edges of the clique on $T$. Its only qualifying core mask is $1_T$. On the routed graph the answer is forced, including every anchor. Compare the four evaluations at $(X_T,i),(X_T,0),(X_U,i),(X_U,0)$ for any $i\ne0$. Their XOR cancels every raw affine term. The output in the collected copies is supported only in block $i$ and equals $1_T+1_U$ there. These differences span the even-parity space of dimension $2k-1$, since a single exchange generates any two-coordinate vector. The blocks are independent. This is an intrinsic constraint on every correct circuit, consistent with the redesign warning in [U3840](restart_projection.md).

For odd $k$ sum each collected block to one parity bit. On the forced inputs at fixed $T$ these are the $L-1$ singleton indicators of nonzero addresses. Modulo affine functions of the address they span dimension $L-1-a$: they form a basis of functions vanishing at zero before quotienting, and the affine ones in this space are the $a$ linear forms. Thus the image of the label matrix after block parities has at least this dimension **in addition** to the even subspaces already in its kernel under that projection. This improvement holds also for ordinary threshold search.

Now fix address zero. The collected outputs must vanish on every YES graph. Pivot their equations with latest gate columns first, as in [U3833](masked_diagonals.md) and [U3844](shared_feedback.md). Each pivot expresses one label by raw pins and earlier labels. Replace these products and drop their gates. Induction preserves every correct execution at zero, including its core mask. The remaining circuit therefore costs at least $S_k$ or $S_k^{\mathrm{exact}}$ respectively. This step uses only formal linear algebra, runs in polynomial description time and does not require testing semantic circuit equivalence. If rank is deficient, the forced test inputs above give a polynomial refutation: use a fixed reference set and all single exchanges from it (the complete bipartite exchange graph is connected), and every address. If a child fails on a supplied YES input, the original at address zero must fail there too.

**Upper bounds.** Compute one core mask. At each internal binary routing node split its vector $v$ into $sv$ and $v+sv$ for one address bit $s$. There are $L-1$ splits. In the fixed-anchor case route only the first $2k-1$ coordinates. Recover each last coordinate by parity and, when $k$ is odd, its address indicator. All indicators can be made from the squarefree address monomials using $L-1-a$ ANDs, one per monomial of degree at least two. This matches the fixed-anchor lower bound. Compare the vector model of [Find and Boyar](https://arxiv.org/abs/1407.6169).

**One-bit restriction.** At $L=2$ the fixed-anchor cost is exactly $S_k^{\mathrm{exact}}+2k-1$. One address bit can be fixed, leaving every original edge pin free, and at least $2k-1$ gates can be removed from any correct circuit even without fixing the anchors in the answer. The two possible addresses jointly force the rank. We do not claim that those gates simplify by local constant propagation. The graph is larger and that one bit is copied into many edges. Recursing on this family grows the number of vertices too: each stage's guaranteed increment is at most the increase in mask length. The upper construction also pays only linearly in that increase above a core solver. This evades the one-pivot accounting in [U3866](shared_selector.md) but cannot on its own yield superpolynomial growth.

## U3869. A randomized loss bound via simultaneous successful addresses

Use mixtures of static circuits, cost the maximum AND count, with success at least $p$ on each YES input. Write $S_{k,p}, W_{k,L,p}$ for the corresponding costs. Fix $2\le h\le L$ and a positive integer $d$. Put
$$
 B=\binom{2k}{k},\qquad
 \gamma=\frac{h-1}{L}+\binom Lh\,2^{(d-1)/(h-1)}/B,\qquad
 p'=1-\frac{(1-p)(1-\gamma)}{p-\gamma}.
$$
For $p>\gamma$ and $p'>0$,
$$
 W_{k,L,p}\ge d+S_{k,p'}.
$$

Fix a tape with collected label rank below $d$. For any $h$ addresses let $\mathcal T$ be the $k$-sets on which all $h$ answers are correct. If nonempty, fix $U\in\mathcal T$ and let $v$ be the dimension spanned by $1_T+1_U$ for $T\in\mathcal T$. The four-point test using one of the $h$ addresses as reference gives at least $(h-1)v$ independent directions. Indeed the address differences are independent even on dropping block zero since the deleted entry of an even vector is determined by the others. Their tensor products with a basis of the $v$-space are independent. Hence $|\mathcal T|\le 2^v\le2^{(d-1)/(h-1)}$. A union bound over address subsets shows that the tape's average success over uniform $T,j$ is at most $\gamma$.

Consequently the mass of tapes with rank at least $d$ is at least $(p-\gamma)/(1-\gamma)$. Condition on these tapes, fix address zero and apply the same pivot substitutions. They preserve every successful zero-address execution even if the circuit fails elsewhere. At any given YES core the unconditional failure mass at zero was at most $1-p$, proving the stated guarantee. No efficient conditioning sampler is asserted. For $L=8,h=3,p=2/3,k\ge 16$ take $d=1+2(\lfloor\log_2 B\rfloor-10)$. Then $\gamma\le1/4+56/1024$ and $p'>0.35$. The constant success can be amplified by verified trials at additional cost. This is search with possible failures, not a one-sided decision separation.

## U3870. Decision and witness recurrences on unmodified half-clique

Use the maximal coordinate padding of [U3746](affine_padding.md) with $r=1,2$ new pairs, each an anchor and an alternative. Matched edges are absent. Removable pins are all alternative-to-old edges and all unmatched new edges incident with alternatives. The other pins, including all old edges, stay symbolic. Then
$$
 \boxed{D_{k+1}\ge D_k+2k,\quad D_{k+2}\ge D_k+4k+3,\quad S_{k+1}\ge S_k+k.}
$$
These are relative bounds above the actual smaller minima. Compare [U3795](rank_cuts.md) for stronger absolute witness bounds in some ranges.

**A useful extra bit in the deletion argument.** Run [U3859](deep_leaf.md) on the removable coordinates. For clarity, at the earliest AND whose operand sees a free removable bit, solve that operand to either zero or one for the bit. The preceding gates depend only on retained pins, so the substitution introduces no cycle. Replace the AND by zero or its other operand respectively and continue on both branches. For each retained setting the leaves partition the removable cube. On recovery join the anchors to all old vertices and each other. Every smaller solution extends, and no large solution uses more than $r$ new vertices. The decision is independent of all removable pins at recovery. Every terminal leaf has an affine output on residual coordinates with slope independent of the retained pins. This follows from syntactic pivots: the eliminated vector is a retained-dependent origin plus a fixed linear embedding of free coordinates. Every child fiber is nonempty for every retained setting. Thus the slope vanishes also at the test setting. An odd number of accepting test assignments now forces a singleton leaf, since every positive-dimensional affine leaf has even cardinality and a constant answer. All removable coordinates on that path are charged. Recover the smaller circuit by the same replies. Existence does not assert an efficient path finder.

**One pair.** Test with the anchor isolated and the old graph complete between $k$ independent pairs and empty within them. The alternative must be used with one old vertex per pair. Each pair needs at least one of its two incident pins, giving $3^k$ accepting settings on $2k$ bits.

**Two pairs.** Test with both anchors joined to all old vertices but not each other. Write $u$ for the edge between alternatives, $v,w$ for the two unmatched alternative-to-anchor edges. For the same old graph let $P_i$ say that alternative $i$ has a neighbor in every old pair, and $P_{12}$ that both alternatives have a common neighbor in each old pair. The test is
$$
 (vP_1)\lor(wP_2)\lor(uP_{12}).
$$
For each fixed set of spokes this has odd weight on the three new bits exactly when all three predicates hold, equivalently when $P_{12}$ holds. Each old pair permits $16-9=7$ patterns with a common neighbor. Thus the parity is odd and the maximal $4k+3$ coordinate charge is attained by this method.

**Witness with one pair.** At recovery use an old graph $X_T$ to force the old output bits constant. Thus those bits have zero slope at every test leaf. On the one-pair test, if the constant old answer is not a transversal the leaf has no YES point. Otherwise YES within that leaf is exactly the condition that the $k$ specified spokes are one. Necessity uses correctness on YES only. Sufficiency follows from the displayed clique. These are at most $k$ affine equations in leaf coordinates. An odd number of YES points forces some leaf of dimension at most $k$, giving at least $k$ deletions. At recovery the projected old bits now solve arbitrary old inputs. This proof neither assumes a fixed choice of witnesses nor charges the cost of a hypothetical witness oracle.

## U3871. Exact decision overhead of the original coupled edits

Use [U3770](coupled_hidden.md) with the [U3811](robust_trace.md) encoding checks. Let $\ell\ge2$, $g=\ell^2$, $H$ an arbitrary graph on $3\ell$ active vertices, and $A_\ell$ its decision AND minimum at target $2\ell$. The two paired-to-single edges per cell are toggled by separate products $x_i y_i$, $1\le i\le 2g$. A third independent product per cell enters the two adjacent sums only. Write $F_\ell$ for the coupled decision on the raw pins at this fixed layout. Then
$$
 \boxed{M(F_\ell)=A_\ell+2g.}
$$
This sharpens an absolute gate floor such as [U3813](odd_trace.md) to an exact **increment above the unrestricted active graph cost**. No formula for $A_\ell$ is assumed.

**General substitution.** For any total Boolean function $f(H)$, toggle any $s$ distinct essential coordinates by independent products $x_i y_i$. Direct implementation adds $s$ ANDs. Conversely, apply the [U3851](scalar_query.md) operand substitutions to the $x_i$ alone, keeping $H,y$ symbolic and choosing reply zero at each step. If the process stops with a free variable, the output difference in that variable is a fixed constant. The substituted vector of first factors is $o(H,y)+Tv$ with $T$ fixed injective. At $y=0$ the difference must be zero. Choose a nonzero entry in the corresponding column of $T$, say at $i$. Set $y=e_i$ and choose a background where toggling coordinate $i$ changes $f$. The two endpoints differ exactly in edited coordinate $i$, regardless of the origin. This contradicts the fixed difference. After all $s$ deletions, $y=0$ recovers $f$ with every old coordinate still free.

Here each edge is essential by taking a complete graph on exactly $2\ell$ vertices containing its endpoints with all remaining vertices isolated. The two endpoint answers are directly known. Thus there is a polynomial-time transformation of a supplied decision circuit which either exhibits a failing input or returns a circuit with $2g$ fewer ANDs for the active graph task. Any child failure lifts by evaluating the saved substitutions. No branch search is needed. This does not detect every failure of an arbitrary candidate.

**Physical scope and completeness.** The OTR-4-v2 frame has the unary site count, five field bits, thirteen bounded addresses per site, overlapping selector windows and equal registers of U3811. Raw bits are loaded by 00010 sites with literal 0/1 addresses. The 01111 gadget gives $xy+zw$ by cases on $x$. Free mask sites, the counting tree and endpoint checks impose an exact-size clique in the edited graph. For a selected edited pair the three U3811 obstruction terms are $(1+e)(1+x),(1+e)(1+y),exy$ for base bit $e$. Their simultaneous vanishing is exactly $e+xy=1$. A clique therefore extends to a valid frame, and every witness gives a clique. Adjacent sums always have their determined values and do not alter existence. The raw language is polynomially verifiable. The exact increment is for the raw function and the fixed legal affine image with wire recovery. A solver required to validate arbitrary encodings inherits the lower bound, not necessarily the matching upper count.

For universality start with [U3828](masked_verifier.md), supplying the verifier, data, unary time and witness bounds, canonical padding and rejection of malformed encodings. A clocked verifier circuit with a gate for each local update reduces to 3-CNF by Boolean gate constraints and acceptance. Make one vertex per literal occurrence, joining consistent choices from different clauses, with threshold the number of clauses. A threshold clique gives a consistent choice and an assignment, and conversely. For a graph on $n$ vertices and threshold $t$, add $n-2t$ universal vertices if nonnegative, otherwise $2t-n$ isolates. This gives an equivalent half-clique instance. For $2\ell$ vertices and target $\ell$, join $\ell$ universal vertices to get the active problem. Use zero products. Trivial sizes can be handled separately and half-clique can be padded by a universal and an isolated vertex to adjust parity. Thus the family is NP-complete. Search retains the usual witness reductions. A polynomial-time decider for the family solves witness-prefix extension by this universal encoding, with a polynomial clock on every input.

**Combination without double counting.** The full frame witness bound of U3770 is the active mask-and-count-trace minimum plus $3g$. After its three-product substitutions the entire active graph is still arbitrary. At $\ell=K=(2L-1)k$, attach $\ell$ universal vertices to the U3868 graph. Projecting any active mask leaves at least $\ell$ vertices of that graph. Thus the full frame cost is at least
$$
 3g+S_k+(L-1)(2k-1)+(k\bmod2)(L-1-a).
$$
The substitutions use disjoint surviving gates in sequence. The decision identity similarly yields $M(F_{k+2})\ge 2(k+2)^2+D_k+4k+3$ by U3870. These are relative bounds. They need not be stronger numerically than all absolute bounds. In particular, do not add the search routing increment to decision: on the routed family, decision ignores the address.

### One execution with a reduced output interface

Even if raw input copies and counting traces are omitted from the answer, suppose a deterministic exact solver must return a clique mask and the adjacent sums. Set all $6g$ raw product factors to one and set the base graph so the edited graph is complete. Each single factor flip changes a mandatory sum and affects at most one edited edge, preserving feasibility. Each selected base edge must also be read because toggling it invalidates that mask but still leaves a feasible graph. Hence this single YES execution needs at least
$$
 6g+\binom{2\ell}{2}
$$
distinct literal bits delivered, counting preprocessing and dividing by word width for a read-count bound. This bound is tight at this point: test all factors and the edges of one fixed proposed clique, return it and the sums if verified, otherwise fall back to a complete algorithm. For the full literal witness with decision, [U3814](odd_trace.md) already charges all raw bits. These are different interfaces. This example does not force repeated reads after retention.

For a fixed solver use [U3817](access_phases.md) with padded time $T$ including fixed kernel overhead. Uniform local update circuits can be generated from length in polynomial time, writing $O(T^2)$ records of $O(\log T)$ bits. Give the same tape to obtain identical output on every input and tape. A streaming evaluator can use two rows of $O(T)$ words, logarithmic addressing, polynomial initialization and reset, and $O(T^2)$ word traffic. Count construction and execution once each and do not count the simulated program again. Polynomial-time uniform polynomial-size circuits conversely give a polynomial algorithm. Nonuniform size bounds allow independent redesign without supplying a builder. Lower bounds on capacity do not multiply by traffic on one path. No superpolynomial resource-or-error result, nonrelativizing step or nonalgebrizing step follows.

Related context: [Golovnev et al. on limits of gate elimination](https://eccc.weizmann.ac.il/report/2016/119/) and [U3738 on pivotal inputs](continuations.md). The proof here uses output equations after specialization. It does not extrapolate a local rewriting obstruction to an optimal redesigned circuit.
