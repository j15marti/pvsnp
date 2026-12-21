"""Finite controls, Python 3.10+. Does not simulate a hierarchy collapse."""
from itertools import combinations
from functools import lru_cache
from math import comb,ceil,log2
import csv
rows=[]
def put(test,n,cases,detail):
    rows.append([test,n,cases,detail])
@lru_cache(None)
def force(h,a):
    # A threshold can put i out of a sorted survivors in its left child.
    if h==0:
        return a>0
    return any(force(h-1,i) and force(h-1,a-i) for i in range(a+1))
for L in range(1,9):
    for a in range((1<<L)+1):
        assert force(L,a)==(a>=1<<L)
    put('threshold',L,(1<<L)+1,'all counts')
for L in range(1,5):
    M=(1<<L)-1
    for mask in range(1<<M):
        b=mask.bit_count()
        assert force(L-1,b) != force(L-1,M-b)
    put('one missing',L,1<<M,'every first split forces unique answer')
for m in range(1,5):
    size=1<<m
    for mask in range(1<<size):
        ones=2*mask.bit_count()+size-1
        assert (ones>2*size)==(2*mask.bit_count()>size)
        assert abs(ones-2*size)>=1
        # Delete fewer than the replication factor, in either branch.
        for loss in range(4):
            for gone in range(loss+1):
                assert (4*ones-gone>=8*size)==(2*mask.bit_count()>size)
                assert (4*(4*size-ones)-(loss-gone)>=8*size)==(2*mask.bit_count()<=size)
    put('tie control',m,1<<size,'all functions, four copies, up to three deletions')
for L in range(2,201):
    d=((1<<L)+L-1)//L
    a=(1<<L)-d
    for h in range(L):
        a=a*(2*L*L+1)//(4*L*L)
    assert a==0
    put('rounding bound',L,1,'integer relaxed recurrence')
for exp in (4,8,16,32,64,96,128,192,256):
    n=2**exp
    s=n*n
    L=4*exp*s
    # Certified coarse finite bound using H2(1/10) < 469/1000.
    d=4*s+1+(s+1)*(n+s+1).bit_length()
    put('sufficient slack',exp,1,'PASS' if 1000*(d+1)<531*L else 'not certified')
for L in range(1,13):
    for r in range(1,L+1):
        masks=[sum(1<<i for i in subset) for j in range(r) for subset in combinations(range(L),j)]
        assert len(set(masks))==sum(comb(L,j) for j in range(r))
        for e in masks:
            # Unrank in lexicographic bit order by counting zero continuations.
            def vol(h,j):
                return sum(comb(h,i) for i in range(min(h,j)+1))
            rank=0
            j=r-1
            for h in reversed(range(L)):
                if e>>h&1:
                    rank+=vol(h,j)
                    j-=1
            y=0
            j=r-1
            for h in reversed(range(L)):
                v=vol(h,j)
                if rank>=v:
                    rank-=v
                    j-=1
                    y+=1<<h
            assert y==e and rank==0
        put('mask rank',L,len(masks),'r='+str(r))
with open('ledger.csv','w',newline='') as stream:
    writer=csv.writer(stream)
    writer.writerow(['test','parameter','cases','scope'])
    writer.writerows(rows)
for test in sorted(set(x[0] for x in rows)):
    print(test,sum(x[2] for x in rows if x[0]==test))
