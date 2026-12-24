from itertools import product, combinations
from math import comb

def check(k):
    pairs = list(combinations(range(k+2),2))
    seen = set()
    for t in product(range(2),repeat=k):
        for a,b in product(range(2),repeat=2):
            y = [a,b]
            cache = {}
            def pair(i,j):
                if a==b==0 and i<2:
                    return 0
                if (i,j) not in cache:
                    cache[i,j] = y[i]&y[j]
                return cache[i,j]
            for i,x in enumerate(t):
                y.append(x ^ pair(i,i+1))
            for i,j in pairs:
                p = 1 ^ pair(i,j)
                assert p == 1 ^ (y[i]&y[j])
            if a==b==0:
                assert len(cache)==comb(k,2)
            assert tuple(y) not in seen
            seen.add(tuple(y))
    assert len(seen)==2**(k+2)
    print(k,len(seen),comb(k,2))

for k in range(4,11):
    check(k)
