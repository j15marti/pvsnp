"""Finite controls for cyclic_offsets.md. Standard Python 3.10+, assertions on."""
from itertools import product
from collections import Counter


def bit(word, k):
    return (word >> k) & 1


def local(f, r):
    # Represent a linear functional by its mask. Use a nonzero mask
    # whenever possible to test independence from extensions.
    dirs = {}
    for d in range(1 << r):
        values = {bit(f, a) ^ bit(f, a ^ d) for a in range(1 << r)}
        if len(values) == 1:
            dirs[d] = values.pop()
    choices = [h for h in range(1 << r)
               if all((h & d).bit_count() % 2 == v for d, v in dirs.items())]
    return dirs, choices


def transform(fs, cols, r, index):
    t = len(fs)
    P, L = zip(*(local(f, r) for f in fs))
    ell = [options[index] for options in L]

    def shift(i, w):
        return xor(
            cols[i][j] for j in range(t) if bit(w, j))

    def lin(i, x):
        return (ell[i] & x).bit_count() % 2

    inv = {}
    for w in range(1 << t):
        b = w ^ sum(lin(i, shift(i, w)) << i for i in range(t))
        inv[b] = w
    if len(inv) < 1 << t:
        return None
    dep = [{j for j in range(t) if shift(i, inv[1 << j]) not in P[i]}
           for i in range(t)]
    order = []
    while len(order) < t:
        pending = [i for i in range(t) if i not in order and dep[i].issubset(order)]
        if not pending:
            return None
        order.extend(pending)

    def solve(u, p):
        b = 0
        for i in order:
            a = u[i] ^ shift(i, inv[b])
            b |= (bit(p, i) ^ lin(i, u[i]) ^ bit(fs[i], a) ^ lin(i, a)) << i
        return inv[b]
    return solve


def xor(seq):
    s = 0
    for a in seq:
        s ^= a
    return s


def networks():
    # All 2-site networks with 2-bit tables and unrestricted 2x2 matrices.
    # Direct enumeration of preimages at p=0, shifted by H p for other p.
    offsets = list(product(range(4), repeat=2))
    counts = Counter()
    for cols in product(offsets, repeat=2):
        shifts = [tuple(xor(row[j] for j in range(2) if bit(w, j))
                        for row in cols) for w in range(4)]
        for fs in product(range(16), repeat=2):
            seen = {}
            for i, j in offsets:
                w = bit(fs[0], i) + 2*bit(fs[1], j)
                a, b = shifts[w]
                seen[i ^ a, j ^ b] = w
            missing = 16 - len(seen)
            counts[missing] += 1
            assert missing == 0 or missing >= 2
            for index in [0, -1]:
                solve = transform(fs, cols, 2, index)
                assert (solve is None) == bool(missing)
                if solve is not None:
                    for p, (a, b) in enumerate(shifts):
                        for i, j in offsets:
                            assert solve((i, j), p) == (seen[i ^ a, j ^ b] ^ p)
    assert counts[2] and sum(counts.values()) == 65536
    print("Networks by number of missing offsets", sorted(counts.items()))


def ring(checks, u, p):
    out = []
    for last in (0, 1):
        y = last
        ans = []
        for i, test in enumerate(checks):
            y = bit(p, i) ^ (test & (bit(u, i) ^ y))
            ans.append(y)
        if y == last:
            out.append(tuple(ans))
    return out


def paired():
    # Wire bits x,y,z. Input constraints, a gate with truth table f, output test.
    total = 0
    for f, p in product(range(16), range(16)):
        faults = 0
        for x, y, z in product(range(2), repeat=3):
            tests = (1, 1, int(z == bit(f, x + 2*y)), z)
            for u in range(16):
                k = len(ring(tests, u, p))
                assert k == (1 if not all(tests) else 2*(1-((p ^ u).bit_count() % 2)))
                faults += k == 0
                total += 1
        assert faults == 8*f.bit_count()
    print("Paired cases", total)


def sharp():
    for t, k in product(range(1, 5), range(3)):
        failures = 0
        for guards in product(range(1 << k), repeat=t):
            tests = [int(g == (1 << k)-1) for g in guards]
            for u in range(1 << t):
                failures += not ring(tests, u, 1)
        assert failures == 1 << (t-1)
    print("Sharp rings passed")


def paired_logic():
    # Each pair of masks has its own forced helper. Check its complete truth table.
    from random import Random
    rng = Random(3915)
    def read(v, mask):
        a, b = bit(mask, 0), bit(mask, 1)
        h = a ^ b
        return (v ^ a) ^ (b ^ h)
    assert all(read(v, s) == v for v, s in product(range(2), range(4)))
    checked = 0
    for f, x in product(range(16), range(2)):
        expected = [y for y in range(2) if bit(f, x + 2*y)]
        for sample in range(64):
            masks = [rng.randrange(4) for _ in range(7)]
            def signal(i, value):
                return read(value, masks[i])
            found = []
            for y, copy, o, b, d in product(range(2), repeat=5):
                if copy != signal(0, y) or y != signal(1, copy):
                    continue
                if o != bit(f, signal(2, x)+2*signal(3, y)):
                    continue
                if d != signal(4, b):
                    continue
                if b == ((1 ^ signal(5, o)) & (1 ^ signal(6, d))):
                    found.append(y)
            assert found == expected
            checked += 1
    print("Paired verifier settings with all logical assignments", checked)


if __name__ == "__main__":
    networks()
    paired()
    sharp()
    paired_logic()
