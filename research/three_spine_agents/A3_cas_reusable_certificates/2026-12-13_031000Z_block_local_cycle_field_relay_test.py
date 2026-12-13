import networkx as nx,itertools as I,random,functools as F
# Tower F_{2^(2^q)}, c_q trace-one in level q, z^2+z+c_{q-1}=0.
@F.lru_cache(None)
def traceone(q):
    return 1 if q==0 else traceone(q-1)<<(1<<(q-1))
@F.lru_cache(maxsize=200000)
def mul(q,a,b):
    if not a or not b:return 0
    if a==1:return b
    if b==1:return a
    if q==0:return a&b
    h=1<<(q-1);mask=(1<<h)-1
    x,y=a&mask,a>>h;u,v=b&mask,b>>h
    z=mul(q-1,y,v)
    return (mul(q-1,x,u)^mul(q-1,z,traceone(q-1)))|((mul(q-1,x,v)^mul(q-1,y,u)^z)<<h)
def power(q,a,b):
    r=1
    while b:
        if b&1:r=mul(q,r,a)
        a=mul(q,a,a);b>>=1
    return r
def rank(q,A):
    A=[list(x) for x in A]; r=0
    if not A:return 0
    for j in range(len(A[0])):
        p=next((i for i in range(r,len(A)) if A[i][j]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r]
        for i in range(r+1,len(A)):
            if A[i][j]:
                a,b=A[r][j],A[i][j];A[i]=[mul(q,a,x)^mul(q,b,y) for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r
def check(r,d,edges):
    G=nx.Graph();G.add_nodes_from(range(r+d));G.add_edges_from((i,r+j) for i,j in edges)
    match=nx.bipartite.maximum_matching(G,top_nodes=range(r))
    if any(i not in match for i in range(r)):return None
    M={(i,match[i]) for i in range(r)}
    blocks=list(nx.biconnected_component_edges(G)); forest=set(); extras=[]
    for block in blocks:
        es={tuple(sorted(e)) for e in block}; B=nx.Graph(); B.add_edges_from(es)
        uf=nx.utils.UnionFind(B.nodes); rest=[]
        for a,b in sorted(es,key=lambda e:(e not in M,e)):
            if uf[a]!=uf[b]:uf.union(a,b);forest.add((a,b))
            else:rest.append((a,b))
        extras.append(rest)
    q=max(map(len,extras),default=0)
    if q>4:return None
    alpha=1 if q==0 else 1<<(1<<(q-1)); A=[[0]*d for _ in range(r)]
    for i,j in forest:A[i][j-r]=1
    for rest in extras:
        for h,(i,j) in enumerate(rest):A[i][j-r]=power(q,alpha,1<<h)
    P=nx.DiGraph();P.add_nodes_from(range(r));inv={match[i]:i for i in range(r)}
    P.add_edges_from((i,inv[r+j]) for i,j in edges if r+j in inv and inv[r+j]!=i)
    blocksets=[{v for e in bl for v in e} for bl in blocks]
    for C in nx.strongly_connected_components(P):
        if len(C)>1:assert any(set(C)|{match[i] for i in C}<=bl for bl in blocksets)
    n=0
    for S in I.combinations(range(d),r):
        valid=any(all((i,j) in edges for i,j in enumerate(p)) for p in I.permutations(S))
        assert (rank(q,[[A[i][j] for j in S] for i in range(r)])==r)==valid,(r,d,edges,S,q)
        n+=1
    return n,q
N=G=0;maxq=0
for r,d in [(2,3),(2,4),(3,3)]:
    coords=list(I.product(range(r),range(d)))
    for bits in range(1<<len(coords)):
        e={x for j,x in enumerate(coords) if bits>>j&1}; z=check(r,d,e)
        if z:G+=1;N+=z[0];maxq=max(maxq,z[1])
rng=random.Random(1956)
for _ in range(300):
    e={x for x in I.product(range(3),range(5)) if rng.random()<.5};z=check(3,5,e)
    if z:G+=1;N+=z[0];maxq=max(maxq,z[1])
for t in range(1,4):
    r=t+1;d=2*t+1;e={(i,j) for j in range(2*t) for i in (j//2,j//2+1)}|{(0,2*t)}
    z=check(r,d,e);assert z;G+=1;N+=z[0];maxq=max(maxq,z[1])
print({'graphs':G,'basis_comparisons':N,'max_block_cycle_rank':maxq})
