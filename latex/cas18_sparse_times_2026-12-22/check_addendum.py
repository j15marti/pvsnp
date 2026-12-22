"""Exhaustive finite checks for the exact-one gadgets and tree bounds."""
from itertools import product
from math import comb
from random import Random


def exact_one(values):
    return sum(values) == 1


def verify_gates():
    zero_models = []
    for f, a, b, c, zero, e in product(range(2), repeat=6):
        if all(map(exact_one, [(f, a, b), (f, a, c), (f, b, c), (f, zero, e)])):
            zero_models.append((f, a, b, c, zero, e))
    assert zero_models == [(1, 0, 0, 0, 0, 0)]
    tested = 0
    for x, y in product(range(2), repeat=2):
        models = []
        for z, a, b, c, d, p in product(range(2), repeat=6):
            constraints = [(a, b, p), (c, d, 1-p), (c, d, 1-x),
                           (b, d, 1-y), (d, 1-z, 0)]
            if all(map(exact_one, constraints)):
                models.append((z, (a, b, c, d)))
            tested += 1
        assert models == [(x & y, tuple(int(i == 2*x+y) for i in range(4)))]
    for size in range(2, 7):
        valid = []
        for ports in product(range(2), repeat=size):
            if all(exact_one((ports[(i+1) % size], 1-port, 0))
                   for i, port in enumerate(ports)):
                valid.append(ports)
        assert valid == [(0,)*size, (1,)*size]
    print("Unique zero gadget, AND cases:", tested, "copy cycles: 5")


def verify_budget():
    rng = Random(1804)
    for _ in range(250):
        depth = rng.randrange(1, 11)
        block = [rng.randrange(3) for _ in range(depth)]
        rank = [rng.randrange(depth) for _ in range(depth)]

        def precedes(j, i):
            return j > i and block[j] == block[i] and rank[j] < rank[i]

        weights = [0]*depth
        for i in reversed(range(depth)):
            weights[i] = 1 + sum(weights[j] for j in range(i+1, depth)
                                 if precedes(j, i))
        by_subsequence = 0
        for selected in product(range(2), repeat=depth):
            path = [i for i, bit in enumerate(selected) if bit]
            by_subsequence += all(precedes(j, i) for i, j in zip(path, path[1:]))
        assert by_subsequence == 1 + sum(weights)
    assert 1 + 20*(2**5-1) == 621
    assert sum(comb(100, j) for j in range(6)) == 79375496
    print("Exact dependency subsequence counts: 250")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    verify_gates()
    verify_budget()
