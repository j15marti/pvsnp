#!/usr/bin/env python3
"""Exact finite checks for the modular-policy affine-lift research note.

Run: python3 affine_lift_order_audit.py --output results.json
Only Python's standard library is required.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path


State = tuple[int, int]


def step(state: State) -> State:
    m, t = state
    if m >= 1 and 0 <= t < m:
        return m, 0 if t + 1 == m else t + 1
    return state


def jump(state: State, count: int) -> State:
    """Signed count permits both forward jumps and inverse charts."""
    m, t = state
    if m >= 1 and 0 <= t < m:
        return m, (t + count) % m
    return state


def iterate(state: State, count: int) -> State:
    assert count >= 0
    for _ in range(count):
        state = step(state)
    return state


def states(k: int) -> list[State]:
    return list(itertools.product(range(1 << k), repeat=2))


def explicit_cycle_order(k: int) -> tuple[int, list[int]]:
    domain = states(k)
    images = {step(s) for s in domain}
    assert len(images) == len(domain)
    visited: set[State] = set()
    lengths: list[int] = []
    for root in domain:
        if root in visited:
            continue
        cursor = root
        length = 0
        while cursor not in visited:
            visited.add(cursor)
            length += 1
            cursor = step(cursor)
        assert cursor == root
        lengths.append(length)
    return math.lcm(*lengths), sorted(lengths)


def universal_identity(k: int, count: int) -> tuple[bool, int, State | None]:
    """Exact universal identity check; a rejection returns a real bad state.

    For count > 0 the loop is proved to inspect at most 2*bit_length(count)+1
    moduli. No factorization or orbit/state enumeration is used.
    """
    assert k >= 1 and count >= 0
    if count == 0:
        return True, 0, None
    limit = (1 << k) - 1
    budget = 2 * count.bit_length() + 1
    tests = 0
    for modulus in range(1, limit + 1):
        tests += 1
        assert tests <= budget, "The proved divisibility-test bound failed"
        if count % modulus:
            witness = (modulus, 0)
            assert jump(witness, count) != witness
            return False, tests, witness
    return True, tests, None


def matrix_multiply(a: tuple[int, ...], b: tuple[int, ...], q: int,
                    dimension: int) -> tuple[int, ...]:
    n = dimension
    return tuple(sum(a[i*n+j] * b[j*n+l] for j in range(n)) % q
                 for i in range(n) for l in range(n))


def matrix_identity(dimension: int) -> tuple[int, ...]:
    return tuple(int(i == j) for i in range(dimension)
                 for j in range(dimension))


def matrix_rank(a: tuple[int, ...], q: int, dimension: int) -> int:
    """Prime-field elimination; the audit uses q=2 or q=3 only."""
    rows = [list(a[i*dimension:(i+1)*dimension]) for i in range(dimension)]
    rank = 0
    for column in range(dimension):
        pivot = next((i for i in range(rank, dimension)
                      if rows[i][column] % q), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, q)
        rows[rank] = [(v * inverse) % q for v in rows[rank]]
        for i in range(dimension):
            if i == rank:
                continue
            coefficient = rows[i][column]
            rows[i] = [(v - coefficient*w) % q
                       for v, w in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def matrix_order(a: tuple[int, ...], q: int, dimension: int) -> int:
    identity = matrix_identity(dimension)
    current = identity
    for exponent in range(1, q**dimension):
        current = matrix_multiply(current, a, q, dimension)
        if current == identity:
            return exponent
    raise AssertionError("Invertible matrix exceeded q^n-1 order bound")


def audit() -> dict:
    result: dict = {
        "status": "PASS",
        "scope": "Finite exact checks; asymptotic claims are proved in the note",
        "cycle_and_jump_controls": [],
        "general_linear_controls": [],
    }
    jump_checks = chart_checks = identity_checks = 0
    for k in range(1, 5):
        maximum = (1 << k) - 1
        lcm_order = math.lcm(*range(1, maximum + 1))
        cycle_order, cycle_lengths = explicit_cycle_order(k)
        assert cycle_order == lcm_order
        assert lcm_order * (maximum + 1) >= 1 << maximum
        domain = states(k)
        for s in domain:
            for count in range(2*maximum + 4):
                assert jump(s, count) == iterate(s, count)
                jump_checks += 1
            for clock in (0, 1, 2, 5, 17, (1 << 64) + 123):
                # phi_(j+1)(F(s)) = phi_j(s).
                assert jump(step(s), -(clock + 1)) == jump(s, -clock)
                # The chart is invertible, with inverse the forward jump.
                assert jump(jump(s, -clock), clock) == s
                chart_checks += 1
        counts = sorted(set(range(101)) | {
            lcm_order, 2*lcm_order, lcm_order+1, (1 << 64) + 123,
        })
        maximum_tests = 0
        for count in counts:
            predicted, tests, witness = universal_identity(k, count)
            exact = all(jump(s, count) == s for s in domain)
            assert predicted == exact == (count % lcm_order == 0)
            assert predicted or witness is not None
            if witness is not None:
                assert witness in domain and jump(witness, count) != witness
            maximum_tests = max(maximum_tests, tests)
            identity_checks += 1
        result["cycle_and_jump_controls"].append({
            "k": k,
            "state_bits": 2*k,
            "state_count": len(domain),
            "permutation_order": lcm_order,
            "cycle_count": len(cycle_lengths),
            "largest_individual_cycle": max(cycle_lengths),
            "binary_affine_dimension_lower_bound": lcm_order.bit_length(),
            "maximum_identity_divisibility_tests_in_audit": maximum_tests,
        })
    binomial_checks = 0
    for maximum in range(1, 32):
        order = math.lcm(*range(1, maximum + 1))
        for index in range(maximum + 1):
            assert order % math.comb(maximum, index) == 0
            binomial_checks += 1
        assert order * (maximum + 1) >= 1 << maximum
    for q, n in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2)):
        orders = []
        for entries in itertools.product(range(q), repeat=n*n):
            if matrix_rank(entries, q, n) == n:
                orders.append(matrix_order(entries, q, n))
        expected_group_size = math.prod(q**n - q**i for i in range(n))
        assert len(orders) == expected_group_size
        assert max(orders) == q**n - 1
        result["general_linear_controls"].append({
            "field_size": q,
            "dimension": n,
            "invertible_matrix_count": len(orders),
            "maximum_order": max(orders),
            "observed_orders": sorted(set(orders)),
        })
    # A very wide symbolic state space remains easy for this universal predicate.
    large_identity, large_tests, large_witness = universal_identity(1000, 1 << 64)
    assert not large_identity and large_witness == (3, 0) and large_tests == 3
    result["check_totals"] = {
        "jump_vs_iteration": jump_checks,
        "time_chart_identities": chart_checks,
        "universal_identity_vs_all_states": identity_checks,
        "binomial_divisibilities": binomial_checks,
        "large_symbolic_k_identity_control": {
            "k": 1000,
            "horizon": 1 << 64,
            "divisibility_tests": large_tests,
            "counterexample_state": large_witness,
        },
    }
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    result = audit()
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output is not None:
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
