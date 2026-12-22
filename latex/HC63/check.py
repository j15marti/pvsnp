"""Finite checks for HC63. Standard library only. Does not decide H63."""
from itertools import product, combinations
from fractions import Fraction as Q
from collections import Counter
from random import Random

rng = Random(630063)
counts = Counter()


def words(n):
    return product((0, 1), repeat=n)


def basis(vectors):
    pivots = {}
    for x in vectors:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return tuple(pivots.values())


def dot(x, y):
    return (x & y).bit_count() % 2


def outer(x, y, width):
    return sum(y << (width * i) for i in range(x.bit_length()) if (x >> i) & 1)


def tree(n):
    nodes = [frozenset([i]) for i in range(n)]
    edges = []
    while len(nodes) > 1:
        a = nodes.pop(rng.randrange(len(nodes)))
        b = nodes.pop(rng.randrange(len(nodes)))
        edges.extend((a, b))
        nodes.append(a | b)
    return edges


def split(edges, marked):
    side = max(edges, key=lambda e: min(len(e & marked), len(marked - e)))
    a, b = side & marked, marked - side
    if len(marked) >= 2:
        assert min(len(a), len(b)) * 3 >= len(marked)
    return a, b


def cuts():
    for n in range(6, 100):
        for _ in range(6):
            u = set(range(n))
            a, b = split(tree(n), u)
            c, d = split(tree(n), u)
            assert max(min(len(a & c), len(b & d)), min(len(a & d), len(b & c))) * 6 >= n
            for i in range(2):
                edges = tree(n)
                marked = a if i == 0 else b
                left, right = split(edges, marked)
                e = next(e for e in edges if e & marked == left)
                if i == 0:
                    a, b = (right, b & e) if len(b & e) * 2 >= len(b) else (left, b - e)
                else:
                    b, a = (right, a & e) if len(a & e) * 2 >= len(a) else (left, a - e)
            assert not a & b and min(len(a), len(b)) * 18 >= n
            counts['cuts'] += 1


def boundary():
    # Left/right boundary vectors on unrelated trees, with two private choices
    # on each side of each tree. These are exact post-cut instances.
    for k in (2, 3):
        for _ in range(300):
            w = rng.randrange(1, 5)
            left, right = [[[[rng.randrange(1 << w) for _ in range(2)]
                               for _ in range(k)] for _ in range(4)] for _ in range(2)]
            def span(side):
                out = []
                for row in side:
                    vectors = [1]
                    for choices in row:
                        vectors = [outer(a, b, w) for a in vectors for b in basis(choices)]
                    out.extend(vectors)
                return basis(out)
            got = any(dot(a, b) for a in span(left) for b in span(right))
            want = any(all(any(dot(u, v) for u in x for v in y) for x, y in zip(a, b))
                       for a in left for b in right)
            assert got == want
            counts['boundary'] += 1


def value(query, word):
    return tuple((word[i] if i >= 0 else 0) ^ b for i, b in query)


def constraints(q, w, l):
    # Use one graph vertex for the constant zero. Every edge carries an XOR bit.
    root = 2*l
    adj = [[] for _ in range(root + 1)]
    for (i, a), (j, b) in zip(q, w):
        u, v = (i if i >= 0 else root), (l+j if j >= 0 else root)
        adj[u].append((v, a ^ b))
        adj[v].append((u, a ^ b))
    assigns, comps = {}, []
    for i in [root] + list(range(root)):
        if i in assigns:
            continue
        assigns[i] = 0
        todo, members = [i], []
        while todo:
            u = todo.pop()
            members.append(u)
            for v, b in adj[u]:
                if v in assigns and (assigns[v] ^ assigns[u]) != b:
                    return None
                if v not in assigns:
                    assigns[v] = assigns[u] ^ b
                    todo.append(v)
        if i != root:
            comps.append(members)
    return assigns, comps


