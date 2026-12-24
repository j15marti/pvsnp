from itertools import product, combinations
from random import Random
for x,y in product(range(2),repeat=2):
    E=[(0,1),(2,3),(4,1-x)]+([(0,3),(1,2)] if y else [(4,3)])
    valid=[(u,v) for u,v in product(range(2),repeat=2)
           if not any({a,b}<={4,u,v+2} for a,b in E)]
    assert valid==[(x,x*y)]
for b in (10,12,16):
    for seed in range(10):
        r=Random(seed)
        H={v:set() for v in range(2*b+1)}
        def edge(i,j):
            H[i].add(j)
            H[j].add(i)
        for i,j in combinations(range(b),2):
            if r.random()<seed/9:edge(i,j)
        triples=[{i,(i+1)%b,(i+2)%b} for i in range(b)]+[{0,2,4}]
        for i,T in enumerate(triples):
            for j in T:edge(b+i,j)
        for u,v in combinations(H,2):
            M={u,v}
            while len(M)<len(H):
                Z={w for w in H if w not in M and 0<len(H[w]&M)<len(M)}
                assert Z
                M.update(Z)
    print(b,'passed')
