#!/usr/bin/env python3
"""Finite audits of the graph, literal projection and paired signs."""

from collections import Counter, defaultdict, deque
from itertools import combinations, product
from pathlib import Path
from runpy import run_path


PREDECESSOR = Path(__file__).resolve().parents[1] / "fixed_sign_exact22" / "audit.py"
PRIOR = run_path(str(PREDECESSOR))
Q, PORTS = PRIOR["Q"], PRIOR["PORTS"]
shifted = PRIOR["shifted"]
signed_counts = PRIOR["signed_counts"]


def port_graph(side):
    edges = set()

    def add(x, y):
        edge = tuple(sorted((x, y)))
        assert x != y and edge not in edges
        edges.add(edge)

    def vertex(x, y):
        return 8 * ((x % side) * side + y % side)

    for x, y in product(range(side), repeat=2):
        start = vertex(x, y)
        for j in range(8):
            add(start + j, start + (j + 1) % 8)
        neighbors = ((x + 2 * y, y), (x + 2 * y + 1, y),
                     (x, y + 2 * x), (x, y + 2 * x + 1))
        for j, (a, b) in enumerate(neighbors):
            add(start + j, vertex(a, b) + j + 4)
    return sorted(edges)


def reachable(adjacency, start):
    seen = {start}
    pending = deque([start])
    while pending:
        for neighbor in adjacency[pending.popleft()]:
            if neighbor not in seen:
                seen.add(neighbor)
                pending.append(neighbor)
    return seen


def connected(adjacency, start):
    return len(reachable(adjacency, start)) == len(adjacency)


def check_graphs():
    for side in range(2, 8):
        edges = port_graph(side)
        adjacency = defaultdict(set)
        for a, b in edges:
            adjacency[a].add(b)
            adjacency[b].add(a)
        assert len(adjacency) == 8 * side**2
        assert all(len(nbrs) == 3 for nbrs in adjacency.values())
        assert connected(adjacency, 0)
    print("Port graphs: connected, simple and cubic at sides 2 through 7")


def bad_clause(variables, values):
    return tuple(-v if bit else v for v, bit in zip(variables, values, strict=True))


class Source:
    def __init__(self):
        self.next_id = 0
        self.clauses = []
        self.images = {}
        self.pairs = {}

    def variable(self, image=None):
        self.next_id += 1
        var = self.next_id
        self.images[var] = var if image is None else image
        return var

    def gadget_q(self):
        start = self.next_id
        self.clauses.extend(shifted(row, start) for row in Q)
        for _ in range(15):
            self.variable(False)
        return tuple(start + p for p in PORTS)

    def pin(self, value):
        var = self.variable(value)
        p, q, t = self.gadget_q()
        spare = self.variable(False)
        literal = var if value else -var
        pos = len(self.clauses)
        self.pairs[var] = ((pos, 0), (pos + 1, 0))
        self.clauses.extend(((literal, p, q), (-literal, -t, spare)))
        return var

    def gate(self, a, b, op):
        output = self.variable(op(self.images[a], self.images[b]))
        for av, bv, guess in product((False, True), repeat=3):
            if guess != op(av, bv):
                self.clauses.append(bad_clause((a, b, output), (av, bv, guess)))
        return output

    def complete_degree(self):
        counts = signed_counts(self.clauses)
        for var in range(1, self.next_id + 1):
            target = max(2, counts[var], counts[-var])
            for lit in (var, -var):
                for _ in range(target - counts[lit]):
                    a, b, c, d, e = [self.variable(False) for _ in range(5)]
                    self.clauses.extend(((lit, -a, -b), (a, c, -d), (a, d, -e),
                                         (b, e, -c), (b, -d, -e), (-a, c, d),
                                         (-b, -c, e)))

    def compile(self):
        self.complete_degree()
        slots = defaultdict(list)
        for row, clause in enumerate(self.clauses):
            for col, lit in enumerate(clause):
                if (row, col) not in self.pairs.get(abs(lit), ()):
                    slots[lit].append((row, col))
        clone_at, projection, cycles = {}, {}, []
        for parent in range(1, self.next_id + 1):
            pairs = list(zip(slots[parent], slots[-parent], strict=True))
            if parent in self.pairs:
                pairs.insert(0, self.pairs[parent])
            clones = []
            for pair in pairs:
                clone = len(projection) + 1
                clones.append(clone)
                projection[clone] = self.images[parent]
                clone_at.update(dict.fromkeys(pair, clone))
            assert len(clones) >= 2
            cycles.extend(zip(clones, (*clones[1:], clones[0]), strict=True))
        compiled = [
            tuple(clone_at[i, j] * (1 if lit > 0 else -1)
                  for j, lit in enumerate(clause))
            for i, clause in enumerate(self.clauses)
        ]
        offset = len(projection)
        assert len(cycles) % 3 == 0
        for i in range(0, len(cycles), 3):
            compiled.extend(shifted(row, offset) for row in Q)
            projection.update(dict.fromkeys(range(offset + 1, offset + 16), False))
            for port, (a, b) in zip(PORTS, cycles[i:i + 3], strict=True):
                compiled.append((-a, b, port + offset))
            offset += 15
        return compiled, projection


