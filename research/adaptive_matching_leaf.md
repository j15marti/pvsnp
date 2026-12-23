# Adaptive edge inspections before a monotone circuit

Unconditional restricted result. No priority claim. This complements the [accepting trace result](repair_polarity/README.md). Here one transcript must support an entire residual function. A leaf can depend arbitrarily on the transcript and need not share its circuit with any other leaf.

## Model and bound

On an n by n Boolean edge matrix a deterministic controller adaptively reads individual input bits. It may use arbitrary computation on the answers. It then chooses a fan-in two AND/OR circuit with constants on the still unread bits. Charge distinct inspections on a path and the size of its final circuit separately. Branching on a computed function of unread bits is excluded. Sharing inside a circuit and merging controller states are allowed.

For all sufficiently large n, every exact scheme for bipartite perfect matching has a transcript requiring either at least $n^2/256$ inspections or a leaf of size

$$2^{(n/\log n)^{1/3-o(1)}}.$$

In particular the worst-case inspection bound with polynomial leaves is tight up to constants, since reading everything suffices. The same statement holds for infeasibility in **deletion** bits by complementing answers and dualizing the leaf (swap AND/OR and constants). This includes circuits in negation normal form with a fixed set of negative inputs, by reading those inputs first.

## Online adversary

Start with all vertices live. Answer zero to a new live-live inspection. Whenever a live vertex has at least $h=\lceil n/8\rceil$ zero answers to currently live neighbors, pair it with an opposite live vertex on an unread edge. Fix the pair edge to one and all other incident edges to zero, retire both endpoints and repeat the cleanup. Answer future inspections of fixed bits consistently. Repeated inspections give the old answer.

Before the inspection budget expires fewer than $n/32$ pairs retire. Each retirement consumes at least h distinct inspected zeros that can never be charged again. Just before an inspection all live zero degrees are below h, and the inspection raises them to at most h. Retirement can only decrease them. Thus an unread partner always exists. At a stopping transcript the live sides have equal size $m>31n/32$ and each vertex misses fewer than $n/8$ live edges. Retired pairs contribute forced matches. The adversary restricts only inputs consistent with the transcript.

## Embedding a large matching instance

Set $b=\lceil 3\log_2 n\rceil$ and $t=\lfloor n/(8b)\rfloor$. Reserve any t live left sources and t live right targets. The remaining two sides have size $p=m-t$ and minimum degree greater than $p/2$, hence admit a perfect matching by Hall's theorem (small nonempty sets have enough neighbors and sets larger than half reach every opposite vertex). Label its pairs $(L_r,R_r)$.

For each source i choose a private block of b pair indices with source i adjacent to every $R_r$ and such that every target j is adjacent to some $L_r$ in that block. Indeed, after excluding earlier blocks and nonneighbors of i there remain at least $p-tb-n/8>n/2$ candidates. For any j fewer than $n/8$ candidates fail to reach j. A uniform b-subset misses j with probability at most $4^{-b}$. The union bound over t targets is less than one. Choose blocks successively. This is an existence argument for a restriction, with no algorithmic assumption on the controller.

Keep all pair edges at one. Connect each source to all right endpoints of its block at one. For each i,j select one eligible index r in block i and put a fresh bit $y_{ij}$ on the edge from $L_r$ to target j. Set all other live edges to zero. Every bit occurs once. Each source displaces exactly one pair edge, forcing its left endpoint to match a target. All other pairs remain intact. Thus a perfect matching induces a permutation using only ones in y. Conversely any such permutation routes through its designated pairs. Even the number of perfect matchings is preserved.

The leaf therefore restricts to ordinary t by t matching without increasing size. Apply [Monotone Circuit Complexity of Matching, Theorem 1, version 2](https://arxiv.org/pdf/2507.16105v2). This proves the bound. Each terminal transcript produced before the budget has both YES and NO completions, so the costly leaf can be reached with either answer.

## Transfer to binary recursive domains

Use three disjoint parts of n vertices each and a deletion bit per ordered triple (one vertex from each part). Give every triple a Boolean variable with domain {0,1}. For each vertex impose sum of incident variables equal to one. For each deleted triple force its variable to zero. This fixed template decides perfect three-dimensional matching, an NP-complete problem by [Karp (1972)](https://doi.org/10.1007/978-1-4684-2001-2_9) and explicit incidence expansion. Its inconsistency problem is coNP-complete.

For clarity, compile each test $E=0$ using private integer variables

$$U\in\{V+E,V+4\},\qquad V\in\{U,U+4\}.$$

Here E is a vertex sum minus one, or a triple variable for deletion and constant zero for availability. Since $E\ge -1$, summing the chosen offsets forces both first alternatives and $E=0$. Conversely take both auxiliaries zero. There is no direct self-reference. Input-dependent rows are indexed lexicographically by triple. The circuit sees one deletion bit per triple, not a redundant pair of opposite input polarities.

Delete permanently every triple except $(i,j,j)$. The remaining instance is exactly bipartite matching. Consequently the theorem transfers to this template with n squared free bits. For the full n cubed mask the resulting lower bound is only order n squared. A sparse version stores just the n squared diagonal slots. This slice is polynomial-time decidable by augmenting paths. Hence the restricted lower bound cannot by itself contradict P = NP.

## Limits

A polynomial-time machine can read the entire mask. A general circuit may feed a negative input into many overlapping computations, or branch on computed predicates outside this model. The proof gives no superpolynomial bound on either resource. Canonical pair and triple indices avoid any hash collision assumption. No oracle or algebraic barrier escape is claimed.
