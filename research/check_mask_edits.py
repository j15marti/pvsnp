"""Finite checks for mask_edits.md. Requires Python 3.10+ with assertions."""
from itertools import combinations, product
from math import comb
from random import Random

rng = Random(3875)


def edge(i, j):
    return (min(i, j), max(i, j))


def edges(v):
    return set(combinations(sorted(v), 2))


def cliques(n, k, E):
    # Enumerate only complete prefixes, independent of gadget semantics.
    adj = [set() for _ in range(n)]
    for i, j in E:
        adj[i].add(j)

    def search(need, rest, chosen):
        if not need:
            yield frozenset(chosen)
        elif len(rest) >= need:
            for i in rest:
                yield from search(need-1, rest & adj[i], chosen+[i])
    return set(search(k, set(range(n)), []))


def layout(l):
    w = l//4
    return {(i, j): (i//w, (j-2*l)//w)
            for i in range(2*l) for j in range(2*l, 3*l)}


def private_tests(l):
    rect = layout(l)
    n, q = 3*l, 2*l
    count = 0
    for number, (e, f) in enumerate(combinations(rect, 2)):
        if l > 4 and number % 47:
            continue
        enabled = {h for h in rect if rect[h] in {rect[e], rect[f]}}
        touched = set().union(*enabled)
        assert len(touched) <= l
        free = sorted(set(range(n))-touched)
        c = set(free[:q-3])
        a, b = free[q-3:q-1]
        core = {h for h in edges(range(n)) if c.intersection(h)}
        core.update(edge(a, i) for i in e)
        core.update(edge(b, i) for i in f)
        for u, v in product(range(2), repeat=2):
            E = core | {h for h in enabled-{e, f} if rng.randrange(2)}
            want = set()
            for flag, h, gate in ((u, e, a), (v, f, b)):
                if flag:
                    E.add(h)
                    want.add(frozenset(c | {gate} | set(h)))
            assert cliques(n, q, E) == want
            count += 1
    return count


def parity():
    for l in range(1, 9):
        rows = range(1 << l)
        ones = max(rows)
        both = sum(a == ones or b == ones for a, b in product(rows, repeat=2))
        assert both == 2**(l+1)-1 and both**l % 2 == 1
    for h, x, y in product(range(2), repeat=3):
        assert (not any(((1^h)*(1^x), (1^h)*(1^y), h*x*y))) == bool(h ^ x*y)


def fibers():
    # All injective linear embeddings of two free bits into four pins.
    cases = 0
    for a, b in product(range(1, 16), repeat=2):
        if a == b:
            continue
        for origin in range(16):
            points = [origin, origin ^ a, origin ^ b, origin ^ a ^ b]
            independent = 0
            for i, j in combinations(range(4), 2):
                proj = [((z >> i) & 1, (z >> j) & 1) for z in points]
                if len(set(proj)) == 4:
                    independent += 1
                    assert sum(u != v for u, v in proj) == 2
                    for fixed in (0, 1):
                        assert sum(u != v and u != fixed for u, v in proj) == 1
            assert independent >= comb(2, 2)
            cases += 1
    return cases


def acquisition(l):
    n, q = 3*l, 2*l
    rect = layout(l)
    twin = {(i, i+l) for i in range(l)}
    graph = edges(range(n))-twin
    singles = set(range(q, n))
    answers = cliques(n, q, graph)
    assert len(answers) == 2**l
    best = 10**9
    for answer in answers:
        selected = edges(answer)
        cross = selected & rect.keys()
        rows = edges(answer-singles)
        touched = {rect[h] for h in cross}
        assert len(cross) == l*l and len(touched) >= 16
        for h in cross | rows:
            assert any(not set(h) <= w for w in answers)
        for group in touched:
            changed = {h for h in rect if rect[h] == group}
            assert selected & changed
            assert any(not (edges(w) & changed) for w in answers)
        best = min(best, 2*len(cross)+len(rows)+len(touched)+len(twin))
    for h, f in product(twin, edges(singles)):
        w = set(range(l)) | set(h) | (singles-{f[0]})
        assert len(w) == q and edges(w) <= ((graph | {h})-{f})
    assert best == 2*l*l + comb(l, 2) + 16 + l
    return best


if __name__ == '__main__':
    parity()
    print('Pair settings', private_tests(4), private_tests(8))
    print('Affine fibers', fibers())
    print('Literal acquisitions', acquisition(4), acquisition(8))
    print('U3872-U3875 checks passed')
