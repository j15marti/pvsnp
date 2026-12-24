"""Finite controls for limited_exclusion.md. Python 3.10+, no packages."""
from itertools import product, combinations_with_replacement
from fractions import Fraction
from collections import defaultdict


def admissible_via_changes(edges, span):
    sites = [x for pair in edges for x in pair]
    good = set()
    for raw in product((0, 1), repeat=len(sites)):
        readings = defaultdict(set)
        for x, bit in zip(sites, raw):
            readings[x].add(bit)
        changed = [x for x, bits in readings.items() if len(bits) == 2]
        if not changed or max(changed) - min(changed) <= span:
            good.add(tuple(a ^ b for a, b in zip(raw[::2], raw[1::2])))
    return good


def residual_space(edges, span, start):
    vertices = sorted({x for pair in edges for x in pair if not start <= x <= start+span})
    labels = set()
    for values in product((0, 1), repeat=len(vertices)):
        f = dict(zip(vertices, values))
        allowed = [(f[a] ^ f[b],) if a in f and b in f else (0, 1) for a, b in edges]
        labels.update(product(*allowed))
    # Independent component count including isolated vertices, loops and repeats.
    components = [{v} for v in vertices]
    kept = 0
    for a, b in edges:
        if a in vertices and b in vertices:
            kept += 1
            touched = [c for c in components if a in c or b in c]
            components = [c for c in components if c not in touched] + [set.union(*touched)]
    mu = kept - len(vertices) + len(components)
    assert len(labels) == 2**(len(edges)-mu)
    return labels


def graphs():
    checks = 0
    for p in range(1, 5):
        choices = list(combinations_with_replacement((0, 1, 4, 8), 2))
        for edges in combinations_with_replacement(choices, p):
            for span in (0, 1, 4):
                sites = {x for pair in edges for x in pair}
                spaces = [residual_space(edges, span, x) for x in sites]
                good = admissible_via_changes(edges, span)
                assert good == set.union(*spaces)
                if sum(map(len, spaces)) < 2**p:
                    assert len(good) < 2**p
                checks += 1
    example = [(10, 11), (11, 10), (200, 201), (201, 200)]
    bad = set(product((0, 1), repeat=4)) - admissible_via_changes(example, 70)
    assert bad == {tuple(map(int, t)) for t in ("0101", "0110", "1001", "1010")}
    many = [(1000*i, 1000*i+1) for i in range(5) for _ in range(2)]
    spaces = [residual_space(many, 190, x) for x in {v for e in many for v in e}]
    assert sum(map(len, spaces)) == 10*2**6
    assert len(set.union(*spaces)) == 6*2**5
    assert len(admissible_via_changes([(2*i, 2*i+1) for i in range(5)], 0)) == 32
    return checks


def selector():
    # All raw feasible relations X(a,c) on two-bit words.
    changes = checks = 0
    words = range(4)
    for relation in range(1 << 16):
        fibers = [[a for a in words if relation >> (4*c+a) & 1] for c in words]
        for s in words:
            masks = [c for c in words if len({a & s for a in fibers[c]}) == 2**s.bit_count()]
            if not masks:
                continue
            c = min(masks)
            changes += int(len(masks) > 1)
            for truth in words:
                keep = s & ~(c ^ truth)
                assert (c ^ truth) & keep == 0
                assert len({a & keep for a in fibers[c]}) == 2**keep.bit_count()
            checks += 1
    assert changes
    # Purely marginal conclusions need not be centered at (0,0).
    x, y = {(a, 1) for a in words}, {(0, b) for b in words}
    assert (0, 0) not in x and (0, 0) in y
    assert {a for a, _ in x} == {b for _, b in y} == set(words)
    assert all({a ^ b for a, b in z} == set(words) for z in (x, y))
    return checks


def agreement():
    count = 0
    for groups, h in ((1, 5), (2, 3), (3, 2), (2, 4)):
        q = h * groups
        missing = 0
        for s in range(1 << q):
            # The chosen c may depend on s and arbitrary fixed address data.
            c = ((s * 129) ^ (s >> 1) ^ 25) % (1 << q)
            for b in range(1 << q):
                good = s & ~(c ^ b)
                missing += any((good >> (j*h)) & ((1 << h)-1) == 0 for j in range(groups))
                count += 1
        assert Fraction(missing, 4**q) == 1-(1-Fraction(3, 4)**h)**groups
    return count


def adaptive():
    # All two-probe binary trees with both frozen matrices full rank on each path.
    def ev(row, x, y):
        u, v, d = row
        return ((x & u).bit_count() ^ (y & v).bit_count() ^ d) & 1

    checks = 0
    rows = list(product(range(1, 4), range(1, 4), (0, 1)))
    for root in rows:
        next_rows = [row for row in rows if row[0] != root[0] and row[1] != root[1]]
        for child in product(next_rows, repeat=2):
            def path(x, y):
                bit = ev(root, x, y)
                return 2*bit+ev(child[bit], x, y)

            for fixed in range(4):
                assert {path(x, fixed) for x in range(4)} == set(range(4))
                assert {path(fixed, y) for y in range(4)} == set(range(4))
                checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for check in (graphs, selector, agreement, adaptive):
        print(check.__name__, check())
