from itertools import combinations, product

def rank(rows):
    basis = {}
    for r in rows:
        while r:
            i = r.bit_length()
            if i not in basis:
                basis[i] = r
                break
            r ^= basis[i]
    return len(basis)

for n in range(3, 10):
    edges = list(combinations(range(n+1), 2))
    rows = [sum(1 << edges.index(e) for e in ((i,j),(0,i),(0,j)))
            for i,j in combinations(range(1,n+1),2)]
    for v in range(n+1):
        mask = sum(1 << i for i,e in enumerate(edges) if v not in e)
        assert rank(r & mask for r in rows) == len(rows)

for n in range(5, 10):
    for k in range(3, n-1):
        for s in combinations(range(n), k):
            v = s[0]
            graph = set(combinations(s, 2))
            graph ^= {e for e in combinations(range(n), 2) if v in e}
            assert not any(set(combinations(t, 2)) <= graph for t in combinations(range(n), k))

for n in range(3, 7):
    edges = list(combinations(range(n-1), 2))
    for bits in product((0,1), repeat=len(edges)):
        graph = {e for e,b in zip(edges,bits) if b}
        def cliques(g,N,k):
            return [s for j in range(k,N+1) for s in combinations(range(N),j)
                    if set(combinations(s,2)) <= g]
        for b in (0,1):
            extended = graph | {(i,n-1) for i in range(n-1) if b}
            for k in range(2,n+1):
                small = cliques(graph,n-1,k-b)
                large = cliques(extended,n,k)
                assert bool(small) == bool(large)
                assert all(tuple(i for i in s if i<n-1) in small for s in large)
print("Passed star rank, switched clique, and compact projection checks")
