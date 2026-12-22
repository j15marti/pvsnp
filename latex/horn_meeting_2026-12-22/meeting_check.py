"""Finite cut substitution on a binary three-cell periodic model.

Each scalar wire expands to a pair of one-hot record bits. Compare all cuts
of five time steps, all elementary rules, all initial rows and both signs.
The semantic check is deliberately separate from the structural substitution.
"""
from itertools import product

ROWS = tuple(product((0, 1), repeat=3))
CUTS = range(1, 5)


def step(rule, row):
    return tuple((rule >> (4 * row[j - 1] + 2 * row[j] + row[(j + 1) % 3])) & 1
                 for j in range(3))


def check_map(a, d):
    wires = [('w', t, j) for t in range(6) for j in range(6)]
    free = [('r', a, j) for j in range(6)]
    tree = [('c', a, j) for j in range(11)]
    image = {w: w for w in wires}
    image.update({v: ('w', a, v[2]) for v in free})
    image.update({v: ('c', d, v[2]) for v in tree})
    assert max(list(image.values()).count(x) for x in set(image.values())) == 2
    for j, x in enumerate(free):
        assert image[x] == image['w', a, j]
        assert image['c', a, j] == ('c', d, j)
    for t, j in product(range(1, 6), range(6)):
        source = ('r' if t - 1 == a else 'w', t - 1, j)
        target = ('r' if t - 1 == d else 'w', t - 1, j)
        assert image[source] == ('w', t - 1, j)
        assert target == image[source] or target == ('r', d, j)


def main():
    for a, d in product(CUTS, repeat=2):
        check_map(a, d)
    claims = 0
    for rule in range(256):
        update = {r: step(rule, r) for r in ROWS}
        for start in ROWS:
            rows = [start]
            for _ in range(5):
                rows.append(update[rows[-1]])
            for cut in CUTS:
                for bit in (0, 1):
                    witnesses = []
                    for candidate in ROWS:
                        suffix = candidate
                        for _ in range(5 - cut):
                            suffix = update[suffix]
                        if candidate == rows[cut] and suffix[1] != bit:
                            witnesses.append(candidate)
                    assert len(witnesses) == int(rows[5][1] != bit)
                    claims += 1
    print(f"16 directed cut maps, {claims} exact meeting claims over all 256 rules")


if __name__ == "__main__":
    main()
