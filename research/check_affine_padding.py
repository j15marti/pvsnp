"""Small independent controls for affine_padding.md. Python 3.10+, no dependencies."""
from itertools import combinations, product
from random import Random
from math import comb


def affine_flats_in(points):
    # Each flat is the union of two parallel half-flats.
    layer = {frozenset([p]) for p in points}
    counts = []
    while layer:
        counts.append(len(layer))
        last = layer
        classes = {}
        for f in layer:
            u = min(f)
            classes.setdefault(frozenset(x ^ u for x in f), []).append(f)
        layer = {a | b for c in classes.values() for a,b in combinations(c,2)}
    return counts, last


def all_single_pair_lifts():
    # k=2, r=1. Eight edges to the core, plus one internal edge.
    # Test every core via its maximum cliques on each subset.
    n = 4
    edges = list(combinations(range(n), 2))
    graphs = []
    for g in range(64):
        pairs = [sum(1 << x for x in e) for j,e in enumerate(edges) if g >> j & 1]
        graphs.append(pairs)
    valid = set()
    for a,b,ab in product(range(16), range(16), range(2)):
        # A triangle with just one old vertex exists iff ab and a & b.
        if ab and a & b:
            continue
        for pairs in graphs:
            if pairs and not any(p & a == p or p & b == p for p in pairs):
                # For graphs containing a triangle, its edges were checked on
                # single-edge graphs too, so the universal condition is exact.
                break
        else:
            valid.add(a | (b << n) | (ab << (2*n)))
    counts, best = affine_flats_in(valid)
    assert len(valid) == 33 and len(counts) == 5
    assert best == {frozenset(15 | (i << 4) for i in range(16)),
                    frozenset(i | 240 for i in range(16))}
    return counts


def kernel_test():
    # r=3. Fix the first three vertices as anchors. All cross edges present.
    # Compute the coordinate matroid of the extremal missing-edge constraints
    # via all maximum possible independent coordinate sets.
    r = 3
    pairs = [p for p in combinations(range(2*r),2) if p[1] >= r]
    masks = []
    for s in combinations(range(2*r), r+1):
        masks.append(sum(1 << i for i,(a,b) in enumerate(pairs) if a in s and b in s))
    safe = [all(m & missing for m in masks) for missing in range(1 << len(pairs))]
    assert not any(ok and i.bit_count() < r for i,ok in enumerate(safe))
    best = {i for i,ok in enumerate(safe) if ok and i.bit_count() == r}
    assert len(best) == 6
    assert all((a ^ b).bit_count() >= 4 for a,b in combinations(best,2))
    return len(safe),len(best)


def backgrounds():
    # Every independent (constant) background for k=r=2. The old graph
    # with one edge tests completeness for its two endpoints. Empty old
    # graph detects all K4s that use fewer than two old vertices.
    edges = [sum(1 << x for x in e) for e in combinations(range(4),2)]
    count = 0
    for graph in range(64):
        if graph == 63:
            continue
        pad = [e for j,e in enumerate(edges) if graph >> j & 1]
        pair_ok = [any(e & v == e for e in pad) for v in range(16)]
        triples = [v for v in range(16) if v.bit_count() == 3
                   and sum(e & v == e for e in pad) == 3]
        choices = [v for v in range(16) if pair_ok[v]
                   and not any(v & t == t for t in triples)]
        for a,b,c,d in product(choices, repeat=4):
            if all(pair_ok[v & w] for v,w in combinations((a,b,c,d),2)):
                count += 1
    assert count == 25954
    return count


def projections():
    # Exhaust all noise settings for k=2,r=2. Test every candidate target
    # clique directly on the old graph with exactly its old edges.
    k,r = 2,2
    n = 2*k+2*r
    a = set(range(2*k,2*k+r))
    b = set(range(2*k+r,n))
    old = set(range(2*k))
    fixed = {tuple(sorted((i,i+r))) for i in a}
    free = [e for e in combinations(range(n),2) if b.intersection(e) and e not in fixed]
    assert len(free) == 2*k*r + 3*comb(r,2)
    # For each noise word check every possible cross witness. The anchor
    # extension and the upper bound on padding work for any underlying graph.
    subsets = [set(s) for s in combinations(range(n),k+r)]
    tests = 0
    for z in range(1 << len(free)):
        missing = fixed | {e for i,e in enumerate(free) if not z >> i & 1}
        for s in subsets:
            ok = all(not s.issuperset(e) for e in missing)
            if ok:
                assert len(s & old) >= k
            if s.issuperset(a) and s.isdisjoint(b):
                assert ok
            tests += 1
    return tests


def rank(rows):
    base = {}
    for u in rows:
        while u:
            j = u.bit_length()
            if j in base:
                u ^= base[j]
            else:
                base[j] = u
                break
    return len(base)


def flat_replay():
    # Index bit 0 of a mask is a constant. Each AND can use all earlier ANDs.
    rng = Random(1944)
    m, t = 9, 5
    def parity(mask, assignment):
        return (mask & assignment).bit_count() & 1
    total = 0
    for _ in range(96):
        x0 = rng.randrange(1 << m)
        gates = [(rng.getrandbits(m+1+i), rng.getrandbits(m+1+i)) for i in range(t)]
        outs = [rng.getrandbits(m+1+t) for _ in range(2)]
        def run(x):
            a = 1 | (x << 1)
            for i,(l,r) in enumerate(gates):
                a |= (parity(l,a) & parity(r,a)) << (m+1+i)
            return tuple(parity(o,a) for o in outs)
        basis = [1 << i for i in range(m+1)]
        rows = []
        def expand(u):
            v = 0
            for j,f in enumerate(basis):
                if u >> j & 1:
                    v ^= f
            return v
        for l,r in gates:
            f = expand(l)
            rows.append(f >> 1)
            basis.append(expand(r) if parity(f,1 | (x0 << 1)) else 0)
        rows.extend(expand(o) >> 1 for o in outs)
        count = 0
        for v in range(1 << m):
            if all(not parity(f,v) for f in rows):
                assert run(x0 ^ v) == run(x0)
                count += 1
        assert count == 1 << (m-rank(rows))
        total += count
    return total


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for test in (all_single_pair_lifts,kernel_test,backgrounds,projections,flat_replay):
        print(test.__name__, test())
