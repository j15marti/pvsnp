"""Exhaustive small checks for the two-pass triangle argument."""
from itertools import product,combinations
def primes(k):
    p=[]; a=2
    while len(p)<k:
        if all(a%b for b in p):p.append(a)
        a+=1
    return p
def edge(x):
    a,b,c=x
    return (a^b,b^c,c^a)
def decode(r):
    a,b,c=r
    return (a&c,a&b,b&c)
def sketch(S,n,k):
    out=[]
    for p in primes(2*k*n+1):
        for r in range(p):
            z=v=0
            for x in S:
                if x%p==r:z^=1;v^=x
            out.append((z,v))
    return out
def isolate(sk,n,k):
    ps=primes(2*k*n+1)
    cand={v for z,v in sk if z and v<2**n}
    return {v for v in cand if sum(sk[sum(ps[:j])+v%p]==(1,v) for j,p in enumerate(ps))>k*n}
rows=[x for x in product(range(2),repeat=3) if sum(x)<=1]
for x in rows:
    assert decode(edge(x))==x
    assert edge(tuple(t^1 for t in x))==edge(x)
    assert sum(1-x[j]-x[j-1] for j in range(3))==3-2*sum(x)
n,k=4,3
cases=0
for w in range(k+1):
    for S in combinations(range(2**n),w):
        assert isolate(sketch(S,n,k),n,k)==set(S)
        cases+=1
print('cycle rows',len(rows),'sparse supports',cases)
# A small public family with within-cluster distance one and cross distance >= 4.
family=[(a,)*7+(b,) for a in range(4) for b in range(4)]
count=0
for f,m in product(family,range(256)):
    raw=[tuple(v^((m>>i)&1) for v in rows[f[i]]) for i in range(8)]
    def sig(bits):return sketch([i for i,b in enumerate(bits) if b],3,1)
    # Each stream arrives separately in a different order. Keep one probe and XOR buckets.
    probes=[]; sketches=[]
    for h in range(3):
        acc=[(0,0)]*len(sig([]))
        for i in [(x*3+h)%8 for x in range(8)]:
            bit=raw[i][h]
            if i==0:probes.append(bit)
            if bit:
                acc=[(a^b,u^v) for (a,u),(b,v) in zip(acc,sketch([i],3,1))]
        sketches.append(acc)
    del raw
    g=next(g for g in family if edge(rows[g[0]])==edge(probes))
    got=[]
    for j in range(3):
        parts=[sketches[j],sketches[(j+1)%3]]
        parts.append(sig([edge(rows[t])[j] for t in g]))
        sk=[(a^b^c,u^v^w) for (a,u),(b,v),(c,w) in zip(*parts)]
        D=isolate(sk,3,1)
        got.append([edge(rows[t])[j]^(i in D) for i,t in enumerate(g)])
    assert [decode(z) for z in zip(*got)]==[rows[t] for t in f]
    count+=1
print('masked recoveries',count)
