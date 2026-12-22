#!/usr/bin/env python3
"""Finite checks only: no evidence of asymptotic coverage or separation."""
from itertools import combinations
from random import Random

def rank(rows):
    basis = {}
    for v in rows:
        while v:
            p = v.bit_length() - 1
            if p in basis:
                v ^= basis[p]
            else:
                basis[p] = v
                break
    return len(basis)

def first(mask):
    return (mask & -mask).bit_length() - 1

def refine(rows, domain, *, reverse=False):
    # Bit t of row i is its failure indicator at tag t.
    retained = []
    candidates = []
    allowed = domain
    while allowed:
        t = allowed.bit_length() - 1 if reverse else first(allowed)
        possible = [f for f in rows if f >> t & 1]
        if not possible:
            return t, retained, candidates
        f = possible[-1] if reverse else possible[0]
        assert all((g >> t & 1) == 0 for g in retained)
        retained.append(f)
        candidates.append(t)
        allowed &= ~f
    return None, retained, candidates

def verify(rows, domain, reverse=False):
    witness, kept, ts = refine(rows, domain, reverse=reverse)
    allowed = domain
    for f in rows:
        allowed &= ~f
    assert (witness is None) == (allowed == 0)
    if witness is not None:
        assert allowed >> witness & 1
    assert len(kept) <= rank(f & domain for f in rows)
    assert rank(f & domain for f in kept) == len(kept)
    for j,t in enumerate(ts):
        assert kept[j] >> t & 1
        assert all(not (kept[i] >> t & 1) for i in range(j))
    return len(kept)

def cube_mask(q, tag, active):
    return sum(1 << t for t in range(1 << q) if (t ^ tag) & active == 0)

def greedy_cube(q, tag, f, domain):
    active = (1 << q) - 1
    assert f >> tag & 1
    for j in range(q):
        proposed = active & ~(1 << j)
        if cube_mask(q, tag, proposed) & domain & ~f == 0:
            active = proposed
    g = cube_mask(q, tag, active)
    assert g >> tag & 1 and g & domain & ~f == 0
    for j in range(q):
        if active >> j & 1:
            assert cube_mask(q, tag, active & ~(1 << j)) & domain & ~f
    return g

def main():
    total = 0
    for mask in range(1 << 16):
        rows = [r for r in range(16) if mask >> r & 1]
        verify(rows, 15)
        total += 1
    print(f"Exhaustive families on 2 tags: {total:,}")
    total = 0
    for k in range(5):
        for rows in combinations(range(16), k):
            for domain in range(16):
                verify(rows, domain, reverse=True)
                total += 1
    print(f"All base domains, families of up to four functions: {total:,}")
    rng = Random(20261222)
    total = 0
    for q in range(3, 7):
        n = 1 << q
        for _ in range(500):
            rows = [rng.getrandbits(n) for _ in range(rng.randrange(1, n+1))]
            domain = rng.getrandbits(n)
            verify(rows, domain, bool(rng.randrange(2)))
            total += 1
    print(f"Random larger restricted-domain families: {total:,}")
    total = 0
    for f in range(256):
        for t in range(8):
            if f >> t & 1:
                greedy_cube(3, t, f, 255)
                # Nonempty random admissible set containing the candidate.
                greedy_cube(3, t, f, rng.randrange(256) | (1 << t))
                total += 2
    print(f"Greedy minimal-cube tests: {total:,}")
    for q in range(1, 10):
        n = 1 << q
        full = (1 << n) - 1
        parity = sum(1 << t for t in range(n) if t.bit_count() % 2)
        assert verify([parity, full ^ parity], full) == 2
        for t in range(n):
            f = parity if parity >> t & 1 else full ^ parity
            assert greedy_cube(q, t, f, full) == 1 << t
        assert verify([1 << t for t in range(n)], full) == n
        affine = [sum(1 << t for t in range(n) if (t & i).bit_count() % 2) for i in range(n)]
        assert rank(affine) == q
    print("Parity, point-indicator, and affine rank controls: q=1..9 passed")
    print("All finite checks passed. The structural premise remains unproved.")

if __name__ == "__main__":
    main()
