# GCR-7 | Linked copies recover a full problem after specialization

Unconditional results in the [ternary pairwise model](specialization_rank.md). [Checks](check_linked_copies.py). Each pair of positions has nine independent binary bans, one per joint value in {0,1,2}². A branch means the observation transcript of a deterministic selector. All size claims concern the number of positions. Nothing here bounds unrestricted SAT solvers superpolynomially.

## Adaptive reads

Follow the all-zero transcript. Join two positions when **none** of their nine bans was read. If the graph has e edges, put d=floor(e/n). For d positive there is an efficiently constructible embedding on this transcript of the entire problem on at least

$$\left\lceil d/(6\lceil(2n/d)(1+\ln n)\rceil)\right\rceil$$

positions. In particular constant positive density gives Ω(n/log n). The construction permits repeated reads, arbitrary internal computation on observations and arbitrary sharing. It requires that the recorded reads include all input access determining the transcript.

Here is the graph argument. Delete vertices of degree less than d until minimum degree is at least d. The graph cannot disappear since that would delete fewer than nd edges. While fewer than d/2 vertices have been extracted since pruning, choose a component of the remaining graph, discard all other components, extract a connected dominating set from the chosen component and continue inside its remainder. Discarded components cost no degree there. The minimum degree before extraction is at least d/2, so the process can continue until the threshold. Every two extracted sets have an edge between them.

Greedily covering uncovered vertices by closed neighborhoods covers at least a d/(2n) fraction each round by averaging. Thus at most B=ceil((2n/d)(1+ln n)) vertices dominate the component. Connect these vertices using at most two additional vertices per tree edge, since the graph on dominators joining those within distance three is connected (map each vertex on a path to a neighboring or identical dominator). Each set costs at most 3B vertices. This proves the count. This uses the standard connected domination construction for clique minors.

Within each extracted set force equality along a spanning tree by banning unequal values. For each pair of sets place all nine child pins on one connecting edge, transposing labels if necessary. Leave other pins zero. Every child witness extends, every parent witness projects, and no observed pin changes. Induction over the reads proves transcript preservation even for adaptive choice. Unused vertices may be assigned freely.

The same proof works on any linear restriction Ax=0 if each used edge has all nine columns in the span of a pool of compensation pins disabled by fixed values on outside vertices. Cancel the syndrome with that pool as in the prior rank proof. No density of such edges is asserted for arbitrary A.

## Fixed observations, even when every pair was touched

If all (0,0) pins are observed, take two positions per child variable with values x and x+1 mod 3. Enforce the shift using six fixed bans inside each pair. Between pairs use the original positions for every ban except (0,0), which becomes (1,0) using the shifted first endpoint. Thus the fixed transcript has ones exactly on the internal (0,0) pins. This recovers floor(n/2) variables. The previous literal obstruction survives on its stated terms. The zero branch here always admits the zero assignment.

More generally, suppose the observations are fixed in advance and the graph of pairs with **at least one** free pin has e edges. Extract t connected sets as above. Group them in batches of

$$L=\lceil 4\log_{9/8}(3n)\rceil.$$

This gives floor(t/L) variables, hence Ω(n/log² n) at constant density. Use a single shift modulo three per set, linking every position in a batch to a common representative by fixed permutation constraints. Internal pins can be observed because they are constants independent of the child. For two different batches match sets by index. For each matched pair choose a connecting edge and one free pin. Under independent uniform shifts the probability of missing a particular target joint value on every matched pair is (8/9)^L. There are at most 9n² targets, so the expected number missed is below one. Fix shifts one at a time minimizing conditional expectation. Each target probability factors over its disjoint matching and is exactly computable in polynomial time. Thus no target is missed. Distinct targets use distinct free pins since a pin represents a unique joint value. Copy each child ban to one representative pin and set all remaining cross pins to zero. Projection and extension follow from the fixed shifts. This branch can depend on the observation layout. Adaptive observations could change when internal constants change.

Consequently a fixed observation scheme leaving a constant fraction of pins free has some branch containing a full smaller problem. A polynomial-time uniform solution on the constructed images would solve arbitrary ternary pairwise search by padding and projection, since the embeddings are efficient and grow at least as a positive power of n. This model includes graph 3-coloring. The conclusion concerns the residual problem, without assuming it is computationally hard.

## Limits and checks

Reading every pin gives singleton transcripts by a linear map. The residual argument then gives no lower bound for the shared function turning transcripts into answers. Across a cut the required additional AND count for one common decoder with raw input access and prepared state is at least the optimal original AND count minus the preparation AND count, by composition. Using that inequality for separation requires an independent lower bound.

The checks exercise graph extraction on 120 graphs and compare full witness sets for 120 children (109 YES, 11 NO) under two shifts-based encodings, the second leaving only (0,0) free between batches. These are finite checks, not a test of asymptotic hardness or of the conditional-expectation algorithm.
