"""Exhaustive finite controls for the critical chain. Python 3 standard library."""
from itertools import combinations, product
from math import comb

def chain(q,n):
    edges = [(0,n)]
    for i in range(n):
        block = [i,i+1]+list(range(n+1+i*(q-1),n+1+(i+1)*(q-1)))
        edges.extend(list(combinations(block,2))[1:])
    return edges

def feasible(edges,q):
    adj = {}
    for a,b in edges:
        adj.setdefault(a,set()).add(b)
        adj.setdefault(b,set()).add(a)
    n=(len(adj)-1)//q
    order=[0]
    for i in range(n):
        order.extend([i+1]+list(range(n+1+i*(q-1),n+1+(i+1)*(q-1))))
    frontier=[[v for v in order[:i] if adj[v].intersection(order[i:])] for i in range(len(order))]
    seen=set()
    col = {}
    def dfs():
        if len(col)==len(adj):
            return True
        def used(v):
            return {col[w] for w in adj[v] if w in col}
        v=order[len(col)]
        key=(v,tuple(col[w] for w in frontier[len(col)]),len(set(col.values())))
        if key in seen:
            return False
        seen.add(key)
        for c in set(range(min(q,1+len(set(col.values())))))-used(v):
            col[v]=c
            if dfs():
                return True
            del col[v]
        return False
    return dfs()

def test(r,n):
    q=r+1
    edges=chain(q,n)
    assert not feasible(edges,q)
    for i in range(len(edges)):
        assert feasible(edges[:i]+edges[i+1:],q)
    pairs=list(combinations(range(n),2))
    ports=[n+1+i*r for i in range(n)]
    parts=[a for a in product(range(r),repeat=n)
           if len(set(a))==r and all(a.index(i)<a.index(i+1) for i in range(r-1))]
    masks=[sum(1<<i for i,(u,v) in enumerate(pairs) if a[u]!=a[v]) for a in parts]
    forced=set()
    for b in range(1<<len(pairs)):
        ok=[i for i,m in enumerate(masks) if b&m==b]
        aug=edges[1:]+[(ports[u],ports[v]) for i,(u,v) in enumerate(pairs) if b>>i&1]
        assert feasible(aug,q)==bool(ok)
        if len(ok)==1:
            forced.add(ok[0])
    assert len(forced)==len(parts)
    for j,a in enumerate(parts):
        reps=[a.index(i) for i in range(r)]
        b=sum(1<<i for i,(u,v) in enumerate(pairs)
              if a[u]!=a[v] and (u in reps or v in reps))
        assert bin(b).count('1')==(r-1)*n-comb(r,2)
        assert [i for i,m in enumerate(masks) if b&m==b]==[j]
    print(q,n,len(edges),1<<len(pairs),len(parts))

if __name__=='__main__':
    for r,n in [(3,5),(4,5),(5,5)]:
        test(r,n)