def collisions():
    for l in range(1, 6):
        u = list(words(l))
        for _ in range(160):
            def query():
                return [(rng.randrange(-1, l), rng.randrange(2)) for _ in range(l+1)]
            q, w = query(), query()
            f, g = [{z: rng.randrange(2) for z in u} for _ in range(2)]
            actual = {(z, y) for z in u for y in u if value(q,z) == value(w,y)}
            result = constraints(q, w, l)
            got = set()
            if result is not None:
                signs, comps = result
                k = sum(len(c) >= 3 for c in comps)
                m = sum(len(c) == 2 for c in comps)
                assert 3*k+2*m <= 2*l and 6*k+5*m <= 5*l
                for choices in words(len(comps)):
                    x = [signs[i] for i in range(2*l)]
                    for c, bit in zip(comps, choices):
                        for i in c:
                            x[i] ^= bit
                    got.add((tuple(x[:l]), tuple(x[l:])))
                t = rng.randint(0, l)
                pairs = {z[:t]+y[:t] for z,y in got}
                origin = next(iter(pairs))
                offsets = [sum((a ^ b) << i for i, (a,b) in enumerate(zip(p,origin))) for p in pairs]
                assert len(pairs) == 1 << len(basis(offsets))
                counts['nonempty_projections'] += 1
            assert got == actual
            pos = {value(q,z) for z in u if f[z]}
            neg = {value(w,y) for y in u if g[y]}
            assert bool(pos & neg) == any(f[z] and g[y] for z,y in got)
            counts['signed_pairs'] += 1


def comparison():
    for m in range(2, 7):
        for a in range(2*m+1):
            if not 2*m <= 3*a <= 4*m:
                continue
            for members in combinations(range(2*m), a):
                side = set(members)
                x = [sum((i in side) != (m+(i+j) % m in side) for i in range(m)) for j in range(m)]
                assert sum(x)*9 >= 4*m*m and max(x)*9 >= 4*m
                counts['matching_cuts'] += 1
        for z in words(2*m):
            for j in range(m):
                def table(y):
                    return all(y[i] == y[m+(i+j)%m] for i in range(m))
                for i in range(m):
                    v = m+(i+j)%m
                    y = list(z)
                    y[i] = y[v] = 0
                    assert table(z) == (table(y) and z[i] == z[v])
                    counts['projection_clauses'] += 1


