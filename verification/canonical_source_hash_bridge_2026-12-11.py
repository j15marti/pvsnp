#!/usr/bin/env python3
"""Exact finite audits for canonical-source hash summary composition.

Checks transformation-affine hull summaries against explicit path enumeration,
tests complete boundary-state gluing, and compiles Boolean circuits into a
fixed-address schedule with one persistent control bit. These are finite
mathematical controls, not a P-versus-NP proof or cryptographic security test.
Only the Python standard library is required.
"""
from __future__ import annotations
from itertools import product
from random import Random
import json


def add(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))


def sub(a, b, p):
    return tuple((x - y) % p for x, y in zip(a, b))


def basis(rows, p):
    rows = [list(row) for row in rows if any(row)]
    if not rows:
        return ()
    out = []
    for col in range(len(rows[0])):
        pivot = next((i for i, row in enumerate(rows) if row[col]), None)
        if pivot is None:
            continue
        row = rows.pop(pivot)
        inv = pow(row[col], -1, p)
        row = [x * inv % p for x in row]
        rows = [[(x - v[col] * y) % p for x, y in zip(v, row)] for v in rows]
        out = [[(x - v[col] * y) % p for x, y in zip(v, row)] for v in out]
        out.append(row)
    return tuple(tuple(row) for row in out)


def hull(points, p):
    points = list(points)
    if not points:
        return None
    anchor = points[0]
    return anchor, basis([sub(x, anchor, p) for x in points[1:]], p)


def hull_equal(a, b, p):
    if a is None or b is None:
        return a is b
    return a[1] == b[1] and basis([*a[1], sub(b[0], a[0], p)], p) == a[1]


def representatives(a, p):
    if a is None:
        return []
    return [a[0], *(add(a[0], v, p) for v in a[1])]


def eye(n):
    return tuple(int(i == j) for i in range(n) for j in range(n))


def mm(a, b, n, p):
    return tuple(
        sum(a[i * n + r] * b[r * n + j] for r in range(n)) % p
        for i in range(n) for j in range(n)
    )


def mv(a, x, n, p):
    return tuple(sum(a[i * n + j] * x[j] for j in range(n)) % p for i in range(n))


def affine_matrix(k, p, rng):
    n = k + 1
    return tuple(rng.randrange(p) if i < k else int(j == k)
                 for i in range(n) for j in range(n))


def table_from_edges(edges, p):
    grouped = {}
    for s, t, a in edges:
        grouped.setdefault((s, t), []).append(a)
    return {key: hull(values, p) for key, values in grouped.items()}


def compose(x, y, states, n, p):
    """X followed by Y, preserving the entire matched boundary state."""
    out = {}
    for s, t in product(range(states), repeat=2):
        products = []
        for u in range(states):
            for a in representatives(x.get((s, u)), p):
                for b in representatives(y.get((u, t)), p):
                    products.append(mm(b, a, n, p))
        h = hull(products, p)
        if h is not None:
            out[s, t] = h
    return out


def identity_table(states, n):
    return {(s, s): (eye(n), ()) for s in range(states)}


def power(table, exponent, states, n, p):
    result = identity_table(states, n)
    while exponent:
        if exponent & 1:
            result = compose(result, table, states, n, p)
        exponent //= 2
        if exponent:
            table = compose(table, table, states, n, p)
    return result


def summarize(phases, states, n, p):
    out = identity_table(states, n)
    for phase in phases:
        out = compose(out, table_from_edges(phase, p), states, n, p)
    return out


def brute(phases, states, n, p):
    reachable = {(s, s): {eye(n)} for s in range(states)}
    for edges in phases:
        new = {}
        for (s, u), matrices in reachable.items():
            for a, t, b in edges:
                if a == u:
                    new.setdefault((s, t), set()).update(mm(b, mat, n, p)
                                                        for mat in matrices)
        reachable = new
    return reachable


def table_equal(a, b, p):
    return a.keys() == b.keys() and all(hull_equal(a[key], b[key], p) for key in a)


def g(z):
    return z ^ (((z >> 1) & 1) & ((z >> 2) & 1) & ((z >> 3) & 1))


def bits(z, k):
    return tuple((z >> i) & 1 for i in range(k))


