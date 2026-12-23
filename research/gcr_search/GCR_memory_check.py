"""Finite checks for GCR_memory.pdf. Run python3 GCR_memory_check.py (3.10+).
Only the standard library is used. Numerical variables are zero based.
"""
from itertools import combinations, product
from collections import Counter
from math import comb

def matrix(d,p):
    return [[pow(r+j,-1,p) for j in range(1,d+1)] for r in range(1,2*d+1)]

def mv(C,x,p):
    return [sum(a*b for a,b in zip(row,x))%p for row in C]

def invertible(A,p):
    for i in range(len(A)):
        j=next((j for j in range(i,len(A)) if A[j][i]),None)
        if j is None:
            return False
        A[i],A[j]=A[j],A[i]
        u=pow(A[i][i],-1,p)
        for j in range(i+1,len(A)):
            c=A[j][i]*u
            A[j]=[(x-c*y)%p for x,y in zip(A[j],A[i])]
    return True

def minors(d,p):
    C=matrix(d,p)
    n=0
    for r in range(1,d+1):
        for R in combinations(range(2*d),r):
            for J in combinations(range(d),r):
                assert invertible([[C[i][j] for j in J] for i in R],p)
                n+=1
    return n

def ring():
    d,p,K=3,29,2
    C=matrix(d,p)
    hist=Counter()
    for a in product(range(p),repeat=d):
        z=mv(C,a,p)
        k=sum(bool(x) for x in a)
        if k:  # use a as a difference vector as well
            assert z.count(0)<k
        answers=set()
        for s in product(range(K),repeat=d):
            v=[sorted(K*(2*z[2*i+b]+b)+s[i] for b in (0,1)) for i in range(d)]
            cut=[K*(p+(t%2)*(p//2)) for t in s]
            def step(y):
                return tuple(v[i][int(y[(i+1)%d]>=cut[i])] for i in range(d))
            y=tuple(row[0] for row in v)
            for _ in range(d):
                nxt=step(y)
                assert all(new>=old for new,old in zip(nxt,y))
                y=nxt
            fixed=[x for x in product(*v) if step(x)==x]
            assert y in fixed
            hist[len(fixed)]+=1
            for x in fixed:
                for i,t in enumerate(x):
                    assert t%K==s[i] and t//(2*K)==z[2*i+(t//K)%2]
                answers.add(x)
        assert len(answers)>=2**d
    print("Ring:",p**d,"inputs;",p**d-1,"differences;",sum(hist.values()),"slack cases;",dict(hist))

def schedules(d):
    # Initial d or more probes and gaps of at least d have the same effect
    # on the event identity and maximum window count as exactly d.
    n=0
    for gaps in product(range(d+1),repeat=d-1):
        s="P"*d+"Y"+"".join("P"*g+"Y" for g in gaps)
        r=[s[i:i+d].count("Y") for i,x in enumerate(s) if x=="P"]
        pos=[i for i,x in enumerate(s) if x=="Y"]
        far=sum(j-i>=d for i,j in combinations(pos,2))
        assert sum(r)==comb(d,2)+far
        assert sum(s[i:i+d].count("Y") for i in range(len(s)))==d*d
        assert far>=comb(d-max(r),2)
        n+=1
    return n

def reuse_windows():
    # Fix one source at time 1. Enumerate its distinct future consumers.
    # Shifting all their indices leaves the identity unchanged.
    checks=0
    for n in range(2,13):
        for mask in range(1<<(n-1)):
            uses=[j+2 for j in range(n-1) if mask>>j&1]
            prev=[1]+uses
            for h in range(1,n+1):
                total=sum(any(t<=j<t+h for j in uses) for t in range(2,n+1))
                assert total==sum(min(h,j-i) for i,j in zip(prev,uses))
                checks+=1
    print("Gate reuse windows:",checks)

def masks():
    checked=0
    for d,p in [(8,67),(16,131),(32,257),(64,521),(128,1031)]:
        ell=d.bit_length()-1
        for mask in range(1,2**ell):
            dist=Counter(x&mask for x in range(p))
            r=mask.bit_count()
            for t in dist.values():
                assert (p*p-(p-t)**2)*16**r<=13**r*p*p
                checked+=1
    print("Two-candidate bit patterns:",checked)

def moment():
    # Small analogue of the Holder inequality on repeat counts. The toy
    # alphabet and moment here test that inequality only.
    p=7
    C=matrix(2,p)[:2]
    checks=0
    one=sum(4**(3-len(set(x))) for x in product(range(p),repeat=3))/p**3
    for u in (1,2):
        for off in (range(p) if u==1 else [0]):
            pop=[mv(C,a,p) for a in product(range(p),repeat=2) if u==2 or a[1]==off]
            for t1,t2 in product(range(3),repeat=2):
                if not (0<t1+t2<=2*u):
                    continue
                w=0
                for a,b,c in product(pop,repeat=3):
                    w+=2**(t1*(3-len({a[0],b[0],c[0]}))+t2*(3-len({a[1],b[1],c[1]})))
                assert w/len(pop)**3<=one**((t1+t2)/2)+1e-10
                checks+=1
    print("Small repeat-moment tests:",checks)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Do not disable assertions")
    print("Minors:",[(d,minors(d,p)) for d,p in [(3,29),(4,37),(5,41),(6,53)]])
    ring()
    print("Schedules:",[(d,schedules(d)) for d in range(2,8)])
    reuse_windows()
    masks()
    moment()
    print("All finite checks passed. These checks do not prove the asymptotic claims.")
