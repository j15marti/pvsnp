"""Finite controls for yes_kernel.md. Run with Python 3 and assertions enabled."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def clause_mask(clause):
    # For two variables, bit i records whether assignment i satisfies the slot.
    return sum(1 << i for i in range(4)
               if any(((i >> a) & 1) == s for a, s in clause))


def opposite(left, right):
    a, sign = left[0]
    return left == ((a, sign),) * 3 and right == ((a, sign ^ 1),) * 3


def check_pair():
    symbols = tuple(product(range(2), repeat=2))
    slots = list(product(symbols, repeat=3))
    zeroes = 0
    for left, right in product(slots, repeat=2):
        unsat = not (clause_mask(left) & clause_mask(right))
        assert unsat == opposite(left, right)
        zeroes += unsat
    assert zeroes == len(symbols)
    print(f"Two-slot formulas: {len(slots)**2}, opposite units: {zeroes}")


def check_signs():
    counts = Counter()
    possibilities = Counter()
    keys = set()
    exceptional = 0
    for addresses in product(range(2), repeat=9):
        same = [len(set(addresses[t:t+3])) == 1 for t in (0, 3, 6)]
        n_units = sum(same)
        for anchor_sign in range(2):
            surviving = []
            for signs in product(range(2), repeat=8):
                literals = tuple(zip(addresses, (anchor_sign,) + signs))
                slots = tuple(literals[t:t+3] for t in (0, 3, 6))
                truth = [clause_mask(slot) for slot in slots]
                if 15 in truth or (truth[0] & truth[1] & truth[2]):
                    continue
                surviving.append((slots, signs))
            counts[len(surviving)] += 1
            if len(set(addresses)) == 1:
                assert len(surviving) <= 3
            elif n_units != 2:
                assert len(surviving) <= 2
            elif len(surviving) > 2:
                a, b = [i for i in range(3) if same[i]]
                assert addresses[3*a] == addresses[3*b]
                c = 3 - a - b
                for slots, signs in surviving:
                    assert opposite(slots[a], slots[b])
                    key = (a, b, slots[a][0], slots[c])
                    assert key not in keys
                    keys.add(key)
                    exceptional += 1
            for size in range(1, len(surviving) + 1):
                for sub in combinations(surviving, size):
                    if size % 2 or any(sum(row[1][i] for row in sub) % 2
                                       for i in range(8)):
                        continue
                    assert size == 4 and n_units == 2
                    possibilities[size] += 1
    print(f"Three-slot formulas: {sum(counts.values()) * 256}")
    print(f"Anchored sign fibers by size: {dict(sorted(counts.items()))}")
    print(f"Nonempty zero-moment subsets by size: {dict(possibilities)}")
    print(f"Exceptional settings with distinct pivot keys: {exceptional}")


def check_moments():
    active = {m: [i for i in range(8) if (m >> i) & 1] for m in range(1, 256)}
    count = 0
    for rows, cols in product(active.values(), repeat=2):
        d = max(len(rows), len(cols))
        bits = {(rows[i % len(rows)], cols[i % len(cols)]) for i in range(d)}
        assert len(bits) == d <= 8
        assert {r for r, _ in bits} == set(rows)
        assert {c for _, c in bits} == set(cols)
        count += 1
    # Each of the two zeta transforms uses this invertible matrix.
    basis = {}
    for mask in active:
        v = sum(1 << (s - 1) for s in active if (s & mask) == mask)
        while v:
            i = v.bit_length() - 1
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    assert len(basis) == 255
    print(f"Address test monomials at b=8: {count}, zeta rank: {len(basis)}")


def check_probability_bound():
    b = 128
    q = 2**b
    k = 8*b
    h = Fraction((k+1)**4, q**2)
    assert h < Fraction(1, 2)
    error = (h**4 / (q * (1-h))
             + Fraction(k*k, q**4) * h**2 / (1-h)
             + Fraction(2**9 * k**3 * (3*k+2)**2, q**8))
    coarse = (Fraction(2*(k+1)**16, q*q)
              + Fraction(2*k*k*(k+1)**8, q)
              + Fraction(2**9*k**3*(3*k+2)**2, q))
    assert error * q**7 <= coarse < Fraction(1, 64)
    print("Probability comparison at b=128: passed in exact rational arithmetic")


def check_boundary_example():
    symbols = tuple(product(range(2), repeat=2))
    total = 0
    for x, y in product(symbols, repeat=2):
        nx, ny = (x[0], x[1] ^ 1), (y[0], y[1] ^ 1)
        slots = ((x,)*3, (y,)*3, (nx, ny, ny))
        assert not (clause_mask(slots[0]) & clause_mask(slots[1])
                    & clause_mask(slots[2]))
        if x[0] != y[0]:
            assert not any(opposite(a, b) for a, b in combinations(slots, 2))
            total += 1
    print(f"Two-variable boundary settings without an opposite pair: {total}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check_pair()
    check_signs()
    check_moments()
    check_probability_bound()
    check_boundary_example()
