"""Finite HC67 checks. Run python3 dynamiccheck.py with assertions enabled."""
from itertools import product


def contract(rows):
    """Test every product clause, then contract one AND coordinate at a time."""
    assert rows and all(row and len(row) & (len(row) - 1) == 0 for row in rows)
    rows = [tuple(row) for row in rows]
    initial = all(any(t) for t in product(*rows))
    for i, row in enumerate(rows):
        while len(row) > 1:
            old = row
            row = tuple(a and b for a, b in zip(old[::2], old[1::2]))
            rows[i] = row
            # Each parent OR is the AND of its two child ORs.
            others = rows[:i] + rows[i + 1:]
            for rest in product(*others):
                q = any(rest)
                for j, parent in enumerate(row):
                    left = q or old[2*j]
                    right = q or old[2*j + 1]
                    assert (q or parent) == (left and right)
            assert all(any(t) for t in product(*rows)) == initial
    assert initial == any(row[0] for row in rows)
    return tuple(row[0] for row in rows)


def test_products():
    # All Boolean leaf matrices with three candidates and four target clauses.
    matrices = tuple(product((False, True), repeat=4))
    count = 0
    for rows in product(matrices, repeat=3):
        assert contract(rows) == tuple(map(all, rows))
        count += 1
    print(f"Product disjunction and AND contraction: {count} leaf matrices.")


def literal(mark, address, bit, suggestion):
    """Value of the new clause x_address -> (y_bit = address_bit)."""
    return not mark or ((address >> bit) & 1) == suggestion


def test_stream(s):
    n = 1 << s
    # A pair of failed leaves for suggestions 0 and 1 must involve two
    # different marked addresses, forbidden by one old exclusion clause.
    local = 0
    for bit in range(s):
        for a, b in product(range(n), repeat=2):
            for x, y in product((False, True), repeat=2):
                if a == b and x != y:
                    continue  # repeated reads must agree
                if a != b and x and y:
                    continue  # the named old clause forbids both marks
                assert literal(x, a, bit, 0) or literal(y, b, bit, 1)
                local += 1

    # Materialize only the tiny control. Retain the whole source assignment.
    models = 0
    for mask in range(1 << n):
        if mask & (mask - 1):
            continue
        source = tuple(bool(mask & (1 << i)) for i in range(n))
        state = source
        for bit in range(s):
            rows = [tuple(literal(state[i], i, bit, y) for i in range(n))
                    for y in (0, 1)]
            roots = contract(rows)
            assert any(roots)
            state += (roots.index(True),)
            assert state[:n] == source
            for j, y in enumerate(state[n:]):
                assert all(literal(source[i], i, j, y) for i in range(n))
        value = sum(y << j for j, y in enumerate(state[n:]))
        assert value == (mask.bit_length() - 1 if mask else 0)
        models += 1

    # A deterministic identity-preserving direct lookup follows one path on
    # the all-zero input. For a proposed output y, every mark of the opposite
    # bit must have been probed on that path. Scan that half for sufficiency.
    for bit in range(s):
        for y in (0, 1):
            opposite = sum(1 << i for i in range(n) if (i >> bit) & 1 != y)
            minimum = min(probes.bit_count() for probes in range(1 << n)
                          if probes & opposite == opposite)
            assert minimum == n // 2
            for mark in range(n):
                answer = 1 - y if opposite & (1 << mark) else y
                assert answer == (mark >> bit) & 1
    print(f"Stream s={s}: {models} models, {local} local cases, "
          f"direct zero-path minimum {n // 2} probes per bit.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    test_products()
    for width in (1, 2, 3):
        test_stream(width)
    print("PASS. Finite controls only.")
