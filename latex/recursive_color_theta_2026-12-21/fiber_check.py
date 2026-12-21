"""Exact local moments and all labeled five-vertex tests. Standard library only."""
from itertools import product, combinations
from fractions import Fraction as F
from collections import Counter
from math import prod

def verify(rows,domains):
    assert sum(rows.values())==1 and min(rows.values())>0
    for i,j in combinations(range(len(domains)),2):
        pair=Counter()
        for t,p in rows.items():
            pair[t[i],t[j]]+=p
        assert len(pair)==domains[i]*domains[j]
        assert set(pair.values())=={F(1,domains[i]*domains[j])}
    # In L2(rows), normalized coordinate indicators expand in the basis
    # constant + centered single-coordinate spaces + private remainder.
    for i,q in enumerate(domains):
        for a in range(q):
            assert sum(p for t,p in rows.items() if t[i]==a)==F(1,q)

even={t:F(1,4) for t in product(range(2),repeat=3) if sum(t)%2==0}
verify(even,[2]*3)
rows={}
for t in product(*[range(q) for q in [2]*3+[3]*4]):
    odd=sum(t[:3])%2
    if odd or (sum(t[3:5])-sum(t[5:]))%3:
        rows[t]=F(1,8*(81 if odd else 54))
verify(rows,[2]*3+[3]*4)
print('Part sizes',len(even),len(rows))
# Eliminate each factor by projecting onto its still-linked hub coordinates.
for off in [0,1]:
    support={t[off:] for t in rows}
    for t in product(*[range(q) for q in [2]*3+[3]*4]):
        assert (t[off:] in support)==bool(off or sum(t[:3])%2 or (sum(t[3:5])-sum(t[5:]))%3)
pairs=list(combinations(range(5),2))
# All color assignments are attained by raw share sums.
colors=list(product(range(3),repeat=5))
assert {tuple((u+v)%3 for u,v in zip(a,b)) for a in colors for b in colors}==set(colors)
def projected(mask):
    # First share of each color can be fixed to zero by translation symmetry.
    active={t[3:] for t in rows if t[:3]==(0,0,0)}
    relaxed={t[3:] for t in rows if t[1:3]==(0,0)}
    return any(all((0,c[i],0,c[j]) in (active if mask>>h&1 else relaxed)
                   for h,(i,j) in enumerate(pairs)) for c in colors)
def direct(mask):
    return any(all(c[i]!=c[j] for h,(i,j) in enumerate(pairs) if mask>>h&1) for c in colors)
total=0
for mask in range(1024):
    x=projected(mask)
    assert x==direct(mask)
    total+=x
print('YES',total,'NO',1024-total)
