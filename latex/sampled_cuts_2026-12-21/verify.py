"""Finite E60-E64 checks. Binary elimination adapted from E54-E59 check.py."""
from itertools import product

def basis(rows):
    pivots = {}
    ids = []
    for i, x in enumerate(rows):
        while x:
            j = x.bit_length()-1
            if j not in pivots:
                pivots[j] = x
                ids.append(i)
                break
            x ^= pivots[j]
    return ids

def skeleton(rows, width):
    I = basis(rows)
    J = basis([sum(((rows[i] >> j)&1)<<a for a,i in enumerate(I))
               for j in range(width)])
    assert len(I)==len(J)
    r = len(I)
    aug = [sum(((rows[i]>>j)&1)<<a for a,j in enumerate(J)) | (1<<(r+b))
           for b,i in enumerate(I)]
    for j in range(r):
        k = next(i for i in range(j,r) if aug[i]>>j&1)
        aug[j],aug[k] = aug[k],aug[j]
        for i in range(r):
            if i!=j and aug[i]>>j&1:
                aug[i] ^= aug[j]
    return I,J,[z>>r for z in aug]

def join(left, right, inv):
    out = []
    for row in left:
        value = 0
        for j, mask in enumerate(inv):
            if row>>j&1:
                for i,v in enumerate(right):
                    if mask>>i&1:
                        value ^= v
        out.append(value)
    return out

from math import log2, e
from fractions import Fraction
assert Fraction(190,254)-Fraction(17,32)>Fraction(1,5)
assert 2*254*log2(e)/25 > 29
assert 1+2*log2(256*e)<21
# Check every deletion of one address in every corrected 4x4 binary matrix.
count = 0
for z in range(65536):
    full = [(z>>(4*i))&15 for i in range(4)]
    for drop in range(4):
        keep = [i for i in range(4) if i!=drop]
        rows = [sum(((full[i]>>j)&1)<<k for k,j in enumerate(keep)) for i in keep]
        I,L,inv = skeleton(rows,3)
        left = [sum(((v>>j)&1)<<k for k,j in enumerate(L)) for v in rows]
        assert join(left,[rows[i] for i in I],inv)==rows
        count += 1
print('retained matrices',count)
# All partial permutation-like column supports, including repeated rows.
checks = 0
for target in product(range(-1,4),repeat=3):
    sums = [0]*12
    for h in product(range(2),repeat=4):
        rows = [sum(int(a>=0 and h[i]==h[a])<<j for j,a in enumerate(target))
                for i in range(4)]
        assert len(basis(rows))<=2
        for i,j in product(range(4),range(3)):
            sums[i*3+j]+=((rows[i]>>j)&1)!=(target[j]==i)
        checks += 1
    for i,j in product(range(4),range(3)):
        assert sums[i*3+j]==(0 if target[j] in (-1,i) else 8)
print('hashed matrices',checks)
# Independent test of the footprint of small sparse changes.
for i,j in product(range(4),repeat=2):
    for z in range(256):
        a = [(z&15) if z>>(4+k)&1 else 0 for k in range(4)]
        a[i]^=1<<j
        assert len(basis(a[:i]+a[i+1:]))<=1
print('entry changes',16*256)
