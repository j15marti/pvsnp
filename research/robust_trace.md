# Adaptive elimination on the coupled GCR-7 and OTR-4-v2 frame

25 December 2026. [Finite checks](check_robust_trace.js). Unconditional lower bounds for specified costs and a polynomial simulation. No class separation or claim of literature priority.

## Encoding audit

We use the single static frame of [U3770](coupled_hidden.md), not two separately solved instances. Let $l$ be even, $g=l^2$. Among $3l$ active vertices there are $2l$ paired vertices and $l$ others, called singles. The target is $2l$, equivalent to half-clique after adding $l$ isolated vertices. For each pair and single, take three disjoint input products $a=x_1y_1,b=x_2y_2,c=x_3y_3$. The two incident pair-to-single edges in base graph $H$ are toggled by $a,b$ respectively. Require an exact-size clique in the edited graph and the adjacent sums $(a+b,b+c)$ in every cell, with the full frame trace. Addition is XOR. Neither the three products nor edited adjacency bits are supplied.

We checked the literal gates against the [U3758 five-bit convention](otr4_matrix_prefix.md) and U3770 section 2. With $m$ sites the code has unary $1^m0$, five field bits and thirteen addresses of width $\lceil\log_2(m+1)\rceil$ per site. The three registers agree. The selector chooses one of two overlapping four-bit windows, with operand multiplexers reading the common register. The route XORs an earlier value or zero. Operand reads may be self-referential. Invalid encodings are rejected. Fix a deterministic emitter for U3770, including tree ordering and zero padding, so its image can be recognized by reading raw pins and re-emitting. Repeated address copies of one raw bit must agree.

* Site 1 is constant one. The 00010 site with selector zero loads a bit by reading its 0/1 address twice. No physical position encodes two raw variables. The 01111 adjacent-sum gadget for $xy+zw$ uses selector $x$ and operands $z,\operatorname{mux}(x,w,y),\operatorname{mux}(z,x,w)$. Its two cases give $zw$ and $y+zw$. The first alternative is selected on zero.
* A free mask site uses zero operands and itself as controller of a route to zero or one. The U3770 binary adder tree and final NAND fixed point force weight $2l$. For endpoints $p,q$, the 10000 site with selector zero and route to one imposes $v=1+vpqLT$ using operands $\operatorname{mux}(p,0,v),\operatorname{mux}(q,0,L),T$. For a base edge $e$ edited by $xy$ use $(L,T)=(1+e,1+x),(1+e,1+y),(e,xy)$. Complements of base edges are earlier sites. Each $T$ fits one multiplexer. When both endpoints are selected this enforces $e+xy=1$. For unedited edges use $(1+e,1)$. All valid checks equal one.

Thus a clique extends to a frame witness and every answer exposes the mask and sums by wires. There are $\Theta(l^2)$ sites, $3m$ witness bits and $N=\Theta(l^2\log l)$ encoded bits. Verification takes polynomial bit time. The following restriction proves NP-hardness and supplies the robustness needed below.

## U3811. Deleting an adaptive prefix while retaining an NP-complete core

Use an arbitrary graph $J$ on the paired vertices. Split the singles into $l/2$ independent twin pairs, complete between different pairs and complete to $J$. Set all products to zero. A solution needs at least $k=3l/2$ vertices in $J$, and any $k$-clique there extends. A **single** pair-to-single edge deletion preserves YES by using the alternate twin. This assertion concerns existence, not persistence of the original answer.

For any nontrivial CLIQUE instance on $n$ vertices with target $t$, choose even $l\ge 2n$. Add $k-t$ universal clique vertices joined to the original graph and fill the rest of the $2l$ positions with isolated vertices. A $k$-clique exists exactly when the original graph contains a $t$-clique. Trivial cases can be mapped to fixed instances. This proves NP-completeness even on the zero-product restriction. The solver below must be correct on the **whole** frame family, including nonzero products.

Let $D_l$ be the minimum worst YES depth of any finite binary parity-query tree on $J$ returning an affine vector at each leaf that marks a clique of at least $k$ vertices on YES. NO outputs are arbitrary. Trees can be nonuniform and exponentially large. Consider any deterministic clocked frame solver represented by a branching computation with free affine operations, paid binary ANDs and paid one-bit affine questions on available wires. Branches may change the entire remaining computation. Allow arbitrary sharing, cancellation, retention and recomputation. Every executed AND and question costs one. Then some YES execution with **all products zero** costs at least

$$3g+D_l.$$

This extends the straight-line specialization of [U3763](otr4_excess.md) and [U3770](coupled_hidden.md) to an adaptive path. Compare the hybrid model in [U3740](memory_continuations.md) and the parity simulation in [U3776](hidden_flats.md). The deleted operations may be interleaved with the surviving ones.

