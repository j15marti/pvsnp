"""Finite checks for filtered_loss.md, Python 3.10+."""
from itertools import product, combinations
from math import comb


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            k = v.bit_length()
            if k not in basis:
                basis[k] = v
                break
            v ^= basis[k]
    return len(basis)


def main():
    count = 0
    for r in range(2, 11):
        covers = set()
        for a in product((0, 1), repeat=r-1):
            clauses = [a[0], *(not x or y for x, y in zip(a, a[1:])), not a[-1]]
            assert not all(clauses)
            if clauses.count(0) == 1:
                covers.add(clauses.index(0))
            count += 1
        assert covers == set(range(r))
    print("Chain assignments", count)
    # r=2, b=1. Evaluate the two opposite units indicator and recover its degree.
    f = []
    for w in range(1 << 12):
        fields = [(w >> (2*j)) & 3 for j in range(6)]
        f.append(int(fields == [fields[0]]*3 + [fields[0] ^ 1]*3))
    for j in range(12):
        for w in range(1 << 12):
            if w & (1 << j):
                f[w] ^= f[w ^ (1 << j)]
    assert max(w.bit_count() for w, v in enumerate(f) if v) == 10
    print("Two-slot indicator degree", 10)
    cases = 0
    for d, p in product(range(1, 4), range(1, 4)):
        n = 4
        bits = d + 1 + n
        def column(subset):
            mask = sum(1 << i for i in subset)
            return sum(1 << x for x in range(1 << bits) if x & mask == mask)
        low = [column(s) for k in range(d+1) for s in combinations(range(bits), k)]
        high = [column(tuple(range(d+1))+s) for s in combinations(range(d+1, bits), p)]
        assert rank(low + high) == rank(low) + comb(n, p)
        cases += 1
    print("Quotient rank cases", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    main()
