"""Exhaust the exceptional-control count for nonconstant coefficient columns."""
from itertools import product
def check(k,r):
    W=range(1<<k)
    best=0
    for a in product(W,repeat=r):
        if len(set(a))==1: continue
        for d in product(W,repeat=r):
            count=0
            for y in range(1,1<<r):
                active={a[i]^d[i] for i in range(r) if y>>i&1}
                count+=len(active)==1 and all((y>>i&1) or d[i]==0 for i in range(r))
            best=max(best,count)
    assert best==1<<(r-1)
    print(k,r,best,2**r-1)
for k,r in [(1,2),(1,3),(1,4),(1,5),(2,2),(2,3),(2,4)]:
    check(k,r)
from math import comb
from fractions import Fraction
for r in range(4,51):
    weights=[r//2,r-r//2]
    def mono(a):
        return sum(Fraction(comb(a,h)+comb(r-a,h),2*comb(r,h)) for h in weights)
    assert max(mono(a) for a in range(1,r))==Fraction(1,2)
print('balanced layers passed through 50')
