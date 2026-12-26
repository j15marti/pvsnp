"""Finite checks for U3900-U3903. Run with Python 3.9+."""
from fractions import Fraction
from itertools import product, permutations
from math import comb, exp, prod


def rank(rows):
    basis = {}
    for val in rows:
        while val:
            p = val.bit_length()
            if p not in basis:
                basis[p] = val
                break
            val ^= basis[p]
    return len(basis)


def curve(n, d):
    u, v = divmod(d, n)
    return Fraction(2*n-u, 2*n)**(n-v) * Fraction(2*n-u-1, 2*n)**v


def frame(n):
    tested = 0
    for data, addr, pol, c in product(range(1 << (n*n)), product(range(n), repeat=n),
                                       range(1 << n), range(2)):
        for j, mark in enumerate(addr):
            x = [(data >> (n*j+i)) & 1 for i in range(n)]
            r = (pol >> j) & 1
            candidates = {0, 1}
            recovered = 0
            for i in range(n):
                y = int(i == mark)
                for a in range(2):
                    row = (1 ^ a ^ r, a ^ r) if y else (1, 1)
                    if a == 0:
                        recovered ^= 1 ^ row[0]
                    for b, e in enumerate(row):
                        ok = not (((1-e) & (1-x[i])) or ((1-e) & (1-y)) or (e & x[i] & y))
                        assert ok == bool(e ^ (x[i] & y))
                        if a == c and not ok:
                            candidates.discard(b)
            assert recovered == r
            w = c ^ r ^ x[0]
            for i in range(1, n):
                w ^= (x[i] ^ x[0]) & int(i == mark)
            assert candidates == {w} == {c ^ r ^ x[mark]}
        tested += 1
    print("row and mask projection cases", n, tested)


def balance(n):
    best = {}
    for counts in product(range(n+1), repeat=n):
        d = sum(counts)
        if d <= n*(n-1):
            value = Fraction(prod(2*n-a for a in counts), (2*n)**n)
            best[d] = max(best.get(d, 0), value)
    for d, val in best.items():
        assert val == curve(n, d)
        assert float(val) <= exp(-d/(2*n)) + 1e-13
        u, v = divmod(d, n)
        for omitted in set([u] + ([u+1] if v else [])):
            hits = 0
            for x, mark in product(range(1 << n), range(n)):
                estimate = 0 if mark <= omitted else mark
                hits += ((x >> estimate) & 1) == ((x >> mark) & 1)
            assert Fraction(hits, n*(1 << n)) == Fraction(2*n-omitted, 2*n)
    print("balanced omission budgets", n, len(best))


def leaf_checks():
    # All subspaces of F_2^4, all ordered pairs of output slope rows.
    spaces = {frozenset([0])}
    for i in range(1, 16):
        spaces |= {s | frozenset(x ^ i for x in s) for s in spaces}
    assert len(spaces) == 67
    checked = 0
    for space in spaces:
        basis = []
        for v in space:
            if rank(basis+[v]) > len(basis):
                basis.append(v)
        s = len(basis)
        assert len(space) == 2**s
        for l0, l1 in product(range(16), repeat=2):
            qs = {}
            for i, j in product(range(2), repeat=2):
                qs[i, j] = rank(basis+[l0 ^ (1 << i), l1 ^ (1 << (2+j))])-s
            for addresses in (list(qs), list(permutations(range(2)))):
                for h in range(3):
                    count = sum(qs[a] <= h for a in addresses)
                    assert count <= comb(2, h)*2**h * 2**(s+h)
            # Restrict data to the common nullspace of A. Compare static slopes.
            if s <= 2:
                assert sum(Fraction(1, 2**q) for q in qs.values())/4 <= curve(2, 2-s)
            checked += 1
    print("all n=2 path spaces and slope pairs", checked)


def main():
    for n in (2, 3):
        frame(n)
    for n in range(2, 7):
        balance(n)
    leaf_checks()
    print("OK. Finite checks only, not a proof of the asymptotic claims.")


if __name__ == "__main__":
    main()
