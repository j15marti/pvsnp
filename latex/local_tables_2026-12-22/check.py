"""Finite checks for Local.tex. Python 3.10+, no dependencies.

python3 check.py                         # verify example and reproduce results.txt
python3 check.py --emit                  # regenerate compact example.json
python3 check.py --expand expanded.json  # write all triples and the failure DAG

An address is a pair of bits, in lexicographic order. The test uses four
different projected slots with fan-out inside a seed. All shifts are used on
this tiny cube. This is an illustrative verifier, not the hierarchy instance.
"""
import argparse
import json
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path


def words(n):
    return list(product(range(2), repeat=n))


Z = words(2)
# Signed projections represented by their finite output tables.
Q = [Z, [(a, b ^ 1) for a, b in Z], [(0, b) for a, b in Z], [(0, 0)] * 4]
CLAUSES = [(1, 2), (-1, -2), (-1, 3), (-4,)]
IGNORED = [[], [], [0], [0, 1]]
STAGES = [[Q[0]], [Q[1]], [Q[2]], [Q[2], Q[3]]]


def bit(a):
    return 2*a[0] + a[1]


def requirements(table, z):
    x = [table[bit(q[bit(z)])] for q in Q]
    return all(any(x[abs(i)-1] == (i > 0) for i in clause) for clause in CLAUSES)


def keys():
    """Generate the two endpoint keys of p.4. Audit all coincidences."""
    plans = []
    for i, j in product(range(4), repeat=2):
        a, b = IGNORED[i], IGNORED[j]
        hi, lo = max(len(a), len(b)), min(len(a), len(b))
        for shift, suffix in product(words(hi), words(hi-lo)):
            matches = []
            for z, w in product(Z, repeat=2):
                if Q[i][bit(z)] != Q[j][bit(w)]:
                    continue
                left = tuple(z[k] for k in a)
                right = tuple(w[k] ^ shift[t] for t, k in enumerate(b))
                long = left if len(left) > len(right) else right
                if left[:lo] == right[:lo] and long[lo:] == suffix:
                    matches.append((z, w))
            if not matches:
                continue
            # In these maps active free bits are the common address suffix.
            free = list(range(hi, 2))
            lrep, rrep = free + a[:lo], free + b[:lo]
            lstar = [k for k in range(2) if k not in lrep]
            rstar = [k for k in range(2) if k not in rrep]

            def params(z, right):
                return tuple(Q[j if right else i][bit(z)][k] for k in free) + tuple(
                    z[k] ^ (shift[t] if right else 0)
                    for t, k in enumerate((b if right else a)[:lo]))

            def star(z, right):
                return tuple(z[k] for k in (rstar if right else lstar))

            pairs = {params(z, False): (z, w) for z, w in matches}
            assert len(pairs) == len(matches) == 2**len(lrep)
            lk, rk = {}, {}
            for z in Z:
                p = params(z, False)
                lk[z] = p + star(z, False) + star(pairs[p][1], True)
                q = params(z, True)
                rk[z] = q + star(pairs[q][0], False) + star(z, True)
            for side in (lk, rk):
                assert len(set(side.values())) == 4
                for col in zip(*(side[z] for z in Z)):
                    assert col in (tuple([0]*4), tuple([1]*4)) or any(
                        col == tuple(z[k] ^ v for z in Z) for k, v in words(2))
            assert matches == [(z, w) for z, w in product(Z, repeat=2) if lk[z] == rk[w]]
            plans.append((i, j, shift, suffix, lk, rk))
    return plans


