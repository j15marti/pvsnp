"""Check shifted product combinations and the low-degree correlation bound."""
from itertools import product
from math import prod
def shifts(n,k,d):
    for mask in range(1,1<<k):
        hist=[0]*(1<<n)
        for y in range(1<<(n+k-1)):
            v=sum((((y>>i)&mask).bit_count()%2)<<i for i in range(n))
            hist[v]+=1
        assert set(hist)=={1<<(k-1)}
        bias=sum((-1)**prod(bits) for bits in product(range(2),repeat=d))/2**d
        assert bias==1-2**(1-d)
for n,k,d in [(2,3,3),(6,4,4),(9,5,6)]: shifts(n,k,d)
# All quadratic or lower polynomial predictions of a single cubic.
truth=[sum(prod((x>>j)&1 for j in range(3) if s>>j&1)<<x
           for x in range(8)) for s in range(8)]
def xor_terms(p):
    a=0
    for j in range(7):
        if p>>j&1: a^=truth[j]
    return a
assert max(abs(1-(xor_terms(p)^truth[7]).bit_count()/4) for p in range(128))==.75
print('53 nonzero shifted masks and 128 cubic controls passed')
