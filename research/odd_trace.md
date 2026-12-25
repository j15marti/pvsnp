# Odd fibers in the coupled frame and a limit on multiplicative growth

25 December 2026. [Finite checks](check_odd_trace.js). Unconditional bounds on a stated resource. No unrestricted complexity separation or literature priority claim.

## U3813. Exact decision and decision-with-witness depth

Use [U3770](coupled_hidden.md) with the encoding audited in [U3811](robust_trace.md). For $l\ge2$ let $g=l^2$, $B=\binom{3l}{2}$. The $3l$ active vertices consist of $2l$ paired vertices and $l$ singles. Find a clique of size $2l$. The $2g$ edges between the paired bank and singles are their raw base bits XOR the products $a_i,b_i$ respectively. Each cell has three disjoint products $a_i,b_i,c_i$ on six independent bits. Witness wires include $a_i+b_i,b_i+c_i$ with addition over the binary field. The frame uses raw bits at separate load sites, no edited edge pins. Outputs for a fixed valid mask, its count trace, the raw data and sums extend by affine wiring and constants.

Compare two total-output conventions on valid instances.

1. Decide existence, returning one bit.
2. Return that bit and on YES return the full frame witness. The witness field on NO is unrestricted.

The second task follows from a correct clocked search solver by verifying its answer, **charging** the verification. A YES-only search solver with arbitrary NO behavior does not automatically pay the bounds below.

The cost is the maximum on YES of the number of affine one-bit questions on a path, with affine witness outputs at leaves and a constant decision flag per leaf. A varying flag can be resolved by one final charged question. We also give the exact variant with a free affine flag. A binary AND on a path may alternatively cost one: ask one operand and replace the product by zero or the other operand. Subsequent affine operations and sharing are free. The depth measure allows a tree of arbitrary size, with separate leaf descriptions. As in U3811, no unit-time lookup in such a tree is assumed for a physical implementation.

Partition the paired bank into $l$ parts of power-of-two sizes totaling $2l$. The singles are $l$ further singleton parts. Within parts fix nonedges. All $M=B-\sum_P\binom{|P|}{2}$ cross edges can vary. The $2g$ edited base bits may either vary or be fixed to any preset pattern. All unedited cross-edge inputs and the six data bits per cell are free.

**The exact minimum YES depths are $M+2g$ for decision and $M+3g$ for decision with a witness.** In particular, $g$ extra questions suffice and are necessary in this comparison of optimal depths. Allowing the flag as a free affine output reduces both exact minima by one. This does not assert that a specific search routine pays $g$ on top of a specific decision routine.

### Odd fibers

By [U3795](rank_cuts.md) the number of accepting edited cross-edge graphs is odd. Independently rotate the vertices in each part. The acting group has power-of-two order. Non-singleton orbits have even size and graph acceptance is invariant. In each singleton orbit the edges between any two parts are all present or all absent. Just the all-present fixed graph has a transversal.

Fix any pattern of the $2g$ edited base pins. For decision also fix the $2g$ raw factors of the unused $c_i$. There are now $d_0=M+2g$ free bits, because the edited edges each use two factors instead of one. Each edited graph has an odd number of preimages: every product value has either one or three representations. Hence the YES count on this cube is odd.

For decision with witness leave the $c_i$ factors free too, giving $d=M+4g$ free bits. Specify any target $z$ for the $g$ second sums. Given the edited graph the values of $a_i,b_i$ are fixed. Then $c_i=z_i+b_i$ is fixed as well. Again all multiplicities are odd. The set of YES inputs with second sums $z$ therefore has odd cardinality for **each** target.

A path fixes affine equations. In a decision tree take the flag as fixed at the leaf for the moment. In the first task an odd number of YES inputs forces an accepting path with a singleton fiber, hence at least $d_0$ independent equations. In the second task intersect each accepting path with the $g$ affine output equations for $z$. Some intersection is odd and hence a singleton. Its path has rank at least $d-g=M+3g$.

**Free affine flag.** If the decision flag itself is a free affine leaf output, deciding whether it is one supplies up to one more independent equation. In that model the preceding argument gives $M+2g-1$ and $M+3g-1$ respectively.

In particular on the restriction with freely varying edited base bits, the witness lower bound occurs on at least $2^{3g}$ distinct YES inputs for each implementation. Take one for every base pattern and target. The input can depend on the implementation. This count neither implies a high fraction of inputs nor forces the solver to enumerate them.

### Attainment and uniformity

For each of the $2g$ editing products query the first factor. Its value makes the product affine. Query each of the $M$ resulting cross edges, using the base bit plus that affine product for edited edges. This suffices for a constant decision flag. For the second task query the first factor of each $c_i$ as well. The sums are now affine. At the leaf the graph is known, so choose a fixed valid mask and its trace whenever possible. All required remaining outputs are affine.

With a free affine flag omit one unedited edge, for example between two singles. There are only two possible completions at the leaf. The flag is affine in the omitted edge. Pick a valid witness mask and counting trace separately for each feasible completion, padding the infeasible case arbitrarily. Any bit depending on one varying edge is affine. The raw loads, complements, sums and fixed check values still suffice. This attains both reduced depths.

The tree size or the cost of finding the mask from the known graph is **not** bounded by the number of questions. Two controls isolate the distinction.

* All paired parts of size two give $M=B-l$. This is a polynomial-time problem: one Boolean choice per pair, with a missing edge forbidding a pair of choices, a single choice, or the instance itself. Use 2-SAT, then fill the frame.
* For $l$ divisible by three take $l/3$ paired-bank parts of size four and $2l/3$ paired-bank singleton parts. Now $M=B-2l$. Decision here is NP-complete. Use one four-option part per 3-CNF clause, repeating one literal. Between distinct clause parts permit exactly noncontradictory choices. All other cross edges are present. Set the product factors to zero and choose base bits accordingly. Even with arbitrary preset edited base bits, use product values giving all the required present edges to the singles. Every transversal selects jointly consistent literals, and conversely. Verifying the frame takes polynomial time. The input length is polynomial in the number of clauses.