class Builder:
    """Construct a degree-three instance together with its canonical extension."""
    def __init__(self):
        self.values, self.external = {}, set()
        self.raw, self.triples, self.seeds = [], [], []

    def named(self, name, value, external=False):
        if name in self.values:
            assert value == self.values[name]
        self.values[name] = value
        if external:
            self.external.add(name)
        return name

    def fresh(self, value):
        return self.named(("aux", len(self.values)), value)

    def add(self, *t):
        self.raw.append((self.seed, t))

    def eq(self, x, y, write):
        h = self.fresh(1-self.values[x])
        write(x, h, None)
        write(y, h, None)

    def step(self, z, table, plans):
        self.seed = z
        main = self.named(("X", z), table[bit(z)])
        x = []
        for i, layers in enumerate(STAGES):
            def stage(k, a):
                value = table[bit(a)] if not k else table[bit(layers[k-1][bit(a)])]
                return self.named(("Y", i, k, a), value, True)

            self.eq(stage(0, z), main, self.add)
            for k in range(1, len(layers)+1):
                # To produce the constant projection, overwrite slot 1 last
                # in the recurrence Y_k(z) = Y_(k-1)(g(z)).
                a = layers[0][bit(z)] if k == 1 else (z[0], 0)
                self.eq(stage(k, z), stage(k-1, a), self.add)
            v = self.named(("slot", i, z), table[bit(Q[i][bit(z)])])
            self.eq(v, stage(len(layers), z), self.add)
            x.append(v)
        for role, (i, j, _, _, left, right) in enumerate(plans):
            for slot, key in ((i, left[z]), (j, right[z])):
                port = self.named(("link", role, key), self.values[x[slot]], True)
                self.eq(port, x[slot], self.add)

        def negate(a):
            v = self.fresh(1-self.values[a])
            self.add(a, v, None)
            return v

        def conjunction(a, b):
            p, q = self.values[a], self.values[b]
            y = self.fresh(p*q)
            s, t, d = self.fresh(p-p*q), self.fresh(q-p*q), self.fresh(1-(p ^ q))
            self.add(y, s, negate(a))
            self.add(y, t, negate(b))
            self.add(s, t, d)
            return y

        for clause in CLAUSES:
            failures = [negate(x[i-1]) if i > 0 else x[-i-1] for i in clause]
            y = failures[0]
            for a in failures[1:]:
                y = conjunction(y, a)
            self.add(negate(y), None, None)

    def finish(self):
        ports = defaultdict(list)
        temp = []
        for seed, triple in self.raw:
            row = []
            for v in triple:
                if v is None or v in self.external:
                    row.append(v)
                else:
                    copy = self.fresh(self.values[v])
                    ports[v].append((copy, seed))
                    row.append(copy)
            temp.append((seed, row))
        for group in ports.values():
            if len(group) == 1:
                continue
            for (u, a), (v, b) in zip(group, group[1:] + group[:1]):
                assert a == b
                self.eq(u, v, lambda *row: temp.append((a, row)))

        def zero():
            f, a, b, c = [self.fresh(v) for v in (1, 0, 0, 0)]
            for t in ((f, a, b), (f, a, c), (f, b, c)):
                self.triples.append(t)
                self.seeds.append(seed)
            return a

        for seed, row in temp:
            self.triples.append(tuple(zero() if v is None else v for v in row))
            self.seeds.append(seed)
        counts = Counter(v for t in self.triples for v in t)
        assert max(counts.values()) <= 3 and all(len(set(t)) == 3 for t in self.triples)
        ids = {name: i for i, name in enumerate(counts)}
        values = [self.values[x] for x in ids]
        primary = [ids[ports["X", z][0][0]] for z in Z]
        triples = [[ids[x] for x in t] for t in self.triples]
        return values, primary, triples, self.seeds


def compile_failure(triples, n):
    """Intern by complete structural key. Each output is the failed triple bit."""
    nodes = [("input", i) for i in range(n)]
    intern = {node: i for i, node in enumerate(nodes)}

    def gate(*key):
        if key not in intern:
            intern[key] = len(nodes)
            nodes.append(key)
        return intern[key]

    out = []
    for x, y, z in triples:
        a = gate("or", x, y)
        empty = gate("not", gate("or", a, z))
        many = gate("or", gate("and", x, y), gate("and", a, z))
        out.append(gate("or", empty, many))
    return nodes, out


def evaluate(values, nodes, outputs):
    data = []
    for op, *a in nodes:
        if op == "input":
            v = values[a[0]]
        elif op == "not":
            v = 1 - data[a[0]]
        elif op == "or":
            v = data[a[0]] | data[a[1]]
        else:
            assert op == "and"
            v = data[a[0]] & data[a[1]]
        data.append(v)
    return [data[o] for o in outputs]


