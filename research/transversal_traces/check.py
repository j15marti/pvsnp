"""Exact small checks. Python 3.10+, standard library, no optimized mode."""
from itertools import permutations, product, combinations
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from math import factorial
from hashlib import sha256
import sys

def match(n, E):
    """Dynamic solver using a canonical minimum-current-degree vertex."""
    @lru_cache(None)
    def rec(left):
        if not left[0]: return 1
        active = [e for e in E if all(left[i]>>x&1 for i,x in enumerate(e))]
        _,i,v=min((sum(e[i]==v for e in active),i,v) for i in range(3)
                  for v in range(n) if left[i]>>v&1)
        return sum(rec(tuple(z^(1<<x) for z,x in zip(left,e)))
                   for e in active if e[i]==v)
    return rec(((1<<n)-1,)*3)

def pad(n,E):
    bare=set(E)
    for i in range(n):
        j=n+i
        bare.update([(j,j,j),(j,i,i),(i,j,i),(i,i,j)])
    weights=[0]*(2*n)+[2,-1,-1]
    all_edges=bare|{e for e in product(range(2*n+3),repeat=3)
                    if max(e)>=2*n and sum(weights[i] for i in e)>=0}
    return bare, all_edges

def witness(n):
    y={}
    for i in range(n):
        j=n+i
        for e in [(j,j,j),(j,i,i),(i,j,i),(i,i,j)]: y[e]=F(1,2)
    a=2*n
    for e in [(a,a+1,a+2),(a+2,a,a+1),(a+1,a+2,a)]: y[e]=F(1)
    return y

def padding():
    n=2
    edges=list(product(range(n),repeat=3))
    sub=lambda bits:{e for i,e in enumerate(edges) if bits>>i&1}
    y=witness(n)
    assert all(sum(y[e] for e in y if e[j]==v)==1 for v in range(7) for j in range(3))
    for bits in range(256):
        E=sub(bits)
        H,G=pad(n,E)
        assert set(y)<=G
        assert all(len({(e[i],e[j]) for e in G})==49 for i,j in combinations(range(3),2))
        count=match(2,E)
        assert match(4,H)==count and match(7,G)==8*count
    print('padding: 256/256, pair-complete, common exact half-integral witness; multiplicity 8')

def tiles(t):
    for i,j in product(range(t),repeat=2):
        u=t+3*(i*t+j)
        yield ((u,u,u),(i,u+1,u+1),(u+1,j,u+2),(u+2,u+2,i),
               (u,u+1,u+2),(u+1,u+2,u),(u+2,u,u+1))

def local():
    block=next(tiles(1))
    # On variables (switch plus three links) against three off variables.
    pairs=set()
    for j in range(3):
        for v in (1,2,3):
            a,b=[k for k,e in enumerate(block) if e[j]==v]
            assert a<4<=b
            pairs.add((a,b))
    reached={0}
    for _ in range(7): reached|={b for a,b in pairs|{(v,u) for u,v in pairs} if a in reached}
    assert len(reached)==7
    counts=Counter()
    for m in range(128):
        allowed={k for k in range(7) if m>>k&1}
        possible=[]
        for bit in (0,1):
            vals=[bit]*4+[1-bit]*3
            if all(i in allowed or not v for i,v in enumerate(vals)):
                possible.append(bit)
        counts[tuple(possible)]+=1
    print('local LP graph: connected; 128 availability patterns by allowed modes',sorted(counts.items()))

def test_subgraphs():
    # Representative of every product of local mode sets; infeasible partial
    # modes are already eliminated by the local equations above.
    t=2; blocks=list(tiles(t))
    for flags in product(range(4),repeat=4):
        E={e for b,f in zip(blocks,flags) for k,e in enumerate(b) if f&(2 if k<4 else 1)}
        ok=sum(all(flags[i*t+j]&(2 if p[i]==j else 1)
                   for i,j in product(range(t),repeat=2)) for p in permutations(range(t)))
        assert match(14,E)==ok
    print('mode products: 256/256 on 2 x 2, including compulsory on and off')

def orbit(t):
    d=t+3*t*t
    H=list(tiles(t)); whole={e for b in H for e in b}
    assert len(whole)==7*t*t
    assert all(len({(e[i],e[j]) for e in whole})==len(whole)
               for i,j in combinations(range(3),2))
    for p in permutations(range(t)):
        M={e for idx,b in enumerate(H) for e in (b[:4] if p[idx//t]==idx%t else b[4:])}
        ids=[{e[i]:j for j,e in enumerate(sorted(M))} for i in range(3)]
        assert all(len(m)==d for m in ids)
        assert len(whole-M)==4*t*t-t
        assert all(len({ids[i][e[i]] for i in range(3)})==3 for e in whole-M)
    print('orbit',t,'side',d,'permutations',factorial(t),'transversal misses',4*t*t-t,
          'canonical SHA256',sha256(repr(sorted(whole)).encode()).hexdigest())

def entropy():
    # Exhaust double forbidden sets for side four; evaluate product
    # upper bound using rational arithmetic
    # via the geometric mean bound (Jensen), with natural exponential avoided.
    d=4
    ms=[{(i,b[i],c[i]) for i in range(d)}
        for b,c in product(permutations(range(d)),repeat=2)]
    count=0
    for z in combinations(list(product(range(d),repeat=3)),2):
        h=sum(m.isdisjoint(z) for m in ms)
        upper=F(1)
        for r in range(3,d+1):
            upper*=1-F(len(z)*(r-1)*(r-2),d*r*r*(d-1)*(d-2))
        assert F(h,len(ms))<=upper
        count+=1
    print('entropy product: all',count,'two-position sets against',len(ms),'matchings')

if __name__=='__main__':
    if not __debug__: sys.exit('Run without -O')
    padding()
    local()
    test_subgraphs()
    for t in (2,3,4,5,6): orbit(t)
    entropy()
