#!/usr/bin/env python3
"""Finite sanity checks for committed polynomial tests. Not a general PIT proof."""
from collections import Counter
from itertools import product
import json


def evaluate(coefficients, point, prime):
    answer = 0
    for coefficient in reversed(coefficients):
        answer = (answer * point + coefficient) % prime
    return answer


def multiply(a, b, prime):
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] = (out[i + j] + ai * bj) % prime
    return tuple(out)


def main():
    prime = 7
    counts = Counter()
    nonzero = pair_checks = 0
    for coefficients in product(range(prime), repeat=4):
        if not any(coefficients):
            continue
        nonzero += 1
        degree = max(i for i, c in enumerate(coefficients) if c)
        roots = [r for r in range(prime) if evaluate(coefficients, r, prime) == 0]
        assert len(roots) <= degree
        counts[(degree, len(roots))] += 1
        passed_pairs = sum(evaluate(coefficients, r, prime) == 0
                           and evaluate(coefficients, s, prime) == 0
                           for r in range(prime) for s in range(prime))
        assert passed_pairs == len(roots) ** 2
        pair_checks += prime ** 2

    # Exact source binding fixes the residual; it does not turn a sample into proof.
    committed = (0, 1)
    roots = [r for r in range(prime) if evaluate(committed, r, prime) == 0]
    assert roots == [0]

    # If the residual is picked after the challenge, every sample can be defeated.
    adaptive_passes = 0
    for r in range(prime):
        after_challenge = ((-r) % prime, 1)
        assert evaluate(after_challenge, r, prime) == 0
        assert after_challenge[1] != 0
        adaptive_passes += 1

    # Without the strict field-size/degree condition, even all-field testing fails.
    frobenius = (0, prime - 1) + (0,) * (prime - 2) + (1,)
    assert len(frobenius) == prime + 1
    assert any(frobenius)
    assert all(evaluate(frobenius, r, prime) == 0 for r in range(prime))

    # Every declared set of at most three field points admits a nonzero cubic
    # (or lower degree) vanishing on it. A fixed set needs degree + 1 points.
    hitting_set_controls = 0
    for size in range(4):
        for sample in product(range(prime), repeat=size):
            polynomial = (1,)
            for r in sample:
                polynomial = multiply(polynomial, ((-r) % prime, 1), prime)
            assert polynomial[-1] == 1
            assert all(evaluate(polynomial, r, prime) == 0 for r in sample)
            hitting_set_controls += 1

    # A digest bucket need not distinguish exact stored statements.
    bucket = []
    for coefficients in [(0,), committed, frobenius]:
        bucket.append((0, json.dumps(coefficients, separators=(",", ":"))))
    assert len({h for h, _ in bucket}) == 1
    assert len({source for _, source in bucket}) == 3

    print(json.dumps({
        "field": "GF(7)", "nonzero_polynomials_degree_at_most_three": nonzero,
        "ordered_two_challenge_checks": pair_checks,
        "root_histogram": {f"degree_{d}_roots_{r}": n for (d, r), n in sorted(counts.items())},
        "fixed_nonzero_polynomial_passing_seed_count": len(roots),
        "postchallenge_nonzero_polynomial_passing_seed_count": adaptive_passes,
        "all_field_false_identity_without_degree_cap": list(frobenius),
        "fixed_small_sample_set_counterexamples": hitting_set_controls,
        "forced_digest_bucket_count": 1,
        "retained_exact_statement_count": len(bucket),
        "status": "all finite controls passed; no source-coverage inference"
    }, indent=2))


if __name__ == "__main__":
    main()
