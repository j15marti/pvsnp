"""Finite checks for Selectors.tex, using Python 3.10 or later."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random

RNG = Random(3640)


def words(n):
    return product((0, 1), repeat=n)


def F(a, b, c, d):
    return int((a or b or c) and (not b or c or d))


def identity():
    for a, b, c, d, h in words(5):
        u, v = a | c, d | c
        assert F(a, b, c, d) == u + (v-u)*b
        assert (F(a, b, c, d) ^ F(a, h, c, d)) == ((1-c) & (a ^ d) & (b ^ h))
        assert max(F(a, x, c, d) for x in (0, 1)) == (a | c | d)
    # The same gate appears outside the two explicit selector occurrences.
    # Compare true all-use cofactors on every choice of the surrounding maps.
    for a0, a1, c0, c1, d0, d1, b, h in words(8):
        out = [F(a0, 0, c0, d0), F(a1, 1, c1, d1)]
        assert (out[b] ^ out[h]) == ((out[0] ^ out[1]) & (b ^ h))
    print("PASS 32 local replacements and 256 whole-gate cofactors")


def conflicts():
    count = 0
    for tests in product(words(4), repeat=3):
        totals = [[0, 0], [0, 0]]
        fixed = 0
        for w, (a, c, d, addr) in enumerate(tests, 1):
            one, zero = not (a or c), not (c or d)
            if one and zero:
                fixed += w
            elif one or zero:
                totals[addr][int(one)] += w
        best = min(sum(w * (1-F(a, p[addr], c, d))
                       for w, (a, c, d, addr) in enumerate(tests, 1))
                   for p in words(2))
        assert fixed + sum(map(min, totals)) == best
        count += 1
    print("PASS", count, "weighted shared-selector systems")


def rounding():
    # Each of three projected positions can use a different map.
    z = list(words(2))
    maps = [[2*a+b for a,b in z], [2*a for a,b in z], [b for a,b in z]]
    w = [Q(1, len(set(q))) for q in maps]
    signs = [1, 0, 0]

    def score(f):
        avg = []
        for i, q in enumerate(maps):
            values = defaultdict(int)
            for a, x in zip(q, f[i]):
                values[a] += x
            avg.append({a: Q(v, q.count(a)) for a,v in values.items()})
        return sum(min(w[i], w[j]) * avg[i][a] * avg[j][a]
                   for i,j in combinations(range(3), 2) if signs[i] != signs[j]
                   for a in avg[i].keys() & avg[j].keys())

    for case in range(4000):
        bound = 2 if case < 2000 else 5
        x, y = ([RNG.randrange(2-bound, bound) for _ in z] for _ in range(2))
        f = [x, y, [1-u-v for u,v in zip(x,y)]]
        b = [[int(v >= 1) for v in row] for row in f]
        D = Q(sum(t*(t-1) for row in f for t in row), len(z))
        E = Q(sum((s-t)**2 for fi,bi in zip(f,b) for s,t in zip(fi,bi)),len(z))
        assert E <= D
        J, Jb = score(f), score(b)
        assert max(0, abs(J-Jb)-3*E/2)**2 <= 27*E
        demands = defaultdict(Counter)
        for i, q in enumerate(maps):
            for a, t in zip(q,b[i]):
                demands[a][signs[i]] += t
        lost = sum(min(p[0], p[1]) for p in demands.values())
        assert Q(lost, len(z))**2 <= 3*Jb
        table = [int(demands[a][1] > demands[a][0]) for a in range(4)]
        fail = sum(all(table[q[j]] != bit for q,bit in zip(maps,signs))
                   for j in range(len(z)))
        assert fail <= lost
    print("PASS 4000 integer requests, averaged conflicts and majority bounds")


def project():
    # A coordinate is a parameter number and a sign, or (-1, constant).
    # None denotes a seed bit averaged independently before the two terms meet.
    def compressed(scope, mapping):
        A = {x: RNG.randrange(-4, 5) for x in words(len(scope))}
        B = defaultdict(int)
        indexes = [mapping[j] for j in scope if mapping[j] is not None]
        for x, v in A.items():
            B[tuple(t for j,t in zip(scope,x) if mapping[j] is not None)] += v
        used = {j for j, s in indexes if j >= 0}

        def read(z):
            key = tuple(s if j < 0 else z[j] ^ s for j,s in indexes)
            return Q(B[key], 2**(len(scope)-len(indexes)))
        return A, read, used

    def enumerate_term(rec, z):
        mapping, scopes, pieces = rec
        free = [j for j,v in enumerate(mapping) if v is None]
        total = 0
        for bits in words(len(free)):
            t = iter(bits)
            seed = [next(t) if u is None else
                    (u[1] if u[0]<0 else z[u[0]] ^ u[1]) for u in mapping]
            total += (pieces[0][0][tuple(seed[i] for i in scopes[0])]
                      * pieces[1][0][tuple(seed[i] for i in scopes[1])])
        return Q(total, 2**len(free))

    done = 0
    for m in [4,5,6,7]:
        r = m+1
        for _ in range(160):
            recs = []
            for t in (0,1):
                mapping = [(j,RNG.randrange(2)) for j in range(m)]
                mapping.append(RNG.choice([None,(-1,0),(-1,1),(0,1)]))
                RNG.shuffle(mapping)
                order = RNG.sample(range(r), r)
                scopes = [order[:r//2], order[r//2:]]
                recs.append((mapping, scopes, [compressed(s,mapping) for s in scopes]))
            pieces = recs[0][2] + recs[1][2]
            anchor = sum(enumerate_term(recs[0], z)*enumerate_term(recs[1], z)
                         for z in words(m))
            good = {i for i in range(m) if all(
                sum(u is not None and u[0]==i for u in rec[0])==1 for rec in recs)}
            cells = [[good & pieces[i][2] & pieces[j+2][2] for j in (0,1)]
                     for i in (0,1)]
            X, Y = max(((cells[0][j],cells[1][1-j]) for j in (0,1)),
                       key=lambda pair: min(map(len, pair)))
            left = [p for p in pieces if not p[2] & Y]
            right = [p for p in pieces if p[2] & Y]
            assert all(not p[2] & X for p in right)
            rest = set(range(m)) - X - Y

            def half(block, items, fixed):
                out = 0
                for vals in words(len(block)):
                    z = fixed | dict(zip(block,vals))
                    v = 1
                    for _, fn, _ in items:
                        v *= fn(z)
                    out += v
                return out

            answer = 0
            for values in words(len(rest)):
                fixed = dict(zip(rest, values))
                answer += half(X, left, fixed) * half(Y, right, fixed)
            assert answer == anchor
            done += 1
    print("PASS", done, "two-cut sums against direct independent fiber enumeration")


if __name__ == "__main__":
    identity()
    conflicts()
    rounding()
    project()
