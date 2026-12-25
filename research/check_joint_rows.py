"""Run with python3 check_joint_rows.py. Finite checks, no packages required."""
from itertools import product, combinations
from math import prod
from fractions import Fraction as F


def span(v):
    s = {0}
    for x in v:
        s |= {a ^ x for a in s}
    return frozenset(s)


def spaces(n):
    pool = {span([])}
    for x in range(1, 1 << n):
        pool |= {span((*u, x)) for u in list(pool) if x not in u}
    return pool


def basis(u):
    b = []
    for x in sorted(u):
        if x not in span(b):
            b.append(x)
    return b


def sparse():
    # Translate the one-hot alphabet by its first point and drop the redundant
    # coordinate. This only changes the target by an affine function of r.
    tests = 0
    for m in (2, 3):
        d = m - 1
        alphabet = [0] + [1 << j for j in range(d)]
        best = [F(0)] * (2*d+1)
        for C in spaces(2*d):
            q = len(basis(C))
            reps = {min(x ^ c for c in C) for x in range(1 << (2*d))}
            for l, h in product(reps, repeat=2):
                wins = 0
                for u, v in product(alphabet, repeat=2):
                    a, b = l ^ u, h ^ (v << d)
                    wins += sum(x in C for x in (0, a, b, a ^ b))
                best[q] = max(best[q], F(wins, 4*m*m))
                tests += 1
        for q, value in enumerate(best):
            assert value == prod(F(m+1+t, 2*m) for t in (q//2, q-q//2))
    # Enumerate the randomized correction including the special pivot.
    for m in range(2, 7):
        for q in range(m):
            for j, r in product(range(m), range(2)):
                good = total = 0
                for exact in combinations(range(m), q):
                    for p in set(range(m)) - set(exact):
                        for guess in (0, 1):
                            y = [int(i == j) * (r if i in exact else guess) for i in range(m)]
                            y[p] ^= r ^ (sum(y) % 2)
                            good += y == [r*int(i == j) for i in range(m)]
                            total += 1
                assert F(good, total) == F(m+1+q, 2*m)
    return tests


def dense():
    # Compare arbitrary mixed leaf directions and all slopes to block optima.
    tests = 0
    sp = spaces(2)
    for columns in ((1, 2, 1, 2), (1, 3, 3, 1), (1, 2, 3, 3),
                    (1, 1, 2, 2), (3, 2, 0, 0)):
        def image(r, t):
            v = 0
            for j, c in enumerate(columns):
                if (t >> j) & (r >> (j//2)) & 1:
                    v ^= c
            return v
        best = [F(0)] * 5
        for W in spaces(4):
            b = basis(W)
            for L in product(range(4), repeat=len(b)):
                score = sum(F(1, len(span([image(r, x) ^ y for x, y in zip(b, L)])))
                            for r in range(4)) / 4
                q = 4 - len(b)
                best[q] = max(best[q], score)
                tests += 1
        blocks = [span(columns[:2]), span(columns[2:])]
        for q in range(5):
            values = []
            for A, B in product(sp, repeat=2):
                if A <= blocks[0] and B <= blocks[1] and len(A)*len(B)*(1 << q) >= len(blocks[0])*len(blocks[1]):
                    values.append((1+F(1,len(A))+F(1,len(B))+F(1,len(span((*A,*B)))))/4)
            assert max(values) == best[q]
    return tests


def literal():
    # Evaluate the field, selector, operand triples and earlier routes.
    tests = 0
    for m in (2, 3, 4):
        for r0, r1, j0, j1 in product(range(2), range(2), range(m), range(m)):
            raw = [r0, r1]+[int(i == j) for j in (j0, j1) for i in range(m)]
            def make(pins):
                rec = []
                def add(field, operands=(0,0,0), selector=0, route=(0,0,0)):
                    rec.append((field, selector, [(0,a,a) for a in operands], route))
                    return len(rec)
                one = add(0)
                b = add(15, route=(2,0,one))
                p = [add(15, route=(0,b*d,b*d)) for d in pins]
                for i in range(2):
                    for j in range(m):
                        add(2, (p[i],p[2+i*m+j],0))
                u = add(0, (b,b,0))
                z = add(0, (u+1,u,0))
                assert z == u+1
                return rec
            rec = make(raw)
            for b, z in product(range(2), repeat=2):
                data = [0,1,b]+[b*d for d in raw]+[b*r*int(j==i) for r,j in ((r0,j0),(r1,j1)) for i in range(m)]+[1^b,z]
                def read(triple):
                    h, lo, hi = triple
                    return data[hi if data[h] else lo]
                failed = []
                for i,(field,s,operands,route) in enumerate(rec,1):
                    assert max(route[1:]) < i
                    op = (field if data[s] else field >> 1) & 15
                    a,c,d = map(read,operands)
                    f = 1^(a*c) if not op else ((op&1)*a*c ^ (op>>1&1)*a*d ^ (op>>2&1)*c*d ^ (op>>3&1)*a*c*d)
                    if data[i] != f ^ read(route):
                        failed.append(i)
                assert failed == ([] if b*z else [len(rec)])
                tests += 1
    return tests


if __name__ == '__main__':
    print("sparse quotient tests", sparse())
    print("dense leaf tests", dense())
    print("literal checks", literal())
