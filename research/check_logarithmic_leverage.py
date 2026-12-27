#!/usr/bin/env python3
"""Finite checks for logarithmic_leverage.tex (not a circuit lower-bound proof)."""
from itertools import combinations, product
from math import comb
import random


def rank(rows):
    piv = {}
    for v in rows:
        while v:
            j = v.bit_length() - 1
            if j in piv:
                v ^= piv[j]
            else:
                piv[j] = v
                break
    return len(piv)


def parity(x):
    return x.bit_count() & 1


def col(points, f):
    return sum(f(x) << i for i, x in enumerate(points))


def quadratic_stability(n=6):
    # Enumerate distinct affine spaces by independent parity constraint sets.
    q = n // 2
    totals = {}
    for h in (0, 1, 2):
        seen = set()
        min_rank = q
        for eq in combinations(range(1, 1 << n), h):
            if rank(eq) != h:
                continue
            for rhs in product((0, 1), repeat=h):
                pts = tuple(x for x in range(1 << n)
                            if all(parity(x & e) == r for e, r in zip(eq, rhs)))
                if pts in seen:
                    continue
                seen.add(pts)
                affine = [col(pts, lambda x: 1)]
                affine += [col(pts, lambda x, i=i: (x >> i) & 1) for i in range(n)]
                quadratics = [col(pts, lambda x, i=i:
                                  int((x & (3 << (2*i))) == (3 << (2*i))))
                              for i in range(q)]
                r = rank(affine + quadratics) - rank(affine)
                assert r >= q-h
                min_rank = min(min_rank, r)
        assert min_rank == q-h
        totals[h] = (len(seen), min_rank)
    return totals


def pivot_incidence(seed=20261227, n=6, trials=200):
    rng = random.Random(seed)
    # The bit order on coefficients is graded, then lexicographic.
    mons = sorted((m for m in range(1 << n) if m.bit_count() >= 2),
                  key=lambda m: (m.bit_count(), m))
    checks = 0
    for _ in range(trials):
        rows = [rng.getrandbits(len(mons)) for _ in range(rng.randint(1, 12))]
        piv = {}
        for v in rows:
            while v:
                j = v.bit_length()-1
                if j in piv:
                    v ^= piv[j]
                else:
                    piv[j] = v
                    break
        for h in (1, 2):
            for idx in combinations(range(n), h):
                mask = sum(1 << i for i in idx)
                survivors = sum(not (mons[j] & mask) for j in piv)
                for bits in product((0, 1), repeat=h):
                    fixed_one = sum(bit << i for i, bit in zip(idx, bits))
                    restricted = []
                    for v in piv.values():
                        r = 0
                        for j, m in enumerate(mons):
                            if ((v >> j) & 1) and (m & mask & ~fixed_one) == 0:
                                k = m & ~mask
                                if k.bit_count() >= 2:
                                    r ^= 1 << k
                        restricted.append(r)
                    assert rank(restricted) >= survivors
                    checks += 1
    return checks


def rectangle(h=3, d=3):
    checks = 0
    for a in product((0, 1), repeat=h):
        for b in product((0, 1), repeat=d):
            for u, v in product((0, 1), repeat=2):
                aa, bb = (0,)+a, (0,)+b
                t = [[(x ^ u) & (y ^ v) for y in bb] for x in aa]
                for i in range(1, h+1):
                    for j in range(1, d+1):
                        assert t[i][j] ^ t[i][0] ^ t[0][j] ^ t[0][0] == a[i-1] & b[j-1]
                        checks += 1
    return checks


def bilinear_bias(h=2, d=2):
    n = h+d
    checks = 0
    for m in range(1, 1 << (h*d)):
        rows = [(m >> (i*d)) & ((1 << d)-1) for i in range(h)]
        r = rank(rows)
        for l in range(1 << n):
            for c in (0, 1):
                bias = 0
                for x in range(1 << n):
                    a, b = x & ((1 << h)-1), x >> h
                    val = 0
                    for i, row in enumerate(rows):
                        val ^= ((a >> i) & 1) * parity(row & b)
                    bias += 1 if val ^ parity(l & x) ^ c == 0 else -1
                assert abs(bias) * (1 << r) <= 1 << n
                checks += 1
    return checks


def reserve_dimension(h=3, d=2, payload_length=30):
    n = h+d
    pts = tuple(range(1 << n))
    affine = [col(pts, lambda x: 1)]
    affine += [col(pts, lambda x, i=i: (x >> i) & 1) for i in range(n)]
    mixed = [col(pts, lambda x, i=i, j=j:
                 ((x >> i) & 1) & ((x >> (h+j)) & 1))
             for i in range(h) for j in range(d)]
    assert rank(affine+mixed)-1 == h+d+h*d
    # x=1, all-zero initial label and payload: each candidate is valid.
    k=14
    payload = "0"*payload_length
    starts = list(range(payload_length-4))
    def read(p,l):
        return "".join(payload[(p+i)%payload_length] for i in range(l))
    for p in starts:
        assert read(p-k,k) == "0"*k
        assert read(p,5) == "00000"
        assert read(p+5+k+1,1) == "0"
    # Affine hull of the unit masks.
    basis = [((1 << p) ^ 1) for p in starts[1:]]
    assert rank(basis) == payload_length-5
    assert rank(basis) == payload_length+16-21
    return len(starts), rank(basis), rank(affine+mixed)-1


if __name__ == "__main__":
    print("quadratic stability (codimension: affine spaces, min rank):",
          quadratic_stability())
    print("pivot-incidence restrictions:", pivot_incidence())
    print("rectangular double differences:", rectangle())
    print("bilinear correlation checks:", bilinear_bias())
    print("reserve dimensions (starts, mask affine hull, bank graph):", reserve_dimension())
