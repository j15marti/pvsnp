# Adaptive inspections preserve full three-dimensional matching

**Scope.** Unconditional restricted theorem, no priority claim. This strengthens [the diagonal restriction](adaptive_matching_leaf.md) from quadratic to cubic inspections in the same model. It also preserves the full remaining 3DM function and its matching counts. It does not separate P from NP.

## Statement

Let $F_n$ be perfect three-dimensional matching on a Boolean availability tensor with three parts of size n. A deterministic controller adaptively inspects individual bits with arbitrary computation on previous answers. On stopping it selects a circuit on unread bits. Charge distinct inspections and leaf size separately. No bound on the number of leaves is needed. The controller cannot branch on functions of unread bits. Sharing within and between leaves is allowed.

For large n set

$$h=\lceil n^2/128\rceil,\quad B=\lceil4\log_2 n\rceil,\quad t=\lfloor n/(16B)\rfloor.$$

There is an online adversary such that after any prefix of fewer than $n^3/4096$ inspections the remaining tensor admits a deterministic polynomial-time constructible restriction to $F_t$. Every logical bit occurs once, all other bits are constants, and the number of perfect matchings is preserved on every logical input. Construction time is polynomial in n given the transcript. This does not bound the controller's time to produce that transcript.

Thus any exact solver either reaches the inspection budget or has a leaf computing full side-t 3DM under restriction. For any circuit basis with constants, restriction does not increase gate count. In particular a monotone AND/OR leaf needs

$$2^{(n/\log n)^{1/3-o(1)}}$$

