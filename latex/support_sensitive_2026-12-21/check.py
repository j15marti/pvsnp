"""Finite checks for support-sensitive decoding. Brute force replaces PH.
These tests verify combinatorial steps, not the asymptotic lower bound."""
from itertools import combinations, product
from random import Random
from functools import lru_cache

@lru_cache(None)
def primes(m):
    p=[]; d=2
    while len(p)<m:
        if all(d%q for q in p): p.append(d)
        d+=1
    return p

def sketch(stream,n,k):
    b={}
    for x in stream:
        for p in primes(2*k*n+1):
            a=(p,x%p)
            b[a]=b.get(a,0)^(2*x+1)
    return b

def recover(b,n,k):
    ps=primes(2*k*n+1)
    return {x for w in b.values() if w%2 for x in [w//2]
            if sum(b.get((p,x%p),0)==w for p in ps)>k*n}

def chain(fam,n,k,rng):
    # Small test thresholds, chosen by direct checking of the exact condition.
    D=set(range(2**n)); levels=[D]
    while D:
        for _ in range(2000):
            E={x for x in D if rng.randrange(2)}
            if E==D: continue
            if all((a^b)&E or len((a^b)&D)<=k for a,b in combinations(fam,2)):
                break
        else: raise AssertionError('no thinning set sampled')
        D=E; levels.append(D)
    return levels

def decode(stream,levels,fam,n,k):
    buckets=[{} for _ in levels[:-1]]
    for x in stream:
        for D,b in zip(levels,buckets):
            if x in D:
                for a,v in sketch([x],n,k).items(): b[a]=b.get(a,0)^v
    g=fam[0]; visits=0
    for D,b in reversed(list(zip(levels,buckets))):
        # Simulate enumeration of candidate positives restricted to D.
        prev=g&D; visits+=len(prev)
        for a,v in sketch(prev,n,k).items(): b[a]=b.get(a,0)^v
        err=recover(b,n,k)
        g=next(h for h in fam if (h&D)==(prev^err))
    return g,visits

def main():
    rng=Random(20261221)
    count=0
    for w in range(4):
        for S in combinations(range(16),w):
            assert recover(sketch(S,4,3),4,3)==set(S)
            count+=1
    print('Exact sparse recovery:',count,'supports')
    fam=[{x for x in range(8) if w>>x&1} for w in range(256)]
    levels=chain(fam,3,2,rng)
    pairs=0
    for f in fam:
        for mask in fam:
            L=list(f^mask); R=list(mask)
            rng.shuffle(L); rng.shuffle(R)
            g,v=decode(L+R,levels,fam,3,2)
            assert g==f and v<=(len(levels)-1)*(len(f)+2)
            pairs+=1
    print('All 8-address tables x masks:',pairs,'cases. Layer sizes:',list(map(len,levels)))
    # Check both the small/large distance regimes and intermediate distances.
    n=7; k=7
    fam=[set(),set(range(128))]+[set(rng.sample(range(128),j)) for j in range(1,128)]
    D=chain(fam,n,k,rng)
    assert any(len(u-v)>k for u,v in zip(D,D[1:]))
    for f in fam:
        a=list(f)+list(range(128))*2
        rng.shuffle(a)
        g,v=decode(a,D,fam,n,k)
        assert g==f and v<=(len(D)-1)*(len(f)+k)
    print('Varying support with cancelling updates:',len(fam),'cases. Layer sizes:',list(map(len,D)))
    for a,b,c,m in product(range(2),repeat=4):
        if a+b+c>1:continue
        x=(a,b,c);z=[j^m for j in x]
        assert [1-(z[i]^z[i-1]) for i in range(3)]==[1-x[i]-x[i-1] for i in range(3)]
    print('All 8 local triangle/mask combinations passed.')
if __name__=='__main__': main()