Thus even the NP-complete restriction has the stated exact depth. A polynomial-time way to supply the correct flag for every fully revealed graph would solve the NP-complete problem. Treating that final computation as free when bounding runtime would be circular.

### Independently redesigned circuits

For binary AND with free affine wiring the two lower bounds are $M+2g-1$ and $M+3g-1$ respectively. Resolve each gate by at most one question as above. Alternatively the decision bit on the first cube has full degree $d_0$ by odd weight. On the larger cube the product of the flag and the $g$ target-equality bits has degree $d$ for every target. In terms of affine combinations of the raw bits and AND labels its degree is at most $g+1$. Substituting labels in reverse topological order raises degree by at most one per label after Boolean multilinearization. See U3795 for the same DAG accounting. These are hardware lower bounds, not matching upper bounds for circuits. No negation cap, uniformity, restricted depth or absence of cancellation is required.

## U3814. A four-track forbidden region and the ceiling of the query measure

On the unrestricted U3770 family, let $R_l$ minimize worst YES question depth with a constant flag. For $\alpha=2$ for decision and $\alpha=3$ for decision with witness,

$$
B+\alpha l^2-l\ \le R_l\le\ B+\alpha l^2.
$$

The lower bound uses two choices per paired part. The upper bound reveals all $B$ edited-graph adjacency bits instead of just cross edges. Both endpoints decrease by one for a free affine flag. The upper construction places no size bound on the controller. For the full family the gap is at most $l$ questions.

**On an actual execution.** Use the [U3812](robust_trace.md) bit-level model for one deterministic algorithm and a fixed kernel. Count executed ANDs $a$, explicit one-bit affine branches $b$ (including the final decision if needed) and $d_i$ newly resolved address or selector bits at each otherwise implicit dynamic access. Conditioned on previous answers the next memory slot can then be wired directly. Charge an implemented multiplexer or its implicit selection, never both. All input-dependent control and preprocessing must be represented. Constants can depend on the length. For the second task some YES run has

$$a+b+\sum_i d_i\ge B+3l^2-l.$$

In a literal input store, every YES execution in the second task must acquire **all $B+6l^2$ raw data bits**. Indeed flip an unobserved raw bit, consistently changing all its encoding copies. This is a valid instance of the unrestricted family. If feasibility changes, the decision must change. Otherwise a mandatory raw load in the witness changes. Count initialized copies, input-to-output wiring and transfers of untouched data as input delivery. With at most $w$ raw input bits per read, $wQ_{\rm in}\ge B+6l^2$. This argument uses the full literal witness, applies even on the selected multipartite test because correctness is global, and does not apply to mask-only answers or a store with free precomputed summaries. On this layout the input-traffic requirement can be met by a single scan and retention. It is not a repeated-read lower bound.

The circuit for this length pays at least $B+3l^2-l-1$ binary ANDs, irrespective of sharing. That statement holds across all inputs and is not added to the run count. Construction time depends on the representation: writing an explicit gate list costs at least its number of records. A streaming builder need not keep the entire list. With input size $N$, a polynomial-time program with padded single-tape time $T\ge N$ admits the [U3809](repeated_matching.md) and U3812 uniform simulation in $O(T^2)$ gates, polynomial construction time, two $O(T)$-word rows with initialization, and $O(T^2)$ word traffic for gate-by-gate evaluation by a fixed kernel. Indexed bit costs allow polylogarithmic overhead. Count actual generation and evaluation once. No inference here requires a positive kernel-only lower bound or simultaneous storage of all past values.

For arbitrary NP problems use the U3809 universal verifier circuit, data and unary witness length, fixing the verifier to the combined frame for these tests. The circuit must reproduce the program on all encodings of each length. A fixed deterministic program and its circuit are charged under the same output convention. For a decision-only program use the first bound, or first derive and charge a search-and-check implementation via prefix extension under P=NP. The arguments do not transfer the second bound to an unmodified decision-only program.

**Why fractional amplification fails for this measure.** For $j\le l$ with $l-j=O(l/\log^2 l)$, the sandwich gives

$$
R_l/R_j\le 1+O(1/\log^2 l).
$$

Indeed $B+\alpha l^2=(9/2+\alpha)l^2-3l/2$, and the endpoint error is only $O(l)$. The same holds for the free-flag convention. For the fixed emitter, $m_l=c l^2+O(l)$ sites with $c>0$ from the fixed records per edge and cell and the linear counting trace. The encoded size $N_l=m_l(6+13\lceil\log_2(m_l+1)\rceil)+1$. If $N_j\le N_l$ and $N_l-N_j=O(N_l/\log^2 N_l)$, the nondecreasing address width gives $m_j/m_l\ge (N_j-1)/(N_l-1)$. Thus $j/l\ge1-O(1/\log^2 l)$ for $j\le l$, including steps near width changes.

This rules out a factor $1+c'/\log N_l$ for any fixed $c'>0$ at those steps for this minimum depth. It does **not** rule it out for a resource measuring uniform computation between questions. If a positive, polynomially bounded joint cost had such growth along a chain with each downward size step at most $C N/\log^2 N$ all the way to a fixed base, the interval from $N$ down to $\sqrt N$ alone would require $\Omega(\log^3 N)$ steps and give a factor $\exp(\Omega(\log^2 N))$. Neither the existence of that chain nor the inequality for unrestricted cost follows from these theorems.