def check_pair(settings):
    plans = keys()
    passing, base = [], None
    for table in words(4):
        builder = Builder()
        for seed in Z:
            builder.step(seed, table, plans)
        values, primary, triples, origin = builder.finish()
        if base is None:
            base = primary, triples, origin
            nodes, outputs = compile_failure(triples, len(values))
        assert base == (primary, triples, origin)
        assert tuple(values[i] for i in primary) == table
        errors = evaluate(values, nodes, outputs)
        assert errors == [int(sum(values[i] for i in row) != 1) for row in triples]
        bad = {z for z, fail in zip(origin, errors) if fail}
        assert bad == {z for z in Z if not requirements(table, z)}
        if not bad:
            passing.append(table)
            solution = values
    assert passing == [(0, 1, 0, 1)]
    degree = Counter(v for row in triples for v in row)
    counts = dict(variables=len(values), triples=len(triples), max_degree=max(degree.values()),
                  nodes=len(nodes), link_plans=len(plans))
    compact = dict(description="Address digits in lexicographic order. Slot literals "
                   "are signed and one-based. The decoder outputs the second address bit.",
                   projections=Q, stages=STAGES, clauses=CLAUSES, solution=passing[0],
                   primary_indices_zero_based=primary, expanded_counts=counts,
                   reproduce="python3 check.py --expand expanded.json")
    payload = json.dumps(compact, indent=2) + "\n"
    path = Path(__file__).with_name("example.json")
    if settings.emit:
        path.write_text(payload)
    assert path.read_text() == payload
    if settings.expand:
        with open(settings.expand, "x") as out:
            json.dump(dict(**compact, extension=solution, triples=triples, origin=origin,
                           nodes=nodes, failure_output_ids=outputs), out)
    print("Generated all 16 extensions, checked every seed and failure gate output.")
    print("Unique original solution 0101. Expansion:", counts)
    print("Occurrence histogram:", sorted(Counter(degree.values()).items()))


def check_scoring():
    # Exhaust both-bit functions of two priority replies with absence distinct.
    # One lookup has two potential records. A route may cite any sublist.
    def subset(mask):
        return [i for i in range(4) if i & mask == i]

    checks = 0
    for cap in (1, 2):
        choices = []
        for actual in range(4):
            for kept in subset(actual):
                for cited in subset(kept):
                    if cited.bit_count() <= cap:
                        choices.append((actual, kept, cited))

        def reply(mask):
            return 1 if mask & 1 else (2 if mask & 2 else 0)

        for left, right in product(choices, repeat=2):
            pairs = list(zip(left, right))
            # A nine-bit truth table describes every Boolean postprocessor.
            for f in range(512):
                def result(k):
                    a, b = pairs[k]
                    return (f >> (3*reply(a)+reply(b))) & 1

                def total(k):
                    return sum(m.bit_count() for m in pairs[k])

                c = [m.bit_count() for m in pairs[1]]
                score = sum(min(v, cap) for v in c) + int(max(c) > cap or result(1))
                assert result(2)+total(2) <= score <= result(0)+total(0)
                checks += 1
    print(f"Pointwise score sandwich: {checks} cases, including overlaps and omissions.")


def check_linear():
    rows = [(f, a, b, c) for f, a, b, c in words(4)
            if f+a+b == f+a+c == f+b+c == 1]
    assert rows == [(1, 0, 0, 0)]
    table = []
    for x, y in words(2):
        models = []
        for z, p, q, d in words(4):
            eqs = (z+p+1-x, z+q+1-y, p+q+d)
            if all(v == 1 for v in eqs):
                models.append(z)
        assert models == [x*y]
        for z in (0, 1):
            p, q = (x-z) % 2, (y-z) % 2
            d = (1-p-q) % 2
            assert (z+p-x) % 2 == (z+q-y) % 2 == (p+q+d-1) % 2 == 0
            table.append((x, y, z))
    print(f"Unique Boolean AND, parity permits all {len(table)} input-output triples.")


def check_matchings():
    # Path and four-cycle control. Test the sign-matrix bound.
    cases = 0
    for edges in ([(0, 1), (1, 2), (2, 3)], [(i, j) for i in (0, 1) for j in (2, 3)]):
        for left in combinations(range(4), 2):
            right = [i for i in range(4) if i not in left]
            rows = [sum(1 << j for j in right if (min(i, j), max(i, j)) in edges)
                    for i in left]
            size = len({0, rows[0], rows[1], rows[0] ^ rows[1]})
            signs = {}
            for a, b in product(range(4), repeat=2):
                z = dict(zip(list(left)+right, words(2)[a] + words(2)[b]))
                signs[a, b] = (-1)**sum(z[i]*z[j] for i, j in edges)
            for x, y in product(range(1, 16), repeat=2):
                values = [s for (a, b), s in signs.items() if x >> a & 1 and y >> b & 1]
                assert size * sum(values)**2 <= 16*len(values)
                cases += 1
    print(f"Rectangle bias: {cases} nonempty rectangles with ordered balanced cuts.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable all checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true")
    parser.add_argument("--expand", metavar="NEW_FILE")
    check_pair(parser.parse_args())
    check_scoring()
    check_linear()
    check_matchings()
