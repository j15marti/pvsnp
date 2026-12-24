"""Finite checks for the two-strip OTR construction, standard Python."""
from itertools import product, combinations
from math import ceil, log2
from fractions import Fraction

def local(L,k):
    s=L-k+1
    counts={}
    for p in product((0,1),repeat=s+1):
        if p[0] or not p[-1] or any(a>b for a,b in zip(p,p[1:])):
            continue
        i=p.index(1)-1
        for x in product((0,1),repeat=L):
            if not (x[i] and x[i+k-1]):
                continue
            if any(b and (not p[min(s,t+1)] or p[max(0,t-k+1)])
                   for t,b in enumerate(x)):
                continue
            hits=[j for j in range(s) if x[j] and x[j+k-1]]
            assert hits==[i]
            u=x+p
            assert sum(u+tuple(1-v for v in u))==L+s+1
            key=(i,x[i:i+k])
            counts[key]=counts.get(key,0)+1
    assert len(counts)==s*2**(k-2) and set(counts.values())=={1}
    return list(counts)

for n in (32,40,48,56,64,72,80,88,96):
    k=ceil(log2(n))
    L=n//8
    if k>L: continue
    s=L-k+1
    assert 4*(L+s+1)<=n
    keys=local(L,k)
    print(n,k,L,len(keys)**2)
# Small independent test with reduced k for full masks
keys=local(4,3)
pairs=list(product(keys,repeat=2))
M=len(pairs)
assert M==16
for mask in range(1<<M):
    witnesses=[w for i,w in enumerate(pairs) if mask>>i&1]
    assert len(witnesses)==mask.bit_count()
    assert bool(witnesses)==bool(mask)
for t in range(M):
    success=0
    for start in range(M):
        order=[(start+j)%M for j in range(M)]
        for target in range(M):
            found=next((j for j in order[:t] if j==target),order[t])
            success+=found==target
    assert Fraction(success,M*M)==Fraction(t+1,M)
print("65536 masks passed")
