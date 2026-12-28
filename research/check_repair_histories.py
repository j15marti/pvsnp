"""Finite checks for repair_histories.tex. Python 3.10+, no dependencies.

Rows are all YES. A column mask specifies exactly which rows its tape solves.
The checks concern the combinatorial implications, not class separations.
"""
from itertools import product


def histories(columns, sets, cap, use_history):
    """Exhaust all valid capped records, with replay and an optional extra rule."""
    def traverse(history, counts, used_rows):
        solved = 0
        for _, tape, _ in history:
            solved |= columns[tape]
        if use_history and history:
            # Additional verified result from the whole past, on this toy domain.
            solved |= 1 << (sum((a + 1) * (t + 1) + i for a, t, i in history) % 3)
        yield history, counts, solved
        for a in range(3):
            if (solved >> a) & 1:
                continue
            new_rows = used_rows | (1 << a)
            for i, domain in enumerate(sets):
                if counts[i] >= cap:
                    continue
                for t in domain:
                    if columns[t] & new_rows != new_rows:
                        continue
                    update = list(counts)
                    update[i] += 1
                    yield from traverse(history + ((a, t, i),), tuple(update), new_rows)
    return traverse((), (0,) * len(sets), 0)


def check_menus():
    full = set(range(3))
    subsets = [{j for j in full if (i >> j) & 1} for i in range(8)]
    systems = missed = triangles = 0
    for columns in product(range(8), repeat=3):
        universal = {t for t, mask in enumerate(columns) if mask == 7}
        if not universal:
            continue
        for si, sj, cap, extra in product(subsets, subsets, (1, 2), (False, True)):
            systems += 1
            sets = [full, si, sj]
            records = list(histories(columns, sets, cap, extra))
            maximum = max(len(r[0]) for r in records)
            for hist, counts, solved in records:
                if len(hist) != maximum or solved == 7:
                    continue
                missed += 1
                assert not any(s and s <= universal for s in sets)
                assert len({t for _, t, _ in hist}) == len(hist)
                for x in range(3):
                    if solved & (1 << x):
                        continue
                    for i, domain in enumerate(sets):
                        if not (domain & universal):
                            continue
                        assert counts[i] == cap
                        pairs = [(a, t) for a, t, j in hist if j == i]
                        pairs.append((x, min(domain & universal)))
                        for j, (a, _) in enumerate(pairs):
                            for k, (_, t) in enumerate(pairs):
                                assert ((columns[t] >> a) & 1) == int(j <= k)
                        triangles += 1
    assert missed and triangles
    return systems, missed, triangles


def check_census():
    tested = 0
    for q in range(1, 9):
        for truth in range(1 << q):
            for report in range(1 << q):
                if report & ~truth:
                    continue
                assert (truth.bit_count() == report.bit_count()) == (truth == report)
                tested += 1
    return tested


def check_masks():
    # The two controls multiply the XOR of all active witness bits.
    tested = 0
    for width in range(1, 11):
        for assignment in product((0, 1), repeat=width):
            valid = []
            for z in (0, 1):
                parity = sum((*assignment, z)) % 2
                mixed = sum(a * b * parity for a, b in product((0, 1), repeat=2)) % 2
                if mixed:
                    valid.append(z)
            assert valid == [1 ^ (sum(assignment) % 2)]
            tested += 1
    return tested


def check_comparator():
    for n in range(1, 10):
        size = 1 << n
        # All r != 0 are universal. For r = 0 exactly one s is universal.
        assert (size - 1) * size + sum(s >= size - 1 for s in range(size)) == size**2 - size + 1
        # On the r = 0 columns, verify every entry against first-differing-bit logic.
        for x, s in product(range(size), repeat=2):
            position = (x ^ s).bit_length()
            le = (not position) or ((x >> (position - 1)) & 1) == 0
            assert le == (x <= s)


if __name__ == "__main__":
    menus, missed, triangles = check_menus()
    print(f"{menus} menu systems, {missed} maximum histories with a miss, {triangles} triangular extensions")
    print(f"{check_census()} one-sided tally report pairs")
    print(f"{check_masks()} witness-mask extensions")
    check_comparator()
    print("Comparator sizes n=1..9 passed")
