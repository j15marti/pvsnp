"""Finite controls for delayed_mask.md. Python 3.10+ with assertions enabled."""
from itertools import combinations, product
from math import comb
from fractions import Fraction as Q


def asymmetric():
    # Direct set-cover search for small cubes, then run both stages.
    for n in range(1, 5):
        U = range(1 << n)
        for h in range(n + 1):
            balls = [sum(1 << u for u in U
                         if c & ~u == 0 and (c ^ u).bit_count() <= h)
                     for c in U]
            def covers(C):
                mask = 0
                for c in C:
                    mask |= balls[c]
                return mask == (1 << len(U)) - 1
            C = next(C for m in range(1, len(U)+1)
                     for C in combinations(U, m) if covers(C))
            if h == 0:
                assert len(C) == len(U)
            if h == n:
                assert len(C) == 1
            for u in U:
                c = next(c for c in C if (balls[c] >> u) & 1)
                probe = c ^ u
                assert probe.bit_count() <= h and c & probe == 0
                for y in U:
                    early = y & probe
                    late = y & c
                    assert early | late == u & y
            print("n,h,K", n,h,len(C))


def field(t):
    poly = {2:7,4:19}[t]
    U = range(1 << t)
    def mul(a,b):
        v = 0
        while b:
            if b & 1:
                v ^= a
            b >>= 1
            a <<= 1
            if a >> t:
                a ^= poly
        return v
    ia = next(x for x in U if mul(2,x) == 1)
    matrices = [set() for _ in range(t)]
    safe = 0
    for a,b in product(U,repeat=2):
        first = [a ^ mul(1 << j,b) for j in range(t)]
        all_one = (1 << t)-1
        for j,A in enumerate(first):
            all_one &= A
            matrices[j].add((A,first[(j+1)%t]))
            B = a ^ mul(mul(2,1 << j),b)
            # Vary s = r0 XOR c. The second polarity cancels.
            assert sum((mul(1 ^ ia,a) ^ s) == A and mul(2,s) == B
                       for s in U) == 1
        safe += not all_one
    assert all(len(m) == len(U)**2 for m in matrices)
    assert safe > len(U)**2 // 2
    print("t, data with no early one, total",t,safe,len(U)**2)


def pair_test():
    for n in range(1,7):
        for l in range(n//2+1):
            for X,r in product(range(1 << n),repeat=2):
                ok = 0
                for c in range(1 << l):
                    out = ((X ^ r) >> (2*l)) << (2*l)
                    for j in range(l):
                        i = 2*j
                        first = ((X >> i) ^ (X >> (i+1)) ^ (c >> j)) & 1
                        last = ((r >> i) ^ (r >> (i+1)) ^ (c >> j)) & 1
                        out |= (first | last << 1) << i
                    ok += out == (X ^ r)
                assert ok == 1


def count_test():
    # All two-bit no-message early response functions (9 choices per datum).
    # For each polarity choose the best of all nine suffix responses separately
    # for each moment. A response is (mask of positions, values).
    responses = [(p,v) for p in range(4) for v in range(4) if not v & ~p]
    full = 3
    for probs in ((1,1,1,1),(9,3,3,1)):
        mass = sum(probs)
        best = 0
        for plan in product(responses,repeat=4):
            tally = [0,0,0]
            for r in range(4):
                counts = {}
                for x,(p,v) in enumerate(plan):
                    if (x ^ r) & p != v:
                        continue
                    key = (full ^ p,(x ^ r) & (full ^ p))
                    s = counts.setdefault(key,[0,0,0])
                    s[0] += probs[x]
                    s[1] += probs[x] << p.bit_count()
                    s[2] += 1 << (2-p.bit_count())
                for j in range(3):
                    tally[j] += max((s[j] for s in counts.values()),default=0)
            assert tally[1] <= 4*mass and tally[2] <= 16
            best = max(best,Q(tally[0],4*mass))
        if mass == 4:
            assert best == Q(1,2)
        print("optimal average with no message",probs,best)
    for n in range(1,9):
        hist = [0]*(n+1)
        for u,y in product(range(1 << n),repeat=2):
            hist[(u & y).bit_count()] += 1
        assert hist == [comb(n,w)*3**(n-w) for w in range(n+1)]


def graph_test():
    # t=2. Enumerate the maximum single choices and maximum paired choices.
    # Fillers 0,1,2, columns 3,4. The four other paired-bank vertices per t
    # are mandatory and meet every filler and the selected column.
    for j in (3,4):
        adj = set(combinations((0,1,2,j),2))
        singles = [s for s in combinations(range(8),4)
                   if set(combinations(s,2)) <= adj]
        assert singles == [(0,1,2,j)]
        for X,r in product(range(16),repeat=2):
            edges = [tuple((base ^ ((X>>i)&1)) for base in
                           (1 ^ ((r>>i)&1),(r>>i)&1)) for i in range(4)]
            masks = [m for m in range(16)
                     if all(edges[i][(m>>i)&1] for i in range(4))]
            assert masks == [X ^ r]


if __name__ == "__main__":
    asymmetric()
    for t in (2,4):
        field(t)
    pair_test()
    count_test()
    graph_test()
    print("U3885-U3889 checks passed")
