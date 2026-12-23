"""Standard library checks for fixed_host_reads.md."""
from itertools import product
from random import Random
rng=Random(123)
def graph(n):
    edges=set()
    for i,j in product(range(n), repeat=2):
        v=8*(i*n+j)
        for k in range(8):
            edges.add(tuple(sorted((v+k,v+(k+1)%8))))
        for k,(a,b) in enumerate([(i+2*j,j),(i,j+2*i),(i+2*j+1,j),(i,j+2*i+1)]):
            u=8*((a%n)*n+b%n)
            edges.add(tuple(sorted((v+k,u+k+4))))
    return edges

def tour(m,E):
    adj=[set() for _ in range(m+1)]
    for u,v in E|{(i,m) for i in range(m)}:
        adj[u].add(v)
        adj[v].add(u)
    assert all(len(a)==4 for a in adj[:m])
    stack=[m]
    out=[]
    while stack:
        v=stack[-1]
        if adj[v]:
            u=adj[v].pop()
            adj[u].remove(v)
            stack.append(u)
        else:
            out.append(stack.pop())
    assert out[0]==out[-1]==m and len(out)==len(E)+m+1
    assert all(out.count(i)==2 for i in range(m))
    assert {tuple(sorted((a,b))) for a,b in zip(out,out[1:]) if m not in (a,b)}==E
    return out

def read(seq,b,forbidden):
    prev=None
    for v in seq:
        cur=None if v==len(b) else b[v]
        if prev==cur==forbidden:
            return False
        prev=cur
    return True
for n in (1,2,3,5,10):
    m=8*n*n
    E=graph(n)
    seq=tour(m,E)
    masks=list(product(range(2),repeat=m)) if n==1 else [
        [int(rng.random()<p) for _ in range(m)] for p in (0,.03,.5,.97,1) for _ in range(50)]
    for x in masks:
        for f in (0,1):
            assert read(seq,x,f)==all(not (x[i]==x[j]==f) for i,j in E)
    if n==1:
        def A(b):
            p,q=b[-2:]
            return (not p or read(seq,b[:-2],1)) and (not q or not read(seq,b[:-2],0))
        for b in product(range(2),repeat=m+2):
            if A(b):
                for i in range(len(b)):
                    assert A(b[:i]+(0,)+b[i+1:])
    print(n,m,len(E),len(masks))
