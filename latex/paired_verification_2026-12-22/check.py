"""Python 3.10+ finite checks for the paired verification manuscript.

Run python3 check.py. Use --emit to regenerate pair.json in this directory.
The three-bit example is a control, not the hierarchy verifier.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from pathlib import Path
from random import Random
import json
import sys

rng = Random(3582)


def cube(n):
    return list(product(range(2), repeat=n))


def read(q, z):
    return tuple((z[abs(t)-1] ^ (t < 0)) if abs(t) <= 3 else int(t == 5) for t in q)


def example():
    # Signed names 1..3, 4=constant zero, 5=constant one.
    rows = []
    for i in range(3):
        flip = tuple(-j if i == j-1 else j for j in (1, 2, 3))
        for b in (0, 1):
            rows.append([((1, 2, 3), b), (flip, b)])
    rows += [[((4, 4, 4), 0)], [((4, 2, 4), 1), ((4, 4, 3), 1), ((4, 2, 3), 0)]]
    return rows


def make_pair(rows, correct):
    """Compile both CNFs in one pass. A literal in the gate CNF is a signed wire."""
    addresses = cube(3)
    words = {a: j+1 for j, a in enumerate(addresses)}
    formula, tests = [], []
    for row in rows:
        for z in addresses:
            formula.append([(2*b-1) * words[read(q, z)] for q, b in row])
        gates, cnf = [], [[-4], [5]]

        def gate(op, x, y):
            out = 6+len(gates)
            gates.append([out, op, x, y])
            for a, b in cube(2):
                c = op >> (2*a+b) & 1
                cnf.append([-x if a else x, -y if b else y, out if c else -out])
            return out

        failed = 5
        for (x, y, z), b in row:
            value = gate(6, x, y)  # XOR mask 0110
            if correct:
                value = gate(6, value, z)
            failed = gate(8, failed, -value if b else value)  # AND mask 1000
        tests.append(dict(gates=gates, output=failed, cnf=cnf+[[failed]]))
    return dict(description="Control on 3 seed bits. Variables 4 and 5 in tests are 0 and 1. "
                "Gate [output, op, x, y] uses bit 2*x+y of op. CNFs use signed integers.",
                address_order=addresses, verifier=rows, formula=formula, tests=tests)


def literal(lit, data):
    return data[abs(lit)-1] ^ int(lit < 0)


def holds(clauses, data):
    return all(any(literal(k, data) for k in clause) for clause in clauses)


def paired_checks():
    tested = 0
    for correct in (False, True):
        pair = make_pair(example(), correct)
        table = [sum(a[:3 if correct else 2]) % 2 for a in cube(3)]
        formula = pair["formula"]
        models = [p for p in cube(8) if holds(formula, p)]
        assert models == [tuple(sum(z) % 2 for z in cube(3))]
        assert holds(formula, table) == correct
        for j, test in enumerate(pair["tests"]):
            for i, z in enumerate(cube(3)):
                data = list(z)+[0, 1]
                for g, op, x, y in test["gates"]:
                    assert g == len(data)+1
                    data.append(op >> (2*literal(x, data)+literal(y, data)) & 1)
                fails = not holds([formula[8*j+i]], table)
                assert holds(test["cnf"], data) == fails == bool(data[-1])
                assert holds(test["cnf"][:-1], data)
                for g in range(5, len(data)):
                    altered = data.copy()
                    altered[g] ^= 1
                    assert not holds(test["cnf"][:-1], altered)
                tested += 1
    target = Path(__file__).with_name("pair.json")
    encoded = json.dumps(pair, separators=(",", ":"))+"\n"
    if "--emit" in sys.argv[1:]:
        target.write_text(encoded)
    assert encoded == target.read_text()
    return tested


def energy_checks():
    seeds = cube(3)
    rows = example()
    occ = [p for row in rows for p in row]
    spans = []
    for row in rows:
        i = sum(map(len, spans))
        spans.append(list(range(i, i+len(row))))
    n = len(occ)
    weights = [Q(1, len({read(q, z) for z in seeds})) for q, b in occ]
    images = [[read(q, z) for z in seeds] for q, b in occ]
    control, tested, accepted = 0, 0, 0
    for trial in range(480):
        U = [i for i in range(8) if rng.randrange(4)] if trial < 360 else list(range(8))
        votes = defaultdict(lambda: [Q(0), Q(0)])
        f = {}
        for i, (_, b) in enumerate(occ):
            for z in U:
                if trial < 360:
                    f[i, z] = Q(rng.randrange(-6, 9), 4)
                else:
                    sign = 1 if sum(images[i][z]) % 2 == b else -1
                    f[i, z] = sign + Q(rng.randrange(-1, 2), 2**(7+trial % 9))
                if f[i, z] > Q(1, 2):
                    votes[images[i][z]][b] += Q(1, 8)
        d0 = Q(0)
        for z in U:
            for c in spans:
                term = Q(1, 8)
                for i in c:
                    term *= 4*(1-f[i, z])**2
                d0 += term
        d1 = Q(0)
        for i, (_, b) in enumerate(occ):
            for j in range(i):
                if b == occ[j][1]:
                    continue
                norm = Q(1, 64)/max(weights[i], weights[j])
                for z in U:
                    for u in U:
                        if images[i][z] == images[j][u]:
                            d1 += norm*(f[i, z]+f[j, u])**2
        loss = sum(min(v) for v in votes.values())
        assert loss**2 <= n*d1
        assignment = {a: int(p[1] > p[0]) for a, p in votes.items()}
        passed = sum(all(any(assignment.get(images[i][z], 0) == occ[i][1]
                             for i in c) for c in spans) for z in U)
        assert Q(len(U)-passed, 8) <= d0 + loss
        residual = Q(len(U), 8)-d0-Q(1, 8)
        if residual > 0 and residual**2 > n*d1:
            assert passed > 1
            accepted += 1
        control += int(loss > 0)
        tested += 1
    assert accepted > 0 and control > 0
    return tested, control, accepted


def contraction_checks():
    # Treat the pieces for one tuple of cut-edge coordinates as scalar factors.
    # Repeated names in one piece receive the same value.
    tested = 0
    for n in range(1, 8):
        for _ in range(16):
            factors = []
            for j in range(4):
                scope = [rng.randrange(n) for k in range(rng.randrange(5))]
                factors.append((scope, {c: Q(rng.randrange(-3, 4), 4) for c in cube(len(scope))}))
            true_sum = Q(0)
            for z in cube(n):
                term = 1
                for scope, vals in factors:
                    term *= vals[tuple(z[i] for i in scope)]
                true_sum += term
            used = set(i for scope, _ in factors for i in scope)
            for order in permutations(factors):
                frontier = []
                table = {(): Q(1)}
                for j, (scope, vals) in enumerate(order):
                    new = sorted(set(scope)-set(frontier))
                    later = set(i for s, _ in order[j+1:] for i in s)
                    keep = sorted(set(frontier+new) & later)
                    updated = defaultdict(Q)
                    for key, weight in table.items():
                        for ext in cube(len(new)):
                            bits = dict(zip(frontier+new, key+ext))
                            updated[tuple(bits[i] for i in keep)] += (
                                weight*vals[tuple(bits[i] for i in scope)])
                    table, frontier = updated, keep
                assert table[()] * 2**(n-len(used)) == true_sum
                tested += 1
    return tested


def adjacency_checks():
    # Fixed full binary tree on 4 leaves. Each box side has a nonempty subset of {0,1}.
    tested = accepted = 0
    def ancestor(i, j):
        return 0 if i//2 != j//2 else 1+i//2
    for labels in cube(3):
        for flat in product(range(1, 4), repeat=8):
            boxes = list(zip(flat[::2], flat[1::2]))
            direct = all(not (boxes[i][k] & boxes[j][k])
                         for i in range(4) for j in range(i+1, 4)
                         for k in [labels[ancestor(i, j)]])
            adjacent = True
            for side, bit in cube(2):
                leaves = [j for j, box in enumerate(boxes) if box[side] & (1 << bit)]
                if any(labels[ancestor(i, j)] == side for i, j in zip(leaves, leaves[1:])):
                    adjacent = False
            assert adjacent == direct
            if adjacent:
                mass = sum(a.bit_count()*b.bit_count() for a, b in boxes)
                assert mass <= 4
                accepted += 1
            tested += 1
    return tested, accepted


def support_checks():
    # Soundness on a two-input gate with any truth table and a local proof
    # using one side only, or a direct constant common proof.
    tested = partial = 0
    masks = [(0,), (1,), (0, 1)]
    for op in range(16):
        for x, y in product(masks, repeat=2):
            for value in (0, 1):
                def forced(X, Y):
                    return all((op >> (2*a+b) & 1) == value for a in X for b in Y)
                for mode in range(3):
                    if mode == 0:
                        ok = forced((0, 1), (0, 1))
                    elif mode == 1:
                        ok = all(forced([a], (0, 1)) for a in x)
                    else:
                        ok = all(forced((0, 1), [b]) for b in y)
                    if ok:
                        assert forced(x, y)
                        partial += int(mode != 0 and op not in (0, 15))
                    tested += 1
    return tested, partial


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("Paired seed, clause and candidate checks:", paired_checks())
    print("Score checks, positive minority losses, strict passes at 1/8:", *energy_checks())
    print("Exact dyadic sum comparisons across piece orders:", contraction_checks())
    print("Tree and list configurations, accepted:", *adjacency_checks())
    print("Local gate checks, nonconstant partial passes:", *support_checks())
    print("PASS. Finite examples only. No hierarchy or printer hypothesis is tested.")
