# Self-similar degree-three matching under adaptive erasures

**Scope.** Unconditional fixed-template result. The input consists of independently variable edge bits. The support and mandatory edges are generated uniformly from length. This differs from [placing arbitrary sparse supports in a dense tensor](tensor_owners.md). No unrestricted time or circuit separation, or claim of priority.

## 1. A family closed under restriction

For integer k at least one use 2k ordered slots. Three independent bits per slot enable symbols #, 0, 1. A witness skips slots or chooses one enabled symbol per used slot. The selected subsequence must have length at least k and be a string of zero or more # symbols followed by a binary word of length $d^3$ for a positive power of two d. The binary word is the lexicographic availability tensor of a perfect three-dimensional matching instance and must admit a perfect matching. Denote this monotone function on exactly 6k input bits by $W_k$. Empty slots have all bits zero. The data symbol 0 is distinct from an empty slot.

**Exact contraction.** On any b entirely erased slots, $0\le b<k$, set the first b surviving slots to # only. Route all $2(k-b)$ remaining slots in order to the smaller input, once per bit. Then

$$ W_k(0 \text{ on erased slots},\ \#^b,\ Y)=W_{k-b}(Y). $$

The notation orders surviving slots only. Prepending all b markers proves one direction. Removing all used prefix markers from any host witness leaves a valid data suffix and at least k−b symbols, proving the other. This proves equality of decision functions, without a count claim. The use of a lower threshold instead of an exact length matters when a witness skips markers. The map composes at every scale. A canonical record stores the sorted surviving indices and b, with slot and symbol ID $3i+j$ using zero-based indices.

An online adversary answers zero to each inspected variable bit. At a stop after q distinct queries, erase all touched slots. For $q<k$ one may add untouched slots to reach b=q. Thus the same family survives even if each inspection hits a different slot. At q=k one still has at least k intact slots. For any q up to k choose k intact slots, blank the others, use $k-d^3$ forced markers then $d^3$ data slots for the largest power of two d with $d^3\le k$. Enable symbol 0 everywhere on those data slots and enable 1 by a distinct input bit. Every witness must use all k slots, so monotonicity of matching gives exactly full side-d 3DM. Erasing k+1 whole slots instead kills all witnesses. This last observation concerns whole slots, not single bit probes.

The family is in NP. Arbitrary 3DM pads to the next power of two by forcing disjoint diagonal triples on added vertices and forbidding other new edges. Taking $k=d^3$ proves NP-hardness. The complementary family in deletion bits is coNP-complete. See [Karp, 1972](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf).

## 2. A uniform physical degree-three host

The following compiler realizes this function as perfect matching on one fixed support per k, with each of the 6k external bits governing just one edge. It does not expose the internal gate variables as inputs.

First make a fan-in-two Boolean verifier with existential witness wires. Guess one of skip, marker, data-zero, data-one for each slot. For each symbol j introduce a request bit $r_{ij}$ constrained to equal the corresponding choice indicator. The **only** dependence on external availability is the requirement that a true request has its bit enabled. Check marker order with a prefix scan and count used slots. Compact the selected data bits stably by a balanced binary tree on slots padded to the next power of two. At each node concatenate its compact child words, shifting the zero-padded right child by the left length and ORing disjoint positions. A width w barrel shifter uses $O(w\log(2w))$ binary gates by conditional shifts through powers of two. Counts are binary. Total size is $O(k\log^2(2k))$.

For each possible d in parallel check that the data length equals $d^3$ and that guessed triple choices use only ones and cover each vertex once. A scan tracking zero, one or multiple selections checks each vertex in linear incident size. OR the branches. Their sizes sum to O(k) apart from length comparisons, since the volumes form a geometric series. Standard gate equivalences and an asserted output give a fixed CNF of width at most three with linear overhead. Keep the request implications external for the next step. Discard unused internal variables. Every request has an occurrence by construction.

Here is the matching compiler explicitly, adapting the [3SAT variable cycle](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/2d39b27fc7d7908c7cf7ee7eb35b0095_MIT6_046JS15_writtenlec16.pdf). Give each occurrence two part-C tokens, one labeled true and one false by **variable value**. For each variable with r occurrences make cyclic vertices $a_i,b_i$ in parts A,B. Include triples

$$ (a_i,b_i,C_{i,0}),\qquad(a_{i+1},b_i,C_{i,1}) $$

with indices modulo r and private tokens per variable. Covering A and B on the cycle forces a uniform choice, including the two options at r=1. The first orientation leaves all true tokens available and represents true. For each request variable make just its first triple of the true orientation conditional on the corresponding external bit. Every other cycle edge is mandatory in the support (available, not forced into a matching).

For a clause with l occurrences add l private A,B pairs. One pair may take any token making its literal true. Each other pair may take any of the clause's 2l tokens. Exactly l tokens remain after the cycles, so the pairs can be covered precisely when the clause is satisfied. With R total occurrences this has side 2R, O(R) edges and no isolated vertices in the template. Filler permutations need not be unique.

Finally apply [the chain split, section 2](tensor_owners.md) to the **full support before any deletions**. Each old vertex of degree r becomes r copies with r−1 private opposite pairs between neighbors. Exactly one copy remains free, uniquely determining all chain choices. Each old gated edge remains one gated edge. Maximum degree is three. The host has $O(k\log^2(2k))$ vertices and edges and can be generated in polynomial time. If exact regular growth is wanted, pad with isolated forced matching triples up to $C k\lceil\log_2(2k)\rceil^2$ per part for a fixed sufficiently large integer C. These are disjoint triples, not isolated vertices.

In particular, contraction by b acts directly on the physical variable mask. It computes the same function as the smaller compiled host. It need not literally delete vertices to obtain an isomorphic graph. Input length is 6k for implicit supports. Listing the physical triples costs $O(k\log^3(2k))$ bits. At half scale both the mask length and the padded physical size shrink by constant factors. No charge is waived for a solver choosing to expand its input.

## 3. Circuit consequences and a counterexample to multiplication

For any fan-in-two basis with constants, restriction cannot increase size. Thus if $S(k)$ is minimum circuit size for this family, every exact residual circuit after at most q<k probes along the zero transcript has size at least $S(k-q)$. This statement allows unrestricted negation. If the model also counts the q queries as separate operations the path cost is at least $q+S(k-q)$, not a product.

For monotone AND/OR leaves the intact-slot projection above followed by retaining just $(i,j,j)$ gives bipartite matching of side $d>k^{1/3}/2$. By [Monotone Circuit Complexity of Matching, Theorem 1](https://arxiv.org/pdf/2507.16105) the leaf size is at least $2^{k^{1/9-o(1)}}$ through k probes. Alternatively read all 6k bits and do arbitrary computation on the answers. The inspection complexity with polynomial monotone leaves is therefore linear. Duality gives the same tradeoff for nonexistence on deletion bits. This model charges no computation on inspected values.

**Control.** Replace the accepted language by all words of length at least k. The resulting function is just threshold k on the 2k nonempty-slot indicators. It satisfies exactly the same erased-slot contraction for every b and every placement. It has a uniform linear-size unrestricted Boolean circuit. OR each slot, reduce equal-weight triples of bits to sum and carry with constant gates, then add the final two binary rows and compare to k. Each full adder decreases the total bit count by one, and the highest possible weight is at most 2k. All 6k variables are essential by fixing k−1 other slots nonempty. Fan-in two therefore requires at least 6k−1 binary gates. Even simultaneous preservation for every erased set permits a bounded ratio of successive minimum sizes at half scale. This refutes any multiplication inference from the contraction identity alone.

## 4. What changed

The residual is itself the same fixed-template degree-three decision family rather than a one-way dense-to-sparse embedding. The benefit comes from existential subsequence semantics. This does not improve the single-occurrence bound for a full tensor inside a damaged full tensor, since the host here is different. The entire erasure identity works for an arbitrary nonempty binary payload language, so it cannot alone exploit matching structure or escape oracle barriers. No evidence for a superpolynomial unrestricted lower bound is claimed.

## 5. Finite controls

Python 3 below checks all nonzero contraction amounts for k=2,3, all erased slot sets and all child masks (25,792 comparisons), then all 256 side-two data tensors. The evaluator only needs d=1,2 at these sizes. It tests the slot identity and tensor projection, not the physical compiler.

```python
from itertools import combinations,product,permutations
from functools import lru_cache
@lru_cache(None)
def f(k,x):
    x=tuple(a for a in x if a)
    for d in (1,2):
        r=d**3
        for I in combinations(range(len(x)),r):
            if sum(bool(a&4) for a in x[:I[0]])+r<k: continue
            data=[x[i] for i in I]
            if any(not a&3 for a in data): continue
            for p in permutations(range(d)):
                for q in permutations(range(d)):
                    if all(data[(i*d+p[i])*d+q[i]]&2 for i in range(d)):
                        return True
    return False
checks=0
for k in range(2,4):
    for b in range(1,k):
        for holes in combinations(range(2*k),b):
            live=[i for i in range(2*k) if i not in holes]
            for y in product(range(8),repeat=2*(k-b)):
                x=[0]*(2*k)
                for i,a in zip(live,(4,)*b+y): x[i]=a
                assert f(k,tuple(x))==f(k-b,y)
                checks+=1
print(checks)
for mask in range(256):
    y=tuple(1+((mask>>i)&1) for i in range(8))+(0,)*8
    expected=any(all(y[(i*2+p[i])*2+q[i]]==2 for i in range(2))
        for p in permutations(range(2)) for q in permutations(range(2)))
    assert f(8,y)==expected==f(10,(4,0,4,0)+y)
print("256 tensor masks")
```
