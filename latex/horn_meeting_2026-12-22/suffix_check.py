"""Finite restriction checks for Lemma 4 on a binary, three-cell periodic tape.

Try every elementary radius-one rule and every ordered pair of starting rows
that agrees after one update. Test early-clause support by propagated target
units, without using the output denial. This checks finite identities only.
"""
from itertools import product

ROWS = tuple(product((0, 1), repeat=3))


def cell(time, position, value):
    return 1 + 6 * time + 2 * (position % 3) + value


def helper(position, triple_number):
    return 13 + 8 * position + triple_number


def clauses(rule, row):
    for j in range(3):
        yield (cell(0, j, row[j]),)
        for time in (0, 1):
            u, v = (cell(time, j, a) for a in (0, 1))
            yield (u, v)
            yield (-u, -v)
        for k, (a, b, c) in enumerate(ROWS):
            left, center, right = cell(0, j - 1, a), cell(0, j, b), cell(0, j + 1, c)
            h = helper(j, k)
            yield (-left, -center, h)
            yield (-h, -right, cell(1, j, (rule >> k) & 1))


def actual(rule, row):
    truth = set()
    updated = []
    for j in range(3):
        neighborhood = (row[j - 1], row[j], row[(j + 1) % 3])
        for k, triple in enumerate(ROWS):
            if triple[:2] == neighborhood[:2]:
                truth.add(helper(j, k))
        output = (rule >> ROWS.index(neighborhood)) & 1
        updated.append(output)
        truth.update((cell(0, j, row[j]), cell(1, j, output)))
    return tuple(updated), truth


def propagate(formula):
    units = set()
    while True:
        old = len(units)
        for clause in formula:
            if any(lit in units for lit in clause):
                continue
            remaining = [lit for lit in clause if -lit not in units]
            assert remaining, "unexpected contradiction"
            if len(remaining) == 1:
                units.add(remaining[0])
        if len(units) == old:
            return units


def main():
    pairs = changed = checks = 0
    for rule in range(256):
        examples = []
        for row in ROWS:
            final, truth = actual(rule, row)
            formula = tuple(clauses(rule, row))
            units = propagate(formula)
            signed_records = {v if v in truth else -v for v in range(1, 13)}
            assert signed_records <= units
            examples.append((final, truth, formula, signed_records))
        for (end_a, a, source, _), (end_b, b, goal, target) in product(examples, repeat=2):
            if end_a != end_b:
                continue
            fixed = (a ^ b) & set(range(1, 7))
            # Each neighborhood on a three-cell cycle meets every input cell.
            if fixed:
                fixed.update(range(13, 37))
            true_fixed = {v if v in a else -v for v in fixed}
            pairs += 1
            changed += bool(fixed)
            for clause in source:
                if all(abs(lit) not in fixed for lit in clause):
                    assert clause in goal
                elif true_fixed.isdisjoint(clause):
                    surviving = [lit for lit in clause if abs(lit) not in fixed]
                    assert any(lit in target for lit in surviving)
                    checks += 1
    assert changed > 0 and checks > 0
    print(f"256 rules, {pairs} coalescing ordered pairs ({changed} nonidentity), "
          f"{checks} surviving affected clauses supported by target record units")


if __name__ == "__main__":
    main()
