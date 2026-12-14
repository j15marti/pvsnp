from random import Random
from itertools import product, permutations

rng=Random(2449)
def bitdot(a,x): return (a&x).bit_count()&1
def span(rows):
    out={0}
    for r in rows: out|={x^r for x in out}
    return out
def fold(x, labels, g):
    v=0
    for i,c in enumerate(labels):
        if (x>>i)&1: v^=1<<c
    return v
def lift(v,labels): return sum(((v>>c)&1)<<i for i,c in enumerate(labels))
def solutions(rows,n): return [x for x in range(1<<n) if all(bitdot(a,x)==b for a,b in rows)]
def folded_row(a,labels,g): return lift(fold(a,labels,g),labels)
checks=0; feasible=0
for _ in range(2000):
    n=rng.randrange(1,9); g=rng.randrange(1,n+1)
    labels=list(range(g))+[rng.randrange(g) for _ in range(n-g)]; rng.shuffle(labels)
    x0=rng.randrange(1<<n); h=rng.randrange(1<<n)
    base=[(a:=rng.randrange(1<<n),bitdot(a,x0)) for _ in range(rng.randrange(n+3))]
    W=span([a|(b<<n) for a,b in base]); xs=solutions(base,n)
    targets=[(rng.randrange(1<<n),rng.randrange(2)) for _ in range(15)]
    keep=[]
    for a,b in targets:
        c=folded_row(a,labels,g); d=b^bitdot(a,h)
        ent=(c|(d<<n)) in W
        assert ent==all(bitdot(a,h^lift(fold(x,labels,g),labels))==b for x in xs)
        checks+=1
        if ent: keep.append((fold(a,labels,g),d))
    ys=solutions(keep,g); assert ys
    rank=(len(span([a for a,b in keep])).bit_length()-1)
    assert min(y.bit_count() for y in ys)<=rank
    feasible+=1
# Exact odd cyclic averaging and sharp weighted approximate countercontrols.
odd_checks=0
for n in (3,5,7,9):
    mask=(1<<n)-1
    def rot(a,j):return ((a<<j)|(a>>(n-j)))&mask
    for _ in range(100):
        rows=[]
        for _ in range(rng.randrange(1,5)):
            a=rng.randrange(1<<n); b=rng.randrange(2)
            rows.extend((rot(a,j),b) for j in range(n))
        for x in solutions(rows,n):
            y=mask if x.bit_count()&1 else 0
            assert all(bitdot(a,y)==b for a,b in rows); odd_checks+=1
    edges=[((1<<j)|(1<<((j+1)%n)),1) for j in range(n)]
    maxscore=max(sum(bitdot(a,x)==b for a,b in edges) for x in range(1<<n))
    assert maxscore==n-1
    assert all(sum(bitdot(a,x)==b for a,b in edges)==0 for x in (0,mask))
    assert n*(n-maxscore)==n
# Even symmetry with exact consistency; signed baseline repairs it.
assert solutions([(3,1)],2)==[1,2]
assert all(bitdot(3,lift(v,[0,0]))!=1 for v in (0,1))
assert all(bitdot(3,1^lift(v,[0,0]))==1 for v in (0,1))
perm_checks=0; found=0
ps=list(permutations(range(3)))
for k in (1,3,5):
    for seq in product(ps,repeat=k):
        columns=[]
        for i in range(3):
            c=0
            for p in seq:c^=1<<p[i]
            columns.append(c)
        if all(c in (0,7) for c in columns):
            assert columns==[7,7,7] and k>=3;found+=1
        perm_checks+=1
print(f'fold entailment comparisons={checks}; sparse quotient cases={feasible}; odd cyclic satisfying assignments={odd_checks}; odd permutation-list comparisons={perm_checks}; valid projection lists={found}; sharp odd-cycle controls=4; even swap control=1; failures=0')
