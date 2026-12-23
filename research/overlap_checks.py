from itertools import combinations, permutations, product
from collections import Counter

# A seven-edge linear replacement for each triple.
on=[(0,0,0),(3,1,1),(1,3,2),(2,2,3)]
off=[(0,1,2),(1,2,0),(2,0,1)]
edges=on+off
for a,b in combinations(edges,2):
    assert sum(i==j for i,j in zip(a,b))<=1
valid=[]
for mask in product(range(2),repeat=7):
    E=[e for e,t in zip(edges,mask) if t]
    if all(sum(e[i]==j for e in E)==1 for i in range(3) for j in range(3)):
        valid.append(E)
assert valid==[off,on]

# Hall deficit inequality on all grids up to order 3.
count=0
for n in range(1,4):
    for x in product(range(2), repeat=n*n):
        ok=any(all(x[i*n+p[i]] for i in range(n)) for p in permutations(range(n)))
        hall=max(sum(S)-sum(any(S[i] and x[i*n+j] for i in range(n))
                            for j in range(n)) for S in product(range(2), repeat=n))
        assert ok==(hall==0)
        count+=1

# Integer identities for the Latin compatibility graph.
for n in (4,16,64):
    for cyclic in (True,False):
        op=lambda i,j: (i+j)%n if cyclic else i^j
        if n==4:
            t=sum(len({op(i,j) for i,j in enumerate(p)})==n
                  for p in permutations(range(n)))
            assert (t==0)==cyclic
        if not cyclic:
            def shift(x):
                return sum([0,2,3,1][(x>>k)&3]<<k for k in range(0,n.bit_length()-1,2))
            assert len({shift(i) for i in range(n)})==n
            assert len({op(i,shift(i)) for i in range(n)})==n
        else:
            assert sum(range(n))%n==n//2
        D=Counter((i,j,op(i,j))[k] for i in range(n) for j in range(n) for k in range(3))
        assert all(D[v]==3*n for v in range(n))
        assert (n-1)*(n-2)+n-2==n*(n-2)
print("128 gadget subsets,",count,"grids, six Latin cases passed")

# Exact Gram and row-sum identities on both order-four leaf graphs.
for cyclic in (True,False):
    cells=[(i,j,(i+j)%4 if cyclic else i^j) for i,j in product(range(4),repeat=2)]
    A=[[int(all(x!=y for x,y in zip(u,v))) for v in cells] for u in cells]
    assert all(sum(row)==6 for row in A)
    # (2I+A)^2 = 4(2I+A) + 2J for the 16-vertex graphs.
    M=[[2*(i==j)+a for j,a in enumerate(row)] for i,row in enumerate(A)]
    assert all(sum(x*y for x,y in zip(M[i],M[j]))==4*M[i][j]+2
               for i,j in product(range(16),repeat=2))
print("two order-four Gram identities passed")
