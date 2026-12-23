"""Finite controls, standard Python 3. No lower bound is inferred from tests."""
from itertools import product, permutations
from random import Random

def route(p):
    # p[i] is the target output of input i.
    n=len(p)
    if n==1:
        return None
    inv=[0]*n
    for i,j in enumerate(p):
        inv[j]=i
    side=[-1]*n
    for i in range(n):
        if side[i]!=-1:
            continue
        side[i]=0
        todo=[i]
        while todo:
            a=todo.pop()
            for b in (a^1,inv[p[a]^1]):
                if side[b]<0:
                    side[b]=1-side[a]
                    todo.append(b)
                assert side[b]!=side[a]
    left=side[::2]
    right=[side[inv[j]] for j in range(0,n,2)]
    return left,right,[route([p[i+int(side[i]!=s)]//2 for i in range(0,n,2)])
                       for s in (0,1)]

def run(net,v):
    if net is None:
        return v
    l,r,sub=net
    w=[run(sub[s],[v[2*i+(a^s)] for i,a in enumerate(l)]) for s in (0,1)]
    return [w[a^s][i] for i,a in enumerate(r) for s in (0,1)]

def fast(a):
    a=list(a)
    d=1
    while d<len(a):
        for i in range(0,len(a),2*d):
            for j in range(i,i+d):
                x,y=a[j],a[j+d]
                a[j],a[j+d]=(x+y)%3,(x-y)%3
        d*=2
    return a

def direct(x,y):
    return sum(a*b*(-1)**bin(i&j).count('1') for i,a in enumerate(x)
               for j,b in enumerate(y))%3
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))%3

def trial(n,rng):
    x,y=[[rng.randrange(3) for _ in range(n)] for _ in range(2)]
    b=max(1,int(n**.5))
    for _ in range(10):
        old=[x[:],y[:]]
        tr=[fast(x),fast(y)]
        changes=[{},{}]
        ans=dot(x,tr[1])
        for _ in range(b):
            s,i,v=rng.randrange(2),rng.randrange(n),rng.randrange(3)
            a=[x,y][s]
            coef=tr[1-s][i]+sum(d*(-1)**bin(i&j).count('1')
                                 for j,d in changes[1-s].items())
            ans=(ans+(v-a[i])*coef)%3
            a[i]=v
            changes[s][i]=(v-old[s][i])%3
            assert ans==direct(x,y)
    return 10*b

if __name__=='__main__':
    c=0
    for n in (2,4,8):
        for p in permutations(range(n)):
            out=run(route(p),list(range(n)))
            assert all(out[j]==i for i,j in enumerate(p))
            c+=1
    t=0
    for n in (1,2,4):
        for v in product(range(3),repeat=2*n):
            x,y=v[:n],v[n:]
            assert dot(x,fast(y))==direct(x,y)
            t+=1
    rng=Random(23)
    print(c,t,sum(trial(2**i,rng) for i in range(8)))
