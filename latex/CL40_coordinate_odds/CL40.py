"""Exact finite controls. These do not prove the asymptotic statements."""
from fractions import Fraction as F
from math import isqrt
from collections import defaultdict

def reach(t,L,u,w):
    state={0:F(1)}
    for _ in range(L):
        nxt=defaultdict(F)
        for x,prob in state.items():
            if x==t:
                nxt[x]+=prob
            else:
                for step,weight in [(1,u),(-1,w),(0,1-u-w)]:
                    nxt[x+step]+=prob*weight
        state=nxt
    return state[t]

n=0
for a in range(1,5):
    for b in range(a+1,8):
        u,w=F(a,12),F(b,12)
        for t in range(1,6):
            for L in (t,2*t,5*t):
                assert reach(t,L,u,w)==(u/w)**t*reach(t,L,w,u)
                n+=1
print(n,'stopped path ratios')
n=0
for k in range(5,501):
    for d in (-1,1):
        p=k*k+k+d
        assert isqrt(p)==k
        x=(p-1)**k
        assert (x*x>p*(p**k-x)**2)==(d>0)
        n+=1
print(n,'integer boundary comparisons')
# Joint factor check on small correlated lists with uniform coordinate choices.
n=0
for p in range(2,7):
    for x in range(2**p):
        for y in range(2**p):
            z=[((x>>i)&1)-((y>>i)&1) for i in range(p)]
            vals=[F(3)**v for v in z]
            assert sum(vals)**2==sum(a*b for a in vals for b in vals)
            n+=1
print(n,'shared pair conditional products')