**Proof.** Resolve each AND by querying one operand, yielding either zero or the other operand. After conditioning on earlier replies, every wire is affine. This gives a parity tree of depth at most the paid path cost. Now construct a tree on $J$ alone. Keep every unprocessed product pair free and keep the eliminated coordinates as affine substitutions along the simulated path.

When a question involves a free coordinate $x$ of a product $xy$, set $y=0$ and solve for $x$ to make the answer zero. This is an affine substitution and deletes the question. Substitute globally on that continuation. Previously constrained questions remain satisfied and every eliminated product stays zero. Questions involving no remaining product variables are asked on $J$, or skipped if constant. Which pivot to use depends only on the symbolic path. No evaluation of an unknown graph bit is free. Substitutions can be evaluated backwards once $J$ and surviving variables are fixed.

Fix a YES graph reaching a leaf. If some pair remains, set every other surviving pair to zero and let that pair range over all four assignments. The resulting original inputs reach this same leaf. All are YES by the twin property, since at most one graph edge can change. A required adjacent sum has mixed difference one on the two bits. After the affine substitutions the leaf's output has mixed difference zero. This contradiction forces deletion of all $3g$ pairs on every projected YES path. In particular, the argument needs no common clique across the four assignments.

At each such leaf project the paired-vertex mask. It is affine in $J$ and gives a valid core solution. On other leaves any leftover variables may be set to zero. The new tree has a YES path of length at least $D_l$ and the reverse substitutions give one actual input with all products zero realizing that path and the deleted questions. This is an existence proof. The expanded tree is not a proposed polynomial-time compiler.

**Explicit bound.** Partition the $2l$ core vertices into $l/2$ independent pairs and $l$ singleton parts. Use all $M=\binom{2l}{2}-l/2$ cross-edge variables. Exactly $k$ parts exist, so every solution is a transversal. The decision polynomial has degree $M$ by the orbit argument of [U3795](rank_cuts.md). Indeed swapping within the pairs gives even nontrivial orbits, and among fixed graphs exactly the all-cross-edge graph accepts.

For each leaf containing a YES input multiply its path indicator by the sum over transversals of the product of their $\binom{k}{2}$ edge bits and the $l/2$ selected pair-position mask bits from that leaf. Sum over leaves in the binary field. The result equals decision. On NO every edge product vanishes. On YES exactly one term survives. A path indicator has degree at most the depth and the mask factors are affine. Consequently

$$
D_l\ge M-\binom{k}{2}-l/2=(7l^2-10l)/8.
$$

We may take the hard input for this explicit numerical bound on the multipartite restriction. For the possibly stronger $D_l$ bound use the unrestricted core. Reading every edge gives $D_l\le\binom{2l}{2}$. Thus this query count alone cannot give a superpolynomial bound.

## U3812. Simultaneous charges without adding representations

On the same input of U3811, assume a conventional explicit input store. Its initial layout is fixed and holds the literal frame bits or raw pins, with no free input-dependent summaries. Count input reads starting at initialization, including preprocessing. Every correct run reads at least one raw coordinate of each of the $3g$ product pairs. Otherwise change that unread pair to $(1,1)$. The old product was zero. The twin property preserves YES, but a required sum changes. Determinism would leave the execution and output unchanged. Repeated physical copies count as access to the same coordinate.

When the core has clique number exactly $k$, at least $2l-k=l/2$ singles must be selected. A larger core clique could require fewer singles. For the explicit multipartite bound every mask necessarily takes $k$ core vertices and $l/2$ singles. Every one of the $k l/2$ selected cross edges must be read as a base pin. Otherwise deleting it preserves feasibility via its twin but invalidates the specific returned mask. These flips may leave the restricted layout, which is why correctness on the full family is necessary. With at most $w$ input bits delivered per read the explicit hard run therefore has

$$
wQ_{\rm in}\ge 3g+3l^2/4.
$$

This counts actual input delivery, not instructions or distinct addresses of already cached copies. The estimate is for an input interface delivering literals. An arbitrary parity oracle does not satisfy it. A full witness must be emitted explicitly, with no free output pointers. A hardwired wire from an input to an output is input delivery if that interface is being charged.

For a bit-level program using a fixed kernel, let $a$ and $b$ count the binary ANDs and explicit single-bit branches actually executed across application and kernel together. Track memory as an array of at most $S$ slots, including input, code if data-dependent, and temporary storage. If data-dependent address choices are still implicit, charge $d_i$ bits for the address or selector of each such access. At a fixed transcript the address bits are affine in available wires after expanding all arithmetic into affine operations and binary products. Query them to select the slot, then read or overwrite by wiring. Include allocation, indirect control, and output selection in the same way. Fixed addresses and previously determined bits require no new questions. Reads and writes do not receive a second charge as multiplexer circuits if resolved by these questions. Thus on one run

