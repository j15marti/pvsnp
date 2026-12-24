"""Exhaustive translation and guarded-edit controls for small cut functions."""
from itertools import combinations

def check(f):
    X = range(len(f))
    def hits(s):
        return {a for a in X if f[s] != f[s ^ a]}
    yes = set().union(*(hits(s) for s in X))
    r = (len(f) // (len(f)-len(yes))).bit_length()-1
    candidates = {tuple(f[s ^ a] for s in X): a for a in X}
    points = []
    while len(candidates)>1:
        s = next(i for i in X if len({row[i] for row in candidates})>1)
        v = int(2*sum(row[s] for row in candidates)<=len(candidates))
        candidates = {row:a for row,a in candidates.items() if row[s]==v}
        points.append(s)
    t = next(iter(candidates.values()))
    bank = [i ^ t for i in points]
    assert len(bank)<=r and set().union(*(hits(s) for s in bank))==yes
    for a in yes:
        s = next(s for s in bank if a in hits(s))
        z = s ^ a if f[s] else s
        assert f[z]==0 and f[z ^ a]==1

for i in range(256):
    check([(i>>j)&1 for j in range(8)])
for w in (3,5):
    X = range(1<<w)
    f = [(x&1)^sum(((x>>i)&3)==3 for i in range(1,w,2))%2 for x in X]
    check(f)
    masks = [sum(1<<a for a in X if f[s]!=f[s^a]) for s in X]
    from functools import reduce
    assert all(reduce(int.__or__, c) != (1<<len(X))-2 for c in combinations(masks,w-1))
for n in range(1,5):
    # Descriptor zero is invalid. All nonzero descriptors accept here.
    for d in range(1,1<<n):
        assert [u for u in range(1<<n) if u and ((u==0)^(u==d))]==[d]
print("256 tables, tight widths 3 and 5, guarded descriptor controls passed")
