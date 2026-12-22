"""Finite controls for CAS-18. Python 3.10+, no dependencies."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, prod
from random import Random


def capacity(d, k):
    return sum(comb(d, i) for i in range(k + 1))


def check_collectors():
    def visit(low, high, d, k, path, limit, positive, negative):
        assert high - low == capacity(d, k)
        assert low in positive and high in negative
        if d * k == 0:
            assert high == low + 1
            return 1
        pivot = low + capacity(d - 1, k - 1)
        height = 1 + max((h for p, h in path if p > pivot), default=0)
        assert height <= limit and low < pivot < high
        path = path + [(pivot, height)]
        left = visit(low, pivot, d - 1, k - 1, path, limit,
                     positive, negative | {pivot})
        right = visit(pivot, high, d - 1, k, path, limit,
                      positive | {pivot}, negative)
        return left + right

    trees = leaves = 0
    for d in range(13):
        for k in range(d + 1):
            m = capacity(d, k)
            count = visit(0, m, d, k, [], k, {0}, {m})
            assert count == m
            trees += 1
            leaves += count
            for i in range(1, d + 1):
                for level in range(1, k + 1):
                    assert 1 + sum(capacity(d - j, k - level - 1)
                                   for j in range(i + 1, d + 1)) == capacity(d - i, k - level)
    print("Collector search trees:", trees, "leaves:", leaves)


def check_cones():
    # Cell, private intermediate and output layers on a small spacetime grid.
    pts = [(t, j, 2 * t - z) for t in range(5) for j in range(-4, 5)
           for z in range(1 + int(t > 0))] + [(4, 0, 9)]

    def before(u, v):
        t, j, a = u
        r, k, b = v
        return a < b and abs(j - k) <= r - t

    pred = {v: {u for u in pts if before(u, v)} for v in pts}
    edges = 0
    for v in pts:
        assert v not in pred[v]
        for u in pred[v]:
            assert pred[u] <= pred[v]
            edges += 1
    for t in range(1, 5):
        for j in range(-3, 4):
            z = (t, j, 2 * t - 1)
            out = (t, j, 2 * t)
            for shift in (-1, 0, 1):
                assert (t - 1, j + shift, 2 * t - 2) in pred[z if shift < 1 else out]
            assert z in pred[out]
    for d in range(1, 31):
        chain = [(d - i, 2 * i + 2, 2 * (d - i)) for i in range(d)]
        assert all(not before(v, u) for u, v in combinations(chain, 2))
    print("Tape-order vertices:", len(pts), "strict ordered pairs:", edges)


def check_macro():
    # Use a partial order given by the actual rule ancestry and equal-rank siblings.
    rng = Random(180)
    masks = joins = 0
    for _ in range(80):
        n = 6
        ranks = [0, 0, 1, 2, 2, 3]
        rules = []
        pred = []
        for i in range(n):
            older = [j for j in range(i) if ranks[j] < ranks[i]]
            options = [set(a) for d in range(3) for a in combinations(older, d)]
            rs = [a for a in options if rng.random() < 0.27]
            rules.append(rs)
            direct = set().union(*rs)
            pred.append(direct.union(*(pred[z] for z in direct)))
        sets = [set(c) for k in range(n + 1) for c in combinations(range(n), k)]

        def local(v, outer, mask, pins):
            return v in mask and all(ranks[u] <= ranks[v] and
                    (u in pins or (u in outer and ranks[u] < ranks[v])
                     or any(p <= mask for p in rules[u])) for u in mask)

        def valid(proof, pins):
            return all(local(v, proof.keys(), m, pins) for v, m in proof.items())

        def available(pins):
            candidates = []
            for outer in sets:
                proof = {}
                for v in sorted(outer):
                    good = [m for m in sets if local(v, outer, m, pins)]
                    if not good:
                        break
                    proof[v] = rng.choice(good)
                else:
                    assert valid(proof, pins)
                    for v in proof:
                        trimmed = {u: proof[u] & (pred[u] | {u})
                                   for u in proof if u in pred[v] | {v}}
                        assert valid(trimmed, pins)
                        candidates.append((v, trimmed))
            return candidates

        base = available(set())
        masks += len(base)
        for pin in sorted({p for p, _ in base}):
            prior = [proof for v, proof in base if v == pin]
            derived = available({pin})
            masks += len(derived)
            for v, proof in derived:
                if any(pin in m for m in proof.values()):
                    combined = {**proof, **rng.choice(prior)}
                    assert set(combined) <= pred[v] | {v}
                    assert valid(combined, set())
                    joins += 1
    assert joins > 100
    print("Trimmed macro proofs:", masks, "pin substitutions:", joins)


def check_history():
    rng = Random(181)
    checks = 0
    for _ in range(100):
        transitions = {(q, a): (rng.randrange(4), rng.randrange(2), rng.randrange(-1, 2))
                       for q in range(4) for a in range(2)}
        start = {j: rng.randrange(2) for j in range(5)}
        tape = start.copy()
        pos = state = 0
        log = []
        rows = []
        freeze = rng.randrange(1, 41)
        for t in range(61):
            read = tape.get(pos, 0)
            log.append((pos, state, read))
            rows.append((pos, state, tape.copy()))
            if t < freeze:
                state, tape[pos], move = transitions[state, read]
                pos += move
        for t, (p, state, tape) in enumerate(rows):
            r = min(t, freeze)
            assert (p, state) == log[r][:2]
            for j in range(-41, 46):
                last = max((u for u in range(r) if log[u][0] == j), default=-1)
                symbol = start.get(j, 0) if last < 0 else transitions[log[last][1:]][1]
                assert tape.get(j, 0) == symbol
                checks += 1
    print("Reconstructed tape cell values:", checks)


@lru_cache(None)
def round_mgf(x, mask):
    # Exact rational calculation at exp(lambda)=2 for a fixed correctness set.
    fractional = [i for i, v in enumerate(x) if 0 < v < 1]
    if not fractional:
        return F(2 ** sum(int(x[i]) for i in mask))
    i, j = fractional[:2]
    up = min(1 - x[i], x[j])
    down = min(x[i], 1 - x[j])

    def child(amount):
        y = list(x)
        y[i] += amount
        y[j] -= amount
        assert sum(y) == sum(x)
        return round_mgf(tuple(y), mask)

    val = (down * child(up) + up * child(-down)) / (up + down)
    assert val <= prod(1 + x[k] for k in mask)
    return val


def check_rounding():
    count = 0
    for v in product(range(4), repeat=5):
        if sum(v) % 3:
            continue
        x = tuple(F(i, 3) for i in v)
        for size in range(6):
            for mask in combinations(range(5), size):
                val = round_mgf(x, mask)
                assert val <= prod(1 + x[k] for k in mask)
                if len(mask) == 1:
                    assert val == 1 + x[mask[0]]
                count += 1
    print("Exact rounding distribution / correctness-set pairs:", count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check_collectors()
    check_cones()
    check_macro()
    check_history()
    check_rounding()
    print("All finite controls passed. No asymptotic separation is tested.")
