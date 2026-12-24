"""Exhaust all two-generator spans for 2 by 3 and sample three generators for 2 by 4."""
from collections import Counter
from itertools import product
from random import Random

def span(gens):
    S={0}
    for g in gens:
        S |= {x^g for x in S}
    return S

def check(r,gens):
    H=span(gens)
    bad=0
    for y in range(1,1<<r):
        if len(H & span([y,y<<r]))>1:
            bad+=1
            continue
        forms=[y,y<<r]+list(gens)
        c=Counter(tuple((x&f).bit_count()%2 for f in forms) for x in range(1<<(2*r)))
        assert len(c)==4*len(H) and len(set(c.values()))==1
    assert bad<=len(H)-1
    return bad
if __name__=='__main__':
    print(max(check(3,g) for g in product(range(64),repeat=2)))
    rng=Random(42)
    print(max(check(4,g) for g in [(1,2,4)]+[rng.sample(range(256),3) for _ in range(200)]))
