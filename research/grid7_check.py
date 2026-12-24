from itertools import product,permutations,combinations
from functools import reduce
from operator import xor
def perm(p):
    return sum(1<<(4*i+j) for i,j in enumerate(p))
def valid(p):
    return len({i^j for i,j in enumerate(p)})==4
solutions=[perm(p) for p in permutations(range(4)) if valid(p)]
base=[perm([j^t for j in (0,2,3,1)]) for t in range(4)]
assert set(base)<=set(solutions)
words=[reduce(xor,S) for r in (1,3) for S in combinations(base,r)]
assert len(set(words))==8 and len(set(words)&set(solutions))==4
forced=0
for mask in range(65536):
    bits={(x&mask).bit_count()%2 for x in solutions}
    if len(bits)==1:
        forced+=1
        assert all((x&mask).bit_count()%2 in bits for x in words)
for b,r,s,c in product(range(2),repeat=4):
    G=lambda p,q:(r^c)*p^s*q^(b^r^c^s)*p*q
    a,d,e,f=G(0,0),G(1,0),G(0,1),G(1,1)
    addr=4*(a^d)+2*(a^e)+(a^d^e^f)
    assert (0,1,1,0,1,0,0,1)[addr]==b
print(len(solutions),"solutions,",forced,"forced homogeneous masks, 16 transition cases passed")
hull={reduce(xor,sub) for k in range(1,9,2) for sub in combinations(solutions,k)}
assert len(hull)==64 and len(hull-set(solutions))==56
groups=[[4*i+j for i,j in product(range(4),repeat=2) if (i,j,i^j)[k]==t]
        for k,t in product(range(3),range(4))]
for x in hull:
    weights=[sum(x>>p&1 for p in g) for g in groups]
    assert all(w%2 for w in weights)
    assert (max(weights)==1)==(x in solutions)
print("64 affine survivors, 56 invalid, zero invalid after pair tests")