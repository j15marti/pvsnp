"""Truth-table checks of path interpolation across four blocks.

Parent boundary bits and projected nonpivot disjunctions range independently.
The checks do not test succinct generation of a whole interpolant sequence.
"""
from itertools import product

BITS = (False, True)
BLOCKS = range(1, 5)
INTERVALS = tuple((l, r) for l in BLOCKS for r in BLOCKS if l <= r)


def combine(interval, cut, value, positive, negative):
    l, r = interval
    if l > cut:
        return positive and negative
    if r <= cut:
        return positive or negative
    return negative if value else positive


def check_resolution():
    tested = enabled = 0
    for interval, j in product(INTERVALS, BLOCKS):
        l, r = interval
        local = l <= j <= r
        for a, b, c, d, value, u, v in product(BITS, repeat=7):
            # Positive parent a -> c, negative parent b -> d.
            tested += 1
            pos = (local and value) or u or not a or c
            neg = (local and not value) or v or not b or d
            entry = combine(interval, j - 1, value, a, b)
            exit_bit = combine(interval, j, value, c, d)
            if pos and neg:
                enabled += 1
                assert u or v or not entry or exit_bit
    return tested, enabled


def check_axioms():
    """All set clauses on two variables, including tautologies and empty clauses."""
    tested = 0
    for k, spans in product(BLOCKS, product(INTERVALS, repeat=2)):
        # Each literal is represented by its variable index and satisfying bit.
        literals = [(i, b) for i, (l, r) in enumerate(spans) if l <= k <= r
                    for b in BITS]
        for mask in product(BITS, repeat=len(literals)):
            clause = [lit for lit, use in zip(literals, mask) if use]
            for values in product(BITS, repeat=2):
                satisfied = any(values[i] == b for i, b in clause)
                for j in BLOCKS:
                    entry = j - 1 < k
                    exit_bit = j < k
                    projected = any(values[i] == b and spans[i][0] <= j <= spans[i][1]
                                    for i, b in clause)
                    # Only block k may assume this axiom.
                    assert (j == k and not satisfied) or projected or not entry or exit_bit
                    tested += 1
    return tested


def check_endpoints():
    tested = 0
    for k in BLOCKS:
        assert 0 < k and not (len(BLOCKS) < k)
        tested += 1
    for interval, value in product(INTERVALS, BITS):
        assert combine(interval, 0, value, True, True)
        assert not combine(interval, len(BLOCKS), value, False, False)
        tested += 1
    return tested


def main():
    tests, enabled = check_resolution()
    axioms = check_axioms()
    endpoints = check_endpoints()
    print(f"4 blocks, {tests} interpolation cases ({enabled} with both parent "
          f"implications true), {axioms} axiom cases, {endpoints} endpoint pairs")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions by running without -O")
    main()
