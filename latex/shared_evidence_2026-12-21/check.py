"""Finite tests for Anchors.tex. Use Python 3.10+ without -O."""
from collections import Counter
from itertools import product, combinations
from math import comb, isqrt
from random import Random

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
counts = Counter()
rng = Random(3523)


def pages(walk):
    n = len(walk)
    edge_sets = [set((i, i+1) for i in range(n-1)), set(), set()]
    latest = {}
    for j, c in enumerate(walk):
        for u in range(c-1, c+2):
            i = latest.get(u)
            if i is not None:
                assert i == max(r for r in range(j) if abs(walk[r]-u) <= 1)
                if i+1 < j:
                    assert walk[i] == c
                    sign = 1 if walk[i+1] > c else -1
                    assert all(sign*(walk[r]-c) > 0 for r in range(i+1, j))
                    edge_sets[1 if sign == 1 else 2].add((i, j))
                    counts["nonadjacent providers"] += 1
            latest[u] = j
    for edges in edge_sets:
        assert len({a for a, _ in edges}) == len(edges)
        assert len({b for _, b in edges}) == len(edges)
        assert not any(a < c < b < d for a, b in edges for c, d in edges)
    counts["unit-speed walks"] += 1
    return set.union(*edge_sets)


def cones(n, edges):
    parents = [set() for _ in range(n)]
    for a, b in edges:
        parents[b].add(a)
    for k in range(n+1):
        found = False
        for z in combinations(range(n), k):
            cut = set(z)
            active = []
            for i in range(n):
                if i in cut:
                    active.append(set())
                else:
                    active.append({i}.union(*(active[p] for p in parents[i])))
            if max(map(len, active)) <= (n+2)//3:
                found = True
                break
        if found:
            break
    assert found
    for i in range(n):
        # Expand even a deleted target, stop at each inherited predecessor.
        used = {i}.union(*(active[p] for p in parents[i]))
        assert all(parents[j] <= used | cut for j in used)
        assert len(used) <= 1 + len(parents[i])*((n+2)//3)
        counts["verified boundary closures"] += 1


def check_graph():
    for moves in product((-1, 0, 1), repeat=8):
        walk = [0]
        for x in moves:
            walk.append(walk[-1]+x)
        edge_set = pages(walk)
        cones(9, edge_set)
    for _ in range(300):
        edges = set()
        for _ in range(3):
            walk = [0]
            for _ in range(11):
                walk.append(walk[-1]+rng.choice((-1, 0, 1)))
            edges |= pages(walk)
        cones(12, edges)


def check_providers():
    # Check the provider and exclusion clauses for windows with signed positions.
    for moves in product((-1, 0, 1), repeat=6):
        centers = [0]
        for delta in moves:
            centers.append(centers[-1]+delta)
        for time, center in enumerate(centers):
            for cell in (center-1, center, center+1):
                past = [j for j in range(time) if abs(centers[j]-cell) <= 1]
                valid = [j for j in range(-1, time)
                         if (j == -1 or abs(centers[j]-cell) <= 1)
                         and all(abs(centers[h]-cell) > 1 for h in range(j+1, time))]
                assert valid == [max(past, default=-1)]
                counts["unique provider tests"] += 1


def options(i):
    return ([('not', j) for j in range(i)] +
            [(op, a, b) for op in ('and', 'or')
             for a in range(i) for b in range(i)])


def check_masks():
    for a, b, g, h in product(range(2), range(2), options(2), options(3)):
        gates = [('input', a), ('input', b), g, h]
        values = [a, b]
        for op, *args in gates[2:]:
            xs = [values[i] for i in args]
            values.append(1-xs[0] if op == 'not' else int((any if op == 'or' else all)(xs)))
        true = sum(1 << (2*i+bit) for i, bit in enumerate(values))
        leaves = true & 15
        # Each child mask is tested separately using the same inherited set.
        def supported(bits):
            ans = leaves
            for i in (2, 3):
                op, *pins = gates[i]
                for sign in (0, 1):
                    children = [bits >> (2*j+(1-sign if op == 'not' else sign)) & 1
                                for j in pins]
                    if (any if (op == 'or') == bool(sign) else all)(children):
                        ans |= 1 << (2*i+sign)
            return ans
        lut = [supported(x | leaves) for x in range(256)]
        small = [x for x in range(1, 256) if x.bit_count() <= 2]
        for parent in range(1, 256):
            proved = 0
            for child in small:
                if child & ~lut[child | parent] == 0:
                    proved |= child
                counts["parent and child mask pairs"] += 1
            if parent & ~proved == 0:
                assert parent & ~true == 0
            # A bogus 'accept any inherited target' rule would even certify
            # the wrong sign of an input by making it the sole parent mark.
            false_input = 1 << (1-a)
            if parent == false_input:
                assert parent & false_input and not proved & false_input
                counts["self-discharge negative controls"] += 1


def check_intervals():
    # Every needed transition time is checked from an earlier available row.
    def verify(left, span, h, level, prior):
        assert left in prior
        gap = span//h
        right = [left+(u+1)*gap for u in range(h)]
        if level == 1:
            assert gap == 1
            assert all(t-1 in prior or t-1 in right for t in right)
            counts["bottom intervals"] += 1
        else:
            for end in right:
                verify(end-gap, gap, h, level-1, prior | set(right))
    for arity in (2, 3, 5, 8):
        for level in range(1, 6):
            verify(0, arity**level, arity, level, {0})


def check_advice():
    for length in (8, 12, 16):
        radius = length//8
        assert (1 << (length//4))*sum(comb(length, j) for j in range(radius+1)) < (1 << length)
        for _ in range(320):
            vectors = [rng.randrange(1 << length) for _ in range(1 << (length//4))]
            u = next(w for w in range(1 << length)
                     if all((w ^ v).bit_count() > radius for v in vectors))
            errors = [sum(1 << j for j in subset) for i in range(radius+1)
                      for subset in combinations(range(length), i)]
            covered = {v ^ e for v in vectors for e in errors}
            assert u not in covered and all(w in covered for w in range(u))
            for v in vectors:
                assert sum(((v ^ u) >> j) & 1 for j in range(length)) > length/8
                counts["advice error fractions"] += 1
            counts["first uncovered vectors"] += 1


def check_clocks():
    for k in range(1, 10001):
        K = isqrt(k)
        if k >= 16:
            assert 4*K <= k
        counts["clock comparisons"] += 1
    for q in (16, 19, 32, 128, 65536):
        v = 4*isqrt(3 if q < 65536 else 4)*q*1024
        for b in range(5, 25):
            for den in (2, 3, 8, 32):
                ell = v//(4*den)
                assert (16*den+1)*(ell-1) > v+b
                assert 1+2*(v+b)-ell < 2*v+3*b-ell
                counts["oracle communication budgets"] += 1


if __name__ == "__main__":
    for run in (check_graph, check_providers, check_masks, check_intervals,
                check_advice, check_clocks):
        run()
    print('All finite checks passed. The ordinary error premise is open.')
    for name, n in counts.items():
        print(f"{name} = {n}")
