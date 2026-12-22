"""Exhaust small partial gate functions, small-bias tests and sample logic. Python 3.10+."""
from itertools import combinations, product
from collections import Counter


def span(bits):
    rows = {0}
    for x in bits:
        rows |= {x ^ y for y in rows}
    return frozenset(rows)


def minima(rows, gates):
    """Search the lattice of closed linear spans. Each edge gains one dimension."""
    todo = {rows}
    cost = {}
    step = 0
    while todo:
        later = set()
        for basis in todo:
            for a in basis:
                cost.setdefault(a, step)
            for a, b in combinations(basis, 2):
                for col in gates(a, b):
                    if col not in basis:
                        later.add(basis | frozenset(col ^ y for y in basis))
        step += 1
        todo = later
    return cost


def gate_checks():
    # Full-cube AND cost with free affine operations, minimized over all
    # completions, versus all binary gate types directly on the restriction.
    rows = span([255, 170, 204, 240])
    whole = minima(rows, lambda a, b: [a & b])
    assert len(whole) == 256
    count = Counter()
    for domain in range(256):
        def binary(a, b):
            parts = (a & b, a & (b ^ domain), (a ^ domain) & b, domain ^ (a | b))
            return {p ^ q ^ r ^ s for p, q, r, s in product(*[(0, c) for c in parts])}
        local = minima(frozenset(a & domain for a in rows), binary)
        best = {}
        for x, c in whole.items():
            v = x & domain
            best[v] = min(best.get(v, 9999), c)
        assert best == local and len(local) == 2 ** domain.bit_count()
        count.update(local.values())
    assert sum(count.values()) == 3 ** 8
    print("Partial tables on three inputs:", sum(count.values()), "by minimum rank", dict(count))


def times(a, b, width=7):
    # x^7+x+1. Field check below verifies invertibility of all nonzero factors.
    value = 0
    for _ in range(width):
        if b & 1:
            value ^= a
        b >>= 1
        a <<= 1
        if a & (1 << width):
            a ^= 131
    return value


def parity(x):
    return x.bit_count() & 1


def bias():
    # Key width 3, rank cap 2, field degree 3+2+2.
    q = 128
    freq = Counter()
    for z in range(q):
        if z:
            assert {times(a, z) for a in range(q)} == set(range(q))
        p = [1]
        for _ in range(7):
            p.append(times(p[-1], z))
        for a in range(q):
            freq[sum(parity(a & c) << i for i, c in enumerate(p))] += 1
    scores = {}
    for mask in range(256):
        scores[mask] = sum(n * (-1 if parity(y & mask) else 1) for y, n in freq.items())
    worst = max(abs(scores[m]) for m in range(1, 256))
    assert worst * 16 < q*q
    cases = 0
    minimum = q*q
    for u, v in combinations(range(1, 256), 2):
        for i, j in product((-1, 1), repeat=2):
            good4 = scores[0]+i*scores[u]+j*scores[v]+i*j*scores[u ^ v]
            assert good4 > 0 and good4 % 4 == 0
            minimum = min(minimum, good4 // 4)
            cases += 1
    print("Small-bias check:", q*q, "seeds,", len(freq), "outputs, worst absolute bias",
          f"{worst}/{q*q}. Affine two-equation systems:", cases, "minimum seed count:", minimum)


def simulation():
    # Unbounded formal multiplicity via recurrent reuse. Compare the full
    # integer against gatewise residues here only at small sizes.
    count = 0
    for a, b, t in product(range(-5, 6), range(-3, 4), range(1, 7)):
        x = a
        history = [a]
        for _ in range(t):
            x = x*x+b
            history.append(x)
        values = set(history)
        bits = max(abs(x).bit_length() for x in values)
        mod = 1 << (bits+2)
        lookup = {e % mod: e for e in values}
        assert len(values) == len(lookup)
        r = a % mod
        for _ in range(t):
            r = (r*r+b) % mod
        assert lookup[r] == x
        count += 1
    print("Repeated multiplication, signed list decoding:", count, "cases.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    gate_checks()
    bias()
    simulation()
    print("PASS. Finite controls only.")