gates by setting all logical entries outside $(i,j,j)$ to zero and applying [Monotone Circuit Complexity of Matching, Theorem 1](https://arxiv.org/pdf/2507.16105). For nonexistence on deletion bits, dualize the circuit and complement inspected bits. Polynomial monotone leaves therefore require worst-case $\Theta(n^3)$ inspections, since all bits can be read. This charge alone is linear in tensor input length.

## 1. Maintain a dense residual tensor

Answer zero to fresh live triples. When a vertex has h inspected zeros to live pairs, choose an unread live triple through it, set it to one, set all other incident triples of its three vertices to zero, and retire those vertices. Respect all fixed answers and repeat cleanup as needed. The retired triples are forced. Each retirement consumes h distinct inspected zeros never again charged, so fewer than n/32 retire. Live degrees of missing triples never exceed h during cleanup and are strictly below h afterward. Since the opposite live pairs number at least $(31n/32)^2$, the required unread triple exists. This induction starts with the empty transcript.

## 2. Route every logical triple

Reserve t live vertices in each part as sources. In each of B rounds propose one disjoint private triple for each of the 3t sources using fresh nonsource vertices. A proposal for an A-source i has two required edges

$$(a,b,c),\qquad (i,b,c).$$

Call the first the base and the second the switch. Its port is a. Rotate the roles for B and C sources. Keep a proposal only when both edges are live and unread. Return discarded vertices to the pool after the round. The pool size p per part before a round exceeds $31n/32-t-3Bt>n/2$ for large n.

For each still uncovered logical triple (i,j,k), success in a round requires all six base and switch edges for its sources and the edge joining their three ports. Take independent random permutations of the three pools and assign the first 3t positions to proposals in source order. Each base and each port triple is marginally uniform on the product of the pools, because its three coordinates come from independent permutations. Each switch uses a uniform opposite pair. Every required edge has failure probability at most $h/p^2$. Hence failure for any logical triple has probability at most $7h/p^2<1/2$. Independence between success events is unnecessary.

Choose a round leaving at most half of the uncovered triples. To do this deterministically expose permutation entries one at a time, minimizing the conditional expected number of failures. Each event depends on at most nine entries, so exact conditional probabilities follow by enumerating their remaining injective completions per part. The denominators are products of falling factorials of bounded order, with polynomial bit complexity for the sum. Tie break lexicographically. After B rounds fewer than one triple remains uncovered. Assign each logical bit to the port edge in its first successful round. No two bits use the same edge. Base and switch edges are distinct from port edges because a port edge joins three separate proposals.

## 3. Complete the unused vertices

Partition the remaining equal pools arbitrarily into triples. For a missing triple indexed 0 choose two distinct other triples indexed r,s. Replace these three by

$$(a_0,b_r,c_s),\quad(a_s,b_0,c_r),\quad(a_r,b_s,c_0).$$

For pool size p above n/2, among $(p-1)(p-2)$ ordered choices each replacement forbids at most h choices, since one coordinate is fixed and the pair map is injective. Thus some choice works. This strictly decreases the number of missing triples. Repeat and force the resulting filler matching.

## 4. Exact correspondence

Keep all valid proposal bases and switches at one, the designated ports at their input values, the forced and filler edges at one, and everything else at zero. Each proposal has two nonport vertices covered only by its base or switch. Each source chooses exactly one switch, releasing one port. The released ports must be covered by logical edges, inducing a logical perfect matching. Conversely each logical matching uniquely specifies the switches by the designated rounds of its incident edges. All unused proposals use their bases. This gives a bijection including the zero-count case.

The same restriction preserves fractional feasibility. A switch has weight equal to the total logical weight through its port, with the base taking the complement. Summing switch weights at a source enforces exactly its logical equation. Conversely these equations force those weights uniquely. Thus the fractional matching polytopes are affinely isomorphic under this restriction.

## 5. A stronger promise and a control

Apply [the common fractional witness gadget, section 5](transversal_traces/README.md) to the entire tensor **before** inspections. Double the sides and for each i allow the four fixed edges

$$(i',i',i'),\quad(i',i,i),\quad(i,i',i),\quad(i,i,i').$$

All remaining edges touching private vertices are zero. Give the controller the half-weight solution on those four edges per index, with old edges weighted zero. In an integral solution omitting the all-private edge forces the other three and double covers old vertices. Hence the integral matching count is unchanged. All additional input bits and witness entries are constants. Simulating inspections on the original tensor proves the same cubic bound up to a constant even with this witness. The promise family is NP-complete for existence by the identity on old bits and this doubling. Its complement is coNP-complete on the old-bit encoding. The [binary recursive domain compiler](adaptive_matching_leaf.md) applies with one mask bit per triple.

For the unpromised fractional decision problem the same cubic inspection theorem holds with monotone leaves. Use section 4 and the diagonal restriction, where fractional feasibility equals bipartite matching by Hall's theorem. Fractional feasibility is in P by linear programming. On the doubled promise it is instead constant YES. This distinguishes the two controls and prevents an unrestricted inference.

## 6. Why synchronized rounds lose a logarithm

This converse concerns only disjoint ports with same-round routing as above. Independently delete each host edge with fixed probability $\delta=1/32768$. With positive probability for large n fewer than $n^3/4096$ edges are deleted and each vertex loses fewer than h edges, by Chernoff bounds and a union bound. Inspecting the deleted edges first is thus consistent with the adversary without retirements.

For fixed disjoint port arrays with L complete rounds and u sources per part, the candidate port triples of distinct logical entries are disjoint as sets of input bits. The probability every entry has a surviving candidate is

$$(1-\delta^L)^{u^3}\leq\exp(-u^3\delta^L).$$

Even allowing arbitrary injective arrays there are at most $n^{3uL}$ choices. Incomplete arrays can be padded with unused ports when $uL\le n$. For $u\ge\sqrt n$ and $L\le (\log n)/(2\log(1/\delta))$, the negative exponent is at least $u^3/\sqrt n$, dominating $3uL\log n$ uniformly. A union bound over u,L gives a dense residual with no such arrays with high probability. Thus guaranteeing large u in this architecture requires logarithmically many rounds and $u=O(n/\log n)$ by disjointness. This is no lower bound against mixed-round routing or general restrictions.

## 7. Reproduction and limits

Canonical zero-based IDs are $(in+j)n+k$. Each logical ID records the first successful round and physical edge ID. Exact tuples suffice. The following Python 3 check exhausts every side-two mask and every assignment of its eight entries to two complete rounds. It tests the counting bijection only. It does not simulate the asymptotic adversary.

```python
from itertools import product
from functools import lru_cache

def count(n, edges):
    rows = [[] for _ in range(n)]
    for i,j,k in edges:
        rows[i].append((1<<j,1<<k))
    @lru_cache(None)
    def visit(i,y,z):
        if i==n:
            return 1
        return sum(visit(i+1,y|u,z|v) for u,v in rows[i]
                   if not (y&u or z&v))
    return visit(0,0,0)

T = list(product(range(2),repeat=3))
base = []
port = {}
n = 2
for r,d,i in product(range(2),range(3),range(2)):
    base.append((n,n,n))
    e = [n]*3
    e[d] = i
    base.append(tuple(e))
    port[r,d,i] = n
    n += 1
checks = 0
for route in range(256):
    out = [tuple(port[(route>>p)&1,d,i] for d,i in enumerate(e))
           for p,e in enumerate(T)]
    for mask in range(256):
        def select(E):
            return [e for p,e in enumerate(E) if (mask>>p)&1]
        assert count(2,select(T)) == count(n,base+select(out))
        checks += 1
print(checks)
```

Expected and observed count of comparisons is 65536. The unrestricted leaf transfer only recovers the complexity of a smaller instance. Neither a multiplicative recurrence nor any oracle or algebraic barrier escape follows.
