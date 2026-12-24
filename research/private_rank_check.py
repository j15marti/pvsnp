#!/usr/bin/env python3
"""Finite controls for balanced private-rank rigidity and sparse Walsh join."""
from itertools import product
from collections import defaultdict
from random import Random

def counts(t, a, b, x, y, d=0):
    z01 = sum((a-i)*j for i,j in zip(x,y)) << d
    z10 = sum(i*(b-j) for i,j in zip(x,y)) << d
    return z01,z10

def check_rigidity():
    cases = 0
    for t,da,db in product(range(3), repeat=3):
        a,b,m=1<<da,1<<db,1<<t
        xs=[x for x in product(range(a+1),repeat=m) if 2*sum(x)==m*a]
        ys=[y for y in product(range(b+1),repeat=m) if 2*sum(y)==m*b]
        for x,y in product(xs,ys):
            za,zb=counts(t,a,b,x,y)
            assert za==zb
            ma=sum(0<i<a for i in x); mb=sum(0<j<b for j in y)
            if t==0:
                assert 4*za==a*b
            else:
                if ma:
                    assert ma>=2 and 2*za>=ma*b and za>=b
                if mb:
                    assert mb>=2 and 2*za>=mb*a and za>=a
                if ma and mb:
                    assert za>=a+b-2
            if za==1 and t+da+db>=3:
                assert not(da and db)
            w=t+da+db
            if za>0 and 4*za<(1<<w):
                assert max(t+da,t+db)>=w-(za.bit_length()-1)
            cases+=1
    sharp=0
    for t,da,db,d in product(range(2,5),range(1,5),range(1,5),range(3)):
        a,b=1<<da,1<<db
        # s is low bit; other shared bits are zero exactly for syndrome 0,1.
        x=[a*(j&1) for j in range(1<<t)]
        y=[b*(j&1) for j in range(1<<t)]
        x[0],x[1]=1,a-1
        y[0],y[1]=1,b-1
        z=counts(t,a,b,x,y,d)
        assert z==((a+b-2)<<d,)*2
        sharp+=1
    return cases,sharp

def parity(x): return x.bit_count()&1

def partitions(w,L,rng):
    # Partition by affine row tests in L, assigning arbitrary leaf labels.
    cells=[list(range(1<<w))]
    for _ in range(rng.randrange(1,8)):
        idx=rng.randrange(len(cells))
        C=cells.pop(idx); v=rng.randrange(1,1<<len(L))
        mask=sum(1<<k for i,k in enumerate(L) if (v>>i)&1)
        cells.extend([D for bit in (0,1) if (D:=[z for z in C if parity(z&mask)==bit])])
    return [(rng.randrange(2),C) for C in cells]

def spectral(w,t,cells,k,prefix,label):
    # Restrict first k shared bits. Enumerate the dual support directly
    # (small-width independent test, not the proposed efficient implementation).
    spec=defaultdict(int); low=(1<<k)-1
    for bit,C0 in cells:
        if bit!=label: continue
        C=[z for z in C0 if z&low==prefix]
        if not C: continue
        J={((z>>k)&((1<<(t-k))-1)) for z in C}
        j0=min(J)
        assert len(C)%len(J)==0
        for v in range(1<<(t-k)):
            if all(parity(v&(j^j0))==0 for j in J):
                spec[v]+=len(C)*(-1 if parity(v&j0) else 1)
    return spec

def check_sparse():
    rng=Random(3718); tests=0
    for _ in range(300):
        w=rng.randrange(3,8); t=rng.randrange(0,w+1)
        da=rng.randrange(0,w-t+1); db=rng.randrange(0,w-t-da+1)
        A=partitions(w,list(range(t+da)),rng) if t+da else [(rng.randrange(2),list(range(1<<w)))]
        B=partitions(w,list(range(t))+list(range(t+da,t+da+db)),rng) if t+db else [(rng.randrange(2),list(range(1<<w)))]
        af={z:i for i,C in A for z in C}; bf={z:i for i,C in B for z in C}
        for k in range(t+1):
            prefix=rng.randrange(1<<k)
            for i,j in product(range(2),repeat=2):
                f=spectral(w,t,A,k,prefix,i); g=spectral(w,t,B,k,prefix,j)
                num=sum(v*g.get(u,0) for u,v in f.items())
                exact=sum(af[z]==i and bf[z]==j and (z&((1<<k)-1))==prefix for z in range(1<<w))
                assert num==exact*(1<<(w-k))
                if exact:
                    active={((z>>k)&((1<<(t-k))-1)) for z in range(1<<w)
                            if (z&((1<<k)-1))==prefix and af[z]==i and bf[z]==j}
                    assert len(active)*sum(v!=0 for v in f.values())*sum(v!=0 for v in g.values()) >= (1<<(t-k))
                tests+=1
    return tests

def rank(f,w):
    periods=sum(all(f[z]==f[z^v] for z in range(1<<w)) for v in range(1<<w))
    assert periods&(periods-1)==0
    return w-(periods.bit_length()-1)

def check_rank_step():
    # All balanced functions on 3 lanes and every target Toffoli.
    from itertools import combinations
    n=0
    for ones in combinations(range(8),4):
        f=[int(z in ones) for z in range(8)]; r=rank(f,3)
        for target in range(3):
            other=7^(1<<target)
            g=[f[z^((1<<target) if z&other==other else 0)] for z in range(8)]
            assert abs(rank(g,3)-r)<=2
            n+=1
    return n

if __name__=="__main__":
    c,s=check_rigidity()
    print(f"balanced count-array pairs: {c}; sharp controls: {s}")
    print(f"restricted sparse spectral count checks: {check_sparse()}")
    print(f"balanced Toffoli rank-step checks: {check_rank_step()}")
    print("PASS")
