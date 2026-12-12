from functools import lru_cache
from itertools import product
from random import Random

@lru_cache(None)
def formulas(n, support):
    full=(1<<(1<<n))-1
    if support & (support-1)==0:
        i=support.bit_length()-1
        return frozenset([sum(((j>>i)&1)<<j for j in range(1<<n))])
    out=set(); first=support&-support
    a=(support-1)&support
    while a:
        b=support^a
        if b and a&first:
            for f in formulas(n,a):
                for g in formulas(n,b):out.add(f&g);out.add(f|g)
        a=(a-1)&support
    return frozenset(out)

def qpoint(d,m,k):
    return sum(1<<(2*i+1-((d>>i)&1)) for i in range(m))

def badpoint(d,a,m,k):
    return qpoint(d,m,k)|sum(1<<(2*(m+i)+1-((a>>i)&1)) for i in range(k))

def project(p, leaves):
    return sum(((p>>j)&1)<<i for i,j in enumerate(leaves))

def closure(m, D):
    d0=D[0]
    return [d for d in range(1<<m) if all(
        ((d>>i)&1)==((d0>>i)&1) for i in range(m)
        if all(((x^d0)>>i)&1==0 for x in D)) and all(
        (((d>>i)^(d>>j))&1)==(((d0>>i)^(d0>>j))&1)
        for i in range(m) for j in range(i) if all((((x^d0)>>i)^((x^d0)>>j))&1==0 for x in D))]

@lru_cache(None)
def enumerate_reference(m,k,D):
    r=sum(len({(d>>i)&1 for d in D})==2 for i in range(m)); K=m+k
    fixed=[i for i in range(m) if len({(d>>i)&1 for d in D})==1]
    varying=[i for i in range(m) if i not in fixed]
    pos=[0]+[qpoint(d,m,k) for d in D]
    neg=[3<<(2*i) for i in range(K)]+[qpoint(d,m,k)|(3<<(2*i)) for d in range(1<<m) for i in range(K)]
    allgood=set(); cnt=0
    for a in range(1<<k):
        leaves=tuple(sorted([2*i+((D[0]>>i)&1) for i in fixed]+[2*i+j for i in varying for j in range(2)]+[2*(m+i)+((a>>i)&1) for i in range(k)]))
        n=len(leaves); assert n==K+r
        pm=sum(1<<j for j in set(project(p,leaves) for p in pos))
        nm=sum(1<<j for j in set(project(p,leaves) for p in neg))
        for g in formulas(n,(1<<n)-1):
            cnt+=1
            if g&pm or (g&nm)!=nm:continue
            # f=NOT g, accepted universal-mask descriptions for this witness.
            accepted=tuple(d for d in range(1<<m) if not (g>>project(badpoint(d,a,m,k),leaves))&1)
            allgood.add((a,accepted))
    return allgood,cnt

def test(m,k,y,D,U):
    E=closure(m,D)
    def good(d,a):return all((U>>((d*(1<<k)+a)*(1<<y)+b))&1 for b in range(1<<y))
    expected=any(all(good(d,a) for d in E) for a in range(1<<k))
    candidates,cnt=enumerate_reference(m,k,D)
    actual=any(all(good(d,a) for d in accepted) for a,accepted in candidates)
    assert actual==expected,(m,k,y,D,U,E,candidates)
    assert all(set(E)<=set(accepted) for a,accepted in candidates)
    assert all((a,tuple(E)) in candidates for a in range(1<<k))
    return actual

if __name__=='__main__':
    total=0; yes=0
    for m,k,y in [(1,1,1),(2,1,0)]:
        for dm in range(1,1<<(1<<m)):
            D=tuple(d for d in range(1<<m) if (dm>>d)&1)
            for U in range(1<<(1<<(m+k+y))):
                yes+=test(m,k,y,D,U);total+=1
    print('exhaustive cases:',total,'lower-cap YES:',yes)
    rng=Random(20261212); yes=0
    for _ in range(1000):
        D=tuple(d for d in range(4) if rng.randrange(2)) or (rng.randrange(4),)
        U=rng.randrange(1<<16);yes+=test(2,1,1,D,U)
    print('random cases: 1000 lower-cap YES:',yes)
    # Test every ordering of the four distinct challenges and closure updates.
    from itertools import permutations
    for order in permutations(range(4)):
        prev=set(); dimprev=-1
        for j in range(1,5):
            cur=set(closure(2,order[:j]));dim=len(cur).bit_length()-1
            assert prev<=cur and (prev==cur or dim>dimprev)
            prev,dimprev=cur,dim
    print('closure-order checks:',24*4)
    print('reference formula families:',enumerate_reference.cache_info())
