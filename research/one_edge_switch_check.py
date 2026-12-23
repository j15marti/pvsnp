"""Finite checks for the one-edge coloring construction. Python 3."""
from itertools import product, permutations
C = range(3)
def nae(a,b,c):
    return len({a,b,c})>1
def clause(a,b,c,s):
    return any(nae(a,b,u) and nae(1-u,c,v) and nae(1-v,1-s,0)
               for u,v in product(range(2),repeat=2))
for a,b,c in product(C,repeat=3):
    assert nae(a,b,c)==any(all(x!=y for x,y in zip(p,(a,b,c))) for p in permutations(C))
for a,b,c,s in product(range(2),repeat=4):
    assert clause(a,b,c,s)==bool(a or b or c or not s)
for a,b,c in product(C,repeat=3):
    assert (a==b==c)==any(x!=y and all(i not in (x,y) for i in (a,b,c))
                        for x,y in product(C,repeat=2))
def path(a,b,L):
    p=[a,b]
    while len(p)<L:
        p.append(3-p[-1]-p[-2])
    assert all(p[i]!=p[j] for i in range(L) for j in range(i+1,min(i+3,L)) if (i,j)!=(0,1))
    return p
def seeds(s):
    return [(y,t) for y,t in product(C,repeat=2) if y not in (0,s) and t not in (1,1-s)]
assert (1,0) in seeds(0) and seeds(1)==[(2,2)]
for L in range(3,101):
    def rails(s,y,t):
        return path(0,1,L)+path(s,y,L)+path(t,1-s,L)
    old=rails(0,1,0)
    new=rails(1,*seeds(1)[0])
    for p in permutations(C):
        assert sum(x!=p[y] for x,y in zip(old,new))==2*L
print("27 triangle, 16 switch, 27 splitter, 588 distance checks passed")
