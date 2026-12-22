"""Finite controls for Changes.tex. Python 3.11+, no dependencies.
Assertions test binary algebra and semantics. They do not implement the
full resolution checker, its time model, or any infinite premise.
"""
from itertools import combinations, product
from functools import reduce
from operator import xor
from random import Random

rng = Random(20261222)


def span_data(rows):
    # Return indices of independent original rows and their coordinate expansions.
    heads, keep, coeff = {}, [], []
    for i, value in enumerate(rows):
        v, c = value, 0
        while v:
            p = v.bit_length() - 1
            if p not in heads:
                unit = 1 << len(keep)
                heads[p] = (v, unit ^ c)
                keep.append(i)
                c = unit
                break
            u, d = heads[p]
            v ^= u
            c ^= d
        coeff.append(c)
        assert value == reduce(xor, (rows[j] for k, j in enumerate(keep) if c >> k & 1), 0)
    return keep, coeff


def assignments(mask):
    a = mask
    while True:
        yield a
        if not a:
            break
        a = (a - 1) & mask


def cut(F, mask, candidates=None):
    rest = list(assignments((len(F) - 1) ^ mask))
    if candidates is None:
        candidates = assignments(mask)
    return [sum(F[x | u] << i for i, u in enumerate(rest)) for x in candidates]


def rank(F, m):
    return len(span_data(cut(F, m))[0])


def check_prefix():
    cases = 0
    for a in range(1, 6):
        for _ in range(15):
            F = [rng.randrange(2) for _ in range(1 << (a+2))]
            T = 1 << a
            D = [x ^ (F[i-1] if i % T else 0) for i, x in enumerate(F)]
            for i in range(len(F)):
                assert F[i] == reduce(xor, D[i-i%T:i+1], 0)
            for m in range(1, len(F)-1):
                x, y = rank(F, m), rank(D, m)
                assert x <= (a+1)*y and y <= (a+1)*x
                cases += 1
    print('Prefix and inverse cut comparisons:', cases)


def random_tree(n):
    leaves = list(range(n))
    while len(leaves) > 1:
        rng.shuffle(leaves)
        leaves.append((leaves.pop(), leaves.pop()))
    return leaves[0]


