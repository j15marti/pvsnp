"""Exhaustive finite checks, not evidence for asymptotic WBRE."""
from fractions import Fraction as Q
import itertools, math, random
rng = random.Random(3487)

def dot(a,b):
    return (a&b).bit_count()%2

def span(rows):
    S={0}
    for a in rows:
        S |= {x^a for x in S}
    return frozenset(S)

def dimension(S):
    return len(S).bit_length()-1

def subspaces(n):
    found={frozenset({0})}
    front=list(found)
    while front:
        S=front.pop()
        for a in range(1,1<<n):
            if a in S: continue
            T=frozenset(S | {x^a for x in S})
            if T not in found:
                found.add(T); front.append(T)
    return found

def defect(Us,weights,spaces):
    return max(sum(w*dimension(W&U) for w,U in zip(weights,Us))-dimension(W) for W in spaces)

count=0
for n in range(2,6):
    spaces=subspaces(n)
    for trial in range(72):
        targets=[1<<i for i in range(n)]
        Vs=[rng.choice([V for V in spaces if t not in V]) for t in targets]
        Us=[span(list(V)+[t]) for V,t in zip(Vs,targets)]
        w=[rng.choice([Q(0),Q(1,2),Q(1)]) for _ in targets]
        delta=defect(Us,w,spaces)
        rows=[list(V) for V in Vs]
        # The decoder is an arbitrary nonlinear function of true measurement results.
        masks=[{tuple(dot(a,x) for a in row):rng.randrange(4) for x in range(1<<n)} for row in rows]
        totals=[0.0]*3
        scores=[]
        for x in range(1<<n):
            p=[]; h=[]
            for i,row in enumerate(rows):
                mask=masks[i][tuple(dot(a,x) for a in row)]
                p.append(Q(mask.bit_count(),2))
                h.append((mask>>dot(targets[i],x))&1)
            for j,u in enumerate((Q(1,8),Q(1,4),Q(1,2))):
                S=sum(wi*(u*(pi-hi)-u*u*hi) for wi,pi,hi in zip(w,p,h))
                totals[j]+=math.exp(float(S))
                if j==1:scores.append(S)
        for val in totals:
            assert val/(1<<n) <= 2**float(delta)*(1+1e-12)
        for L in range(4):
            assert sum(S>delta+L for S in scores)*2**L <= 1<<n
        # A random invertible row transformation: swap two coordinates and shear.
        i,j=rng.sample(range(n),2)
        def mix(a):
            return a^((1<<j) if (a>>i)&1 else 0)
        mixed=[frozenset(map(mix,U)) for U in Us]
        assert defect(mixed,w,spaces)==delta
        count+=1
for n in range(2,6):
    G=(1<<n)-1
    U=[span([1<<i,G]) for i in range(n)]
    assert defect(U,[Q(1)]*n,subspaces(n))>=n
    for x in range(1<<n):
        for i in range(n):
            assert dot(G,x)^dot(G^(1<<i),x)==dot(1<<i,x)
print(f'{count} finite dense measurement systems; three moments each, exact rational tails, common-mixing checks passed.')
print('4 dense parity control dimensions passed.')
