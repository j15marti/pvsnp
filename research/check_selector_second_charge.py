from itertools import combinations, product
from math import comb
from random import Random

def edges(s):
    return set(combinations(sorted(s),2))

for n,k in [(8,6),(9,6),(12,8)]:
    d=n-k
    B=set(range(d+2))
    U=set(range(n))-B
    for t in range(1,d+1):
        T=set(range(t))
        R=B-T
        b=edges(B)-edges(R)
        Q=len(b)
        assert Q+t==sum(d-i+2 for i in range(t))
        for u in T:
            required=edges(U|{u})
            max_graph=b|required|{(r,v) for r in R for v in U}
            possible=[set(s) for s in combinations(range(n),k)
                      if edges(s)<=max_graph]
            assert possible and len(possible)==len(R)
            for s in possible:
                assert required<=edges(s)
                assert s&T=={u} and len(s&R)==1
                assert edges(s)&b=={(u,next(iter(s&R)))}
        assert all(sum(v in e for e in b)<k-1 for v in T)

# Simulate different invertible branch maps at each test point.
rng=Random(123)
for t,m in [(1,3),(2,3),(3,2),(4,2)]:
    q=t*m+comb(t,2)
    for trial in range(5):
        failures=[]
        for i in range(t):
            values=list(range(1<<q))
            rng.shuffle(values)
            failures.append([int(((v>>(i*m)) & ((1<<m)-1))==0) for v in values])
        counts=list(map(sum,zip(*failures)))
        while len(counts)>1:
            mid=len(counts)//2
            counts=min((counts[:mid],counts[mid:]),key=sum)
        assert counts[0]<=t//(1<<m)
print("Passed clique cubes, degree caps, telescoping and conditional branch checks")
