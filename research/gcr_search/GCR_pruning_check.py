"""Exhaustive small threshold and survival identities. Run with Python 3."""
from itertools import combinations, product
from math import comb
from fractions import Fraction
from collections import Counter

def thresholds():
    count = 0
    for r in range(1, 6):
        pairs = list(combinations(range(r+1), 2))
        for mask in range(1, 1 << r):
            s = {j+1 for j in range(r) if mask >> j & 1}
            lo, hi = min(s), max(s)
            destructive = {(a,b) for a,b in pairs if all(a<j<=b for j in s)}
            assert len(destructive) == lo*(r-hi+1)
            for labels in product(range(3), repeat=r+1):
                equal = {(a,b) for a,b in pairs if labels[a] == labels[b]}
                low, high = Counter(labels[:lo]), Counter(labels[hi:])
                assert len(equal) == sum(comb(n,2) for n in Counter(labels).values())
                assert len(equal & destructive) == sum(low[v]*high[v] for v in low)
                for a,b in equal-destructive:
                    assert s-set(range(a+1,b+1))
                count += 1
    print("Threshold cases",count)

def survival():
    # First six programs. All later programs survive the four finite stages.
    count=0
    for failures in product(range(1,6),repeat=6):
        q=Fraction(1)
        leader=1
        increments=Fraction(0)
        for stage in range(1,5):
            live=[i for i,t in enumerate(failures,1) if t>stage]
            nxt=sum((Fraction(1,2**i) for i in live),Fraction(1,64))
            first=min(live+[7])
            assert (first!=leader)==(2*nxt<=q)
            increments+=(q-nxt)/(q*nxt)
            assert increments==1/nxt-1
            q,leader=nxt,first
        count+=1
    print("Survival schedules",count)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    thresholds()
    survival()
