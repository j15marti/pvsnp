"""Exact arithmetic controls for CL30 and CL32. No finite test proves an asymptotic bound."""
from fractions import Fraction as F
from itertools import product
for r in range(1, 501):
    assert F(16, 7 * 8**r) <= F(1, 2**r)
# Enumerate all 3-variable monotone functions by their truth tables.
def subset(a,b):
    return (a & b) == a
count = 0
pairs = 0
for f in product((0,1), repeat=8):
    if any(f[a] > f[b] for a in range(8) for b in range(8) if subset(a,b)):
        continue
    count += 1
    # Minimal true sets are a one-sided DNF. Replacing signed leaves in
    # any sound minterm extension by a mask preserves one-sided soundness.
    for a in range(8):
        if not f[a] or any(f[b] and b!=a and subset(b,a) for b in range(8)):
            continue
        assert sum(f) >= 2**(3-a.bit_count())
        for neg in range(8):
            if neg & a:
                continue
            for mask in range(8):
                for x in range(8):
                    transformed = subset(a,x & mask) and not (neg & mask)
                    assert not transformed or (f[x & mask] and f[x])
                    pairs += 1
assert count == 20
print("500 tail bounds,",count,"monotone functions,",pairs,"mask cases")
