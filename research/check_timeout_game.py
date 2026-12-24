"""Finite checks for the timeout game note. Python 3.10+, assertions enabled."""
from itertools import product, combinations, combinations_with_replacement
from functools import lru_cache

def shattering():
    count = 0
    for n in range(1,5):
        for family in range(1 << (1 << n)):
            words = [x for x in range(1 << n) if family >> x & 1]
            shattered = {s for s in range(1<<n)
                         if len({x & s for x in words}) == 1 << s.bit_count()}
            assert len(shattered) >= len(words)
            count += 1
    # Three groups of two positions. Count the subsets meeting all groups.
    kept = sum(all(mask & (3 << i) for i in (0,2,4)) for mask in range(64))
    assert kept == 27
    return count

def hybrid():
    # All single-step tests after the other samples have been fixed.
    from fractions import Fraction as F
    # Store one bit at each of three addresses.
    count = 0
    for truth in range(8):
        for p in [(1,1,1),(1,2,3),(3,2,1)]:
            for fixed in range(2):
                for test in range(64):
                    D = lambda x,y: (test >> (2*x+y)) & 1
                    good = lambda x: (truth>>x)&1
                    pred = lambda x: (D(x,1) if D(x,1)!=D(x,0) else fixed&1)
                    gap = sum(F(p[x],sum(p))*(D(x,good(x))-F(D(x,0)+D(x,1),2)) for x in range(3))
                    acc = sum(F(p[x],sum(p))*(pred(x)==good(x)) for x in range(3))
                    alt = sum(F(p[x],sum(p))*((D(x,1) if D(x,1)!=D(x,0) else 1-(fixed&1))==good(x)) for x in range(3))
                    assert (acc+alt)/2 == F(1,2)+gap
                    count += 1
    return count

def halve():
    # Three variables. Use every nonempty disjunction of width <= 2.
    clauses = [dict(zip(I,v)) for r in (1,2) for I in combinations(range(3),r)
               for v in product((0,1),repeat=r)]
    def fails(x,C):
        return all((x>>i)&1 == b for i,b in C.items())
    def check(pool,depth):
        if not depth or not pool:
            return 0
        maj = sum((2*sum((x>>j)&1 for x in pool)>len(pool))<<j for j in range(3))
        worst = 0
        for c in clauses:
            if not fails(maj,c):
                continue
            nodes = len(c)
            for i,b in c.items():
                keep = tuple(x for x in pool if (x>>i)&1 != b)
                assert 2*len(keep) <= len(pool)
                nodes += check(keep,depth-1)
            worst = max(worst,nodes)
        return worst
    count = 0
    for m in range(1,6):
        for pool in combinations_with_replacement(range(8),m):
            assert check(pool,2)<=6
            count += 1
    return count

def chain():
    # N edges, with endpoints 0 and 1. Every internal bit must copy the last.
    # A queried separating gap of length 1 already violates an exposed clause.
    count = 0
    for b in (1,2,3):
        @lru_cache(None)
        def win(N,r):
            if N <= 1:
                return False
            if r == 0:
                return True
            for batch in combinations(range(1,N),min(b,N-1)):
                p = (0,)+batch+(N,)
                if not any(win(v-u,r-1) for u,v in zip(p,p[1:])):
                    return False
            return True
        for r in range(4):
            cutoff = (b+1)**r
            for N in range(1,cutoff+2):
                assert win(N,r)==(N>cutoff)
                count += 1
    return count

if __name__ == '__main__':
    print('families, hybrid tests, state multisets, gap games:',
          shattering(),hybrid(),halve(),chain())
