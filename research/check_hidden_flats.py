"""Finite controls for the shared-control flat bound. Python 3.10+."""
from itertools import combinations, product
def span(B):
    S={0}
    for v in B:
        S|={v^s for s in S}
    return S
def subspaces(k):
    levels=[{frozenset([0])}]
    for _ in range(k):
        levels.append({frozenset(S|{s^v for s in S}) for S in levels[-1] for v in range(1,1<<k) if v not in S})
    return levels
def cube(a):
    return sum_xor(1<<(2*i+j) for i in range(a.bit_length()) for j in range(a.bit_length()) if a>>i&1 and a>>j&1)
def sum_xor(v):
    s=0
    for x in v:s^=x
    return s
def check(k,r):
    levels=subspaces(k*r)
    V=[span(y<<(r*i) for i in range(k)) for y in range(1,1<<r)]
    for q,L in enumerate(levels):
        for H in L:
            for d in range(1,k+1):
                assert sum(len(H&v)>=2**d for v in V)<=2**min(r,q//d)-1
    print(k,r,sum(map(len,levels)),'subspaces')
for k,r in [(2,3),(3,2)]:
    check(k,r)
for k in range(2,9):
    S=set()
    for a,b in combinations(range(1<<k),2):
        p=(a^b,cube(a)^cube(b))
        assert p not in S
        S.add(p)
    print('cube',k,len(S))
for k in (2,4):
    def f(z):return sum((z>>i&3)==3 for i in range(0,k,2))%2
    for c,L in enumerate(reversed(subspaces(k))):
        for S in L:
            for u in range(1<<k):
                bias=abs(sum((-1)**(f(z)+((z&u).bit_count()%2)) for z in S))/len(S)
                assert bias<=2**min(0,c-k//2)
print('quadratic flat checks passed')
