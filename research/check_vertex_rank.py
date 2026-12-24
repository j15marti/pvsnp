from itertools import combinations
from math import comb

def rank(columns):
    pivots = {}
    for x in columns:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)

for l in range(3, 6):
    for j in range(l//2+1):
        n, k = 3*l-j, 2*l
        sets = list(combinations(range(n), k))
        cols = [sum(1 << i for i,S in enumerate(sets) if v in S) for v in range(n)]
        assert rank(cols) == n-1
        for v,c in enumerate(cols):
            assert c.bit_count() == comb(n-1,k-1)
            assert rank(x & ~c for x in cols) == n-2
            assert len(sets)-c.bit_count() == comb(n-1,k)
print("Passed isolated-witness column and deletion checks, l=3..5")
