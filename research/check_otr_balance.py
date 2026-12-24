"""Python 3. Generate OTR-3 instances as dictionaries of accepted window pairs."""
from functools import lru_cache
from itertools import combinations, product
from random import Random, SystemRandom
from math import log2, ceil, comb

def steps(r):
    d=len(r)
    for s in combinations([i for i,x in enumerate(r) if x],d//2):
        yield s,tuple(x-(i in s) for i,x in enumerate(r))

@lru_cache(None)
def count(r):
    if not sum(r):
        return 1
    return sum(count(tuple(sorted(t))) for s,t in steps(r))

def regular(d,rng):
    r=(d//2,)*d
    a=set()
    for i in range(d):
        z=rng.randrange(count(tuple(sorted(r))))
        for s,t in steps(r):
            weight=count(tuple(sorted(t)))
            if z<weight:
                a.update((i,j) for j in s)
                r=t
                break
            z-=weight
    return a

def build(w,mode='strict',rng=None):
    if rng is None:
        rng=SystemRandom()
    assert mode in ('strict','half','fair')
    G={}
    for i,j in combinations(range(len(w)-2),2):
        d=2**min(3,j-i)
        cells=[(x,y) for x in range(8) for y in range(8) if x%(8//d)==y//d]
        plant=(int(w[i:i+3],2),int(w[j:j+3],2))
        if mode=='strict':
            a={(x*(8//d)+b,b*d+y) for b in range(8//d) for x,y in regular(d,rng)}
            if plant not in a:
                a=set(cells)-a
            for x in range(8):
                assert sum(u==x for u,v in a)==sum(v==x for u,v in a)==d//2
        elif mode=='half':
            a=set(rng.sample(cells,len(cells)//2))
            if plant not in a:
                a=set(cells)-a
        else:
            a={c for c in cells if rng.randrange(2)}|{plant}
        assert plant in a
        G[i,j]=a
    return G

def ok(G,w):
    a=[int(w[i:i+3],2) for i in range(len(w)-2)]
    return all((a[i],a[j]) in G[i,j] for i,j in combinations(range(len(a)),2))

def solve(G,n,strict=True,L=None):
    if L is None:
        L=ceil(8*log2(n))
    frontier=[format(i,'03b') for i in range(8)]
    for length in range(4,n+1):
        j=length-3
        frontier=[x for w in frontier for x in (w+'0',w+'1')
                  if all((int(x[i:i+3],2),int(x[j:j+3],2)) in G[i,j] for i in range(j))]
        if not strict and length>=min(n,L+2) and len(frontier)!=1:
            return []
    return frontier

if __name__=='__main__':
    rng=Random(2026)
    print([count((d//2,)*d) for d in (2,4,8)])
    print('half fraction',(log2(comb(64,32))-1)/64)
    for n in range(5,10):
        for _ in range(10):
            w=''.join(rng.choices('01',k=n))
            G=build(w,'strict',rng)
            assert solve(G,n)==[x for x in map(''.join,product('01',repeat=n)) if ok(G,x)]
    print('50 exhaustive comparisons passed')
    for mode in ('strict','half','fair'):
        wins=0
        for _ in range(20):
            w=''.join(rng.choices('01',k=24))
            G=build(w,mode,rng)
            wins+=solve(G,24,mode=='strict',L=10)==[w]
        print(mode,wins,'/ 20 unique recoveries (early cutoff 10 for half and fair)')
