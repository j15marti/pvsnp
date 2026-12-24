from itertools import combinations, product
from random import Random
rng=Random(7)
def clusters(n,edges):
    N=[{w for w in range(n) if tuple(sorted((v,w))) in edges} for v in range(n)]
    d=len(edges)//n
    if not d: return []
    V=set(range(n))
    while any(len(N[v]&V)<d for v in V):
        V.remove(next(v for v in V if len(N[v]&V)<d))
    out=[]
    while sum(map(len,out))*2<d:
        C={min(V)}
        while (T:=C.union(*(N[v]&V for v in C)))!=C: C=T
        U=C.copy()
        S=set()
        while U:
            v=max(C,key=lambda v:len(U&(N[v]|{v})))
            S.add(v)
            U-=N[v]|{v}
        D={min(S)}
        while S-D:
            paths={x:[x] for x in D}
            while not (paths.keys()&(S-D)):
                for x,p in list(paths.items()):
                    for y in (N[x]&C)-paths.keys(): paths[y]=p+[y]
            p=paths[min(paths.keys()&(S-D))]
            assert len(p)<=4
            D.update(p)
        assert all(any(w in N[v] for w in D) for v in C-D)
        assert all(any(w in N[v] for w in A for v in D) for A in out)
        out.append(D)
        V=C-D
    return out
for n in (20,50,100):
    for p in (.2,.5,.9,1):
        for _ in range(10):
            E={e for e in combinations(range(n),2) if rng.random()<p}
            clusters(n,E)
def solutions(n,F):
    return {x for x in product(range(3),repeat=n)
            if all((x[i],x[j])!=(a,b) for i,j,a,b in F)}
yes=no=0
for _ in range(120):
    F={(i,j,a,b) for i,j in combinations(range(3),2)
       for a,b in product(range(3),repeat=2) if rng.random()<0.5}
    W=solutions(3,F)
    yes+=bool(W)
    no+=not W
    for copies in (2,3):
        P={(copies*i,copies*i+k,a,b) for i in range(3)
           for k in range(1,copies) for a,b in product(range(3),repeat=2)
           if (a+k)%3!=b}
        for i,j,a,b in F:
            if copies==2:
                u=int(a==b==0)
                pin=(2*i+u,2*j,(a+u)%3,b)
                assert pin[2:]!=(0,0)
            else:
                pin=(3*i+(-a)%3,3*j+(-b)%3,0,0)
            P.add(pin)
        assert solutions(3*copies,P)=={tuple((v+k)%3 for v in x for k in range(copies)) for x in W}
print(yes,no)
