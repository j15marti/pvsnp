"""Run python3 check_pair_direction.py. Standard library only."""
from itertools import combinations, product
from random import Random

def tests(n, v):
    p,q = sorted(v)[:2]
    A,B = [None]*n,[None]*n
    for w,(i,j,a,b) in [(A,p),(B,q)]:
        w[i],w[j] = a,b
    for i in range(n):
        if A[i] is None:
            A[i]=next(a for a in range(3) if a!=B[i])
        if B[i] is None:
            B[i]=next(a for a in range(3) if a!=A[i])
    for change in [None]+[i for i in range(n) if i not in q[:2]]:
        C=B.copy()
        if change is not None:
            C[change]=3-A[change]-C[change]
        core=[i for i in range(n) if A[i]!=C[i]]
        u,w,y,z=core[:4]
        t0=[(u,w),(w,y),(y,z)]; t1=[(u,y),(u,z),(w,z)]
        for i in range(n):
            if i not in core[:4]:
                t0.append((u,i)); t1.append((w,i))
        x=set()
        for bit,T in enumerate([t0,t1]):
            for i,j in T:
                i,j=sorted((i,j))
                for a,b in product(range(3),repeat=2):
                    pin=i,j,a,b
                    ban=int((a,b) not in [(A[i],A[j]),(C[i],C[j])])
                    if ban ^ (bit and pin in v):
                        x.add(pin)
        for i,j in combinations(range(n),2):
            x.discard((i,j,A[i],A[j]))
            pin=i,j,C[i],C[j]
            if pin in v:
                x.add(pin)
            else:
                x.discard(pin)
        yield x,x^v,tuple(A),tuple(C)

def solve(n, v, candidate):
    for x,y,a,b in tests(n,v):
        for g,witness in [(x,a),(y,b)]:
            if candidate(g)!=witness:
                return g,witness
    return None

if __name__=="__main__":
    n=5
    pins=[(i,j,a,b) for i,j in combinations(range(n),2)
          for a,b in product(range(3),repeat=2)]
    lookup={p:1<<i for i,p in enumerate(pins)}
    allw={w:sum(lookup[i,j,w[i],w[j]] for i,j in combinations(range(n),2))
          for w in product(range(3),repeat=n)}
    rng=Random(7)
    directions=[set(d) for d in combinations(pins,2)]
    directions += [set(pins)] + [set(rng.sample(pins,rng.randint(3,len(pins)))) for _ in range(100)]
    count=0
    for v in directions:
        for x,y,a,b in tests(n,v):
            assert x^y==v
            for g,w in [(x,a),(y,b)]:
                mask=sum(lookup[p] for p in g)
                assert [z for z,k in allw.items() if not mask&k]==[w]
                count+=1
    print(len(directions),"directions;",count,"unique-witness checks passed")