def word(x):
    return sum(bit << i for i, bit in enumerate(x))


def circuit_eval(n_inputs, gates, assignment):
    values = [(assignment >> i) & 1 for i in range(n_inputs)]
    for op, a, b in gates:
        values.append((1 - values[a]) if op == "NOT" else (values[a] & values[b]))
    return values[-1]


def compile_hub(n_inputs, gates):
    """Every instruction touches at most one explicitly addressed memory cell."""
    instructions = []
    for j, (op, a, b) in enumerate(gates):
        instructions.append(("READ", a))
        instructions.append(("NOT", None) if op == "NOT" else ("AND", b))
        instructions.append(("WRITE", n_inputs + j))
    instructions.append(("READ", n_inputs + len(gates) - 1))
    return instructions


def hub_eval(n_inputs, gates, assignment):
    memory = [(assignment >> i) & 1 for i in range(n_inputs)] + [0] * len(gates)
    hub = 0
    for op, address in compile_hub(n_inputs, gates):
        if op == "READ":
            hub = memory[address]
        elif op == "AND":
            hub &= memory[address]
        elif op == "NOT":
            hub ^= 1
        elif op == "WRITE":
            memory[address] = hub
        else:
            raise ValueError(op)
    return hub


def main():
    rng = Random(202612112)
    counts = {
        "random_matrix_systems": 0,
        "endpoint_matrix_hulls": 0,
        "terminal_affine_predicates": 0,
        "composition_associativity": 0,
        "binary_power_comparisons": 0,
        "nonlinear_conjugacy_paths": 0,
        "circuit_to_hub_assignments": 0,
        "circuit_universal_zero_equivalences": 0,
        "missing_boundary_counterexamples": 0,
        "affine_fixed_point_maps": 0,
    }
    for _ in range(180):
        p = rng.choice((2, 3, 5))
        k = rng.choice((1, 2))
        n = k + 1
        states = rng.choice((1, 2, 3))
        phases = []
        for _ in range(rng.randrange(1, 5)):
            edges = [(s, t, affine_matrix(k, p, rng))
                     for s, t in product(range(states), repeat=2)
                     if rng.randrange(3)]
            if edges and rng.randrange(2):
                s, t, _ = rng.choice(edges)
                edges.append((s, t, affine_matrix(k, p, rng)))
            phases.append(edges)
        summary = summarize(phases, states, n, p)
        actual = brute(phases, states, n, p)
        assert table_equal(summary, {key: hull(mats, p) for key, mats in actual.items()}, p)
        counts["random_matrix_systems"] += 1
        for key in product(range(states), repeat=2):
            assert hull_equal(summary.get(key), hull(actual.get(key, set()), p), p)
            counts["endpoint_matrix_hulls"] += 1
            start = tuple(rng.randrange(p) for _ in range(k)) + (1,)
            reachable = {mv(a, start, n, p)[:-1] for a in actual.get(key, ())}
            image = hull([mv(a, start, n, p)[:-1]
                          for a in representatives(summary.get(key), p)], p)
            assert hull_equal(image, hull(reachable, p), p)
            for coeff in product(range(p), repeat=k):
                for const in range(p):
                    test = lambda v: (sum(a * b for a, b in zip(coeff, v)) + const) % p
                    via_summary = image is None or (
                        test(image[0]) == 0 and
                        all(sum(a * b for a, b in zip(coeff, v)) % p == 0
                            for v in image[1]))
                    assert via_summary == all(test(v) == 0 for v in reachable)
                    counts["terminal_affine_predicates"] += 1
        padded = [table_from_edges(x, p) for x in phases[:3]]
        while len(padded) < 3:
            padded.append(identity_table(states, n))
        a, b, c = padded
        left = compose(compose(a, b, states, n, p), c, states, n, p)
        right = compose(a, compose(b, c, states, n, p), states, n, p)
        assert table_equal(left, right, p)
        counts["composition_associativity"] += 1
        if len(phases) <= 2 and states <= 2:
            repeat = rng.randrange(4)
            powered = power(summary, repeat, states, n, p)
            direct = brute(phases * repeat, states, n, p)
            assert table_equal(powered, {key: hull(mats, p) for key, mats in direct.items()}, p)
            counts["binary_power_comparisons"] += 1

    # Nonlinear conjugation, using independently changing affine edge matrices.
    for _ in range(140):
        z = z0 = rng.randrange(16)
        matrices = [affine_matrix(4, 2, rng) for _ in range(rng.randrange(1, 7))]
        total = eye(5)
        for a in matrices:
            y = mv(a, bits(g(z), 4) + (1,), 5, 2)[:-1]
            z = g(word(y))
            total = mm(a, total, 5, 2)
        fast = g(word(mv(total, bits(g(z0), 4) + (1,), 5, 2)[:-1]))
        assert fast == z
        counts["nonlinear_conjugacy_paths"] += 1

    # A persistent label is chosen once. Omitting it at a boundary creates
    # impossible combinations, even though both individual block marginals match.
    # Branch r uses identity if r=0 and bit flip if r=1, twice.
    ident = eye(2)
    flip = (1, 1, 0, 1)
    actual_products = {mm(a, a, 2, 2) for a in (ident, flip)}
    forgotten_products = {mm(b, a, 2, 2) for a, b in product((ident, flip), repeat=2)}
    assert actual_products == {ident}
    assert forgotten_products == {ident, flip}
    correct = {(r, r): (a, ()) for r, a in enumerate((ident, flip))}
    full = compose(correct, correct, 2, 2, 2)
    assert all(hull_equal(v, (ident, ()), 2) for v in full.values())
    counts["missing_boundary_counterexamples"] += 1

    # Even a one-bit hub can copy and combine persistent tape values.
    for _ in range(240):
        n_inputs = rng.randrange(1, 7)
        gates = []
        for j in range(rng.randrange(1, 13)):
            n_values = n_inputs + j
            op = rng.choice(("AND", "NOT"))
            gates.append((op, rng.randrange(n_values), rng.randrange(n_values)))
        outputs, hub_outputs = [], []
        for assignment in range(1 << n_inputs):
            expected = circuit_eval(n_inputs, gates, assignment)
            actual = hub_eval(n_inputs, gates, assignment)
            assert actual == expected
            outputs.append(expected)
            hub_outputs.append(actual)
            counts["circuit_to_hub_assignments"] += 1
        assert (not any(outputs)) == (not any(hub_outputs))
        counts["circuit_universal_zero_equivalences"] += 1

    # A nonlinear terminal predicate must not be checked on an affine hull
    # as if the hull were exact reachable support.
    support = {(0, 0), (0, 1), (1, 0)}
    assert hull_equal(hull(support, 2), hull(product((0, 1), repeat=2), 2), 2)
    assert all(a * b == 0 for a, b in support)
    assert any(a * b != 0 for a, b in product((0, 1), repeat=2))

    # Binary horizon with a branch-dependent affine map, without expansion.
    # From either state, state 0 applies identity and state 1 applies a flip.
    edges = [(s, t, ident if t == 0 else flip) for s, t in product((0, 1), repeat=2)]
    powered = power(table_from_edges(edges, 2), 2**100, 2, 2, 2)
    expected = hull((ident, flip), 2)
    assert all(hull_equal(value, expected, 2) for value in powered.values())

    # Global affine conjugacy preserves the number of fixed points. Every
    # affine map on three bits has zero or a power-of-two number of fixed points.
    fixed_point_counts = set()
    for mask in range(1 << 12):
        coefficients = tuple((mask >> i) & 1 for i in range(12))
        fixed = 0
        for x in product((0, 1), repeat=3):
            y = tuple((sum(coefficients[4*i+j] * x[j] for j in range(3))
                       + coefficients[4*i+3]) % 2 for i in range(3))
            fixed += y == x
        assert fixed == 0 or fixed & (fixed - 1) == 0
        fixed_point_counts.add(fixed)
        counts["affine_fixed_point_maps"] += 1
    counterexample = (0, 1, 2, 4, 5, 6, 7, 3)
    assert sorted(counterexample) == list(range(8))
    assert sum(i == j for i, j in enumerate(counterexample)) == 3
    assert 3 not in fixed_point_counts
    counts["affine_fixed_point_counts"] = sorted(fixed_point_counts)
    counts["binary_horizon"] = "2**100"
    counts["all_checks_passed"] = True
    print(json.dumps(counts, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

