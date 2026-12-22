"""Reproduce the finite checks for Indexed.tex with Python 3.10+.

Run python3 check.py to verify the example on disk, or use --emit to rebuild it.
All comparisons are exact. The experiments do not test the printer hypothesis.
"""
import argparse
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path


def bits(n):
    return product((0, 1), repeat=n)


def check_gadgets():
    constants = [(f, g, a, b, t) for f, g, a, b, t in bits(5)
                 if f+a+b == g+a+b == f+g+t == t+a+f == 1]
    assert constants == [(0, 0, 0, 1, 1)]
    for x, z in bits(2):
        rows = [(y, c, p, q, d) for y, c, p, q, d in bits(5)
                if y+p+1-x == y+q+1-z == p+q+d == y+c == 1]
        assert len(rows) == 1 and rows[0][0] == x*z
    print("Gadgets: 32 constant assignments and 128 AND rows verified.")


def example(table):
    """Each seed compares its bit with both neighbors of the square, plus a pin."""
    values = dict(F=0, G=0, a=0, b=1, T=1)
    mates = {}
    triples, origins, clauses = [], [], []

    def pair(x, nx, bit):
        values[x], values[nx] = bit, 1-bit
        mates[x], mates[nx] = nx, x

    for z, bit in enumerate(table):
        pair(f"X{z}", f"N{z}", bit)

    def add(*t):
        assert len(set(t)) == len(t) == 3
        triples.append(t)
        origins.append((seed, role))

    def gate(x, z, prefix):
        y, c, p, q, d = [prefix+k for k in "ycpqd"]
        pair(y, c, values[x]*values[z])
        values[p] = values[x]-values[y]
        values[q] = values[z]-values[y]
        values[d] = 1-values[p]-values[q]
        add(y, p, mates[x])
        add(y, q, mates[z])
        add(p, q, d)
        add(y, c, "F")
        return y

    for seed in range(4):
        role = "constant"
        add("F", "a", "b")
        add("G", "a", "b")
        add("F", "G", "T")
        add("T", "a", "F")
        role = "complement"
        for z in sorted({0, seed, seed ^ 1, seed ^ 2}):
            add(f"X{z}", f"N{z}", "F")
        local = [(f"{s}{seed}", f"{s}{seed^a}", f"{s}{seed^a}")
                 for a in (1, 2) for s in ("X", "N")] + [("N0",)*3]
        clauses.append(local)
        for i, clause in enumerate(local):
            role = f"clause-{i}"
            x, y, z = [mates[k] for k in clause]
            root = gate(gate(x, y, f"{seed}.{i}.1."), z, f"{seed}.{i}.2.")
            add(root, "T", "F")

    # Every key collides on purpose. Complete tuples determine reuse.
    buckets = defaultdict(list)
    nodes = []

    def intern(*key):
        bucket = buckets[0]
        for old, number in bucket:
            if key == old:
                return number
        number = len(nodes)
        nodes.append(key)
        bucket.append((key, number))
        return number

    wires = {name: intern("input", name) for name in sorted(values)}
    outputs = []
    for triple in triples:
        u, v, w = [wires[k] for k in triple]
        uv = intern("OR", u, v)
        empty = intern("NOT", intern("OR", uv, w))
        multiple = intern("OR", intern("AND", u, v), intern("AND", uv, w))
        outputs.append(intern("OR", empty, multiple))

    def evaluate(assignment):
        cache = []
        for op, *arg in nodes:
            if op == "input":
                bit = assignment[arg[0]]
            elif op == "NOT":
                bit = 1-cache[arg[0]]
            elif op == "OR":
                bit = cache[arg[0]] | cache[arg[1]]
            else:
                assert op == "AND"
                bit = cache[arg[0]] & cache[arg[1]]
            cache.append(bit)
        return [cache[k] for k in outputs]

    failures = evaluate(values)
    assert failures == [int(sum(values[x] for x in t) != 1) for t in triples]
    for z, group in enumerate(clauses):
        passed = all(any(values[x] for x in c) for c in group)
        assert passed == all(f == 0 for f, (s, _) in zip(failures, origins) if z == s)
    if not any(failures):
        # Changing any one variable must break a positive exact-one equation.
        for x in values:
            assert any(evaluate({**values, x: 1-values[x]}))
    return dict(notes="Zero-based IDs. Xj is bit j, Nj its complement. Each output "
                "is 1 on violation of the aligned triple. Origins give seed and role.",
                table=table, clauses_by_seed=clauses, triples=triples, origins=origins,
                full_assignment=values, nodes=nodes, failure_outputs=outputs), not any(failures)


