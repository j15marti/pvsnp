"""Finite checks for Addresses.tex. Run with Python 3 and assertions on."""
from itertools import combinations, permutations, product
from collections import defaultdict


def block(a):
    return frozenset(-v if b else v for v, b in a.items())


def dp(formula, order):
    later = {v: set() for v in order}
    home, children = defaultdict(list), defaultdict(list)
    for clause in formula:
        vs = sorted(map(abs, clause), key=order.index)
        home[vs[0]].append(clause)
        later[vs[0]].update(vs[1:])
    for v in order:
        sep = sorted(later[v], key=order.index)
        if sep:
            children[sep[0]].append(v)
            for i, x in enumerate(sep):
                later[x].update(sep[i+1:])
    bad = defaultdict(set)
    lines = list(formula)
    rows = 0
    for v in order:
        for bits in product((0, 1), repeat=len(later[v])):
            rows += 1
            rho = dict(zip(sorted(later[v]), bits))
            parents = []
            for b in (0, 1):
                extension = rho.copy()
                extension[v] = b
                clause = block(extension)
                fail = next((c for c in home[v] if c <= clause), None)
                if fail is None:
                    for u in children[v]:
                        small = block({j: extension[j] for j in later[u]})
                        if small in bad[u]:
                            fail = small
                            break
                if fail is not None:
                    assert fail in lines and fail <= clause
                    lines.append(clause)
                    parents.append(clause)
            if len(parents) == 2:
                assert v in parents[0] and -v in parents[1]
                resolvent = (parents[0]-{v}) | (parents[1]-{-v})
                assert resolvent == block(rho)
                lines.append(resolvent)
                bad[v].add(resolvent)
    assert rows <= len(order)*2**max(map(len, later.values()))
    return frozenset() in lines


def proof_checks():
    variables = (1, 2, 3)
    possible = [frozenset((i*a, j*b)) for i, j in combinations(variables, 2)
                for a, b in product((-1, 1), repeat=2)]
    negatives = [block(dict(zip(variables, bits)))
                 for bits in product((0, 1), repeat=3)]
    tests = unsat = 0
    for flags in product((0, 1), repeat=len(possible)):
        f = [c for c, keep in zip(possible, flags) if keep]
        expected = all(any(c <= row for c in f) for row in negatives)
        unsat += expected
        for order in permutations(variables):
            assert dp(f, order) == expected
            tests += 1
    print("Three-variable 2-CNF subsets:", 2**len(possible), "UNSAT:", unsat)
    print("Formula and elimination-order pairs:", tests)


def control(x, edges):
    return tuple(((x >> i) ^ (x >> j)) & 1 for i, j in edges)


def arithmetic(time_pairs, position_pairs):
    # Only shift masks and XORs. No initialization or invariant constraints.
    fields = [(8, time_pairs, (1,)), (11, position_pairs, (-1, 1))]
    buckets = []
    for m, edges, deltas in fields:
        cells = defaultdict(list)
        for x in range(1 << m):
            e, masks = control(x, edges), []
            for delta in deltas:
                y = (x + delta) if m == 8 else (x + delta) % (1 << m)
                mask = x ^ y
                assert mask & (mask+1) == 0
                assert control(y, edges) == tuple(a ^ b for a, b in
                                                  zip(e, control(mask, edges)))
                masks.append(mask)
            cells[(e, tuple(masks))].append(x)
        grouped = defaultdict(list)
        for (e, _), xs in cells.items():
            both, either = (1 << m)-1, 0
            for x in xs:
                both &= x
                either |= x
            grouped[e].append((len(xs), m-(both ^ either).bit_count()))
        for e, rows in grouped.items():
            assert sum(n for n, _ in rows) == 2**(m-len(e))
        buckets.append(grouped)
    total = kept = cases = 0
    for left, right in product(buckets[0].values(), buckets[1].values()):
        group = 0
        for (a, i), (b, j) in product(left, right):
            group += a*b
            kept += a*b*(i+j <= 4)
            cases += 1
        assert group == 2**15
        total += group
    assert total == 2**19
    print("Step addresses:", total, "XOR classes:", 16)
    print("Nonempty XOR and ripple cells:", cases)
    print("At least 15 of 19 bits individually variable:", kept)


def checkpoint():
    # Scaled arithmetic test. Use r=4 and ell=4 with m=8+11.
    # The time and position tests are independent in the step address cube.
    groups = defaultdict(lambda: [0, 0, (1 << 19)-1, 0])
    for t, p in product(range(256), range(2048)):
        e = control(t, [(4, 5), (6, 7)]) + control(p, [(8, 9), (9, 10)])
        cell = groups[e]
        cell[0] += 1
        if (t & 15) == 15 or (p & 15) in (0, 15) or ((p >> 4) & 15) in (0, 15):
            continue
        address = (t << 11) + p
        cell[1] += 1
        cell[2] &= address
        cell[3] |= address
    assert len(groups) == 16
    for total, kept, both, either in groups.values():
        assert total == 2**15 and 16*kept >= 11*total
        assert both == 0 and either == 2**19-1
    print("Four-bit checkpoint. Each of 16 classes retains all 19 bits.")
    print("Addresses in the large case:", sum(x[1] for x in groups.values()))
    print("Total addresses:", sum(x[0] for x in groups.values()))


def rewire():
    # Original and replacement edge coordinates are bijective on each tree.
    # Enumerate every increasing rooted tree on seven coordinates.
    count = 0
    new = [(3, i) for i in (4, 5, 6, 0, 1, 2)]
    for parents in product(*(range(i) for i in range(1, 7))):
        old = list(enumerate(parents, start=1))
        mapping = {}
        for x in range(128):
            assert mapping.setdefault(control(x, new), control(x, old)) == control(x, old)
        assert len(mapping) == len(set(mapping.values())) == 64
        count += 1
    print("Tree basis changes:", count)


def tree_checks():
    count = 0
    for table in range(1 << 16):
        rows = [(table >> (4*i)) & 15 for i in range(4)]
        cols = [sum(((row >> j) & 1) << i for i, row in enumerate(rows))
                for j in range(4)]
        combine = {}
        for i, j in product(range(4), repeat=2):
            key = rows[i], cols[j]
            bit = (rows[i] >> j) & 1
            assert combine.setdefault(key, bit) == bit
            count += 1
    print("Residual-state combinations:", count)


def code_checks():
    k, m = 2, 64
    columns = tuple(sum((int((i-j) % 4 < 2) << i) for i in range(m-k))
                    for j in range(k))
    words = [u | (((columns[0] if u & 1 else 0) ^
                   (columns[1] if u & 2 else 0)) << k) for u in range(4)]
    dist = min((x ^ y).bit_count() for x, y in combinations(words, 2))
    assert dist > m // 4
    print("Toy code length:", m, "dimension:", k, "minimum distance:", dist)


if __name__ == "__main__":
    proof_checks()
    print("Low-to-high pairs")
    arithmetic([(0, 4), (1, 5)], [(0, 8), (1, 9)])
    print("High pairs")
    arithmetic([(4, 5), (6, 7)], [(7, 8), (9, 10)])
    checkpoint()
    rewire()
    tree_checks()
    code_checks()
    print("Finite examples only. No verification of the asymptotic hypotheses.")
