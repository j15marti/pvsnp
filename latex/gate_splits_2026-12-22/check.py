"""Finite checks for Splits.tex. Python 3 standard library."""
from itertools import product, combinations
from collections import Counter


def assignments(n):
    return list(product((0, 1), repeat=n))


def recombine(target, variables, path):
    if not variables:
        return target | path
    v = variables[0]
    left = recombine(target, variables[1:], path | {v})
    right = recombine(target, variables[1:], path | {-v})
    if v in target:
        parent = left
    elif -v in target:
        parent = right
    else:
        assert v in left and -v in right
        parent = (left - {v}) | (right - {-v})
    assert parent == target | path
    return parent


def clauses():
    count = 0
    for n in range(1, 6):
        variables = tuple(range(1, n + 1))
        lits = variables + tuple(-v for v in variables)
        for signs in assignments(2*n):
            target = {v for v, bit in zip(lits, signs) if bit}
            for size in range(n+1):
                for cut in combinations(variables, size):
                    assert recombine(target, cut, set()) == target
                    count += 1
    return count


def route():
    count = 0
    for ranks in product(range(3), repeat=5):
        records = sorted((r, i) for i, r in enumerate(ranks))
        directory = [(k, 3*i+1) for i, k in enumerate(records)]
        requests = []
        for rank, i in records:
            for key in reversed(records):
                if key[0] < rank:
                    for _ in range(1 + i % 2):
                        requests.append((key, len(requests)))
        filled = []
        j = 0
        for key, slot in sorted(requests):
            while directory[j][0] < key:
                j += 1
            assert directory[j][0] == key
            filled.append((slot, directory[j][1]))
        assert [idx for _, idx in sorted(filled)] == [
            dict(directory)[key] for key, _ in requests]
        count += len(requests)
    return count


def extension(z, point, p):
    total = 0
    for i, val in enumerate(z):
        factor = val
        for j, x in enumerate(point):
            factor *= x if (i >> j) & 1 else 1-x
        total += factor
    return total % p


def fiber_check():
    # N=8. A Boolean projection or one field evaluation, or an empty list.
    profiles = [('00', lambda z: (), 0)]
    for i in range(8):
        profiles.append(('01'+format(i, '03b'), lambda z, i=i: (z[i],), 1))
    for i, point in enumerate(((2,2,2),(2,1,0),(1,2,2),(0,0,2))):
        profiles.append(('10'+format(i, '02b'),
                         lambda z, y=point: (extension(z, y, 3),), 2))
    profiles.append(('11', lambda z: (extension(z, (9,9,9), 17),), 5))
    assert not any(a.startswith(b) for a, _, _ in profiles
                   for b, _, _ in profiles if a != b)
    zs = assignments(8)
    possible = set(zs)
    for code, answer, length in profiles:
        counts = Counter(answer(z) for z in zs)
        threshold = 2**(8-len(code)-length)
        possible &= {z for z in zs if counts[answer(z)] >= threshold}
    assert 0 < len(possible) < len(zs)
    first = min(possible)
    actual = (1, 0, 0, 1, 0, 1, 0, 1)
    other = tuple(x ^ y for x, y in zip(first, actual))
    for _, answer, _ in profiles:
        changed = next(z for z in zs if z != first and answer(z) == answer(first))
        assert tuple(x ^ y for x, y in zip(changed, other)) != actual
    return len(profiles), len(possible)


def linearity():
    count = 0
    for p in (2, 3, 5):
        for a in assignments(4):
            for b in assignments(4):
                for y in product(range(p), repeat=3):
                    first = extension(a, y[:2], p)*(1-y[2])
                    second = extension(b, y[:2], p)*y[2]
                    assert extension(a+b, y, p) == (first+second) % p
                    count += 1
    return count


if __name__ == '__main__':
    print("Clause and cut pairs:", clauses())
    print("Routed reference slots:", route())
    lists, shares = fiber_check()
    print("Toy request lists:", lists)
    print("Shares meeting all toy thresholds:", shares)
    print("Multilinear decompositions:", linearity())
    print("Finite checks only. No conclusion on the asymptotic premise.")
