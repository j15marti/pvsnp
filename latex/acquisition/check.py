"""Finite sanity checks only. The toy sampler uses degree-one polynomials mod 5."""
from itertools import product, combinations
from collections import Counter
seeds=list(product(range(5),repeat=2))
samples={x:tuple((x[0]+j*x[1])%5 for j in range(5)) for x in seeds}
# A table passing on at most two symbols has success >= 4/5
# on at most two of the 25 starts.
tests=[set(c) for k in range(3) for c in combinations(range(5),k)]
fiber={tuple(sorted(a)):{x for x in seeds if sum(y in a for y in samples[x])>=4} for a in tests}
assert max(map(len,fiber.values()))==2
print('Fixed tests and maximum fiber',len(tests),max(map(len,fiber.values())))
# Coded cyclic side information and causal replay, first receiver
# sees sum of both records, second gets free first record after release.
counts=Counter()
for x,y in product(seeds,repeat=2):
    z=tuple((a+b)%5 for a,b in zip(x,y))
    for u,v in product(range(5),repeat=2):
        a=tuple(sorted({z[0],u}))
        b=tuple(sorted({x[0],v}))
        if x in fiber[a] and y in fiber[b]: counts[z,u,v]+=1
assert max(counts.values())<=4
print('Largest joint successful fiber for a fixed transcript',max(counts.values()))
# Exhaust all signed 3-literal clauses on three repeated source variables.
# Splitting each occurrence, cycles of implications preserve exactly the models.
cases=0
for names in product(range(3),repeat=3):
    for signs in product(range(2),repeat=3):
        groups=[[i for i in range(3) if names[i]==a] for a in sorted(set(names))]
        for vals in product(range(2),repeat=3):
            ring=all(not vals[i] or vals[j] for g in groups for i,j in zip(g,g[1:]+g[:1]))
            ok=any(x==b for x,b in zip(vals,signs))
            projected=dict(zip(names,vals))
            original=any(projected[a]==b for a,b in zip(names,signs))
            assert (ring and ok)==(all(projected[a]==x for a,x in zip(names,vals)) and original)
            cases+=1
print('Occurrence splitting cases',cases)
# h products can carry 2h selector coefficients, via disjoint address signals.
for h in range(1,5):
    rows={tuple(sum((x[2*i]^a[2*i])*(x[2*i+1]^a[2*i+1]) for i in range(h))%2
                for a in product(range(2), repeat=2*h)) for x in product(range(2),repeat=2*h)}
    assert len(rows)==4**h
print('Distinct rows with h products verified for h=1 through 4')
# Quotient by arbitrary pure functions via four-corner differences.
def rank(rows):
    pivots={}
    for v in rows:
        while v:
            i=v.bit_length()
            if i not in pivots:
                pivots[i]=v
                break
            v ^= pivots[i]
    return len(pivots)
for h in range(1,4):
    n=4**h
    cols=[]
    for j in range(h):
        def gate(x,a):
            t=(x^a)>>(2*j)
            return (t&3)==3
        v=sum((gate(x,a)^gate(x,0)^gate(0,a)^gate(0,0))<<(x*n+a)
              for x in range(n) for a in range(n))
        cols.append(v)
    assert rank(cols)==h
print('Mixed quotient ranks verified for h=1 through 3')
