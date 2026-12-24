"""Finite checks of the GCR-7 affine graph embedding. Python 3."""
from itertools import combinations, product

import random

class Graph(dict):
    def add_nodes_from(self,nodes):
        for u in nodes: self.setdefault(u,set())
    def add_edge(self,u,v):
        self.add_nodes_from([u,v])
        self[u].add(v)
        self[v].add(u)
    def add_edges_from(self,edges):
        for u,v in edges: self.add_edge(u,v)

def has(G,k):
    def visit(S,r):
        if not r: return True
        while len(S)>=r:
            v=max(S,key=lambda i:len(G[i]&S))
            S.remove(v)
            if S<=G[v]: return visit(S,r-1)
            if visit(S & G[v],r-1): return True
        return False
    return visit(set(G),k)

def test(l,x,b,y):
    pairs=list(combinations(range(3*l),2))
    base=Graph()
    base.add_nodes_from(range(3*l))
    target=Graph()
    def reps(i):
        return [(i,a,c) for a,c in (product(range(2),repeat=2) if i<l else [(0,0)])]
    for i in base:
        target.add_nodes_from(reps(i))
    for i,j in pairs:
        marked=i<l and j==l+i
        if x[i,j] ^ (marked and b[i]*y[i]):
            base.add_edge(i,j)
        for u,v in product(reps(i),reps(j)):
            if x[i,j] ^ (marked and u[1]*u[2]):
                target.add_edge(u,v)
    anchors=[('guard',r,j) for r in range(2) for j in range(l+1)]
    target.add_edges_from(combinations(anchors,2))
    for i in base:
        for u,g in product(reps(i),anchors):
            if i>=l or u[1+g[1]]==(b,y)[g[1]][i]:
                target.add_edge(u,g)
    for i in range(4*l-2):
        v=('universal',i)
        target.add_edges_from((v,u) for u in list(target))
    assert len(target)==12*l
    assert has(base,2*l)==has(target,8*l)

rng=random.Random(7)
for l in (1,2,3,4):
    edges=list(combinations(range(3*l),2))
    bits=lambda n:tuple(rng.randrange(2) for _ in range(n))
    samples=product(product(range(2),repeat=3),product(range(2),repeat=1),product(range(2),repeat=1)) if l==1 else ((bits(len(edges)),bits(l),bits(l)) for _ in range(100))
    for X,b,y in samples:
        test(l,dict(zip(edges,X)),b,y)
    print(l,'passed')
