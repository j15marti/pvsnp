"""Finite controls for translation_chain.md. Python 3.10+, standard library."""
from itertools import product

def dot(x,y):
    return (x & y).bit_count() % 2

def Q(x,m):
    return dot(x & ((1<<m)-1),x>>m)

def polar(x,y,m):
    return Q(x^y,m)^Q(x,m)^Q(y,m)

def spaces(n):
    # All binary linear subspaces, duplicate-free.
    now={frozenset([0])}
    while now:
        yield from now
        now={s | frozenset(u^v for u in s)
             for s in now for v in range(1,1<<n) if v not in s}

def flats(m):
    n=2*m
    hist=[0]*(n+1)
    count=0
    for V in spaces(n):
        d=len(V).bit_length()-1
        iso=all(not polar(u,v,m) for u in V for v in V)
        if iso:
            hist[d]+=1
            assert d<=m
        for a in range(1<<n):
            # One representative per coset.
            if min(a^v for v in V)!=a:
                continue
            for ell in range(1<<n):
                for tail in (0,1):
                    values={v:Q(a^v,m)^(tail & dot(a^v,ell)) for v in V}
                    slopes={v:f^values[0] for v,f in values.items()}
                    assert all(slopes[v]==(Q(v,m)^polar(a,v,m)^(tail&dot(v,ell))) for v in V)
                    assert iso==all(slopes[v^u]==(slopes[v]^slopes[u]) for v in V for u in V)
                    for v in V:
                        if dot(v,ell):
                            assert tail==(slopes[v]^Q(v,m)^polar(a,v,m))
                    count+=1
    return hist,count

def cost(widths):
    v=0
    for m in reversed(widths):
        v=min(2*m,m+v)
    return v

def main():
    for m in (1,2):
        print('m, isotropic counts by dimension, flat tests:',m,flats(m))
    count=0
    for length in range(1,6):
        for w in product(range(1,6),repeat=length):
            assert cost(w)==min([sum(w)]+[sum(w[:j])+2*m for j,m in enumerate(w)])
            count+=1
    print('Width schedules:',count)
    for h in range(1,17):
        assert cost([1<<j for j in reversed(range(h))])==(1<<h)-1
        if h>=2:
            assert cost([11]*h)==22
    # Compare the factored layer with its full cubic expansion.
    for m in range(1,5):
        for a,w,tail in product(range(1<<(2*m)),range(1<<(2*m)),(0,1)):
            f=Q(w,m)^(dot(a,w)&tail)
            r=0
            for i in range(m):
                x,y=(w>>i)&1,(w>>(m+i))&1
                r^=(x&y)^(x&((a>>i)&1)&tail)^(y&((a>>(m+i))&1)&tail)
            assert r==f
    for q,l in product(range(2),repeat=2):
        s=q
        for d in range(1,101):
            assert s==(q if d%2 else q^(l&q))
            s=q^(l&s)
    checks=0
    for v,e,a in product(range(4), repeat=3):
        if not dot(e,a):
            continue
        b=v^((1^dot(a,v))*e)
        for table in range(16):
            def g(x):
                return Q(x,1)^(dot(a,x)&(table>>x)&1)
            assert g(v^e)^g(v)==Q(e,1)^polar(v,e,1)^((table>>b)&1)
            checks+=1
    print('Expansion and repeated-bank checks passed. Endpoint tests:',checks)

if __name__=='__main__':
    main()
