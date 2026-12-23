#!/usr/bin/env python3
"""Check the forcing gadget and the sign-slot invariants on a two-bit template."""

from collections import Counter, defaultdict
from itertools import product


PORTS = (1, 7, 13)
Q = (
    (-1, 3, -14), (2, -8, 9), (10, -13, 14), (3, 7, -13),
    (-4, -9, -11), (5, 8, -14), (4, -8, -11), (1, -7, 10),
    (-5, -6, -15), (-2, -6, 12), (-4, 9, -10), (-2, 5, -12),
    (-3, 6, -15), (6, -7, 11), (2, -9, 11), (4, 8, -10),
    (-3, 12, 15), (-5, -12, 15), (-1, 13, 14),
)


def holds(clauses, assignment):
    return all(any(assignment[abs(lit)] == (lit > 0) for lit in clause)
               for clause in clauses)


def signed_counts(clauses):
    return Counter(lit for clause in clauses for lit in clause)


def check_q():
    models = [bits for bits in product((False, True), repeat=15)
              if holds(Q, (False, *bits))]
    assert len(models) == 244
    assert (False,) * 15 in models
    assert all(not bits[port - 1] for bits in models for port in PORTS)
    counts = signed_counts(Q)
    for v in range(1, 16):
        assert (counts[v], counts[-v]) == (1 if v in PORTS else 2, 2)
    print("Q: all 32768 assignments checked, 244 models with zero ports")


def shifted(clause, offset):
    return tuple((offset + abs(lit)) * (1 if lit > 0 else -1) for lit in clause)


def toy_template(bits):
    # XOR(u,v) is true. The four clauses are the ordinary odd-parity
    # truth table on (u,v,o), followed by an explicit pin for o.
    clauses = [(1, 2, -3), (1, -2, 3), (-1, 2, 3), (-1, -2, -3)]
    next_var = 3
    reserved = {}
    known_values = {}
    for var, bit in enumerate((*bits, True), 1):
        sign = var if bit else -var
        p, q, t = (port + next_var for port in PORTS)
        clauses.extend(shifted(row, next_var) for row in Q)
        for i in range(1, 16):
            known_values[next_var + i] = False
        next_var += 16
        known_values[next_var] = False
        if var <= len(bits):
            reserved[var] = ((len(clauses), 0), (len(clauses) + 1, 0))
        clauses.extend(((sign, p, q), (-sign, -t, next_var)))
        known_values[var] = bit

    counts = signed_counts(clauses)
    for var in range(1, next_var + 1):
        target = max(2, counts[var], counts[-var])
        for lit in (var, -var):
            for _ in range(target - counts[lit]):
                a, b, c, d, e = range(next_var + 1, next_var + 6)
                clauses.extend(((lit, -a, -b), (a, c, -d), (a, d, -e),
                                (b, e, -c), (b, -d, -e), (-a, c, d), (-b, -c, e)))
                known_values.update(dict.fromkeys(range(a, e + 1), False))
                next_var = e

    slots = defaultdict(list)
    for row, clause in enumerate(clauses):
        for column, lit in enumerate(clause):
            if (row, column) not in reserved.get(abs(lit), ()):
                slots[lit].append((row, column))
    clone_at = {}
    parents = {}
    implications = []
    for var in range(1, next_var + 1):
        pairs = list(zip(slots[var], slots[-var], strict=True))
        if var in reserved:
            pairs.insert(0, reserved[var])
        clones = []
        for pair in pairs:
            clone = len(parents) + 1
            clones.append(clone)
            parents[clone] = var
            clone_at.update(dict.fromkeys(pair, clone))
        assert len(clones) >= 2
        implications.extend(zip(clones, (*clones[1:], clones[0])))
    compiled = [
        tuple(clone_at[row, col] * (1 if lit > 0 else -1)
              for col, lit in enumerate(clause))
        for row, clause in enumerate(clauses)
    ]
    last_var = len(parents)
    assert len(implications) % 3 == 0
    for group in range(0, len(implications), 3):
        compiled.extend(shifted(row, last_var) for row in Q)
        for port, (u, v) in zip(PORTS, implications[group:group + 3], strict=True):
            compiled.append((-u, v, port + last_var))
        last_var += 15

    assignment = [False] * (last_var + 1)
    for clone, parent in parents.items():
        assignment[clone] = known_values[parent]
    assert holds(compiled, assignment) == (bits[0] != bits[1])
    # All cycle and gadget rows must hold even for a rejecting input.
    assert holds(compiled[4:], assignment)
    assert all(len({abs(lit) for lit in clause}) == 3 for clause in compiled)
    counts = signed_counts(compiled)
    assert all(counts[v] == counts[-v] == 2 for v in range(1, last_var + 1))
    return compiled


def main():
    check_q()
    variants = {bits: toy_template(bits) for bits in product((False, True), repeat=2)}
    flat = {bits: [lit for clause in formula for lit in clause]
            for bits, formula in variants.items()}
    baseline = flat[False, False]
    changed = []
    for index in range(2):
        one_hot = tuple(i == index for i in range(2))
        coordinates = {i for i, (x, y) in enumerate(zip(baseline, flat[one_hot], strict=True))
                       if x != y}
        assert len(coordinates) == 2
        a, b = sorted(coordinates)
        assert baseline[a] == -baseline[b]
        changed.append(coordinates)
    assert changed[0].isdisjoint(changed[1])
    for bits, literals in flat.items():
        expected = [-lit if any(bit and j in positions for bit, positions in
                                zip(bits, changed, strict=True)) else lit
                    for j, lit in enumerate(baseline)]
        assert literals == expected
    print(f"XOR template: all four sign patterns checked across {len(variants[False, False])} clauses")


if __name__ == "__main__":
    main()
