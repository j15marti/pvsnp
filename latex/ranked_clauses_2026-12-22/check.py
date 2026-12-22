"""Finite checks only. Run using Python 3 with assertions enabled."""
from itertools import product, combinations
from random import Random

rng = Random(221226)
F = frozenset


def derive(q):
    """Test binary prefix splits, aliases, dominated supersets and physical line checks."""
    def clause(p):
        return F(-i if x else i for i, x in enumerate(p, 1))

    keys = {(q - l, clause(p)) for l in range(q + 1) for p in product([0, 1], repeat=l)}
    full = {c for r, c in keys if r == 0}
    # An alias for each key, plus a later superset of every nonleaf.
    allkeys = keys | {(r + 4, c) for r, c in keys}
    for r, c in keys:
        if r:
            allkeys.add((r + 1, c | {q + 1}))
    def le(a, b):
        return a[0] <= b[0] and a[1] <= b[1]
    essential = {a for a in allkeys if not any(z != a and le(z, a) for z in allkeys)}
    assert essential == keys
    lines = []
    index = {}
    for rank, c in sorted(essential, key=lambda a: (a[0], sorted(a[1]))):
        if rank == 0:
            lines.append(("input", c))
        else:
            k = q - rank + 1
            left, right = (index[rank - 1, c | {i}] for i in (k, -k))
            lines.append(("res", c, left, right, k))
        index[rank, c] = len(lines) - 1

    # A separate chain in which a dominated premise has to be recovered.
    # x, ¬x∨y, ¬y derive false via the weakened premise x∨y.
    extra = [("input", F([1])), ("input", F([-1, 2])), ("input", F([-2])),
             ("weak", F([1, 2]), 0), ("res", F([2]), 3, 1, 1),
             ("res", F(), 4, 2, 2)]
    for proof, axioms in ((lines, full), (extra, {a[1] for a in extra[:3]})):
        for i, (kind, c, *args) in enumerate(proof):
            if kind == "input":
                assert c in axioms
            elif kind == "weak":
                j, = args
                assert 0 <= j < i and proof[j][1] <= c
            else:
                j, k, v = args
                assert 0 <= j < i and 0 <= k < i
                a, b = proof[j][1], proof[k][1]
                assert v in a and -v in b and c == ((a - {v}) | (b - {-v}))
        assert not proof[-1][1]
    return len(lines)


def parity(x):
    return x.bit_count() & 1


def isolation():
    # All subsets of at most 4 points in F_2^3. Count collisions for each focal point.
    mats = list(product(range(8), repeat=3))
    count = 0
    for n in range(1, 5):
        for keys in combinations(range(8), n):
            fail = []
            for x in keys:
                bad = sum(any(y != x and all(not parity((x ^ y) & row) for row in M)
                              for y in keys) for M in mats)
                assert 8 * bad <= (n - 1) * len(mats)
                fail.append(bad)
            assert sum(v**3 for v in fail) < len(mats)**3
            count += 1
    return count


def inner(x, h):
    return parity(sum(int(((x >> (2*j)) & 3) == 3) << j for j in range(h)))


def gate_test(h, k, mode):
    m, n = h + k, 2*h
    A = [rng.randrange(1 << n) for _ in range(2*m)]
    if mode == 1:
        A[:n] = [1 << i for i in range(n)]
    if mode == 2:
        A = [a & ~1 for a in A]
    c = rng.randrange(1 << (2*m))
    B = [rng.randrange(1 << (i//2)) for i in range(2*m)]
    u, v = rng.randrange(1 << n), rng.randrange(1 << m)

    def g(y):
        return sum(int(((y >> (2*i)) & 3) == 3) << i for i in range(m))

    def z(y):
        return y ^ c ^ sum(parity(mask & g(y)) << i for i, mask in enumerate(B))

    def a(x):
        return sum(parity(mask & x) << i for i, mask in enumerate(A))

    inverse = {a(x): x for x in range(1 << n)}
    wrong = set()
    for x in range(1 << n):
        base = a(x) ^ c
        y = 0
        for i, mask in enumerate(B):
            y |= (((base >> i) & 1) ^ parity(mask & g(y))) << i
        assert z(y) == a(x)
        if (parity(u & x) ^ parity(v & g(y))) != inner(x, h):
            wrong.add(x)
    if len(inverse) < 1 << n:
        assert len(wrong)*4 >= 1 << n
        return 0
    lifted = [y for y in range(1 << (2*m)) if z(y) in inverse and
              (parity(u & inverse[z(y)]) ^ parity(v & g(y))) != inner(inverse[z(y)], h)]
    assert len(lifted) == len(wrong)
    if wrong:
        assert len(wrong) * (1 << (2*k+4)) >= 1 << n
        assert min(y.bit_count() for y in lifted) <= 4*k+4
    return 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("Prefix-tree proof lines checked:", sum(derive(q) for q in range(1, 9)))
    print("Isolation sets checked:", isolation())
    full = [gate_test(h, k, mode) for h in range(1, 5) for k in range(2)
            for mode in range(3) for _ in range(10)]
    print("Circuit checks:", len(full), "full column rank:", sum(full),
          "deficient:", len(full) - sum(full))
    print("All assertions passed. No test establishes the asymptotic hypothesis.")