def check_example(emit):
    perfect = [data for table in bits(4) for data, passed in [example(table)] if passed]
    assert len(perfect) == 1 and perfect[0]["table"] == (0, 1, 1, 0)
    data = perfect[0]
    path = Path(__file__).with_name("example.json")
    payload = json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n"
    if emit:
        path.write_text(payload, encoding="utf-8")
    assert path.read_text(encoding="utf-8") == payload
    print("Square: all 16 tables and 64 seed checks agree. Unique table 0110.")
    print("Index: %d variables, %d triples, %d circuit nodes, %d distinct outputs."
          % (len(data["full_assignment"]), len(data["triples"]),
             len(data["nodes"]), len(set(data["failure_outputs"]))))
    print("Forced hash collisions and every one-bit mutation of the extension checked.")


def check_loss():
    # Use units of 1/16 and clear denominators.
    count = 0
    for t in product(range(-16, 33), repeat=3):
        votes = [int(z > 8) for z in t]
        missed = any(abs(z-16*b) >= 2 for z, b in zip(t, votes))
        bad = missed or sum(votes) != 1
        real = 4*256*(sum(t)-16)**2 + 100*sum((z*(16-z))**2 for z in t)
        assert real >= int(bad)*16**4
        if all(z % 16 == 0 for z in t):
            integer = (sum(t)-16)**2 + sum(z*(z-16) for z in t)
            assert integer >= int(bad)*256
        count += 1
    print(f"Loss: {count} exact grid triples verified.")


def mul(a, b):
    # GF(8) with modulus X^3+X+1.
    z = 0
    while b:
        if b & 1:
            z ^= a
        a <<= 1
        if a & 8:
            a ^= 11
        b >>= 1
    return z


def trace(a):
    b = mul(a, a)
    result = a ^ b ^ mul(b, b)
    assert result in (0, 1)
    return result


def check_mixing():
    for d in (1, 2, 3):
        n = 1 << d
        hist = Counter()
        for y, v in product(range(8), repeat=2):
            h = 0
            for j in range(d):
                h |= trace(v) << j
                v = mul(v, y)
            hist[h] += 1
        assert sum(hist.values()) == 64
        bias = max(abs(sum(w*(-1)**((h & a).bit_count()) for h, w in hist.items()))
                   for a in range(1, n))
        assert bias <= 8*(d-1)
        sets = [[i for i in range(n) if x >> i & 1] for x in range(1 << n)]
        largest = 0
        for left in sets:
            row = [sum(hist[i ^ j] for i in left) for j in range(n)]
            for right in sets:
                delta = abs(n*sum(row[j] for j in right) - 64*len(left)*len(right))
                largest = max(largest, delta)
                assert delta <= bias*n*n
        print(f"Shifts D={d}: {len(sets)**2} indicator pairs. Bias {bias}/64,"
              f" max discrepancy {largest}/{64*n*n}.")


def parity(word):
    return sum(x*y for x, y in zip(word, word[1:])) & 1


def check_states():
    states = {(x, 0): {(x,)} for x in (0, 1)}
    transitions = 0
    for m in range(3, 14, 2):
        children = defaultdict(dict)
        for (x, old), domain in states.items():
            for u, y in bits(2):
                h = (old ^ (x*u)) ^ (u*y)
                g = old ^ ((x*u) ^ (u*y))
                assert g == h and (x, u) not in children[y, h]
                children[y, h][x, u] = {w+(u, y) for w in domain}
                transitions += 1
        states = {}
        for state, parts in children.items():
            for (x, u), words in parts.items():
                assert all(w[-3:-1] == (x, u) for w in words)
            full = set.union(*parts.values())
            assert len(full) == sum(map(len, parts.values()))
            states[state] = full
        direct = defaultdict(set)
        for word in bits(m):
            direct[word[-1], parity(word)].add(word)
        assert direct == states
        print(f"Path m={m}: {1<<m} seeds, {len(states)} states,"
              f" {transitions} cumulative transitions.")


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            col = row.bit_length()
            if col not in pivots:
                pivots[col] = row
                break
            row ^= pivots[col]
    return len(pivots)


def check_cuts():
    cases = 0
    for m in range(2, 14):
        for colors in bits(m):
            rows, crossings = [], 0
            for i, c in enumerate(colors):
                if c == 0:
                    row = sum(1 << j for j in (i-1, i+1)
                              if 0 <= j < m and colors[j] == 1)
                    crossings += row.bit_count()
                    rows.append(row)
            assert 2*rank(rows) >= crossings
            cases += 1
    print(f"Rank: {cases} binary path cuts through 13 inputs verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="regenerate example.json")
    check_example(parser.parse_args().emit)
    check_gadgets()
    check_loss()
    check_mixing()
    check_states()
    check_cuts()
