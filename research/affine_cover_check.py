"""Small exhaustive checks for the affine cover note. Python 3, assertions enabled."""
from itertools import combinations
from math import comb

def parity(x):
    return x.bit_count() % 2

def linear_span(gens):
    space = {0}
    for g in gens:
        space |= {x ^ g for x in space}
    return frozenset(space)

def flats(n):
    points = frozenset(range(1 << n))
    levels = {frozenset({0})}
    for r in range(n + 1):
        for space in levels:
            for shift in sorted({min(t ^ x for x in space) for t in points}):
                yield frozenset(shift ^ x for x in space), space
        levels = {linear_span((*s, x)) for s in levels for x in points - s}

def rank_size(s):
    assert s and len(s) & (len(s)-1) == 0
    return len(s).bit_length()-1

def all_tests():
    covers = leaves = 0
    F = list(flats(2))
    X = frozenset(range(4))
    def check(fam, Q, cells, d, budget):
        nonlocal leaves
        if any(cells <= A for A, _ in fam):
            leaves += 1
            return
        items = [(A, W, linear_span(Q | W)) for A,W in fam if cells & A]
        r = max(rank_size(V)-rank_size(Q) for _,_,V in items)
        V = Q
        count = 0
        for A,W,U in items:
            if rank_size(U)-rank_size(Q) == r and U & V == Q:
                V = linear_span(V | U)
                count += 1
        assert 0 < count <= d and rank_size(V)-rank_size(Q) == count*r <= budget
        groups = {}
        for x in cells:
            groups.setdefault(tuple(parity(x & g) for g in sorted(V)), set()).add(x)
        for group in groups.values():
            for A,W,_ in items:
                if group & A:
                    assert rank_size(linear_span(W | V))-rank_size(V) < r
            check(fam,V,group,d,budget-count*r)

    # Store equation spaces, not direction spaces.
    F = [(a,frozenset(g for g in X if all(not parity(x & g) for x in B))) for a,B in F]
    for i in range(1, len(F)+1):
        for family in combinations(F,i):
            if set.union(set(),*(a for a,_ in family)) != X:
                continue
            covers += 1
            d = 0
            for j in (1,2,3):
                for sub in combinations(family,j):
                    patterns = {tuple(x in a for a,_ in sub) for x in X}
                    shattered = len(patterns) == (1 << j)
                    private = any(all(p) for p in patterns) and all(
                        tuple(t != k for t in range(j)) in patterns for k in range(j))
                    assert shattered == private
                    if shattered:
                        d = max(d,j)
            w = max(rank_size(B) for _,B in family)
            check(family,frozenset({0}),X,d,d*w*(w+1)//2)
    print("covers on two bits, terminal transcripts:",covers,leaves)
    triples = 0
    for sub in combinations([A for A,_ in flats(3)],3):
        patterns = {tuple(x in A for A in sub) for x in range(8)}
        private = (True,True,True) in patterns and all(
            tuple(t != k for t in range(3)) in patterns for k in range(3))
        assert (len(patterns) == 8) == private
        triples += 1
    print("affine triples on three bits:",triples)
    tested = 0
    for a in range(1,4):
        m = 1 << a
        for address in range(m):
            for data in range(1 << m):
                hits = [(i,b) for i in range(m) for b in (0,1)
                        if address == i and (data>>i)&1 == b]
                assert hits == [(address,(data>>address)&1)]
                tested += 1
    print("address/data pairs:",tested)
    # Every nonzero difference changes the required label somewhere.
    trials = 0
    for a in [1,2]:
        m = 1 << a
        for V,_ in flats(m+a):
            if 0 not in V:
                continue
            for v in V - {0}:
                i = 0 if v >> m else (v & -v).bit_length()-1
                x = i << m
                label = lambda t: (t >> m, (t >> (t >> m)) & 1)
                assert label(x) != label(x ^ v)
            trials += 1
    print("fixed query kernels:",trials)
    for m in [2,4,6,8]:
        W = [set(t) for t in combinations(range(m),m//2)]
        Z = [set(t) for t in combinations(range(m),m//2+1)]
        multiplicities=[]
        unique=set()
        for x in range(1<<m):
            S = {j for j in range(m) if x>>j&1}
            hits=[i for i,T in enumerate(W) if T <= S]+[len(W)+i for i,T in enumerate(Z) if not T & S]
            assert hits
            if len(hits)==1:
                unique.add(hits[0])
            multiplicities.append(len(hits))
        assert len(unique)==len(W)+len(Z)
        assert max(multiplicities)==comb(m,m//2)
    print("irredundant high-overlap examples: 4")

if __name__ == "__main__":
    all_tests()
