from itertools import product
from random import Random
rng=Random(20)
# Table of all balanced codes for the two-stage, two-position payload
def pack(bits,n):
    return tuple(y for b in bits for y in (b,1-b))+(0,)*(n-2*len(bits))
total=0
for bits in product(range(2),repeat=8):
    n=8
    X=[bits[:2],bits[2:4]]
    tags=(bits[4]&bits[6],bits[5]&bits[7])
    got=set()
    for a,b,c in product(product(range(2),repeat=2),repeat=3):
        if c!=tags or any(b[i]!=(a[i]^c[i]) or not X[i][b[i]] for i in range(2)): continue
        W=[pack(w,n-k+1) for w,k in zip((a,b,c),(3,4,5))]
        assert all(sum(w)==2 for w in W)
        got.add(b)
    assert len(got)==sum(X[0])*sum(X[1])
    total+=len(got)
# Adaptive joint cut adversary. Enumerate the surviving inputs explicitly.
for m,r,D in [(2,2,1),(3,2,1),(2,2,2)]:
    N=m*r+2*D
    mask=[((1<<m)-1)<<(m*i) for i in range(r)]+[((1<<(2*D))-1)<<(m*r)]
    dot=lambda x: ((x>>(m*r))&(x>>(m*r+D))).bit_count()%2
    for _ in range(120):
        live=set(range(r+1))
        H=set(range(1<<N)); off=0
        for step in range(r*(m-1)+D):
            # Before threshold, exhibit incompatible promised completions.
            valid=[x^off for x in H if all((x^off)&u for u in mask[:-1])]
            def common(i):
                a=mask[i]
                for x in valid: a&=x
                return a
            assert valid and (any(not common(i) for i in range(r)) or len(set(map(dot,valid)))>1)
            q=rng.randrange(1<<N)
            H={x for x in H if (x&q).bit_count()%2==0}
            for i in list(live):
                K=[x for x in H if not any(mask[j]&x for j in live-{i})]
                if len(K)!=2**(1 if i<r else D): continue
                for b in range(N):
                    if mask[i]>>b&1 and any(x>>b&1 for x in K):
                        v=next(x for x in K if x>>b&1)
                        if i<r: off^=v
                        H={x for x in H if not (x>>b&1)}
                        K=[x for x in K if not (x>>b&1)]
                live.remove(i)
print(total,"balanced witnesses, 360 joint trials passed")
