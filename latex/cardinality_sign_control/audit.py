#!/usr/bin/env python3
"""Replay the guarded integer refutation and check a compiled mask control."""

from dataclasses import dataclass
from itertools import combinations, product
from pathlib import Path
from runpy import run_path


LATEX = Path(__file__).resolve().parents[1]
PREDECESSOR = run_path(str(LATEX / "tseitin_sign_control" / "audit.py"))
Source = PREDECESSOR["Source"]
project_clause = PREDECESSOR["project_clause"]
signed_counts = PREDECESSOR["signed_counts"]
connected = PREDECESSOR["connected"]


@dataclass(frozen=True)
class Inequality:
    terms: dict[int, int]
    rhs: int

    def add(self, other):
        terms = self.terms.copy()
        for var, coef in other.terms.items():
            terms[var] = terms.get(var, 0) + coef
        return Inequality({var: coef for var, coef in terms.items() if coef}, self.rhs + other.rhs)

    def scale(self, multiplier):
        assert multiplier > 0
        return Inequality({var: multiplier * coef for var, coef in self.terms.items()},
                          multiplier * self.rhs)

    def divide(self, divisor):
        assert divisor > 0 and all(coef % divisor == 0 for coef in self.terms.values())
        return Inequality({var: coef // divisor for var, coef in self.terms.items()},
                          -(-self.rhs // divisor))


def clause_bound(clause, rhs=1):
    line = Inequality({}, rhs)
    for literal in clause:
        term = Inequality({abs(literal): 1 if literal > 0 else -1}, -int(literal < 0))
        line = line.add(term)
    return line


def balanced_sum(lines):
    assert lines
    while len(lines) > 1:
        paired = [lines[i].add(lines[i + 1]) for i in range(0, len(lines) - 1, 2)]
        if len(lines) % 2:
            paired.append(lines[-1])
        lines = paired
    return lines[0]


def ordinary_quota(literals):
    triples = [clause_bound(t) for t in combinations(literals, 3)]
    return balanced_sum(triples).divide(3)


def guarded_left_quota(edges, extra, gate):
    guard_bound = clause_bound((-gate,), rhs=0)
    guarded_triples = {}
    for triple in combinations(edges, 3):
        if extra not in triple:
            guarded_triples[triple] = clause_bound(triple).add(guard_bound)
        else:
            i, j = [edge for edge in triple if edge != extra]
            fresh = 1 + max(*edges, gate)
            split = clause_bound((i, j, fresh)).add(clause_bound((-fresh, extra, -gate)))
            assert split == clause_bound((*triple, -gate))
            guarded_triples[triple] = split
    four_quotas = []
    for four in combinations(edges, 4):
        total = balanced_sum([guarded_triples[t] for t in combinations(four, 3)])
        quota = total.add(guard_bound.scale(2)).divide(3)
        assert quota == clause_bound((*four, -gate, -gate), rhs=2)
        four_quotas.append(quota)
    return balanced_sum(four_quotas).add(guard_bound.scale(2)).divide(4)


def right_quota(edges):
    if len(edges) == 4:
        return ordinary_quota(edges)
    return balanced_sum([ordinary_quota(four) for four in combinations(edges, 4)]).divide(4)


def check_cutting_planes():
    for side in (5, 7, 12):
        pairs = [(i, (i + step) % side) for i in range(side) for step in (1, 2, 3, 4)]
        extra = len(pairs) + 1
        gate = extra + 1
        pairs.append((0, 0))
        left = [tuple(i for i, (u, _) in enumerate(pairs, 1) if u == a) for a in range(side)]
        right = [tuple(-i for i, (_, v) in enumerate(pairs, 1) if v == b) for b in range(side)]
        guarded = guarded_left_quota(left[0], extra, gate)
        assert guarded == clause_bound((*left[0], -gate, -gate, -gate), rhs=3)
        lhs = balanced_sum([guarded, *(ordinary_quota(row) for row in left[1:])])
        rhs = balanced_sum([right_quota(row) for row in right])
        assert lhs.add(rhs).divide(3) == clause_bound((-gate,))
        assert lhs.add(rhs).divide(3).add(clause_bound((gate,))) == Inequality({}, 1)
    print("Cutting Planes: guarded quota divisions and contradiction replayed at h = 5, 7, 12")


def build(raw, enabled, z):
    source = Source()
    d = source.pin(enabled)
    o = source.pin(z)
    spare = source.variable(False)
    source.clauses.extend(((d, o, spare), (d, o, -spare)))
    flags = []
    for a, c, t in raw:
        aa, cc, tt = (source.pin(x) for x in (a, c, t))
        output = source.gate(aa, cc, lambda x, y: x and y)
        flags.append(source.gate(tt, output, lambda x, y: x ^ y))
    while len(flags) > 1:
        following = [source.gate(flags[i], flags[i + 1], lambda x, y: x or y)
                     for i in range(0, len(flags) - 1, 2)]
        if len(flags) % 2:
            following.append(flags[-1])
        flags = following
    g = source.gate(d, flags[0], lambda x, y: x and y)
    active = source.images[g]

    side = 5
    left = [[] for _ in range(side)]
    right = [[] for _ in range(side)]
    for u, step in product(range(side), (1, 2, 3, 4)):
        e = source.variable(None if active else step < 3)
        left[u].append(e)
        right[(u + step) % side].append(-e)
    extra = source.variable(None if active else False)
    left[0].append(extra)
    right[0].append(-extra)

    expected = set()
    for row in (*left, *right):
        for triple in combinations(row, 3):
            expected.add(frozenset(triple))
            if extra in triple:
                i, j = [x for x in triple if x != extra]
                split = source.variable(extra if active else True)
                source.clauses.extend(((i, j, split), (-split, extra, -g)))
            else:
                source.clauses.append(triple)
    spare = source.variable(False)
    source.clauses.extend(((g, -extra, spare), (g, -extra, -spare)))

    # Small audit layout. Keep the hub clause across the two logical groups.
    hub = source.variable(True)
    spare = source.variable(False)
    source.clauses.append((hub, o, spare))
    spare = source.variable(False)
    source.clauses.append((hub, extra, spare))
    return source, expected, active


def check_compiled():
    zero = (False, False, False)
    via_pin = (False, False, True)
    via_product = (True, True, False)
    patterns = [
        (True, False, (zero,) * 5),
        (True, False, (via_pin, zero, zero, zero, zero)),
        (True, True, (zero, zero, via_product, zero, zero)),
        (True, True, (via_product,) * 5),
        (False, True, (via_product,) * 5),
    ]
    baseline = []
    previous = None
    for enabled, z, raw in patterns:
        source, expected, active = build(raw, enabled, z)
        compiled, projection = source.compile()
        counts = signed_counts(compiled)
        assert all(counts[v] == counts[-v] == 2 for v in projection)
        actual = {image for clause in compiled
                  if (image := project_clause(clause, projection)) is not None}
        assert len(expected) == 52
        assert actual == (expected if active else set())
        adjacency = {v: set() for v in projection}
        for clause in compiled:
            assert len(set(map(abs, clause))) == 3
            for a, b in combinations(map(abs, clause), 2):
                adjacency[a].add(b)
                adjacency[b].add(a)
        assert connected(adjacency, 1)
        flat = [x for clause in compiled for x in clause]
        layout = list(map(abs, flat))
        if not baseline:
            baseline = layout
            previous = flat
        else:
            assert baseline == layout
        if raw == (via_pin, zero, zero, zero, zero):
            flips = [(a, b) for a, b in zip(previous, flat, strict=True) if a != b]
            assert len(flips) == 2 and flips[0] == flips[1][::-1]
    print(f"Compiled mask control: five fixed-layout variants, {len(baseline) // 3} clauses")


if __name__ == "__main__":
    check_cutting_planes()
    check_compiled()
