from itertools import combinations
from random import Random
def rank(cols):
    basis={}
    for x in cols:
        while x:
            k=x.bit_length()
            if k not in basis:
                basis[k]=x
                break
            x ^= basis[k]
    return len(basis)
def mul(cols,x):
    y=0
    for i,c in enumerate(cols):
        if x>>i&1: y ^= c
    return y
rng=Random(42)
for h in range(3,9):
    while True:
        M=[rng.randrange(1<<h) for _ in range(h)]
        if rank(M)==h: break
    H=M+[1<<i for i in range(h)]
    low=h
    for k in range((2*h+2)//3,h+1):
        for S in combinations(range(2*h),k):
            a=rank(H[i] for i in S)
            b=rank(H[i] for i in range(2*h) if i not in S)
            low=min(low,a+b-h)
            assert a+b>=h
    for x in range(1<<h):
        y=mul(M,x)
        assert mul(H,x|(y<<h))==0
    print(h,low)
# Adaptive one-coordinate isolators on the unit vectors
for m in range(2,11):
    assert rank([sum(((1<<j)>>i&1)<<j for j in range(m)) for i in range(m)])==m
