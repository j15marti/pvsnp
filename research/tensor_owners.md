# Sparse versus full 3DM after adaptive inspection

**Status.** Unconditional restriction theorems for the [adaptive tensor adversary](adaptive_tensor.md). No separation, priority claim or assumption about unrestricted algorithms. Sizes are per part. The old logarithmic converse applied only to disjoint synchronized rounds. Here the dense obstruction allows arbitrary placements and constants. The sparse result uses a different NP-complete family.

## Model

Write $F_n$ for perfect tripartite 3-uniform matching on n vertices per part with one availability bit per triple. After fewer than $n^3/4096$ distinct adaptive inspections the earlier adversary has retired fewer than $n/32$ forced triples. Every live vertex misses fewer than $h=\lceil n^2/128\rceil$ pairs. Indeed answer zero on unread live triples, retiring an unread incident triple at threshold h, fixing that triple to one and all competitors to zero. Each retirement consumes h different inspected zeros, and more than h opposite pairs exist at each step. Respect every fixed value. A restriction assigns constants and distinct fresh input bits to remaining entries, each bit used once. Even allowing a single complemented occurrence cannot help for full matching, since every bit is essential and the function is increasing.

## 1. Linear side length for sparse supports

Fix any support H of m triples on s vertices per part with $s+3m\le n/4$. After **every** such transcript we can implement the matching function on every submask of H with one copy of each bit. H may be chosen after the transcript but before the submask. Counts are preserved. The construction is deterministic polynomial time given H and the transcript.

Reserve s sources in each part. For each logical triple (i,j,k) choose three fresh disjoint private triples, one for each incident source. Keep each base triple and its switch replacing the vertex in the corresponding part by the source. The displaced vertex in that part is its port. Require the three ports together to form an available host triple. Set that edge to the logical bit. All six bases and switches are set to one.

To see that the seven required edges exist, choose three ordered distinct vertices in each remaining pool independently across parts and form private triples by columns. Each of the seven failures has probability at most $h/p^2$ for pool size $p>n/2$, including each switch since its source was reserved. The union bound is below one. Lexicographically enumerate at most $n^9$ choices per logical triple. Every incidence gets a private proposal, including multiple incidences of the same source.

Force a filler matching on unused vertices. Starting with any partition, replace a missing triple 0 and two other triples r,s by $(a_0,b_r,c_s),(a_s,b_0,c_r),(a_r,b_s,c_0)$. At most 3h ordered pairs fail among $(p-1)(p-2)$, so the number of missing triples strictly decreases. Set all other live edges to zero. The two nonport vertices force each proposal to use its base or switch. A switch releases its port and hence forces its unique logical edge. Thus the switches occur in groups of three, one group for each selected logical edge. The sources enforce exact cover. Conversely each logical matching has a unique extension. The same equations give a unique fractional lift, with switch weight equal to the logical weight and base weight its complement.

For maximum degree three take $s=\lfloor n/40\rfloor$, since $m\le3s$. Independent supports can be combined by disjoint union within the same budget. Index proposals by (lexicographic edge rank, part), recording the physical edge IDs from the earlier note. No hashing assumption is required.

## 2. Why degree three is the right threshold here

Degree at most two is in P. Every vertex gives either an immediate contradiction, a forced bit or an XOR of two incident selection bits equal to one. Unavailable edges force zero. Propagate each component and test the two possible starting values. Equivalently precompute the two compatible edge sets on each bipartite component of the constraint graph, reject structural contradictions and OR the two ANDs of required availability bits. AND across components. This gives linear monotone size on fixed supports.

