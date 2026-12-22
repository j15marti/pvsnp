"""Finite checks for Local demands for one proof table. Run with Python 3.10+."""
from itertools import product
from random import Random

rng = Random(3563)


def cube(d):
    return product((0, 1), repeat=d)


def basis(vectors):
    rows = {}
    for x in vectors:
        while x:
            i = x.bit_length()
            if i in rows:
                x ^= rows[i]
            else:
                rows[i] = x
                break
    return list(rows.values())


def dot(x, y):
    return (x & y).bit_count() % 2


def projection_checks():
    # Input symbols 0,1 are constants. 2,3 denote x,~x and 4,5 denote y,~y.
    def named(token, offset):
        return (0 if token < 2 else token // 2 + offset, token % 2)

    def apply(q, z):
        return tuple(z[t // 2] ^ (t % 2) for t in q)

    def solve(q, s):
        adj = [[] for _ in range(5)]
        for a, b in zip(q, s):
            i, d = named(a, 0)
            j, e = named(b, 2)
            adj[i].append((j, d ^ e))
            adj[j].append((i, d ^ e))
        expr = {}
        count = 0
        for root in range(5):
            if root in expr or not adj[root]:
                continue
            count += int(root != 0)
            expr[root] = count, 0
            stack = [root]
            while stack:
                i = stack.pop()
                for j, d in adj[i]:
                    expected = (expr[i][0], expr[i][1] ^ d)
                    if j in expr and expr[j] != expected:
                        return set()
                    if j not in expr:
                        expr[j] = expected
                        stack.append(j)
        assert count <= len(q)
        out = set()
        for assignment in cube(count):
            x = (0,) + assignment
            z = [x[a] ^ b for a, b in (expr.get(i, (0, 0)) for i in range(5))]
            assert apply(q, z) == apply(s, [0] + z[3:])
            out.add(apply(q, z))
        return out

    maps = list(product(range(6), repeat=2))
    images = {q: {apply(q, (0,) + z) for z in cube(2)} for q in maps}
    for q, s in product(maps, repeat=2):
        assert solve(q, s) == images[q] & images[s]
    return len(maps)**2


def glue_checks():
    # Two clauses with two occurrences apiece and opposite signs.
    maps = [(0, 0), (1, 1), (0, 1), (1, 0)]
    count = 0
    signs = (1, 0, 0, 1)
    for q in product(maps, repeat=4):
        true = [tuple(tuple(int(p[f[z]] == d) for z in range(2))
                      for f, d in zip(q, signs)) for p in cube(2)]
        perfect = [x for x in true if all(x[2*i][z] or x[2*i+1][z]
                                          for i, z in cube(2))]
        possible = False
        for masks in product(*[[m for m in cube(2) if f[0] != f[1] or m[0] == m[1]]
                               for f in q]):
            if not all(masks[2*i][z] or masks[2*i+1][z] for i, z in cube(2)):
                continue
            count += 1
            live = [{q[i][z] for i in range(4) if signs[i] == d
                     for z in range(2) if masks[i][z]} for d in range(2)]
            extendible = any(all(not masks[i][z] or values[i][z]
                                 for i in range(4) for z in range(2))
                             for values in perfect)
            assert extendible == live[0].isdisjoint(live[1])
            possible |= extendible
        assert possible == bool(perfect)
    return count


def contractions():
    # Random full binary trees with two-dimensional vectors at every node.
    # Leaves in opposite sides read disjoint private inputs plus a shared pair.
    trials, entries, zero, same = 0, 0, 0, 0
    for _ in range(120):
        children = {}
        queue = list(range(8))
        for t in range(8, 15):
            i = queue.pop(rng.randrange(len(queue)))
            j = queue.pop(rng.randrange(len(queue)))
            children[t] = (i, j)
            queue.append(t)
        parent = {child: t for t in children for child in children[t]}
        cuts = sorted(rng.sample(range(14), 4))
        colors = {14: 0}
        for j in reversed(range(14)):
            colors[j] = rng.randrange(2) if j in cuts else colors[parent[j]]
            same += int(j in cuts and colors[j] == colors[parent[j]])
        name = [rng.choice([2*colors[t], 2*colors[t]+1, 4, 5]) for t in range(8)]
        tensors = [[rng.randrange(1, 4) for _ in range(4)] for t in range(15)]

        def value(t, args, labels=None):
            if t < 8:
                return tensors[t][args[name[t]]]
            a, b = [1 << labels[i] if labels is not None and i in labels
                    else value(i, args, labels) for i in children[t]]
            result = 0
            for i, j in cube(2):
                if (a >> i) & (b >> j) & 1:
                    result ^= tensors[t][2*i+j]
            return result

        def vector(color, args):
            result = 0
            for index, digits in enumerate(cube(len(cuts))):
                labels = dict(zip(cuts, digits))
                bit = all((value(t, args, labels) >> labels.get(t, 0)) & 1
                          for t in cuts + [14] if colors[t] == color)
                result |= int(bit) << index
            return result

        for exterior in cube(2):
            trials += 1
            u = [vector(0, a + (0, 0) + exterior) for a in cube(2)]
            v = [vector(1, (0, 0) + b + exterior) for b in cube(2)]
            direct = [value(14, z + exterior) & 1 for z in cube(4)]
            assert direct == [dot(a, b) for a in u for b in v]
            assert any(direct) == any(dot(a, b) for a in basis(u) for b in basis(v))
            entries += len(direct)
            zero += int(not any(direct))
    assert 0 < zero < trials and same > 0
    return trials, entries, zero, same


def gate_checks():
    # A DAG with fanout. Exact protocols send raw values in gate order.
    # Further trials include parity messages, incorrect predictions and silence.
    from collections import Counter
    network = [(0, 1, 8), (1, 2, 6), (4, 5, 14), (4, 3, 8), (6, 7, 6),
               (5, 7, 8), (8, 9, 14)]
    total = bidirectional = unresolved = bad_certificates = 0

    def direct(z):
        data = list(z)
        for a, b, op in network:
            data.append((op >> (2*data[a]+data[b])) & 1)
        return data

    for pair in [(8, 9, 14), (8, 8, 6), (8, 8, 9)]:
        network[-1] = pair
        for colors in cube(len(network)):
            owners = {i: set() for i in range(11)}
            for j, (a, b, _) in enumerate(network):
                for i in (a, b):
                    owners[i].add(colors[j])
            cross = [i for i in range(4, 11) if owners[i] - {colors[i-4]}]
            outside = [i for i in range(4) if len(owners[i]) == 2]
            private = [[i for i in range(4) if owners[i] == {c}] for c in range(2)]
            if len({colors[i-4] for i in cross}) == 2:
                bidirectional += 1
            for mode in ("exact", "partial", "silent", "parity"):
                schedule = ([colors[i-4] for i in cross] if mode in ("exact", "partial")
                            else [0, 1, 0] if mode == "parity" else [])

                def send(step, data, messages):
                    speaker = schedule[step]
                    if mode == "parity":
                        return (sum(data[i] for i in private[speaker]+outside)
                                + sum(messages) + step) % 2
                    values = dict(data)
                    values.update(zip(cross, messages))
                    for j, (a, b, op) in enumerate(network):
                        if colors[j] == speaker:
                            values[j+4] = (op >> (2*values[a]+values[b])) & 1
                        if j+4 == cross[step]:
                            return values[j+4]
                    raise AssertionError("Missing gate")

                def passes(side, data, transcript):
                    claims = {}
                    for j, gate in enumerate(cross):
                        if mode == "silent" or (mode == "partial" and j % 2 == 0):
                            claims[gate] = {0, 1}
                        elif mode == "parity":
                            claims[gate] = {transcript[j % 3]}
                        else:
                            claims[gate] = {transcript[j]}
                    values = {i: {v} for i, v in data.items()}
                    values.update(claims)
                    for j, (a, b, op) in enumerate(network):
                        if colors[j] != side:
                            continue
                        result = {(op >> (2*x+y)) & 1
                                  for x in values[a] for y in values[b]}
                        if j+4 in claims and not result <= claims[j+4]:
                            return False
                        values[j+4] = result
                    return colors[-1] != side or values[10] == {0}

                def records(side, ext):
                    out = []
                    for z in cube(len(private[side])):
                        data = ext | dict(zip(private[side], z))
                        for incoming in cube(schedule.count(1-side)):
                            guesses = iter(incoming)
                            tr = []
                            for step, speaker in enumerate(schedule):
                                tr.append(send(step, data, tr) if speaker == side
                                          else next(guesses))
                            if passes(side, data, tr):
                                out.append(tuple(tr))
                    return Counter(sorted(out))

                by_join = 0
                for setting in cube(len(outside)):
                    ext = dict(zip(outside, setting))
                    left, right = [records(c, ext) for c in range(2)]
                    by_join += sum(left[x]*right[x] for x in left)
                certified = 0
                for z in cube(4):
                    data = dict(enumerate(z))
                    tr = []
                    for step in range(len(schedule)):
                        tr.append(send(step, data, tr))
                    passed = all(passes(side, data, tr) for side in range(2))
                    actual = direct(z)[-1] == 0
                    if mode == "exact":
                        assert actual == passed
                    if passed and not actual:
                        bad_certificates += 1
                    if passed and cross and mode == "silent":
                        unresolved += 1
                    certified += int(passed)
                assert by_join == certified
                total += 1
    assert bidirectional and unresolved and bad_certificates == 0
    return total, bidirectional, unresolved, bad_certificates

def matching_checks():
    count = 0
    for b in range(3, 11):
        for mask in range(1 << b):
            if not b <= 3*mask.bit_count() <= 2*b:
                continue
            parts = [[i for i in range(b) if ((mask >> i) & 1) == side]
                     for side in range(2)]
            classes = [[(i, j) for i in parts[0] for j in parts[1] if (i+j) % b == y]
                       for y in range(b)]
            edges = max(classes, key=len)
            assert len(set(i for e in edges for i in e)) == 2*len(edges)
            assert 9*len(edges) >= 2*b
            d = len(edges)
            rows = [sum(int((a & c) == 0) << c for c in range(1 << d))
                    for a in range(1 << d)]
            assert len(basis(rows)) == 1 << d
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions execute")
    print("Ordered signed projection pairs checked:", projection_checks())
    print("Covered demand families checked for extension:", glue_checks())
    print("Span tests, dot products, zero tests returning true, same-color cuts:", *contractions())
    print("Transcript counts, two-way colorings, silent passes with crossings, false passes:", *gate_checks())
    print("Balanced data cuts and matching rank checks:", matching_checks())
    print("PASS. Finite checks only. No test of the printer hypothesis or P versus NP.")
