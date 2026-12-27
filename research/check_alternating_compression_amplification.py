#!/usr/bin/env python3
"""Finite arithmetic controls for alternating_compression_amplification.
No experiment here asserts an asymptotic complexity-class separation.
Run with Python 3.10+; no third-party packages.
"""
from fractions import Fraction as Q
from itertools import product, combinations


def dot(xs, ys):
    return sum((x * y for x, y in zip(xs, ys)), Q(0))


def weight_checks():
    total = 0
    for L in range(20):
        captured = sum((2**ell * Q(1, 2**(2*ell+1))
                        for ell in range(L+1)), Q(0))
        assert captured + Q(1, 2**(L+1)) == 1
        total += 1
    return total


def deterministic_checks():
    counts = 0
    weights = [Q(1, 2), Q(1, 8), Q(1, 8)]
    eta, delta = Q(1, 3), Q(1, 16)
    for bits in product((0, 1), repeat=9):
        rows = [bits[i:i+3] for i in (0, 3, 6)]
        v = [1] * 3
        for _ in range(20):
            j = dot(weights, v)
            if j <= delta:
                break
            nxt = [[x*y for x, y in zip(v, row)] for row in rows]
            candidates = [z for z in nxt if dot(weights, z) <= (1-eta)*j]
            if not candidates:
                assert all(any(x*y for x, y in zip(v, row)) for row in rows)
                break
            v = candidates[0]
            assert dot(weights, v) < j
        else:
            raise AssertionError("greedy process did not terminate")
        counts += 1
    # Every subset of an explicit 'fail only on j' portfolio is distinguishable.
    for m in range(1, 9):
        masks = {tuple(1 - ((s >> j) & 1) for j in range(m))
                 for s in range(1 << m)}
        assert len(masks) == 1 << m
    return counts


def rounded_checks():
    # Rounded probability products on all grid-valued two-program, two-round
    # true/empirical schedules satisfying the specified additive-error bound.
    eps = tau = Q(1, 4)
    grid = [Q(i, 4) for i in range(5)]
    close = [(x, y) for x in grid for y in grid if abs(x-y) <= eps]
    weights = (Q(1, 2), Q(1, 8))
    count = 0
    pairs = list(product(close, repeat=2))
    for schedule in product(pairs, repeat=2):
        exact = [Q(1), Q(1)]
        u = [Q(1), Q(1)]
        for i, round_choices in enumerate(schedule, start=1):
            true = [a for a, _ in round_choices]
            measured = [b for _, b in round_choices]
            previous = u
            u = [tau * ((old * new) // tau) for old, new in zip(previous, measured)]
            assert dot(weights, u) <= sum(w * a * v for w, a, v in zip(weights, previous, measured))
            exact = [old * new for old, new in zip(exact, true)]
            assert all(abs(x-y) <= 2*i*eps for x, y in zip(u, exact))
            assert abs(dot(weights, u)-dot(weights, exact)) <= 2*i*eps
            # The per-candidate inequality used for the stall reversal.
            assert dot(weights, true) >= dot(weights, u) - eps
        count += 1
    return count


def hidden_sign_checks():
    # The base transcript is determined by an arbitrary set of inspected
    # clause positions. Until it hits a replacement it is unchanged, even
    # for an adaptive algorithm. Check the upper bound for all such sets
    # and all fixed projected base outputs on a two-block example.
    m, B = 2, 3
    positions = tuple(product(range(m), range(B)))
    replacements = list(product(range(B), repeat=m))
    witnesses = list(product((0, 1), repeat=m))
    tests = 0
    for t in range(4):
        for probes in combinations(positions, t):
            for guess in witnesses:
                favorable = 0
                for rep in replacements:
                    hit = any(rep[j] == b for j, b in probes)
                    for w in witnesses:
                        favorable += hit or (w == guess)
                probability = Q(favorable, len(replacements)*len(witnesses))
                assert probability <= Q(t, B) + Q(1, 2**m)
                tests += 1
    return tests


if __name__ == "__main__":
    print("Prefix-weight identities:", weight_checks())
    print("Binary payoff matrices:", deterministic_checks())
    print("Rounded two-program histories:", rounded_checks())
    print("Hidden-sign probe controls:", hidden_sign_checks())
    print("All finite checks passed.")
