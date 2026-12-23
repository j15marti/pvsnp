"""Finite checks for U3706. Run python3 research/check_overwrite_cube.py."""
from itertools import product


def main():
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled")
    cases = 0
    for n in range(2, 8):
        for b in (0, 1):
            errors = [0] * (n + 1)
            for x, y, a in product(range(1 << n), range(1 << n), range(2)):
                shifted = x ^ (1 << b)
                target = b ^ (a & (shifted & y).bit_count())
                pred = b
                for s in range(n + 1):
                    errors[s] += pred != target
                    if s < n:
                        pred ^= a & (shifted >> s) & (y >> s)
                cases += 1
            assert errors == [(2**(2*n) - 2**(n+s)) // 2 for s in range(n+1)]
    weights = []
    for mask in range(128):
        bits = [(mask >> i) & 1 for i in range(7)]
        weight = 0
        for a, x, y in product(range(2), repeat=3):
            terms = (1, a, x, y, a*x, a*y, x*y)
            pred = sum(c*t for c, t in zip(bits, terms)) % 2
            weight += pred ^ (a*x*y)
        weights.append(weight)
    assert all(w % 2 for w in weights) and min(weights) == 1
    assert weights.count(1) == 8
    rows = list(product(range(2), repeat=3))
    for signs in rows:
        assert sum(not any(x ^ s for x, s in zip(row, signs)) for row in rows) == 1
    for row in rows:
        assert sum(any(x ^ s for x, s in zip(row, signs)) for signs in rows) == 7
    print(cases, "inputs, 128 quadratic readouts and 8 clauses passed")


if __name__ == "__main__":
    main()
