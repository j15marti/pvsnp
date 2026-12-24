"""Exhaustive small checks of the sparse tree construction, not the asymptotic bound."""
from itertools import combinations, product
from math import comb

n = 4
bits = [1 << i for i in range(n)]
terms = list(product(range(1 << n), repeat=2))
# Each input DNF has one consistent monotone term and one contradictory term.
def paths(rem, depth):
    yield [(0, 0)]
    if depth:
        for i in rem:
            sub = list(paths([j for j in rem if j != i], depth-1))
            for left, right in product(sub, repeat=2):
                yield [(a, b|i) for a,b in left]+[(a|i,b) for a,b in right]

def admitted(x, leaves, dnf):
    return any(not ((a|i)&~x or a&z or t&i)
               for i,z in leaves for a,t in dnf)

def via_gates(x, leaves, dnf):
    for i,z in leaves:
        pos,neg = x & ~z, ((1<<n)-1) & ~i
        if i & x == i and any(a & pos == a and t & neg == t for a,t in dnf):
            return True
    return False

trees = list(paths(bits,2))
count = 0
for tree in trees:
    leaves = [(i,z) for i,z in tree if i.bit_count() <= 1]
    assert len(leaves) <= comb(2,0)+comb(2,1)
    for x in range(1<<n):
        i,z = next((i,z) for i,z in tree if i & x == i and not z & x)
        for a,t in terms:
            if not a & t:
                continue
            dnf = [(3,0),(a,t)]
            ok = admitted(x,leaves,dnf)
            assert ok == via_gates(x,leaves,dnf)
            if x & 3 == 3 and i.bit_count() <= 1:
                assert ok
            if x & 3 != 3 and all((j|w)&a&t for j,w in leaves):
                assert not ok
            count += 1
print(len(trees), "trees,", count, "tests passed")

