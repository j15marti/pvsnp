"""Finite checks for hidden_compatibility.md (Python 3.10+, assertions enabled)."""
from itertools import combinations, product
from fractions import Fraction as Q
from math import exp, log
from random import Random

def matchings(vertices):
    if not vertices:
        yield ()
        return
    i = vertices[0]
    for j in vertices[1:]:
        for rest in matchings([v for v in vertices if v not in (i,j)]):
            for a in (0,1):
                yield ((i,j,a),)+rest

def rank(rows):
    basis = {}
    for r in rows:
        while r:
            h = r.bit_length()-1
            if h not in basis:
                basis[h] = r
                break
            r ^= basis[h]
    return len(basis)

def toggle_test():
    for n in range(1,5):
        # Diagonal shifts do not change the average, so enumerate off diagonal.
        pos = [(i,j) for i in range(n) for j in range(n) if i!=j]
        best = 0
        for m in range(1<<len(pos)):
            rows = [0]*n
            for u,(i,j) in enumerate(pos):
                rows[i] |= ((m>>u)&1)<<j
            total = sum(1<<(n-rank([r^(((s>>i)&1)<<i)
                         for i,r in enumerate(rows)])) for s in range(1<<n))
            best = max(best,total)
        assert best == 3**n
    print("diagonal toggles through dimension 4 passed")

def matching_test():
    k = 4
    E = [(i,j,a) for i,j in combinations(range(k),2) for a in (0,1)]
    Ms = list(matchings(list(range(k))))
    assert len(Ms)==12
    masks = [sum(1<<E.index(e) for e in M) for M in Ms]
    F = [Q(0)]*(len(E)+1)
    for s in range(1<<len(E)):
        d=s.bit_count()
        hits=[(s&m).bit_count() for m in masks]
        p=sum(Q(3,4)**h for h in hits)/len(Ms)
        mu=d/(2*(k-1))
        assert abs(sum(hits)/len(Ms)-mu)<1e-10
        assert .75**mu-1e-12 <= p <= exp(-7*mu/32)+1e-12
        F[d]=max(F[d],p)
    assert F[-1]==Q(9,16) and F[0]==1
    print("k=4 exact F(d)", " ".join(map(str,F)))
    for M in Ms:
        for drop in range(4):
            successes=0
            for bits in product(range(2),repeat=6):
                h={e:1 for e in E}
                d=[None]*k
                x={e:0 for e in E}
                y={e:0 for e in E}
                actual=[None]*k
                for s,(i,j,a) in enumerate(M):
                    e=i,j,a
                    x[e],y[e],r=bits[3*s:3*s+3]
                    h[e]=1^r
                    d[i],d[j]=1<<a,3
                    actual[i],actual[j]=a,r^(x[e]&y[e])
                out=[1^(di&1) for di in d]
                for e in E:
                    out[e[1]] ^= 1^h[e]
                    if e not in M or not (drop>>M.index(e))&1:
                        out[e[1]] ^= x[e]&y[e]
                successes+=out==actual
            assert Q(successes,64)==Q(3,4)**drop.bit_count()

def core_test():
    # All two-block base tables and domain combinations, all two row edits.
    cnt=0
    for h in range(512):
        for edits in range(4):
            edited=h^(3*(edits&1))^(24*((edits>>1)&1))
            for di,dj in product(range(8),repeat=2):
                choices=[(a,b) for a,b in product(range(3),repeat=2)
                         if di>>a&1 and dj>>b&1]
                ok=[(a,b) for a,b in choices if edited>>(3*a+b)&1]
                via_mirror=[(a,b) for a,b in choices if
                            ((h>>(3*a+b))&1)^((edits>>a)&1 if b<2 else 0)]
                assert ok==via_mirror
                cnt+=1
    print("base / domain / edit combinations",cnt)

def graph_test():
    t,l=8,3
    n=2*t
    pairs=n+l
    free=4*t-2*l-6
    fillers=2*t+l+3
    assert fillers+t<=4*t and pairs+2+free+fillers+1==8*t
    # Each mirror consists of two adjacent vertices. Distinct mirrors conflict.
    for dom in range(8):
        for a in range(t):
            possible=[bits for bits in range(64) if
                      all(i//2==a for i in range(6) if bits>>i&1)]
            assert (max(map(int.bit_count,possible))==2 and
                    bool(dom>>a&1)) == (a<3 and bool(dom>>a&1))
    rng=Random(3899)
    for _ in range(1000):
        a,u,r = rng.randrange(256),rng.randrange(65536)|7,rng.randrange(65536)&~7
        r|=a&7
        for j in range(3):
            W=r^(((a^(1<<j))|((a^(1<<(j+1)))<<8))&u)
            assert W&7==1<<j
            for h in range(4,t):
                q=((a>>h)&1)&((u>>(t+h))&1)
                assert (W>>(t+h))&1 == ((r>>(t+h))&1)^q
    for s in range(l,n):
        def tail(a,u):
            return (((a^4)|((a^8)<<t))&u)>>l
        a,u=1<<(s%t),1<<s
        assert (tail(a,u)^tail(a,0)^tail(0,u)^tail(0,0))==1<<(s-l)
    print("mirror capacity, shared gates and mixed differences passed")

def affine_small():
    # On k=2 all 2^8 affine predictions of the target bit with zero gates.
    # Raw varying coordinates are row, x0, x1, y0, y1 and the two marked
    # polarity deviations from 1. Redundant aliases cannot enlarge their span.
    rows=[]
    for a,x0,x1,y,r in product(range(2),repeat=5):
        inp=[1,a,x0,x1,y*(1-a),y*a,r*(1-a),r*a]
        rows.append((sum(v<<i for i,v in enumerate(inp)),r^((x0,x1)[a]&y)))
    best=max(sum(((mask&u).bit_count()%2)==w for u,w in rows)
             for mask in range(256))
    assert best==24
    print("k=2 all affine predictions",best,"of",len(rows))

if __name__=="__main__":
    toggle_test()
    matching_test()
    core_test()
    graph_test()
    affine_small()
    assert 1-(1/3)/(1-(1/3)/(1-exp(-7/4)))>.43
    print("U3895-U3899 finite checks passed")