def density():
    for l in range(1, 9):
        for n in range(2**l+1):
            for gamma in (Q(1, 2), Q(1, 10), Q(1, 100)):
                k = 1
                while (1+gamma)**k <= 4*(k*l+1):
                    k *= 2
                h = -(-n // (1+gamma))
                if h > 1:
                    threshold = (k*l+1)*(h-1)**k
                    size = 1 << threshold.bit_length()
                    assert threshold < size and size*2 <= n**k
                assert h <= n and h*(1+gamma) >= n
                counts['density'] += 1
    for n in range(1, 500):
        for t in range(n//5+1):
            assert 45*(18*t+17*(n-t)) <= 18*43*n
            assert 15*(6*t+2*(n-t)) <= 3*14*n
            if 8*t <= n:
                assert 48*(12*t+5*(n-t)) <= 6*47*n
            counts['costs'] += 1



def paid_deletion():
    for _ in range(500):
        m = rng.randint(2, 9)
        # Two positive and two negative occurrences, each in a separate clause.
        addr = [[rng.randrange(7) for _ in range(m)] for _ in range(4)]
        on = [[rng.randrange(4) != 0 for _ in range(m)] for _ in range(4)]
        cells = [list(range(m//2)), list(range(m//2, m))]
        deleted, loss = set(), 0
        base = {z for z in range(m) if all(f[z] for f in on)}
        for i, j in product((0,1),(2,3)):
            for a,b in product(cells, repeat=2):
                end = rng.randrange(2)
                bad = {(z,w)[end] for z in a for w in b
                       if on[i][z] and on[j][w] and addr[i][z] == addr[j][w]}
                deleted.update(bad)
                loss += len(bad)
        live = set(range(m)) - deleted
        assert len(base & live) >= len(base) - loss
        assert not any(on[i][z] and on[j][w] and addr[i][z] == addr[j][w]
                       for i,j,z,w in product((0,1),(2,3),live,live))
        counts['deletions'] += 1


def upper():
    for l in range(1, 9):
        for n in range(1, 2**l):
            for rho in (Q(1,2), Q(1,10), Q(1,100)):
                k = 1
                while (1+rho)**k <= 4*(k*l+1):
                    k *= 2
                u = min(2**l, int((1+rho)*n))
                if u < 2**l:
                    m = k*l
                    limit = ((u+1)**k-1) // (m+1)
                    j = min(m, limit.bit_length()-1)
                    assert (m+1)*(1<<j) < (u+1)**k
                    assert j == m or (1<<j) > 2*n**k
                counts['upper_rounding'] += 1


def walsh(vals):
    return [sum(x*(-1)**dot(i,j) for j,x in enumerate(vals)) for i in range(len(vals))]


def joins():
    # Independent seed coordinates in the normal form. Use naive rectangular
    # multiplication here to test the identity rather than its speed.
    for _ in range(250):
        x,y,z,p,h = [1 << rng.randrange(3) for _ in range(5)]
        direct = transformed = 0
        for _ in range(h):
            def tab(a,b):
                return {(i,j): [rng.randrange(-3,4) for _ in range(p)]
                        for i,j in product(range(a),range(b))}
            f,g,k = tab(x,y), tab(x,z), tab(y,z)
            direct += sum(f[i,j][u]*g[i,w][v]*k[j,w][u^v]
                          for i,j,w,u,v in product(range(x),range(y),range(z),range(p),range(p)))
            F,G,K = [{key:walsh(val) for key,val in d.items()} for d in (f,g,k)]
            transformed += sum(sum(F[i,j][a]*G[i,w][a] for i in range(x))*K[j,w][a]
                               for j,w,a in product(range(y),range(z),range(p)))
        assert transformed == p*direct
        counts['walsh_joins'] += 1


def pair_sums():
    for _ in range(250):
        l = rng.randint(1,5)
        q = [(rng.randrange(-1,l),rng.randrange(2)) for _ in range(l)]
        w = [(rng.randrange(-1,l),rng.randrange(2)) for _ in range(l)]
        rows = [[rng.randrange(1<<l) for _ in range(rng.randrange(l+1))] for _ in range(2)]
        tables = [[rng.randrange(-3,4) for _ in words(len(r))] for r in rows]
        def mapping(side,z):
            word = sum(b<<i for i,b in enumerate(z))
            return sum(dot(word,v)<<i for i,v in enumerate(rows[side]))
        freq = Counter((mapping(0,z),mapping(1,y)) for z,y in product(words(l),repeat=2)
                       if value(q,z) == value(w,y))
        if freq:
            assert len(set(freq.values())) == 1
            # Equal-key joins of an affine relation form disjoint rectangles.
            neighborhoods = {a: frozenset(b for u,b in freq if u == a) for a,b in freq}
            groups = set(neighborhoods.values())
            assert all(not (a & b) for a,b in combinations(groups,2))
            joined = sum(sum(tables[0][a] for a in neighborhoods if neighborhoods[a] == g)
                         * sum(tables[1][b] for b in g) for g in groups)
            assert joined * next(iter(freq.values())) == sum(
                v*tables[0][a]*tables[1][b] for (a,b),v in freq.items())
        counts['affine_pairs'] += 1


if __name__ == '__main__':
    cuts()
    boundary()
    collisions()
    comparison()
    density()
    paid_deletion()
    upper()
    joins()
    pair_sums()
    for name, count in sorted(counts.items()):
        print(name, count)
