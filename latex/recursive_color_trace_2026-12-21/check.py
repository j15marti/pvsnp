"""Exact mask probabilities for all negative edge sets on a fixed triangle."""
from itertools import combinations
from fractions import Fraction as Q

def subsets(items):
    for i in range(len(items)+1):
        yield from map(frozenset,combinations(items,i))

S=frozenset(range(3))
V=frozenset(range(6))
edges=[frozenset(e) for e in combinations(V,2) if not S.issuperset(e)]
count=0
for neg in subsets(edges):
    a=len({v for e in neg if e&S for v in e-S})
    b=sum(not e&S for e in neg)
    good=[S|t for t in subsets(V-S) if all(not e<=S|t for e in neg)]
    for p in [Q(1,4),Q(1,2),Q(3,4)]:
        actual=sum(p**len(w)*(1-p)**len(V-w) for w in good)
        bound=p**len(S)*(1-p)**a*(1-p*p)**b
        assert actual>=bound
        count+=1
print(count,'exact probability checks passed')