def project_clause(clause, projection):
    result = set()
    for lit in clause:
        value = projection[abs(lit)]
        if isinstance(value, bool):
            if value == (lit > 0):
                return None
        else:
            image = value if lit > 0 else -value
            if -image in result:
                return None
            result.add(image)
    return frozenset(result)


def build_small(raw, z):
    source = Source()
    d = source.pin(True)
    o = source.pin(z)
    spare = source.variable(False)
    source.clauses.extend(((d, o, spare), (d, o, -spare)))

    edges = list(combinations(range(4), 2))
    incident = [list() for _ in range(4)]
    for i, j in edges:
        x = source.variable()
        incident[i].append(x)
        incident[j].append(x)
    expected, charges = set(), []
    for i, raw_bits in enumerate(raw):
        a, c, t = [source.pin(value) for value in raw_bits]
        p = source.gate(a, c, lambda x, y: x and y)
        beta = source.gate(t, p, lambda x, y: x ^ y)
        if i == 0:
            beta = source.gate(beta, d, lambda x, y: x ^ y)
        charge = source.images[beta]
        charges.append(charge)
        for assignment in product((False, True), repeat=4):
            if (sum(assignment[:3]) % 2) == assignment[3]:
                continue
            l1, l2, l3, l4 = bad_clause((*incident[i], beta), assignment)
            inactive = charge != assignment[3]
            split = source.variable(True if inactive else l3)
            source.clauses.extend(((l1, l2, split), (-split, l3, l4)))
            if not inactive:
                expected.add(frozenset((l1, l2, l3)))

    adjacency = defaultdict(set)
    for clause in source.clauses:
        for a, b in combinations(map(abs, clause), 2):
            adjacency[a].add(b)
            adjacency[b].add(a)
    unseen = set(adjacency)
    representatives = []
    while unseen:
        representative = min(unseen)
        representatives.append(representative)
        unseen.difference_update(reachable(adjacency, representative))
    hub = source.variable(True)
    for representative in representatives:
        source.clauses.append((hub, representative, source.variable(False)))
    compiled, projection = source.compile()
    return compiled, projection, expected, sum(charges) % 2 == 0


def check_small():
    baseline = None
    variants = {}
    for charges in product((False, True), repeat=4):
        raw = [(bool(i & 1), True, bit ^ bool(i & 1)) for i, bit in enumerate(charges)]
        for z in (False, True):
            clauses, projection, expected, sat = build_small(raw, z)
            assert sat == (sum(charges) % 2 == 1)
            actual = {image for clause in clauses
                      if (image := project_clause(clause, projection)) is not None}
            assert len(expected) == 16 and actual == expected
            counts = signed_counts(clauses)
            assert all(counts[var] == counts[-var] == 2 for var in projection)
            adjacency = defaultdict(set)
            for clause in clauses:
                a, b, c = map(abs, clause)
                assert len({a, b, c}) == 3
                for x, y in ((a, b), (b, c), (c, a)):
                    adjacency[x].add(y)
                    adjacency[y].add(x)
            assert connected(adjacency, 1)
            assert len(set(frozenset(clause) for clause in clauses)) == len(clauses)
            flat = tuple(lit for clause in clauses for lit in clause)
            layout = tuple(map(abs, flat))
            if baseline is None:
                baseline = layout
            assert baseline == layout
            if not z:
                variants[charges] = flat
    for charges, flat in variants.items():
        for i in range(4):
            other = list(charges)
            other[i] = not other[i]
            changes = [(x, y) for x, y in zip(flat, variants[tuple(other)], strict=True)
                       if x != y]
            assert len(changes) == 2 and changes[0] == changes[1][::-1]
    print(f"Compiled K4: 32 variants, exact projection, degrees, connectivity and two-sign flips"
          f" ({len(baseline) // 3} clauses per variant)")


def main():
    check_graphs()
    check_small()


if __name__ == "__main__":
    main()
