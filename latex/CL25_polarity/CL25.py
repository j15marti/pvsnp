"""Check stars and matchings by independently finding cliques."""
from itertools import product, combinations

def clique(adj, cand, k):
    if not k:
        return True
    while len(cand) >= k:
        v = cand.pop()
        if clique(adj, cand & adj[v], k-1):
            return True
    return False

def test(pattern):
    h = len(pattern)
    tokens = [dict(zip(edge, ab)) for edge in pattern for ab in product(range(2), repeat=2)]
    for matching in (False, True):
        size = len(tokens)*(1+matching) + (0 if matching else h)
        base = [set() for _ in range(size)]
        def join(a,b):
            base[a].add(b)
            base[b].add(a)
        def block(i):
            return [2*i,2*i+1] if matching else [i]
        for i,j in combinations(range(len(tokens)),2):
            x,y = tokens[i],tokens[j]
            if i//4 != j//4 and all(x[v]==y[v] for v in x.keys() & y.keys()):
                for a,b in product(block(i),block(j)):
                    join(a,b)
        z = len(tokens)
        if not matching:
            for v in range(z+1,size):
                for u in range(v):
                    join(u,v)
        for bits in range(1<<len(tokens)):
            adj = [s.copy() for s in base]
            for i in range(len(tokens)):
                if (bits>>i)&1:
                    a,b = block(i) if matching else [z,i]
                    adj[a].add(b)
                    adj[b].add(a)
            expected = any(all((bits>>(4*i+2*x[u]+x[v]))&1 for i,(u,v) in enumerate(pattern))
                           for x in product(range(2),repeat=1+max(max(e) for e in pattern)))
            assert clique(adj,set(range(size)),2*h)==expected
        print(pattern,matching,1<<len(tokens))
test([(0,1),(1,2)])
test([(0,1),(1,2),(0,2)])
for k in range(2,101):
    for m in range(3*k,3001):
        assert k*((2*m+3*k-1)//(3*k))<=m

