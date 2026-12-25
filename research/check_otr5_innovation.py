"""Small exhaustive checks for signed witness lists and hidden shifts."""
from itertools import product
def subspaces(n):
    seen=set()
    for gens in product(range(1<<n),repeat=n):
        V={0}
        for g in gens:
            V |= {v^g for v in V}
        seen.add(tuple(sorted(V)))
    return seen
def rho(W,V,n):
    return max(sum((v^a) in W for v in V) for a in range(1<<n))
count=0
for n in range(1,4):
    for V in subspaces(n):
        for mask in range(1,1<<(1<<n)):
            W={i for i in range(1<<n) if mask>>i&1}
            M=rho(W,V,n)
            for offset in range(1<<n):
                assert max(sum((v^offset^a) in W for v in V)
                           for a in range(1<<n))==M
            count+=1
print(count,'subspace/list pairs passed')
# Two rounds with second offset depending on first innovation.
V=(0,1,2,3)
W={0,1,4}
M=rho(W,V,3)
for a,b in product(range(8), repeat=2):
    hits=sum((a^u) in W and (b^v^(u<<1)) in W for u,v in product(V,repeat=2))
    assert hits<=M*M
print('64 correlated two-round answer pairs passed')