$$
a+b+\sum_i d_i\ \ge\ 3l^2+(7l^2-10l)/8,\qquad
wQ_{\rm in}\ge15l^2/4 .
$$

For binary slot addressing $d_i\le\lceil\log_2 S\rceil$ per unresolved access, with additional offset bits charged if needed. The lower bound is on a joint quantity. An input-oblivious kernel can have no data-dependent branches of its own. A program implemented by a kernel that performs every logical step explicitly can count each logical event at its execution site. If it uses a different algorithm internally, apply the result to the actual implementation. No claim is made that separate worst cases of unrelated programs coincide.

Separately, any one circuit at this length handling every valid input, including independently redesigned nonuniform circuits, has at least

$$3l^2+3\binom l2-l$$

binary ANDs in the free-affine basis. By [U3770](coupled_hidden.md) it needs $3g$ plus the core mask-and-trace cost. In that core make the $l$ singles a universal clique and partition the remaining $2l$ vertices into $l$ independent pairs. Apply [U3795](rank_cuts.md) to the transversal on those pairs. This is a **whole-circuit** bound, valid for the circuit used on the hard run because the circuit is fixed across the length. It is not a count of gates switching on that particular input. The stronger static bound uses a different restriction to certify the common hardware size. Do not add it to the execution inequality.

## Four-track closure test

Take one clocked program on a universal encoding of an explicit verifier circuit, input data and unary witness length, with output padding and a fixed malformed-input convention as in [U3809](repeated_matching.md). For each scale use the fixed combined-frame verifier and pass the literal frame as data. This is a positive input projection with polynomial length overhead. Each fixed NP verifier can be compiled with its own polynomial verification bound. The full encoded length is charged. A uniform deterministic search solver decides existence by checking its returned answer. Conversely P=NP would allow choosing successive witness bits by deciding prefix extension. A decision solver need not itself produce the frame outputs, so the search bounds apply after that transformation with its overhead.

For an explicit simultaneous upper simulation, suppose the uniform program runs in time $T\ge N$ on a fixed single-tape machine with clock padding, where here $N$ counts its full input. Standard machine conversions incur polynomial overhead. Encode each tape symbol and possible head state by a constant number of bits per cell. In each of $T$ layers, $O(T)$ constant-size local circuits give the next layer. Freeze halted configurations. Place the answer in designated cells by including any copying in the clock. Given the length, a uniform builder emits $O(T^2)$ gates with $O(\log T)$-bit wire names in polynomial time. The circuit implements the same program on every input of the length. If a fixed random tape is included, supply its bits identically. The lower bound above assumes deterministic correctness, without a randomized extension.

A fixed kernel may generate the gate records in layer order and evaluate them as emitted. With $O(\log T)$-bit words, two rolling rows need $O(T)$ words, including initialization, input and output. Each gate takes constant word transfers and a polynomial in $\log T$ bit cost for addressing and bookkeeping. Total traffic is $O(T^2)$ words and kernel plus builder time is $O(T^2\,\mathrm{polylog}\,T)$ bit operations in this indexed model. If the complete netlist must be stored, allow $O(T^2)$ words including its writes and reads. A literal scanning tape can replace indexed storage at polynomial cost. The algorithm clock is semantic time, not another physical run to add after gate evaluation. Gate generation, address arithmetic, memory access and execution are counted once at their actual sites. Compare [Pippenger and Fischer](https://www.khoury.northeastern.edu/~viola/classes/papers/PippengerF-Oblivious.pdf) for sharper classical simulations and [CMT-ST1](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/nonrelativizing/2026-12-01_234336_CUMULATIVE_MEMORY_SORTED_TRACE_TRANSFER.md) for memory trace conventions.

This upper construction survives full retention or streaming and permits bit-level cancellation. The lower bounds are linear in free data and of order $N/\log N$ on the fixed frame encoding. Indeed the numerical hard restriction admits a polynomial algorithm even allowing arbitrary product bits with this multipartite base: each of the $2l$ parts in the active graph has at most two vertices, and edits only change cross edges. A clique must choose one per part. Each missing edge forbids one pair of choices, a 2-CNF constraint with units for mandatory vertices. Solve, then fill the frame. The numerical bound does not distinguish this control from unrestricted search.

The unresolved step is to charge the computation **between** resolved queries or across reused residuals after the graph has been read. The projected tree allows exponentially many continuations and does not preserve a small uniform description at the same cost. No contradiction follows for arbitrary polynomial time, kernel work, space or traffic. No relativization or algebrization barrier is overcome.
