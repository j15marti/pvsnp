from itertools import product, combinations
bits=lambda n: product(range(2),repeat=n)
nae=lambda *a: len(set(a))==2
lines=[(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]
assert len({p for t in lines for p in combinations(t,2)})==21
for a in bits(3):
    extensions=[x for x in bits(4) if all(nae(*[(a+x)[i] for i in t]) for t in lines[1:])]
    assert bool(extensions)==(len(set(a))==1)
    assert any(nae(a[0],a[1],u) and nae(1-u,a[2],0) for u in range(2))==any(a)
for a,b in bits(2):
    assert nae(a,b,b)==(a!=b)
    assert nae(a,b,0)==bool(a or b)
for n in range(1,8):
    for a in bits(n):
        ok=any(p[-1] and all(p[i+1]==(p[i] or a[i]) and not(p[i] and a[i]) for i in range(n)) for p in ((0,)+q for q in bits(n)))
        assert ok==(sum(a)==1)
print("Fano, OR3, OR2, inequality and prefix checks passed")
