# Sparse permutations and an exact fixed-tape gate threshold

[Finite checks](check_otr4_perm.py) | [Sparse compiler](otr4_group_tapes.md)

## Literal frame

Take m=2^l >= 2. Use the preceding grouped compiler's seed e, free root b, m row trees of m leaves each, and OR readouts for their label bits a_i (rows start at zero). In active mode the leaf matrix P has one 1 per row. Require every column OR to be one, so P is a permutation matrix. Add a second column test after swapping adjacent leaf pairs within each row under a control s_i. This groups the same cells by color j XOR s_i where only the low bit changes. Implement each swapped leaf by mux(s_i,leaf_j,leaf_(j XOR 1)) using one operand of an AND with e. The instruction 00010 selected at zero computes AND. OR uses 01110 selected at zero and operands e,u,v. To XOR earlier bits use a direct copy via AND with e plus an earlier fixed route. Use balanced column OR trees. Conjoin both sets of column tests, b and any specified label tests into o. Finish with u=NAND(o,o), z=NAND(z,u) using the previous 01111 construction. All auxiliary gates are deterministic given row choices.

The start has b=0, all trees inactive, prefix evaluated correctly, and z=1. Only the last equation fails. Each accepted permutation extends uniquely. Each column OR layer costs O(m^2) sites but only O(m log m) active sites since each active leaf has log m ancestors. Swapping preserves row weight. With O(m log m) further gates the total is Theta(m^2) sites and O(m log^2 m) active or changed sites, including all copies up to constants.

For a parsimonious NAND circuit reduction take m >= twice the number of inputs and at least the gate count. Restrict row i to columns in its own pair by testing the high bits against floor(i/2). Column coverage then makes each pair straight or crossed. Read the orientation from the even row's low bit. Force unused pairs straight. Set s_0=NOT V(orientation), every other s_i=0. Failing V swaps just one selected cell to the column occupied by its partner, so the color test fails. Passing V preserves all colors. This gives exactly one witness per accepting input, with the unique case preserved. The color constraint implements acceptance here; the circuit complexity of V has not disappeared.

## A separately analyzed family

Index frames by all permutations p, using l-bit words t_i=p(i) XOR p(i-1) with previous label zero at i=0. Encode each t bit by a zero instruction output routed to b for one or zero-reference for zero, giving w_i=b t_i. Thus all variable address bits are affine in t. Demand the l-bit residuals a_i XOR a_(i-1) XOR w_i vanish (previous label zero at the start). Use s_i equal to the low bit of that residual. This makes the color test redundant on accepted permutations in this family. Implement zero tests as bitwise NOT then AND. At b=0 the supplied initialized triple is independent of p. At b=1 the only labels possible are p. Hence these are same-length unique single-defect instances with all m! permutation matrices represented. All frame bits and supplied bits are affine in the label bits, under the fixed-width encoding without checksums.

## Shared computation and the error matrix

For each fixed random tape consider the joint XOR/AND DAG on the raw frame and supplied start. Charge every binary AND including decoding and dynamic selection. Allow arbitrary affine operations, fanout and retention. Use a fixed-format proposed witness with the leaf coordinates available directly, charging any conversion. Let q be an upper bound per tape. Put

    D=1+(m-1)^2,   a=1+(m-1)l,   q*=D-a.

The span of augmented vectors (1,P) has dimension D. Row and column sums give the upper bound. Differences of permutations realizing the two matchings of rows i,m-1 against columns j,m-1, agreeing elsewhere, give the (m-1)^2 independent four-corner rectangles. The span of all raw input coordinate functions plus constants has dimension at most a because each label bit has fixed parity across all rows and t is a linear change. All output coordinate functions belong to the span of those input functions and at most q gate functions. Consequently on the set S of successful permutations for any tape the augmented P rows have rank at most a+q.

Choose a basis of D augmented permutations and randomly relabel columns by one common uniform permutation. This preserves independence and makes each basis member marginally uniform, without requiring independence. At most a+q basis members can be successful. Averaging gives

    Pr_p[success on fixed tape] <= min(1,(a+q)/D).

Average over tapes. Some one fixed unique frame has failure probability at least max(0,(q*-q)/D). If tape budgets vary, average the positive part per tape. Every tape below q* fails somewhere. In particular the identity map sends every such tape to a defective tape with zero information loss. If at least 2^-N of tapes have this low-cost property the desired defective fraction follows. No such frequency is established for unrestricted machines.

## Exact upper bound on the permutation family

Recover p by prefix XOR. For each of the first m-1 rows, decode a label one bit at a time. Given 2^j prefix indicators, multiply all but the last by the next bit. Recover the last right child as that bit XOR all computed right children since exactly one parent is active. Every left child follows by XOR with its parent. This costs sum_{j=0}^{l-1}(2^j-1)=m-1-l ANDs. Recover the last row by column parities. All tree and readout sites can be reconstructed affinely from row leaves since ORs combine disjoint possibilities. Column OR subtrees also equal parities on these permutations. The swapped leaves coincide with the original leaves, residuals are zero, the difference wires are affine and all final tests have known values. Copy the registers. This is a uniform exact solver using q* ANDs on this family. It need not verify its output on other frames.

Thus the restricted threshold is sharp. It does not lower-bound the full problem above linear in the site count. A deterministic solver can recognize the example structure, reconstruct the proposed permutation, verify and fall back elsewhere. The sparse general compiler and this exact family must not be conflated.

The checker exhausts m=2,4,8 permutations for the two ranks and decoder. It does not simulate the full serialized frame.
