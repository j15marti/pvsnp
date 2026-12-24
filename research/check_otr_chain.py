from itertools import product
from math import comb
from random import Random
rng=Random(17)
def paths(A):
    P=[(0,())]
    for pair in A:
        P=[(h^(j%2),p+(j,)) for h,p in P for j,b in enumerate(pair[h]) if b]
    return {p for h,p in P}
def count(A):
    z=[1,1]
    for pair in A[::-1]:
        z=[sum(z[h^(j%2)] for j,b in enumerate(row) if b) for h,row in enumerate(pair)]
    return z[0]
rows=list(product(range(2),repeat=4))
for r in (2,3,4):
    for _ in range(300):
        A=[rng.choices(rows,k=2) for i in range(r)]
        assert len(paths(A))==count(A)
        B=[(x,x) for x,y in A]
        assert paths(B)==set(product(*[[i for i,b in enumerate(x) if b] for x,y in A]))
# Exact small affine spaces. Retire when supported kernel dimension hits one.
for r,m in [(2,3),(3,3),(2,4)]:
    for _ in range(150):
        live=set(range(r))
        mask=lambda i:((1<<m)-1)<<(m*i)
        H=set(range(1<<(r*m)))
        off=0
        for step in range(r*(m-1)):
            q=rng.randrange(1<<(r*m))
            H={x for x in H if (q&x).bit_count()%2==0}
            for i in list(live):
                S=[x for x in H if x&mask(i) and not any(x&mask(j) for j in live-{i})]
                if len(S)==1:
                    v=S[0]
                    bit=(v&mask(i))&-(v&mask(i))
                    off^=v
                    H={x for x in H if not x&bit}
                    live.remove(i)
            if step+1<r*(m-1):
                assert live
                i=min(live)
                S=[x for x in H if x&mask(i) and not any(x&mask(j) for j in live-{i})]
                a,b=S[:2]
                base=off
                for j in live-{i}:
                    base^=next(x for x in H if x&mask(j) and not any(x&mask(k) for k in live-{j}))
                X=[base^a,base^b,base^a^b]
                assert all(x&mask(j) for x in X for j in range(r))
                assert not X[0]&X[1]&X[2]&mask(i)
                assert all(x^off in H for x in X)
print("900 path checks and 450 adaptive trials passed")
