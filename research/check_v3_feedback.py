from itertools import product
from collections import Counter
def frame(u,y,b):
    n=len(y)
    pins=[]
    for i in range(n):
        prev=y[i-1]
        older=0 if i==0 else y[i-2]
        sel=u[i]^y[n-b+(i%b)]
        pins.append(y[i]^older^(sel&prev))
    return tuple(pins)
def extend(u,x,s):
    n=len(x)
    a=[0,s[-1]]
    for i in range(n):
        a.append(x[i]^a[-2]^((u[i]^s[i%len(s)])&a[-1]))
    return tuple(a[2:]) if tuple(a[-len(s):])==s else None
for n in range(2,7):
    V=list(product(range(2),repeat=n))
    for b in range(1,n):
        S=list(product(range(2),repeat=b))
        for u in V:
            D=Counter(frame(u,y,b) for y in V)
            for x in V:
                sol=[v for s in S if (v:=extend(u,x,s)) is not None]
                assert len(sol)==D[x]<=2**b and all(frame(u,v,b)==x for v in sol)
        print(n,b,"passed")
