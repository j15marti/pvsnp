"""Exact tiny joint circuit optimization and finite checks of TR76-79."""
from collections import Counter, defaultdict
from math import comb, factorial

def pairs(m,s):
    d=1<<m
    mask=(1<<d)-1
    start=frozenset([0,mask]+[sum(((i>>j)&1)<<i for i in range(d)) for j in range(m)])
    states={start}
    out=defaultdict(set)
    for level in range(s+1):
        nxt=set()
        for wires in states:
            for v in wires:
                if d<=3*v.bit_count()<=2*d:
                    out[v].update(wires)
            if level<s:
                new={mask^x for x in wires}|{x&y for x in wires for y in wires}|{x|y for x in wires for y in wires}
                nxt.update(wires|{z} for z in new-wires)
        states=nxt
    return out

def count_bound(m,s):
    total=0
    for k in range(s+1):
        u=m+k+2
        total+=((u*(u+2))**k*u**2)//factorial(k)
    return total

def exhaustive(m,s):
    d=1<<m
    options=pairs(m,s)
    num=sum(map(len,options.values()))
    assert num<=count_bound(m,s)
    hist=Counter()
    for a in range(1<<(2*d-1)):
        best=0
        for v,ps in options.items():
            # Reverse the selector mask to match a[d-1+i-j].
            vrev=int(format(v,'0%db'%d)[::-1],2)
            y=sum((((a>>i)&vrev).bit_count()%2)<<i for i in range(d))
            best=max(best,d-min((y^p).bit_count() for p in ps))
        hist[best]+=1
    assert sum(hist.values())==1<<(2*d-1)
    print(m,s,num,dict(sorted(hist.items())),min(hist))

def moment(N,r):
    actual=sum(comb(N,j)*(N-2*j)**(2*r) for j in range(N+1))
    top=2**N * N**r * factorial(2*r)//(2**r*factorial(r))
    assert actual<=top
    assert actual*N**r>=top*factorial(N)//factorial(N-r)

if __name__=='__main__':
    for m in (2,3):
        for s in range(3):
            exhaustive(m,s)
    for N in range(1,65):
        for r in range(1,min(N,12)+1):
            moment(N,r)
    print('Moment comparisons passed')
