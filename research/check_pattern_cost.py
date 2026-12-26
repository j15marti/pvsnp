"""Run with python3 -I research/check_pattern_cost.py with assertions enabled.
Finite diagnostics for U3847-U3849. No asymptotic inference from sampling.
"""
from itertools import combinations, product
from random import Random
from fractions import Fraction as F

rng = Random(3849)


def rank(xs):
    basis = {}
    for x in xs:
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def parity(x):
    return x.bit_count() & 1


def shift(a, b, h):
    return parity(a & (b >> h))


def row(n, c, r, a, b, w):
    out = ((a << c | b) << 1) | 1
    for i in range(n):
        out = (out << c) | (b if a >> i & 1 else 0)
    for j in range(r):
        v = w >> j & 1
        s = v ^ shift(a, b, 2*j)
        t = v ^ shift(a, b, 2*j+1)
        out = (out << n) | (a if t else 0)
        out = (out << c) | (b if s else 0)
        out = (out << 1) | ((s & t) ^ v)
    return out


def examples():
    n, c, r = 8, 11, 2
    # Degree at most four for these particular policies.
    def inputs():
        for k in range(5):
            for js in combinations(range(n+c), k):
                z = sum(1 << j for j in js)
                yield z >> c, z & ((1 << c)-1)
    def rows(policy):
        for a, b in inputs():
            e = shift(a, b, 0) + 2*shift(a, b, 2)
            w = (e, 3*(e & 1), 0)[policy]
            yield row(n, c, r, a, b, w)
    got = [rank(rows(i))-n-c-1 for i in range(3)]
    assert got == [104, 116, 128]
    print("Affinely restricted examples", got)


def parities():
    n, c = 8, 11
    for policy in range(3):
        def rows():
            for k in range(4):
                for js in combinations(range(n+c), k):
                    z = sum(1 << j for j in js)
                    a, b = z >> c, z & ((1 << c)-1)
                    e = shift(a,b,0)+2*shift(a,b,2)
                    w = (e,3*(e&1),0)[policy]
                    out = (z<<1)|1
                    for i in range(n):
                        out = (out<<1)|((a & b)>>i & 1)
                    for j in range(2):
                        out = (out<<1)|(((w>>j&1)^shift(a,b,2*j+1)) & (a>>j))
                        out = (out<<1)|(((w>>j&1)^shift(a,b,2*j)) & (b>>j))
                    yield out
        actual = rank(rows())-n-c-1
        assert actual == 10+policy
        print("Row parity rank", actual)


def requests():
    count = 0
    for r in range(1, 5):
        n = 2*r*r + 2*r
        c = n+2*r-1
        for _ in range(20):
            # Freeze coordinate subspaces with total codimension 2r^2.
            frozen = rng.sample(range(n+c), 2*r*r)
            first = sum(1 << i for i in frozen if i < n)
            second = sum(1 << (i-n) for i in frozen if i >= n)
            while True:
                a = rng.getrandbits(n) & ~first
                forms = [(a << j) & ~second for j in range(2*r)]
                if rank(forms) == 2*r:
                    break
            # Build a linear section of the shifts.
            basis = {}
            for i in range(c):
                if second >> i & 1:
                    continue
                x = sum(((z >> i) & 1) << h for h, z in enumerate(forms))
                y = 1 << i
                while x:
                    j = x.bit_length()
                    if j not in basis:
                        basis[j] = x, y
                        break
                    x ^= basis[j][0]
                    y ^= basis[j][1]
            offset = rng.randrange(1 << r)
            for z, v in product(range(1 << r), (0, (1 << r)-1)):
                x = sum((((z>>j)&1) | ((((z^v)>>j)&1)<<1)) << (2*j) for j in range(r))
                b = 0
                while x:
                    dx, dy = basis[x.bit_length()]
                    x ^= dx
                    b ^= dy
                E = sum(shift(a, b, 2*j)<<j for j in range(r))
                O = sum(shift(a, b, 2*j+1)<<j for j in range(r))
                assert (E, O) == (z, z^v) and not b & second
                w = z^offset
                assert ((w^E) & (w^O)) ^ w == z ^ (offset & v)
                count += 1
    print("Shift sections at v=0 and v=ones", count)


def offsets():
    # Include the case where two independent maps use one common bit.
    count = 0
    for a, b in product(range(4), repeat=2):
        for x, y in combinations(range(1, 4), 2):
            for common in (False, True):
                pairs = [(0,0),(1,1)] if common else list(product(range(2), repeat=2))
                mean = sum(1-F(1,2**rank([a ^ (x*i), b ^ (y*j)])) for i,j in pairs)/len(pairs)
                assert mean >= F(3,8)
                count += 1
    print("Offset tests", count)
    for r in range(1, 1001):
        h = 2*r+6
        b = 4*r+6
        n = 8*r*r+28*r+54
        assert n >= 2*r*b and n-2*r*(h+2) > 5*(h+3)
    beta = 1-(F(3,8)-F(1,64))*(1-F(1,64))
    assert F(5,8) < beta < F(2,3)
    print("Low-rank success cap", beta)


def fiber_check():
    # Small analogue with rank threshold one and minimum shift rank seven.
    n, c, r = 7, 8, 1
    checks = 0
    for _ in range(40):
        linear = [rng.randrange(1 << c) for _ in range(3)]
        # Arbitrary affine terms added to the intended shift relations.
        shifts = [rng.randrange(4) for _ in range(3)]
        for x,y in product(range(2), repeat=2):
            cols = [x, y<<1, x^(y<<1)]
            excess = max(0, rank([u^v for u,v in zip(cols,shifts)])-r)
            if not excess:
                continue
            success = trials = 0
            for a in range(x, 1 << n, 2):
                for b in range(y, 1 << c, 2):
                    z = shift(a,b,1) | shift(a,b,0)<<1
                    success += any(all(parity((u^v)&z) ^ parity(u)*w ^ parity(t&b) == 0
                                       for u,v,t in zip(cols,shifts,linear)) for w in (0,1))
                    trials += 1
            assert 2*success*32 <= trials*33
            checks += 1
    assert checks > 0
    print("Nontrivial small conditional fiber bounds", checks)


if __name__ == '__main__':
    examples()
    parities()
    requests()
    offsets()
    fiber_check()
