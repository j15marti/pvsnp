from itertools import product
from collections import Counter
def step(x,g):
    t,a=g
    b=(x>>((t+1)%3))&1
    c=(x>>((t+2)%3))&1
    return x^([1,b,b*c][a]<<t)
def run(x,gates):
    for g in gates:
        x=step(x,g)
    return x
cnt=Counter()
for length in range(6):
    for gates in product(list(product(range(3),repeat=2)),repeat=length):
        k=sum(a==2 for t,a in gates)
        j=next(j for j in range(length+1) if sum(a==2 for t,a in gates[:j])==k//2)
        w=sum(run(x,gates).bit_count()%2 for x in range(0,8,2))
        mismatch=[0,0]
        for z in range(8):
            a=run(z,gates[:j][::-1])&1
            b=run(z,gates[j:]).bit_count()%2
            mismatch[a]+=a!=b
        assert mismatch==[w,w]
        assert not w or (w<<((k+1)//2+1))>=4
        cnt[bool(w)]+=1
print(cnt)
