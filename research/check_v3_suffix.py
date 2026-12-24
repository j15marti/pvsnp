from itertools import product
from math import isqrt
def bits(n):return list(product(range(2),repeat=n))
def forward(u,x,s,start):
    p,q=start
    for i,(v,w) in enumerate(zip(u,x)):
        p,q=q,w^p^((v^s[i%len(s)])&q)
    return p,q
def local(u,x,s):
    m=len(u)-len(s)
    return all(s[t]==(x[m+t]^s[t-2]^((u[m+t]^s[(m+t)%len(s)])&s[t-1])) for t in range(2,len(s)))
def trial(u,x,s):
    p,q=0,s[-1]; y=[]
    for i,v in enumerate(u):
        p,q=q,x[i]^p^((v^s[i%len(s)])&q);y.append(q)
    return tuple(y[-len(s):])==s
cases=0
for d in range(3,8):
    for b in range(2,d):
        M=d-b;r=d%b
        counts=[0,0]
        for u,x in product(bits(d),repeat=2):
            good=0
            for s in bits(b):
                a=local(u,x,s)
                hit=a and forward(u[:M],x[:M],s,(0,s[-1]))==(s[0]^x[M]^((u[M]^s[r])&(s[1]^x[M+1]^((u[M+1]^s[(r+1)%b])&s[0]))),s[1]^x[M+1]^((u[M+1]^s[(r+1)%b])&s[0]))
                assert hit==trial(u,x,s)
                counts[0]+=a;counts[1]+=hit;good+=a
            assert good<=2**min(b,2+min(r,b-r))
            cases+=1
        assert counts==[4*4**d,4**d]
print(cases)
for b in range(2,501):
    k=isqrt(b-1)+1
    for r in range(b):
        j=min(range(1,k+1),key=lambda i:min(i*r%b,(-i*r)%b))
        assert min(j*r%b,(-j*r)%b)<=k
print("modular distances passed")
from functools import lru_cache
from random import Random
def count(u,x,b,pins=None):
    n=len(u);m=n-b;r=m%b;k=isqrt(b-1)+1
    j=min(range(1,k+1),key=lambda t:min(t*r%b,(-t*r)%b))
    pos=[t*j%b for t in range(b)]
    order=sorted(range(b),key=lambda t:(min(pos[t],b-pos[t])>4*k,pos[t],t))
    idx={v:i for i,v in enumerate(order)}
    end=[[] for _ in order]
    last=list(range(b))
    for t in range(2,b):
        scope=[idx[v] for v in (t,t-1,t-2,(t+r)%b)]
        h=max(scope)
        end[h].append((t,scope))
        for v in scope:last[v]=max(last[v],h)
    keep=[[v for v in range(i) if last[v]>=i] for i in range(b+1)]
    @lru_cache(None)
    def rec(i,vals):
        if i==b:return 1
        z=dict(zip(keep[i],vals));ans=0
        for v in ([pins[order[i]]] if pins and order[i] in pins else [0,1]):
            z[i]=v
            if all(z[a]==(x[m+t]^z[c]^((u[m+t]^z[f])&z[e])) for t,(a,e,c,f) in end[i]):
                ans+=rec(i+1,tuple(z[h] for h in keep[i+1]))
        return ans
    return rec(0,())
rng=Random(12)
for _ in range(100):
    b=rng.randrange(2,14);d=rng.randrange(b+1,4*b)
    u,x=([rng.randrange(2) for _ in range(d)] for _ in range(2))
    pins={rng.randrange(b):rng.randrange(2)}
    assert count(u,x,b,pins)==sum(local(u,x,s) and all(s[j]==v for j,v in pins.items()) for s in bits(b))
print("100 pinned DP tests passed")
for b,r in [(100,49),(100,51),(128,63),(144,47)]:
    d=b+r
    u,y=([rng.randrange(2) for _ in range(d)] for _ in range(2))
    s=y[-b:]
    x=[y[i]^(0 if i==0 else y[i-2])^((u[i]^s[i%b])&y[i-1]) for i in range(d)]
    c=count(u,x,b)
    assert c>=1 and c==sum(count(u,x,b,{0:v}) for v in [0,1])
    print(b,r,c)
