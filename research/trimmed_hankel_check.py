"""Finite controls for trimmed_hankel.md. Python 3, standard library only."""
from itertools import product, combinations
from random import Random

def value(x,y):
    return sum(a*x[j]*y[i+j] for i,a in enumerate(x) for j in range(i))%2

def mult(a,b):
    n=len(a)
    if n==1:
        return [a[0]&b[0]]
    h=n//2
    lo,hi=mult(a[:h],b[:h]),mult(a[h:],b[h:])
    mid=mult([u^v for u,v in zip(a,a[h:])],[u^v for u,v in zip(b,b[h:])])
    c=[0]*(2*n-1)
    for i,(u,v,w) in enumerate(zip(lo,hi,mid)):
        c[i]^=u
        c[i+h]^=u^v^w
        c[i+n]^=v
    return c

def build(a,y):
    if len(a)==1:
        return 0
    h=len(a)//2
    z=mult(a[:h],a[h:])
    return build(a[:h],y)^build(a[h:],y[2*h:])^(sum(b*y[h+i] for i,b in enumerate(z))%2)

def gradient(a,y):
    n=len(a)
    z=mult((a[::-1]+[0]*n),y+[0])
    return [z[n-1+i]^(a[i]&y[2*i]) for i in range(n)]

def rank(rows):
    piv={}
    for r in rows:
        while r:
            k=r.bit_length()
            if k not in piv:
                piv[k]=r
                break
            r^=piv[k]
    return len(piv)

def checkrect(y):
    n=4
    vec=list(product(range(2),repeat=2))
    subsets=[[a for i,a in enumerate(vec) if m>>i&1] for m in range(1,16)]
    count=0
    for I in combinations(range(n),2):
        J=sorted(set(range(n))-set(I))
        r=rank([sum(y[i+j]<<k for k,j in enumerate(J)) for i in I])
        def f(a,b):
            x=[0]*4
            for i,v in zip(list(I)+J,a+b):
                x[i]=v
            return value(x,y)
        table={(a,b):f(a,b) for a in vec for b in vec}
        for U in subsets:
            for V in subsets:
                if len({table[a,b] for a in U for b in V})==1:
                    assert len(U)*len(V)<=2**(4-r)
                count+=1
    return count

if __name__=='__main__':
    rect=c=flips=0
    for n in [1,2,4]:
        for y in product(range(2),repeat=2*n-1):
            y=list(y)
            if n==4:
                rect+=checkrect(y)
            for x in product(range(2),repeat=n):
                x=list(x)
                assert value(x,y)==build(x,y)
                c+=1
    rng=Random(123)
    for n in [2,4,8,16,32,64]:
        y=[rng.randrange(2) for _ in range(2*n-1)]
        x=[rng.randrange(2) for _ in range(n)]
        z=build(x,y)
        for _ in range(12):
            d=gradient(x,y)
            pending=[]
            for _ in range(9):
                i=rng.randrange(n)
                z^=d[i]^(sum(y[i+j] for j in pending if i!=j)%2)
                x[i]^=1
                pending.append(i)
                assert z==value(x,y)
                flips+=1
    print(c,rect,flips)
