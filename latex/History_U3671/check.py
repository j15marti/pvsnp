#!/usr/bin/env python3
"""Finite controls for Historical rows and hard paths. Python 3.10+, no dependencies.

The examples do not simulate a postulated correct SAT solver. The minimax game uses
a finite subfamily of sound implications. Missing arbitrary fragments are not
declared impossible. Run without Python's -O flag.
"""
from itertools import combinations, product
from functools import lru_cache


def schedule():
    count = 0
    for H in (2, 4, 8, 16, 32, 64, 128):
        order = [(t, x) for t in range(H + 1) for x in range(-4*H, 4*H)]
        core = [(t, x) for t, x in order if abs(x) <= 2*H - t]
        outside = [(t, x) for t, x in order if abs(x) > 2*H - t]
        region = set(core)
        ids = {p: i for i, p in enumerate(core + outside)}
        assert len(ids) == len(order)
        assert len(outside) >= H*H + H + 1
        for t, x in order:
            if t == 0:
                continue
            for dx in (-1, 0, 1):
                parent = t - 1, (x + dx + 4*H) % (8*H) - 4*H
                assert ids[parent] < ids[t, x]
                assert (t, x) not in region or parent in region
                count += 1
    return count


def gate(f, a, b):
    return (f >> (2*a + b)) & 1


@lru_cache(None)
def supports(f, j, actual):
    """All forcing sets on a j-step backward neighborhood. Ring offset 0,1."""
    def result(bits):
        for step in range(j):
            bits = tuple(gate(f, a, b) for a, b in zip(bits, bits[1:]))
        return bits[0]
    truth = result(actual)
    rivals = [v for v in product((0, 1), repeat=j+1) if result(v) != truth]
    out = []
    for size in range(j+2):
        for subset in combinations(range(j+1), size):
            if all(any(v[i] != actual[i] for i in subset) for v in rivals):
                out.append(subset)
    assert tuple(range(j+1)) in out
    return out


def game():
    width, T, b = 5, 5, 2
    roots = edges = 0
    for f in range(16):
        for initial in product((0, 1), repeat=width):
            rows = [initial]
            for _ in range(T):
                v = rows[-1]
                rows.append(tuple(gate(f, v[x], v[(x+1) % width]) for x in range(width)))
            for use_advice in (False, True):
                depth = {(0, x): 0 for x in range(width)}
                best = {}
                for t in range(1, T+1):
                    for x in range(width):
                        rules = []
                        if use_advice and t % (b*b) == 0:
                            rules.append(())
                        for j in range(1, min(b, t)+1):
                            cone = tuple((t-j, (x+i) % width) for i in range(j+1))
                            values = tuple(rows[a][p] for a, p in cone)
                            rules.extend(tuple(cone[i] for i in subset)
                                         for subset in supports(f, j, values))
                        cost = lambda U: 1 + max((depth[y] for y in U), default=0)
                        r = min(rules, key=cost)
                        best[t, x] = r
                        h = depth[t, x] = cost(r)
                        if use_advice:
                            assert h <= b+1
                        for rule in rules:
                            if h > 1:
                                assert any(depth[y] >= h-1 for y in rule)
                            edges += 1
                        todo, used = [(t, x)], set()
                        while todo:
                            node = todo.pop()
                            if node not in used:
                                used.add(node)
                                todo.extend(best.get(node, ()))
                        assert len(used) <= (b*h + 1)*(2*b*h + 1)
                        for y in used:
                            assert depth[y] <= h
                            assert t-b*h <= y[0] <= t
                        roots += 1
    return roots, edges


def split_test():
    # H consists of two hidden bits. All affine slices of dimension 0, 1, 2.
    # A predicate of H, Y for one remaining Y bit is a pair of masks.
    slices = sorted(set([15] + [1 << i for i in range(4)] +
                        [(1 << i) | (1 << j) for i, j in combinations(range(4), 2)]))
    classes = tests = 0
    for F in slices:
        for a, b in product(range(16), repeat=2):
            old = (a & F) == (b & F)
            continuing = all((v & F) in (0, F) for v in (a, b))
            # Compare semantic classification with direct evaluation.
            tab = [[(v >> x) & 1 for x in range(4) if (F >> x) & 1] for v in (a, b)]
            assert old == (tab[0] == tab[1])
            assert continuing == all(len(set(row)) == 1 for row in tab)
            classes += 1

        # Any probe list, including child forms, induces a partition into fibers.
        # Enumerate row spaces through dimension two, with offsets immaterial.
        partitions = set()
        for a, b in product(range(4), repeat=2):
            groups = {}
            for x in range(4):
                if (F >> x) & 1:
                    ans = tuple((q & x).bit_count() % 2 for q in (a, b))
                    groups[ans] = groups.get(ans, 0) | (1 << x)
            partitions.add(tuple(sorted(groups.values())))
        for k in range(1, 4):
            for old_rows in combinations(range(16), k):
                for cells in partitions:
                    # (P) for this batch vs availability of one earlier witness
                    # on every answer if both continuing failures are universal.
                    common_answer = any(all(R & cell for R in old_rows) for cell in cells)
                    pair_defended = all(any(not (R & cell) for R in old_rows) for cell in cells)
                    assert common_answer != pair_defended
                    tests += 1
    # Different points can satisfy different old rows on a cell.
    assert (3 & 1) and (3 & 2) and not (1 & 2)
    # Separate probe answers per row would be unsound.
    cells = (1, 2)
    assert all(any(R & c for c in cells) for R in (1, 2))
    assert not any(all(R & c for R in (1, 2)) for c in cells)
    # A mixed row x == y lies outside the split unless history is constrained.
    assert (1 & 3) != (2 & 3) and (1 & 3) not in (0, 3)
    return classes, tests


def twins():
    count = 0
    for f in range(16):
        for a, b, c, d, first in product((0, 1), repeat=5):
            second = gate(f, c, d)
            if second != first:
                assert a != c or b != d or first != gate(f, a, b)
            count += 1
    # Check all 4-phase Boolean tables and all nonempty sets of altered latches.
    flips = 0
    for table in range(16):
        for altered in range(16):
            error = 0
            for i in range(4):
                bit = (table >> i) & 1
                retained = bit ^ ((altered >> i) & 1)
                error |= retained ^ bit
            assert bool(error) == bool(altered)
            flips += 1
    return count, flips


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("Predecessor checks:", schedule())
    print("Roots and alternative rules:", game())
    print("Semantic splits and fiber tests:", split_test())
    print("Matched gates and erasure trials:", twins())
