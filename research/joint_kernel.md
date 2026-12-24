# Joint quadratic equations before terminal slack

[Executable tests](joint_kernel.py) · [Anchored spokes](anchored_spokes.md) · [Terminal kernel](terminal_star_kernel.md). Unconditional structural bounds for GCR-7, no separation or priority claim.

## Generalized adversary

Supply any XOR-AND candidate C for returning a clique of size at least k on YES graphs. NO behavior is unconstrained. Count s ANDs and allow arbitrary affine operations, cancellation and sharing. With n>=k+2 and k>=4, evaluate the complete graph. From the first k marked vertices consider every ordered pair w,p of distinct vertices, taking the remaining k-2 as B. For each of these k(k-1) choices apply the anchored elimination. If any local test fails, return the explicit failure. Otherwise keep the smallest certified child. This is a polynomial menu, not every possible block.

In detail, pivot the spokes wB to keep the complete execution, removing k-2 products. A stall leaves a fixed output difference for toggling an unpivoted spoke. This difference must vanish on the unique outside-clique test but cannot vanish on the complete background where both endpoints were marked. After pivoting, the w answer is one on the complete graph and zero when the remaining spokes are zero. On the complete outside graph minus one edge in B, w must be zero for remaining spokes zero or any unit vector, because even with k-1 neighbors it would need both missing-edge endpoints. These are all YES tests. Passing forces a nonzero product coefficient in the w output expression.

Set the remaining spokes to zero without dropping gate labels. Save the original embedding. Let h=s-k+2 be the surviving product count and H the affine expression for the w output on this restriction. The graph outside w is free. Correctness on any particular YES input requires H=0.

## A common kernel on the execution wires

Use Boolean variables for remaining inputs and all h product labels. For g=AB with affine operands add the three quadratic equations

$$g+AB=0,\qquad g(1+A)=0,\qquad g(1+B)=0.$$

Add H=0 and H times each input or product label equal to zero. Reduce squares by idempotence. Write the row matrix as [Q | G | X] for quadratic terms, linear product columns, and affine input columns including one. The exact number of product pivots certified in one pass is

$$D=\operatorname{rank}[Q\mid G]-\operatorname{rank} Q.$$

Indeed take the left kernel of Q and project the resulting rows to G. Its image dimension is the displayed difference. Row-reduce from latest product backwards. Each pivot wire equals an affine expression in earlier labels and inputs wherever H vanishes on the original execution. Substituting in topological order preserves all remaining values there by induction. Ignore pure input conditions. The H row ensures D>=1. The child has at most h-D products. Repeat with ordinary product identities alone until stable. This computes one space of certified consequences, not the full semantic kernel.

If the child fails, lift its graph through the saved embedding. If H was one the parent already failed by degree. If zero all substitutions are exact on that input. The outside witness and the child failure therefore give a parent counterexample. No global identity oracle or assumption about incorrect circuits is needed. Recurse, then use the terminal kernel at n=k+1 below 2k-3 products. This gives at least the earlier (n-k+1)(k-1)-1 lower bound. All transformations and reverse maps use polynomial time in the explicit circuit description. A polynomial-clock algorithm can be unrolled with memory operations charged in that description.

## A sufficient size-dependent contraction test

Assign any disjoint sets of child gates to earlier gates g=AB, each assigned child having form gL_i for affine L_i. A gate assigned as a child may itself be a parent. For each group take r_g to be the rank of its L_i modulo span of 1,A,B,g as formal affine vectors. If the group has m_g children then

$$D\ge\max(1,\sum_g(m_g-r_g)).$$

Each dependency of the L_i modulo that span gives an XOR of child labels equal to zero or g. Multiply the dependency by g and use gA=gB=g²=g. These equations are already combinations of the rows in the algorithm. Choose echelon dependencies in each group. The leading child labels are distinct across groups and the parent label always precedes its children. Hence all these equations have independent product pivots. The maximum avoids counting H twice.

If groups cover at least a fraction beta of h gates and each has rank at most (1-delta)m_g, then at least beta times delta times h gates disappear after the spoke pivots. This sufficient test allows shared parents and cancellation. It does not prove that any candidate must meet the coverage or rank conditions. For example repeated multiplication by unrelated fresh variables can have zero group deficit. That example is not a clique solver.

## Checks and limits

On independent triples g=ab, u=gz, v=g(z+a) the old formal quadratic pass retains all three, whereas the joint pass derives u+v=g. For 32 copies this changes 96 gates to 64. This is a control, not a hard clique instance.

For first-success enumeration circuits at (6,4) and (7,4), joint preprocessing reduced 105 and 245 gates to 84 and 194. Over the 12 anchored choices, post-restriction counts ranged from 28 to 36 and 84 to 95. The legacy post-restriction pass on the same preprocessed parents reached the same minimum and maximum in each case. Thus the menu mattered on these examples, with no improvement in best size from the new post-restriction equations. Tests exhaust all inputs of the best child at each size and check lifted deliberate faults, random small circuits and the attack budget. They do not test asymptotic hardness.

To force superpolynomial growth one still needs a path with logarithmic contraction exceeding every constant times log n. Neither a universal density of dependent child groups nor a comparable lower bound on D is known from this argument. Both oracle barriers remain open.
