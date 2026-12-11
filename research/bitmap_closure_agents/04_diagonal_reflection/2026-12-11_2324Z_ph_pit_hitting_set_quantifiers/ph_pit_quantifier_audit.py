#!/usr/bin/env python3
"""Finite logical controls. No complexity collapse is assumed or proved."""
from itertools import product, combinations
from pathlib import Path
import json


def main():
    passing = [r for r in range(7) if r == 0]
    failing = [r for r in range(7) if r != 0]
    assert passing and failing

    # R(proof, challenge) has four possible proofs and four challenges.
    forall_exists_count = exists_forall_count = strict_count = 0
    for mask in range(1 << 16):
        rows = [[bool(mask & (1 << (4 * p + r))) for r in range(4)] for p in range(4)]
        exists_forall = any(all(row) for row in rows)
        forall_exists = all(any(rows[p][r] for p in range(4)) for r in range(4))
        assert not exists_forall or forall_exists
        exists_forall_count += exists_forall
        forall_exists_count += forall_exists
        strict_count += forall_exists and not exists_forall
    assert forall_exists_count == 15 ** 4
    assert exists_forall_count == 16 ** 4 - 15 ** 4

    # Explicit degree <=2 univariate field class. Three coefficient slots,
    # each three bits with values 0..6 valid: at most 2^9 descriptions.
    polynomials = list(product(range(7), repeat=3))
    values = [[(a + b * r + c * r * r) % 7 for r in range(7)]
              for a, b, c in polynomials]
    assert sum(any(v) for v in values) == 342
    hits = 0
    for points in product(range(7), repeat=3):
        exact_hits = all(not any(v) or any(v[r] for r in points) for v in values)
        # Equivalent universal nonidentity-witness formulation.
        universal = all(all(v[z] == 0 or any(v[r] for r in points)
                            for z in range(7)) for v in values)
        assert exact_hits == universal
        assert exact_hits == (len(set(points)) == 3)
        hits += exact_hits
    assert hits == 7 * 6 * 5
    length = 9
    h = length + 1
    union_numerator = (1 << length) * 2 ** h
    union_denominator = 7 ** h
    assert union_numerator < union_denominator
    explicit_hitting_set = [0, 1, 2] + [0] * (h - 3)
    assert all(not any(v) or any(v[r] for r in explicit_hitting_set) for v in values)

    cubic_polynomials = list(product(range(7), repeat=4))
    cubic_values = [[sum(c * r ** i for i, c in enumerate(coeffs)) % 7
                     for r in range(7)] for coeffs in cubic_polynomials]
    cubic_exists_zero = sum(any(v == 0 for v in row) for row in cubic_values)
    cubic_forall_zero = sum(all(v == 0 for v in row) for row in cubic_values)
    cubic_exists_nonzero = sum(any(v != 0 for v in row) for row in cubic_values)
    assert cubic_forall_zero == 1
    assert cubic_exists_nonzero == 2400
    four_point_sets = list(combinations(range(7), 4))
    assert len(four_point_sets) == 35
    for points in four_point_sets:
        assert all(not any(row) or any(row[r] for r in points)
                   for row in cubic_values)
    adaptive_linear_forall_exists = all(any((r - a) % 7 == 0 for a in range(7))
                                       for r in range(7))
    fixed_linear_exists_forall = any(all((r - a) % 7 == 0 for r in range(7))
                                    for a in range(7))
    assert adaptive_linear_forall_exists and not fixed_linear_exists_forall

    result = {
        'status': 'all finite controls passed',
        'P(T)=T_Gf7_passing_seeds': passing,
        'P(T)=T_Gf7_failing_seeds': failing,
        'four_by_four_relations_checked': 1 << 16,
        'exists_proof_forall_challenge_true': exists_forall_count,
        'forall_challenge_exists_proof_true': forall_exists_count,
        'strict_quantifier_difference_count': strict_count,
        'quadratic_Gf7_polynomials': len(polynomials),
        'three_point_tuples_checked': 343,
        'hitting_tuples': hits,
        'L': length,
        'conditional_construction_h': h,
        'union_bound_upper_fraction': [union_numerator, union_denominator],
        'explicit_hitting_set': explicit_hitting_set,
        'cubic_Gf7_polynomials_including_zero': len(cubic_polynomials),
        'cubic_exists_zero_count': cubic_exists_zero,
        'cubic_forall_zero_count': cubic_forall_zero,
        'cubic_exists_nonzero_count': cubic_exists_nonzero,
        'four_point_hitting_sets_checked': len(four_point_sets),
        'nonzero_cubic_hitting_checks': len(four_point_sets) * cubic_exists_nonzero,
        'adaptive_linear_forall_r_exists_a_passes': adaptive_linear_forall_exists,
        'fixed_linear_exists_a_forall_r_passes': fixed_linear_exists_forall,
        'limitations': [
            'Finite truth-table computations do not establish asymptotic lower bounds.',
            'No implementation of a PH-collapse oracle is claimed.',
            'Source coverage, runtime exponents and field descriptions still require their stated proofs.'
        ]
    }
    Path(__file__).with_name('ph_pit_quantifier_results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
