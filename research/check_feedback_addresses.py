"""Small checks of feedback_addresses.md with Python 3.10+."""
from itertools import product, combinations


def bit(v, i):
    return (v >> i) & 1


def code(z, s):
    return z | sum((bit(z, i) & bit(z, j)) << (s+k)
                   for k, (i, j) in enumerate(combinations(range(s), 2)))


def sidon():
    for s in range(1, 9):
        graph = [code(z, s) for z in range(1 << s)]
        assert len({x ^ y for x, y in combinations(graph, 2)}) == len(graph)*(len(graph)-1)//2
    print("pair sums through s=8")


def frame():
    # Two levels, first via a witness bit, second via the preceding answer.
    count = 0
    for z, x, p in product(range(4), range(256), range(4)):
        seen = set()
        for u in range(16):
            prev, addrs, recovered = 0, [], 0
            for j in range(2):
                hi = bit(u, 2*j+1) ^ bit(z, j)
                lo = bit(u, 2*j) ^ prev
                path = [lo if b == hi else 2 for b in (0, 1)]
                legal = {0, 1}
                for i in range(4):
                    if path[i//2] == i % 2:
                        for w in (0, 1):
                            e = 1 ^ w ^ bit(p, j)
                            if not (e ^ bit(x, 4*j+i)):
                                legal.discard(w)
                a = 2*hi + lo
                addrs.append(a)
                w = bit(x, 4*j+a) ^ bit(p, j)
                assert legal == {w}
                recovered |= (a ^ (bit(z, j) << 1) ^ prev) << (2*j)
                prev = w
            assert recovered == u
            seen.add(tuple(addrs))
            count += 1
        assert len(seen) == 16
    print("two-stage lookup and inversion", count)


def affine_leaf():
    # All linear direction spaces for (one address bit, two data bits)^2.
    # A selected-bit function is quadratic so affinity is invariant under translation.
    spaces = {frozenset([0])}
    for x in range(1, 64):
        spaces |= {s | frozenset(v ^ x for v in s) for s in spaces}
    assert len(spaces) == 2825

    def prediction(v):
        return bit(v, 1+bit(v, 0)) | (bit(v, 4+bit(v, 3)) << 1)
    values = [prediction(v) for v in range(64)]
    best = max(len(s) for s in spaces if all(values[x ^ y] == values[x] ^ values[y]
                                             for x, y in combinations(s, 2)))
    assert best == 16
    print("affine spaces", len(spaces), "maximum exact size", best)


def fourier():
    # Verify the per-character bound, including a dependence on the prior output.
    m = 4
    for table in range(1 << m):
        signs = [(-1)**bit(table, i) for i in range(m)]
        scores = [sum(signs[i]*(-1)**((i & f).bit_count()) for i in range(m))
                  for f in range(m)]
        assert sum(v*v for v in scores) == m*m
        for eta, gamma, f in product(range(2), range(1 << m), range(m)):
            val = sum(signs[i]*(-1)**((f & i).bit_count()+(gamma & x).bit_count()+eta*bit(x, i))
                      for i in range(m) for x in range(1 << m))
            assert abs(val) <= max(map(abs, scores))*(1 << m)
    print("column character bound m=4")


if __name__ == "__main__":
    sidon()
    frame()
    affine_leaf()
    fourier()
    assert [w for w in range(2) if w == (1, 0)[w]] == []
    assert [w for w in range(2) if w == (0, 1)[w]] == [0, 1]
    print("finite checks passed")
