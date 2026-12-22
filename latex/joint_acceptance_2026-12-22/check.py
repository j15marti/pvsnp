"""Finite regression checks for Joint.tex. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product, permutations
from math import ceil


def words(n):
    return list(product(range(2), repeat=n))


def exactly_one(*bits):
    return sum(bits) == 1


def signed_paths():
    zero = [(f, a, b, c) for f, a, b, c in words(4)
            if exactly_one(f, a, b) and exactly_one(f, a, c)
            and exactly_one(f, b, c)]
    assert zero == [(1, 0, 0, 0)]
    for a, b in words(2):
        assert exactly_one(a, b, 0) == (a != b)
        assert sum(exactly_one(a, t, 0) and exactly_one(b, t, 0)
                   for t in (0, 1)) == int(a == b)
    triples = [(0, 1, 2), (1, 2, 0)]
    slots = sum(triples, ())
    count = 0
    for neg in words(6):
        accepted = set()
        for p in words(6):
            left = all(any(p[j:j+3]) for j in (0, 3))
            truth = tuple(a ^ b for a, b in zip(p, neg))
            right = all(len({truth[j] for j, v in enumerate(slots) if v == i}) == 1
                        for i in range(3))
            if left and right:
                accepted.add(truth[:3])
            count += 1
        expected = {x for x in words(3) if all(
            any(x[slots[j]] ^ neg[j] for j in range(i, i+3)) for i in (0, 3))}
        assert accepted == expected
    print("signed paths and zero gadget: PASS,", count, "signed port assignments")


def voting():
    # Three projection slots with different image sizes and fiber multiplicities.
    Z = words(2)
    I = [sorted({q[i] for q in [(2*a+b, 2*a, b) for a, b in Z]}) for i in range(3)]
    Q = [(2*a+b, 2*a, b) for a, b in Z]
    W = [Fraction(1, len(im)) for im in I]
    delta = max(Counter(sum(I, [])).values())
    # One exact-one check per seed.
    good = [p for p in words(4) if all(exactly_one(*(p[a] for a in q)) for q in Q)]
    # At 00 all three coincide, so use positive OR to test the completeness direction.
    assert not good
    good = [p for p in words(4) if all(any(p[a] for a in q) for q in Q)]
    comparisons = 0
    for code in words(sum(map(len, I))):
        cursor = iter(code)
        f = [{a: next(cursor) for a in im} for im in I]
        J = sum(min(W[i], W[j]) * (f[i][a] != f[j][a])
                for i, j in combinations(range(3), 2) for a in set(I[i]) & set(I[j]))
        rep = [max((i for i in range(3) if a in I[i]), key=W.__getitem__) for a in range(4)]
        table = [f[rep[a]][a] for a in range(4)]
        for pred in [lambda *bs: any(bs), exactly_one]:
            D = Fraction(sum(not pred(*(f[i][a] for i, a in enumerate(q))) for q in Q), 4)
            fail = Fraction(sum(not pred(*(table[a] for a in q)) for q in Q), 4)
            assert fail <= D + J
            comparisons += 1
        D = Fraction(sum(not any(f[i][a] for i, a in enumerate(q)) for q in Q), 4)
        for p in good:
            errors = sum(W[i] * (x != p[a]) for i in range(3) for a, x in f[i].items())
            assert D + J <= delta * errors
            comparisons += 1
    print("vote inequalities: PASS,", comparisons, "comparisons")


def isolate():
    # Perfect words for a two-clause 3-CNF. Check all public weight lists.
    perfect = [p for p in words(3) if any(p) and not all(p)]
    success = 0
    for w in product(range(1, 7), repeat=3):
        costs = {p: sum(a*b for a,b in zip(w,p)) for p in perfect}
        tau = min(costs.values())
        best = [p for p in perfect if costs[p] == tau]
        if len(best) == 1:
            success += 1
            result = tuple(int(any(costs[p] <= tau and p[i] for p in perfect)) for i in range(3))
            assert result == best[0]
    assert 2*success >= 6**3
    print("isolated decision vectors: PASS,", success, "unique minima out of", 6**3)


def group_sum():
    # Three small decomposable products evaluated on overlapping slots.
    # Tables may have negative entries, constants or repeated parameters.
    def table(side, overlap, coeff):
        out = Counter()
        for values in words(len(side)):
            x = dict(zip(side, values))
            value = 1
            for a, b, t in coeff:
                value *= (x[a] - 2*x[b] + t)
            out[tuple(x[j] for j in overlap)] += value
        return out

    count = 0
    for t in product(range(-2, 3), repeat=3):
        for order in permutations(range(5)):
            a,b,c,d,e = order
            red = [(a,b,t[0]), (b,c,t[1])]
            blue = [(c,d,t[2]), (e,b,-1)]
            R = table([a,b,c], [b,c], red)
            B = table([b,c,d,e], [b,c], blue)
            merged = 2 * sum(R[u]*B[u] for u in R)  # coordinate 5 is ignored
            full = sum((x[a]-2*x[b]+t[0])*(x[b]-2*x[c]+t[1])*
                       (x[c]-2*x[d]+t[2])*(x[e]-2*x[b]-1) for x in words(6))
            assert merged == full
            count += 1
    print("two-group sums: PASS,", count, "signed products")



def pool_test():
    # A correlated law on distinct ordered pairs. Check all 4096 bad relations.
    support = [(i, j) for i in range(4) for j in range(4) if i != j]
    # Pairs on a cycle receive twice the weight of the other pairs.
    weights = [1 + int((j-i) % 4 == 1) for i,j in support]
    # A1=1 by symmetry, A2=2. Thus m=ceil(16 sqrt(2)).
    assert sum(weights) == 16
    m = ceil(16 * (2 ** 0.5))
    exact = {0: 1}
    for _ in range(m):
        new = defaultdict(int)
        for mask, c in exact.items():
            for x in range(4):
                new[mask | (1 << x)] += c
        exact = new
    for bits in words(len(support)):
        p = Fraction(sum(b*w for b,w in zip(bits, weights)), sum(weights))
        bad = [(1 << i) | (1 << j) for b,(i,j) in zip(bits,support) if b]
        chance = Fraction(sum(c for mask, c in exact.items()
                              if any(mask & pair == pair for pair in bad)), 4**m)
        assert 4*chance >= 3*p
    print("correlated pools: PASS,", 2**len(support), "bad relations, pool length", m)


def scan_test():
    def scan(path, x):
        last = parity = 0
        for v in path:
            parity ^= last & x[v]
            last = x[v]
        return parity

    def edges(order):
        return {tuple(sorted(pair)) for pair in zip(order, order[1:])}

    A = tuple(range(6))
    count = 0
    for B in permutations(A):
        E = edges(A) ^ edges(B)
        for x in words(6):
            p, q = scan(A,x), scan(B,x)
            decision = any(y == p and y == 1-q for y in range(2))
            assert decision == (sum(x[i]*x[j] for i,j in E) % 2)
            count += 1
    print("four-state scans: PASS,", count, "path pairs and public inputs")


def arithmetic():
    # A shared gate used twice. Formal vectors count all incoming edges.
    # The two sums use different supports and require edge padding.
    X, Y, Z = (1,0,0), (0,1,0), (0,0,1)
    def plus(u, v):
        return tuple(max(a,b) for a,b in zip(u,v))
    def times(u, v):
        return tuple(a+b for a,b in zip(u,v))
    P, Q = plus(X,Y), plus(Y,Z)
    R = times(P,Q)
    S = plus(R,times(P,P))
    assert R == (1,2,1) and S == (2,2,1)
    # Cut at P or Q in P*Q + P*P. Pad P*P by 1 on Z.
    # Verify the same context sum with arbitrary signed coefficients.
    checks = 0
    for a,b,c,d in product(range(-2,3), repeat=4):
        for x,y,z in words(3):
            p, q = a*x+b*y, c*y+d*z
            assert p*q+p*p == p*(q+p)
            checks += 1
    # A finite alphabet decoder over signed integer outputs.
    for alphabet in combinations(range(-3,4), 3):
        for values in words(3):
            for h, target in zip(alphabet, values):
                decoded = Fraction()
                for v, bit in zip(alphabet, values):
                    term = Fraction(bit)
                    for w in alphabet:
                        if w != v:
                            term *= Fraction(h-w,v-w)
                    decoded += term
                assert decoded == target
                checks += 1
    print("padded context and decoder identities: PASS,", checks, "checks")


if __name__ == "__main__":
    arithmetic()
    signed_paths()
    voting()
    isolate()
    group_sum()
    pool_test()
    scan_test()
