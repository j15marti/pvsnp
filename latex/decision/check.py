"""Finite checks. No external packages required."""
from itertools import product, combinations
from fractions import Fraction as Q

def bits(n):
    return product((0,1),repeat=n)

def sat(v,c):
    return any(v[i]==b for i,b in c)

# Sample uses up to three keys. Additional clause can also use a fresh key.
lits=list(product(range(3),range(2)))
clauses=[c for j in (1,2) for c in combinations(lits,j)]
queries=list(product(list(product(range(4),range(2))),repeat=3))
count=0
for base in combinations(clauses,2):
    support={i for c in base for i,b in c}
    models=[v for v in bits(4) if all(sat(v,c) for c in base)]
    entries={tuple((i,v[i]) for i in J) for v in models
             for h in range(4) for J in combinations(sorted(support),h)}
    for c in queries:
        pins={(i,1-b) for i,b in c}
        consistent=len(pins)==len(dict(pins))
        partial=tuple(sorted((i,b) for i,b in pins if i in support))
        assert (consistent and partial in entries)==any(not sat(v,c) for v in models)
        count+=1
print('Base/query comparisons',count)

count=0
for a,b,c,s in bits(4):
    possible=any((not s or a or h) and (not h or b or c) for h in (0,1))
    assert possible==(not s or a or b or c)
    count+=1
print('Switch projection cases',count)

# Toy sampler on 16 indices. 12 seeds give a balanced list, four give x mod 4.
def sample(x):
    return list(range(4))*3+[x%4]*4
eta=Q(1,8)
k=3
mx=0
for row in bits(4):
    gaps=[Q(sum(row),4)-Q(sum(row[z] for z in sample(x)),16) for x in range(16)]
    assert sum(sorted(gaps,reverse=True)[:2**k])<=eta*2**k
    good=sum(d>eta for d in gaps)
    assert good<2**k
    mx=max(mx,good)
print('Toy extractor tests',16,'largest strict-gap fiber',mx)

# Exact one-bit-per-address control and list membership prediction.
cases=0
for groups in product(product(range(4),repeat=2),repeat=2):
    keys=set(groups[0]+groups[1])
    for q in product(range(4),repeat=2):
        decision=any(all(v[i] for i in keys) and not all(v[i] for i in q)
                     for v in bits(4))
        assert decision==bool(set(q)-keys)
        if q in groups: assert not decision
        cases+=1
print('Exact grouped control cases',cases)