For a self-contained degree-three reduction start with [Karp's 3DM](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf), side d with M supported triples and no isolated vertex. Replace each vertex of degree r by r copies in its own part, one for each incidence. Between each consecutive pair of copies add a fresh pair of vertices in the other two parts and two triples joining that pair to either adjacent copy. Retain the old triples on their designated copies. The new side is $M+2(M-d)=3M-2d$. Degree is at most three. Each chain consumes exactly r−1 copies, leaving exactly one for an old edge. For a specified free copy the choices on both sides are uniquely forced from the ends. This preserves counts for every old mask while the chain edges stay available. Isolated vertices are trivial NO cases.

In particular taking the complete original support gives a fixed template for each d, with M equal to d cubed and all M original bits independently variable. The decision family is NP-complete by this polynomial expansion and its inconsistency complement is coNP-complete. Taking n equal to 40 times the new side gives a linear-side embedding of this sparse family. The original dense side d is only of order $n^{1/3}$ in this example. No linear-side dense embedding follows.

## 3. A converse for every single-occurrence full tensor restriction

For all sufficiently large n there is a legal all-zero inspection prefix of length less than $n^3/4096$, with no retirements, on which **every** restriction computing full $F_t$ has

$$t=O(n/\sqrt{\log n}).$$

This is a worst-case residual for the specified adversary. It does not say that an arbitrary controller must encounter that prefix.

**Structural step.** Place a label (i,j,k) on the physical edge carrying that logical bit. Two disjoint logical triples extend together to a perfect matching. On the input consisting of just this matching, deleting either bit changes YES to NO. Every physical witness must therefore use both labeled edges, regardless of auxiliary constant edges. Hence at any physical vertex the incident labels are pairwise intersecting.

A pairwise intersecting family of triples on three parts of size t either has a common coordinate vertex or has size at most 6t. Indeed choose a member e. For each of its three vertices x choose a family member avoiding x if no global common vertex exists. Each member containing x must meet this avoiding triple in one of the other two parts, giving at most 2t possibilities per x. All members meet e.

Assign each physical vertex with more than 6t incident labels its unique common logical vertex as owner (two common vertices allow at most t labels). Leave others unowned. At most 18nt labels meet an unowned vertex. Write $P_x$ for the physical vertices owned by logical vertex x over all three physical parts. In each logical part at least half the vertices are light, meaning $|P_x|\le 6n/t$, since total ownership is at most 3n.

For triples of light logical vertices, an edge avoiding unowned vertices whose three owners are not all different must use two physical vertices of one owner x. There are at most

$$3n\sum_{x\ {\rm light}} |P_x|^2\le54n^3/t$$

such labels. Thus except for $18nt+54n^3/t$ light triples the physical edge uses exactly one representative of each logical vertex, in any permutation of physical parts.

**Adversarial holes.** Independently mark every unordered pair across different physical parts with probability $\delta=1/100000$. Inspect and zero every triple containing a marked pair. With high probability the total is below the inspection budget and every vertex loses fewer than h incident triples. In detail the total marked pairs is at most $6\delta n^2$, and each vertex meets at most $4\delta n$ marked pairs, by Chernoff and a union bound. Thus at most $6\delta n^3$ triples are removed and each vertex loses at most $10\delta n^2$. Any order works.

Fix an ownership map. For each light pair x,y from the first two logical parts, ask that all cross-part physical pairs between their pools be marked. These events use disjoint random pair sets across distinct logical pairs, even with shared x or y. Each has probability at least $\delta^{36n^2/t^2}$. Empty pair sets cause certain success. For $t\ge K n/\sqrt{\log n}$ and sufficiently large constant K this probability is at least $n^{-1/4}$ (natural logs). There are at least $t^2/4$ such events. With failure probability at most $\exp(-t^2 n^{-1/4}/32)$ at least $t^2 n^{-1/4}/8$ occur by the lower-tail Chernoff bound.

There are at most $(3t+1)^{3n}$ ownership maps. Union bounding also over $t\le n$ gives the event simultaneously for every map and every t in range, since $t^2 n^{-1/4}$ dominates $n\log n$. This handles ownership chosen after seeing the holes. Each successful pair rules out all distinct-owner realizations for at least t/2 light choices of the third coordinate. Consequently at least

$$t^3 n^{-1/4}/16 > 18nt+54n^3/t$$

light labels require exceptions for large n uniformly in range, a contradiction. This argument uses decision alone, even if the restriction does not preserve counts.

## 4. Implications and limits

The worst residual full side guaranteed by the earlier adversary lies between order $n/\log n$ and order $n/\sqrt{\log n}$. This rules out side n−O(1) and even a fixed positive fraction for arbitrary single-occurrence placements. It leaves a square-root logarithmic gap. Multiple copies per logical bit, computed substitutions, or a different adversary require new arguments.

On the sparse side the linear preservation is unconditional, but there are only O(n) free mask bits against $n^3$ host entries. A leaf circuit restricts without growth to a circuit for the sparse support. Nothing forces multiple independent payments in a shared circuit. In particular a controller can inspect every host bit in polynomial time. No unrestricted lower bound or oracle barrier escape follows.

## 5. Finite check

The Python 3 check compares all 256 side-two masks with the split chains and separately with private proposals on an untouched host. It tests the bijections, not the probabilistic converse or adaptive prefixes. Observed output was 256 20 26.

```python
from itertools import product
from functools import lru_cache

def count(n,edges):
    rows=[[] for _ in range(n)]
    for i,j,k in edges: rows[i].append((j,k))
    @lru_cache(None)
    def f(i,b,c):
        if i==n: return 1
        return sum(f(i+1,b|1<<j,c|1<<k) for j,k in rows[i]
                   if not ((b>>j)&1 or (c>>k)&1))
    return f(0,0,0)

def split(n,E):
    m=len(E)
    idx=[m]*3
    aux=[]
    for d in range(3):
        a,b=(d+1)%3,(d+2)%3
        for x in range(n):
            pool=[i for i,e in enumerate(E) if e[d]==x]
            assert pool
            for j,k in zip(pool,pool[1:]):
                for i in (j,k):
                    e=idx.copy()
                    e[d]=i
                    aux.append(tuple(e))
                idx[a]+=1
                idx[b]+=1
    assert idx==[3*m-2*n]*3
    return idx[0],aux,[(i,i,i) for i in range(m)]

def route(n,E):
    base=[]
    out=[]
    for e in E:
        ports=[]
        for d in range(3):
            row=[n]*3
            base.append(tuple(row))
            row[d]=e[d]
            base.append(tuple(row))
            ports.append(n)
            n+=1
        out.append(tuple(ports))
    return n,base,out

E=list(product(range(2),repeat=3))
s,A,X=split(2,E)
t,B,Y=route(2,E)
for mask in range(256):
    def sub(L): return [x for i,x in enumerate(L) if mask>>i&1]
    assert count(2,sub(E))==count(s,A+sub(X))==count(t,B+sub(Y))
print(256,s,t)
```
