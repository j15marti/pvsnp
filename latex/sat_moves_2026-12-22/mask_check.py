"""Exact finite checks for noisy mask measurements on a punctured 3-chart.

Run python3 mask_check.py with assertions enabled.  Coordinates and masks use
the polynomial basis 1,X of GF(4), where X^2 = X + 1.  A word is a bitset
of its negative signs.  Prediction outside its separate support is zero.
"""
from itertools import combinations, product


Q = 4
FIELD = range(Q)


def mul(a, b):
    raw = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
    return raw ^ (7 if raw & 4 else 0)


def dot(a, t):
    return mul(a[0], t[0]) ^ mul(a[1], t[1]) ^ mul(a[2], t[2])


def sign_bit(value, mask):
    return (value & mask).bit_count() & 1


POINTS = tuple(t for t in product(FIELD, repeat=3) if any(t))
M = len(POINTS)
N = M * Q
FULL = (1 << N) - 1


def encode(function):
    return sum(sign_bit(function(t), u) << (i * Q + u)
               for i, t in enumerate(POINTS) for u in FIELD)


def support(test):
    return sum(int(test(t, u)) << (i * Q + u)
               for i, t in enumerate(POINTS) for u in FIELD)


def check_lists():
    words = [encode(lambda t: a[0] ^ dot(a[1:], t))
             for a in product(FIELD, repeat=4)]
    assert len(set(words)) == Q ** 4
    pairs = saturated_pairs = 0
    for left, right in combinations(words, 2):
        # Hadamard orthogonality leaves exactly the fraction of equal symbols.
        raw = N - 2 * (left ^ right).bit_count()
        assert 0 <= raw * M <= N * Q ** 2
        saturated_pairs += raw * M == N * Q ** 2
        pairs += 1
    assert saturated_pairs > 0
    print(f"GF(4) punctured chart, {len(words)} affine words, {pairs} pairs, "
          f"{saturated_pairs} attaining tau=16/63")

    fixed = [
        support(lambda t, u: u == 0),
        support(lambda t, u: t[0] == 1),
        support(lambda t, u: t[0] == 1 or (t == (2, 0, 0) and u == 0)),
        support(lambda t, u: sign_bit(t[0], u) == 0),
        support(lambda t, u: t[1] != u and t[0] != 2),
        support(lambda t, u: (t[0] ^ mul(t[1], u) ^ t[2]) != 0),
    ]
    noise = support(lambda t, u: t[1] == 1 and u == (t[2] ^ 2))
    experiments = [(0, 0)]
    for index, word in enumerate(words):
        other = words[(index + 77) % len(words)]
        third = words[(index + 111) % len(words)]
        majority = (word & other) | (word & third) | (other & third)
        experiments.extend([(word, FULL), (word, FULL ^ (word ^ other)),
                            (majority, FULL), (word ^ noise, FULL)])
        for active in fixed:
            experiments.extend([(word, active), (word ^ noise, active)])

    checked = nonpositive = multi = exact_multi = 0
    for guesses, active in experiments:
        count = active.bit_count()
        scores = [count - 2 * ((guesses ^ w) & active).bit_count() for w in words]
        if not count:
            assert max(scores) == 0
            continue
        # All distinct positive scores suffice, since L changes only there.
        for threshold in set(scores):
            if threshold <= 0:
                continue
            length = sum(score >= threshold for score in scores)
            # beta=count/N, s=threshold/N, tau=Q^2/M.  No rounding.
            denominator = threshold ** 2 * M - count * N * Q ** 2
            if denominator <= 0:
                nonpositive += 1
                continue
            lhs = length * denominator
            rhs = count * N * (M - Q ** 2)
            assert lhs <= rhs
            checked += 1
            multi += length >= 2
            exact_multi += length >= 2 and lhs == rhs
    assert checked and nonpositive and exact_multi
    print(f"{len(experiments)} ternary predictors, {checked} positive-denominator "
          f"thresholds ({multi} multilists, {exact_multi} tight), "
          f"{nonpositive} nonpositive thresholds excluded")


def check_blind_masks():
    # Every Y=t_1-1 codeword measurement on Y=0 is zero.  Distinct affine
    # words cY therefore agree on this entire support at beta=tau.
    affine = support(lambda t, u: t[0] == 1)
    hidden = [encode(lambda t: mul(c, t[0] ^ 1)) for c in FIELD]
    assert len(set(hidden)) == Q and all(not (word & affine) for word in hidden)
    assert affine.bit_count() * M == Q ** 2 * N
    # With a single additional sample, at least one word attains s=beta>tau.
    enlarged = affine | ((FULL ^ affine) & -(FULL ^ affine))
    assert enlarged.bit_count() * M > Q ** 2 * N
    assert sum(not (word & enlarged) for word in hidden) >= 1
    # A nonzero monomial vanishes identically if one factor is zero.
    monomial = encode(lambda t: mul(t[0], t[1]))
    blind = support(lambda t, u: t[0] == 0 or t[1] == 0)
    assert monomial and not (monomial & blind)
    assert blind.bit_count() == Q * (M - Q * (Q - 1) ** 2)
    print(f"Affine blind mask {affine.bit_count()}/{N} at tau, "
          f"nonzero degree-two monomial masked on {blind.bit_count()}/{N}")


def check_chart_variance():
    # For a scalar target x enumerate all 1-by-3 chart matrices.  Collinear
    # nonzero directions need not be independent.  Test the variance bound
    # by exact integer moments for every ternary function on GF(4).
    matrices = tuple(product(FIELD, repeat=3))
    count = len(matrices)
    tests = 0
    for x in FIELD:
        rows = [[x ^ dot(a, t) for t in POINTS] for a in matrices]
        for f in product((-1, 0, 1), repeat=Q):
            totals = [sum(f[z] for z in row) for row in rows]
            assert Q * sum(totals) == M * count * sum(f)
            numerator = sum((s * Q - M * sum(f)) ** 2 for s in totals)
            second = sum(v ** 2 for v in f)
            # Var(chart mean) <= (Q-1) E[f^2] / M.
            assert numerator <= count * M * Q * (Q - 1) * second
            tests += 1
    print(f"{tests} scalar mean and variance tests over all {count} chart matrices")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    check_lists()
    check_blind_masks()
    check_chart_variance()


if __name__ == "__main__":
    main()