class Node:
    # Build minimal coordinates directly from a small truth table.
    def __init__(self, tree, F):
        self.leaf = isinstance(tree, int)
        if self.leaf:
            self.mask = 1 << tree
            self.candidates = [0, self.mask]
        else:
            self.left, self.right = [Node(u, F) for u in tree]
            self.mask = self.left.mask | self.right.mask
            self.candidates = [a | b for a in self.left.reps for b in self.right.reps]
        rows = cut(F, self.mask, self.candidates)
        keep, self.coeff = span_data(rows)
        self.reps = [self.candidates[i] for i in keep]
        assert len(self.reps) == rank(F, self.mask)
        self.out = [F[x] for x in self.reps]

    def combine(self, a, b):
        return reduce(xor, (c for i, c in enumerate(self.coeff)
                            if a >> (i//len(self.right.reps)) & 1
                            and b >> (i%len(self.right.reps)) & 1), 0)

    def dot(self, v):
        return reduce(xor, (x for i, x in enumerate(self.out) if v >> i & 1), 0)

    def value(self, x):
        if self.leaf:
            return self.coeff[bool(x & self.mask)]
        return self.combine(self.left.value(x), self.right.value(x))

    def visit(self):
        if not self.leaf:
            yield from self.left.visit()
            yield from self.right.visit()
        yield self

    def summed_basis(self, fixed, points):
        # A direct sum of restrictions using the same assignment on all free leaves.
        if self.leaf:
            values = (0,) if fixed & self.mask else (0, self.mask)
            vecs = [tuple(self.coeff[bool((x | a) & self.mask)] for a in points)
                    for x in values]
        else:
            L = self.left.summed_basis(fixed, points)
            R = self.right.summed_basis(fixed, points)
            vecs = [tuple(self.combine(x, y) for x, y in zip(a, b)) for a in L for b in R]
        packed = [sum(x << (i*len(self.reps)) for i, x in enumerate(row)) for row in vecs]
        return [vecs[i] for i in span_data(packed)[0]]


def equal(A, B):
    for v in A.visit():
        for x, c in zip(v.candidates, v.coeff):
            points = [x] + [a for i, a in enumerate(v.reps) if c >> i & 1]
            for vector in B.summed_basis(v.mask, points):
                if reduce(xor, map(B.dot, vector), 0):
                    return False
    return all(B.dot(B.value(x)) == a for x, a in zip(A.reps, A.out))


def check_trees():
    counts = [0, 0]
    for n in range(2, 8):
        for i in range(36):
            F = [rng.randrange(2) if i % 9 else 0 for _ in range(1 << n)]
            G = F.copy()
            if i % 2:
                G[rng.randrange(len(F))] ^= 1
            A, B = Node(random_tree(n), F), Node(random_tree(n), G)
            assert all(A.dot(A.value(k)) == v for k, v in enumerate(F))
            assert all(B.dot(B.value(k)) == v for k, v in enumerate(G))
            assert equal(A, B) == (F == G)
            counts[F == G] += 1
    print('Different-tree equality tests, identical / different:', counts[1], '/', counts[0])


def check_product():
    # Test a product of three aligned tree outputs by spanning their tensor images.
    def span(nodes):
        if nodes[0].leaf:
            candidates = [tuple(u.coeff[i] for u in nodes) for i in (0, 1)]
        else:
            L, R = [span([getattr(v, side) for v in nodes]) for side in ('left', 'right')]
            candidates = [tuple(v.combine(x, y) for v, x, y in zip(nodes, a, b))
                          for a in L for b in R]
        packed = []
        for item in candidates:
            value = 1
            for v, block in zip(nodes, item):
                value = sum(block << (i*len(v.reps)) for i in range(value.bit_length())
                            if value >> i & 1)
            packed.append(value)
        return [candidates[i] for i in span_data(packed)[0]]
    stats = [0, 0]
    for n in range(2, 7):
        for i in range(24):
            cols = [[rng.randrange(2) for _ in range(1 << n)] for _ in range(3)]
            if i % 2:
                cols[-1] = [1 ^ (x & y) for x,y in zip(*cols[:2])]
            tr = random_tree(n)
            nodes = [Node(tr, F) for F in cols]
            ok = not any(all(v.dot(x) for v,x in zip(nodes, a)) for a in span(nodes))
            assert ok == (not any(all(row) for row in zip(*cols)))
            stats[ok] += 1
    print('Product-span tests, zero / nonzero:', stats[1], '/', stats[0])

def check_pulses():
    checked = 0
    for T in (2,4,8,16):
        for t in range(T+1):
            assert (t-T) % (8*T) == (7*T+t) % (8*T)
        permitted = [((1 << (8*T))-1) ^ (1 << ((t-T) % (8*T))) for t in range(T+1)]
        assert len(span_data(permitted)[0]) == T+1
        checked += 1
    print('Full time-cut pulse ranks:', checked)


def check_code():
    # Length-eight affine truth tables, dimension four and distance four.
    code = [sum((((a & x).bit_count()+b) % 2) << x for x in range(8))
            for a in range(8) for b in range(2)]
    assert min(v.bit_count() for v in code if v) == 4
    count = 0
    for S in combinations(range(8), 3):
        mask = sum(1 << i for i in S)
        fiber = max(sum((v & mask)==(w & mask) for v in code) for w in code)
        assert fiber == 2
        for _ in range(30):
            subset = set(rng.sample(code, rng.randrange(1, 17)))
            F = [int(x in subset) for x in range(256)]
            R = rank(F, mask)
            assert R == len({x & mask for x in subset})
            if R < 8:
                assert len(subset) <= fiber * rank([1 ^ x for x in F], mask)
            assert len(subset) <= fiber * R
            count += 1
    print('Disjoint row support and projection-fiber controls:', count)


def check_quadratic():
    pairs = 7
    n = 1 << pairs
    rows = [sum(((x & y).bit_count() % 2) << y for y in range(n)) for x in range(n)]
    assert len(set(rows)) == n and len(span_data(rows)[0]) == pairs
    print('Quadratic control, distinct rows / rank:', n, '/', pairs)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions are required. Run without -O.')
    check_prefix()
    check_trees()
    check_product()
    check_pulses()
    check_code()
    check_quadratic()
    print('All finite controls passed. No infinite premise or separation tested.')
