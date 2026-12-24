# GCR-7 | Many compensating pins per variable and a matching obstruction

Unconditional restriction theorem for the ternary pairwise model **without unary bans**. Extends [fixed specialization](specialization.md). [Finite checks](check_specialization_rank.py). P versus NP remains open.

## Result

Let n>=2. For each pair of positions the nine bans on ordered value combinations are independent bits. Zero means no bans. Given ANY binary matrix A of rank a on these pins, there is a polynomial-time linear embedding of the full pairwise problem on m variables into ker A, where

$$ h=\lceil 3a/n\rceil,\qquad m\ge \max\{n-a,\lceil n/(2(h+1))\rceil\}.$$

In particular m is Ω(n²/(n+a)). All child pins are literal active pins, all other nonzero pins are linear functions of them, all child witnesses extend by a single fixed tuple, and every parent witness projects. Every child NO remains NO. The embedding depends on A only, never on the particular child.

## Two phases

Maintain a pool of independent pivot columns and evaluate ranks modulo their span. Each pivot is attached to a retired endpoint with a fixed safe value different from the ban's value there. This disables every pivot ban on the designated extensions. Initially all positions are live.

1. While some live vertex has incident column rank δ>h on pairs still live, take δ independent incident columns modulo the pool. Their labels at the chosen vertex have three possible values. Retire the vertex with the least frequent of these values and add all columns with a different label to the pool. This gains at least 2δ/3 rank. For a>0 this exceeds 2a/n. Hence fewer than n/2 retirements occur. For a=0 no retirement occurs.
2. Select any live vertex v to keep. For each other still live neighbor w, if any column on vw is outside the current span, add one such column and retire w with a safe value for it. At most h neighbors are retired since the new columns are independent modulo the pool as it was at the start of this step. Put v aside permanently and repeat on the live set. Incident ranks never increase. Each retained vertex accounts for at most h+1 live positions including itself.

Every pair of kept vertices has all nine columns in the final span by the time its earlier vertex was processed. Each retirement contributed at least one independent column. This proves both bounds. For any child input cancel the sum of its active columns using the independent pool, by Gaussian elimination. Set all other bans to zero. The safe tuple and literal child pins prove the witness claims. Unary bans are excluded because a separate fixed restriction on each retained vertex need not be compensable.

## Application to one specialization

On the selector's zero run freeze one operand per AND to its observed value, then each control decision and required program bit as encountered. Each equation is linear in the original pins after earlier products become affine. All data-dependent routing belongs in this accounting. On the kernel of the resulting matrix the strategy stays fixed and retained information is affine. The theorem applies to that actual rank, even well above n. If a=O(n^(2−epsilon)) for fixed 0<epsilon<=1 at all sufficiently large sizes, the branch contains every instance on Ω(n^epsilon) positions. A uniform polynomial-time solver for just those branch inputs, together with an efficient selector, would solve arbitrary ternary pairwise search by polynomial padding and projection. The latter contains graph 3-coloring.

## Reverse direction and sharpness for coordinate embeddings

Partition the n positions into g equal groups (take g dividing n). Read the ban for values (0,0) on every within-group pair. Record the answers as the branch identifier. This costs a=n(n/g−1)/2 independent raw observations and no AND gates for the recorded bit vector. EVERY transcript fixes a pin on every within-group pair. A literal unrestricted child can therefore use at most one position from each group, so m<=g=n²/(n+2a). At zero the full g-position child exists by choosing one per group and leaving other pins zero except for the child. This matches the lower bound in order along these parameter sequences. It does not exclude encodings using other coordinates or indirect gadgets.

For any such embedding all three values at two retained positions must be able to occur in any combination as projections of parent witnesses on the image of the empty child. On a branch with a within-group (0,0) ban present, retaining those two positions already conflicts with that extension property. On zero branches it is the literal-pin requirement that supplies the upper bound.

For g=1 the zero branch is easy (assign all zero). Reading every pin as a transcript can even isolate every input with no ANDs in the transcript map. This does not generate the answer or pay for any downstream decoder. One can describe the selector uniformly by a loop, without storing a separate program table. Consequently a count of selector ANDs alone cannot force a large residual. A claim that the complete solver must fail still needs a lower bound on what it costs to produce correct answers across the branches.

The rank cap is quadratic in n. Neither this theorem nor the matching obstruction proves a superpolynomial bound, nonrelativization or nonalgebrization. The checks compare complete solution sets and verify the syndrome on 720 small cases, 574 YES and 146 NO.
