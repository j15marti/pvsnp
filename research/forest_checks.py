"""Finite checks for the two reductions. Standard library only."""
from itertools import combinations, product
from math import comb

def forest(edges):
    nbr = {}
    for x,y in edges:
        nbr.setdefault(x,set()).add(y)
        nbr.setdefault(y,set()).add(x)
    color = {}
    for v in nbr:
        if v in color: continue
        color[v] = 0
        stack = [v]
        while stack:
            w = stack.pop()
            for u in nbr[w]:
                if u not in color:
                    color[u] = 1-color[w]
                    stack.append(u)
    b = int(2*sum(color.values()) >= len(color))
    return [(v,min(u for u in nbr[v] if color[u]!=b))
            for v in color if color[v]==b]

def clique(edges,k):
    vertices = set().union(*edges)
    return any(all(frozenset(p) in edges for p in combinations(S,2))
               for S in combinations(vertices,k))

def check(F):
    leaves, centers = zip(*F)
    assert set(leaves).isdisjoint(centers)
    assert len(set(leaves))==len(leaves)
    target=len(set(centers))+2
    base={frozenset(p) for p in combinations(set(centers),2)}
    base.update(frozenset((x,y)) for x,c in F for y in set(centers) if y!=c)
    compat={(i,j) for i,j in combinations(range(6),2) if i//3!=j//3 and i%3!=j%3}
    base.update(frozenset((leaves[i],leaves[j])) for i,j in compat)
    for z in product(range(2),repeat=6):
        E=base|{frozenset(e) for e,b in zip(F,z) if b}
        want=any(all(z[i] for i in p) and all(e in compat for e in combinations(p,2))
                 for p in combinations(range(6),2))
        assert clique(E,target)==want

for mask in range(1<<comb(6,2)):
    E=[e for i,e in enumerate(combinations(range(6),2)) if mask>>i&1]
    F=forest(E)
    assert 2*len(F)>=len(set().union(*E))
    assert not ({x for x,y in F}&{y for x,y in F})
    assert all(tuple(sorted(e)) in E for e in F)
for centers in [(0,)*6,tuple(range(6)),(0,0,1,1,1,2)]:
    check(list(zip(range(6,12),centers)))
print("32768 graphs and 192 activation cases passed")
