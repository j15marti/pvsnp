# Adaptive row splits and the cost of choosing a residual

Let T be an explicitly represented balanced three-dimensional matching instance with m vertices per part and input bit length N. A witness covers every vertex exactly once. At each node choose a vertex of maximum current degree D across all three parts, breaking ties lexicographically. If D exceeds one, partition its incident triples into two sets of sizes differing by at most one. Make two children, each deleting one set. Stop after b splits or when D is at most one.

## Theorem 1. Simultaneous preservation and deletion

The leaf witness sets partition the parent witness set. Along every feasible path of t splits the edge count satisfies
$
E_t-m \le (1-1/(2m))^t(E_0-m).
$
Here and below m is positive.

**Proof.** Every parent witness uses precisely one triple at the chosen vertex and belongs to exactly one child. Every child witness is already a parent witness. Induct down the tree. At a split, the largest degree is at least E/m by averaging within one part. Either child deletes at least floor(D/2), which is at least (E/m-1)/2. Subtract m from the resulting recurrence and iterate. This counts each deleted triple once even when successive splits use overlapping coordinates. ∎

## Theorem 2. Uniform cost of an input-dependent branch

Fix a deterministic leaf procedure with time cap L(N) per invocation, measured against the parent length. If on every feasible parent at least one generated leaf yields a valid witness within the cap, there is a deterministic parent witness procedure taking O(2^b (P(N)+L(N))) time, for a fixed polynomial P covering construction, copying, and verification in the explicit encoding. In particular logarithmic depth and polynomial leaf cost give polynomial parent time.

**Proof.** Traverse both children at each internal node. There are at most 2^(b+1)-1 nodes. Validate each returned candidate against the parent and stop at the first success. A matching lifts by identity. On an infeasible parent validation always fails. Timeouts cost at most L(N) each. This pays for branch choice by enumeration, including unsuccessful attempts. Shared preprocessing can be charged once if independent of the leaf, or repeated within the stated bound. ∎

## Witness coverage can need all leaves

Take h disjoint blocks, each with two vertices per part indexed 0 and 1. Include exactly the triples (i,j,i) for i,j in {0,1} in each block. Each block admits two matchings, indexed by a permutation of its second coordinates. Bisecting a degree-two row in each successive block pins one independent permutation bit. These splits can use a maximum-degree vertex throughout (choose the next untouched block among ties). After h splits there are 2^h feasible leaves, with pairwise disjoint singleton witness sets. Thus covering *all* original witnesses by these fully pinned leaves needs all 2^h. Producing one witness on this example needs only one predetermined permutation per block. This example does not lower-bound the time to find a feasible leaf.

## SP19 boundary

The partition preserves all witnesses collectively. An individual leaf preserves just its assigned witnesses. Neither theorem embeds an unrestricted smaller 3DM instance into that leaf or bounds the gates in a minimum circuit that become redundant. In particular edge deletions are not gate deletions. A circuit-wise fixed split avoids runtime selection but still requires a correctness argument over its entire child domain. Input-dependent selection needs a uniform chooser or the enumeration cost above. Inputs and outputs, switching, validation, and any child reconstruction must use the same conventions on both sides of a circuit-size recurrence. No separation or barrier crossing follows here.
