"""Finite checks for HC51. Run with Python 3.10 or newer and no dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def bit(x, i):
    return (x >> i) & 1


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length() - 1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def rho(table, n):
    d = 1 << n
    return rank(sum(bit(table, x ^ y) << y for y in range(d))
                for x in range(d))


def bit_linear(mask, x):
    return (mask & x).bit_count() % 2


def rank_examples():
    # All residuals g(x,w) on three bits, and both affine factors on two.
    count = tight = 0
    for g in range(256):
        r = rho(g, 3)
        for u, v in product(range(8), repeat=2):
            f = 0
            for x in range(4):
                w = bit_linear(u, x | 4) * bit_linear(v, x | 4)
                f |= bit(g, x | (w << 2)) << x
            s = rho(f, 2)
            assert s <= 2 * r
            tight += int(s == 2 * r and s > 0)
            count += 1
    print(f"Translation rank checks {count}, positive equalities {tight}")
    # Equality masks for two independent pairs have full product rank.
    for k, l in product((2, 4, 8), repeat=2):
        labels = list(product(range(k), range(l)))
        rows = [sum(int(x == a and y == b) << j
                    for j, (a, b) in enumerate(labels)) for x, y in labels]
        assert rank(rows) == k*l
    print("Independent equality matrices 9")


def test_family():
    # Each address is two bits. Include repeated signed coordinates, a
    # constant coordinate, nonuniform fiber sizes, and within-test repetitions.
    return [(z, bit(z, 0)*3, 2*(1-bit(z, 1))) for z in range(4)]


def trial_checks(q):
    t = len(q[0])
    for a in range(4):
        pools = [[z for z, row in enumerate(q) if row[i] == a]
                 for i in range(t)]
        total = sum(map(len, pools))
        largest = max(map(len, pools))
        size = 1 << (t-1).bit_length()
        chance = [F(len(pool), size * largest) for pool in pools]
        assert sum(chance) >= F(1, 2*t)
        for i, pool in enumerate(pools):
            for _ in pool:
                assert chance[i]/sum(chance)/len(pool) == F(1, total)
    # Two one-bit linear hashes separate pairs but not triples.
    # For all triples of distinct addresses use a third hash to cover
    # each test with one injective map, as in the manuscript.
    maps = [(1, 0), (0, 2), (1, 2)]
    for row in q:
        addrs = sorted(set(row))
        coeff = [sum(1 << (4*j+bit_linear(u, a)+2*bit_linear(v, a))
                     for j, (u, v) in enumerate(maps)) for a in addrs]
        assert rank(coeff) == len(addrs)
    print("Uniform incidence pools 4, independent tape checks 4")


def accepted(bits):
    x, y, z = bits
    return (x or y) and (not z or x)  # A fixed CNF.


def probability(assignment, probs):
    return prod(p if bit(assignment, i) else 1-p
                for i, p in enumerate(probs))


def votes(q):
    val = []
    for assignment in range(16):
        val.append(F(sum(accepted([bit(assignment, a) for a in row])
                         for row in q), len(q)))
    assert max(val) == 1
    incidences = [a for row in q for a in row]
    totals = Counter(incidences)
    scores = []
    for votes in range(1 << len(incidences)):
        ones = Counter(a for i, a in enumerate(incidences) if bit(votes, i))
        p = [F(ones[a], totals[a]) for a in range(4)]
        phi = sum(val[w]*probability(w, p) for w in range(16))
        assert phi <= max(val)
        mass = []
        for z, row in enumerate(q):
            b = [bit(votes, 3*z+i) for i in range(3)]
            answers = dict(zip(row, b))
            if accepted(b) and all(answers[a] == x for a, x in zip(row, b)):
                mass.append(prod(p[a] if x else 1-p[a]
                                 for a, x in answers.items()))
        assert phi >= sum(mass, F(0))/len(q)
        if mass:
            # Exponentiate the arithmetic/geometric mean inequality.
            assert (phi*len(q)/len(mass))**len(mass) >= prod(mass)
        scores.append(phi)
    flips = 0
    for v, score in enumerate(scores):
        for i in range(len(incidences)):
            if not bit(v, i):
                assert abs(score-scores[v ^ (1 << i)]) <= F(1, len(q))
                flips += 1
    print(f"Vote tables {len(scores)}, single-entry corrections {flips}")
    checks = 0
    for target in range(16):
        if val[target] != 1:
            continue
        for predictor in range(16):
            errors = sum(bit(target ^ predictor, a) for a in incidences)
            w = F(errors, len(incidences))
            expected = sum(val[predictor ^ flips]*probability(flips, [w]*4)
                           for flips in range(16))
            assert expected**len(q) >= w**errors*(1-w)**(len(incidences)-errors)
            checks += 1
    print(f"Reverse entropy checks {checks}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions execute.")
    q = test_family()
    trial_checks(q)
    votes(q)
    rank_examples()
    print("All finite checks passed. Hypothesis H is open.")


if __name__ == "__main__":
    main()
