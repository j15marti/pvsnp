"""Small finite checks for routed_clique.md. Run python3 check_routed_clique.py."""
from itertools import combinations, product
from math import comb, log2
from random import Random


def rank(rows):
    basis = {}
    for r in rows:
        while r:
            i = r.bit_length()
            if i not in basis:
                basis[i] = r
                break
            r ^= basis[i]
    return len(basis)


def cliques(n, k):
    bits = {e: 1 << i for i, e in enumerate(combinations(range(n), 2))}
    return [(sum(1 << i for i in c), sum(bits[e] for e in combinations(c, 2)))
            for c in combinations(range(n), k)]


def routed():
    rng = Random(3871)
    for k, a in product((2, 3, 4), (1, 2, 3)):
        L = 1 << a
        b = 2*k*(L-1)
        K = b+k
        assert a*(k+1) <= b and 2*K == b+2*k*L
        n = comb(2*k, 2)
        forced = cliques(2*k, k)
        rows, augmented = [], []
        for mask, graph in forced:
            for j in range(L):
                raw = 1 | (graph << 1) | (j << (n+1))
                rows.append(raw)
                out = 0 if j == 0 else mask << (2*k*(j-1))
                augmented.append(raw | (out << (n+1+a)))
        assert rank(augmented)-rank(rows) == (L-1)*(2*k-1)+(k % 2)*(L-1-a)
        pool = list(range(1 << n)) if k == 2 else [rng.getrandbits(n) for _ in range(64)]
        candidates = [c for t in range(1, 2*k+1) for c in cliques(2*k, t)]
        for graph in pool+[g for _, g in forced]:
            possible = [m for m, e in candidates if graph & e == e]
            for j in range(L):
                fits = {(i, m) for i in range(L) for m in possible
                        if m.bit_count()+b-(i ^ j).bit_count()*(k+1) >= K}
                assert fits == {(j, m) for m in possible if m.bit_count() >= k}
    for k in range(16, 81):
        B = comb(2*k, k)
        d = 1+2*(int(log2(B))-10)
        gamma = 1/4+56*2**((d-1)//2)/B
        assert 1-(1/3)*(1-gamma)/(2/3-gamma) > .35


def pairs():
    for k in (2, 3, 4):
        width = 1 << (2*k)
        good = [all((s >> (2*i)) & 3 for i in range(k)) for s in range(width)]
        assert sum(good) == 3**k
        # Enumerate each transversal of the old pairs independently.
        ts = [sum(1 << (2*i+v) for i, v in enumerate(t))
              for t in product(range(2), repeat=k)]
        possible = [any(s & t == t for t in ts) for s in range(width)]
        assert possible == good
        weight = 0
        for x, y in product(range(width), repeat=2):
            for u, v, w in product((0, 1), repeat=3):
                f = (v and good[x]) or (w and good[y]) or (u and good[x & y])
                assert f == any(possible[s] for flag, s in ((v,x),(w,y),(u,x & y)) if flag)
                weight += f
        assert weight % 2 == 1


def coupled():
    # ell=2. Every product edit vector and every active graph.
    pos = {e: 1 << i for i, e in enumerate(combinations(range(6), 2))}
    coords = [pos[i, j] for i in range(4) for j in (4, 5)]
    goals = [e for _, e in cliques(6, 4)]
    decide = [any(H & e == e for e in goals) for H in range(1 << 15)]
    for bit in coords:
        H = next(e for e in goals if e & bit)
        assert decide[H] and not decide[H ^ bit]
    for edit in range(256):
        delta = sum(c for i, c in enumerate(coords) if edit >> i & 1)
        # A mask passes exactly if no selected edge is obstructed.
        table = bytearray(1 << 15)
        for e in goals:
            other = ((1 << 15)-1) ^ e
            s = other
            while True:
                table[(e & ~delta) | s] = 1
                if not s:
                    break
                s = (s-1) & other
        assert all(table[H] == decide[H ^ delta] for H in range(len(table)))
    for e, x, y in product((0, 1), repeat=3):
        assert (not any(((1^e)*(1^x), (1^e)*(1^y), e*x*y))) == bool(e ^ (x*y))
    full = (1 << 15)-1
    for i in range(24):
        factors = [1]*24
        factors[i] = 0
        products = [x*y for x, y in zip(factors[::2], factors[1::2])]
        assert any(a ^ b or b ^ c for a, b, c in zip(products[::3], products[1::3], products[2::3]))
        assert decide[full ^ (0 if i%6 >= 4 else coords[2*(i//6)+(i%6)//2])]
    for mask in goals:
        assert sum(1 for bit in pos.values() if bit & mask and decide[full ^ bit]) == 6


if __name__ == "__main__":
    routed()
    pairs()
    coupled()
    print("U3868-U3871 finite checks passed")
