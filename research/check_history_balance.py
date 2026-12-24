"""Finite controls for history_balance.md. Python 3.10+, no dependencies."""
from collections import Counter


def dot(a, b):
    return (a & b).bit_count() % 2


def check(m, c):
    n = 1 << m
    low = (1 << (m-c)) - 1
    tail = (1 << c) - 1
    counts = Counter()
    for f in range(n):
        for w in range(n):
            j = dot(f, w)
            # For u=f the two cross terms cancel.
            t = f >> (m-c)
            assert j == (dot(f & low, w) ^ dot(t, w) ^
                         dot(t, (w >> (m-c)) ^ (w & tail)))
            b = f if f & low else f ^ ((w & tail) << (m-c))
            counts[b] += j
            # Test sibling selection for every prefix on small instances.
            if m <= 5 and j:
                for p in range(n//2):
                    u0 = p ^ (0 if p & low else (w & tail) << (m-c))
                    answer = u0 ^ (int(u0 != f) << (m-1))
                    assert (answer == f) == (p == b % (n//2))
    for b in range(n):
        assert counts[b] == n//2 - (0 if b & low else n >> (c+1))
    spectrum = [sum((-1)**dot(v,b)*counts[b] for b in range(n))
                for v in range(1,n)]
    assert sum(x != 0 for x in spectrum) == (n >> c)-1
    assert set(spectrum) <= {0, -n//2}
    return sum(counts.values())


if __name__ == "__main__":
    print(sum(check(m,c) for m in range(2,10) for c in range(m//2+1)),
          "eligible pairs across parameter choices")
