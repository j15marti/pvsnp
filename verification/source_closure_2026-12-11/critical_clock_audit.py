#!/usr/bin/env python3
"""Exact finite controls for critical-clock and horizon-cost accounting.

This program verifies finite algebraic identities and counterexamples. It does
not simulate the canonical source, establish source coverage, or prove P != NP.
Only the Python standard library is required.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


def power_two(exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << (-exponent))


def fourth_root_of_power_two(value: int) -> int:
    if value < 1 or value & (value - 1):
        raise ValueError("The argument must be a positive power of two")
    exponent = value.bit_length() - 1
    if exponent % 4:
        raise ValueError("The power must have an exact integer fourth root")
    return 1 << (exponent // 4)


def check_residual_moments() -> dict:
    checked = 0
    tight = 0
    strict = 0
    for count in range(1, 6):
        for lengths in itertools.product(range(1, 6), repeat=count):
            total = sum(lengths)
            largest = max(lengths)
            for gamma in range(1, 6):
                actual = sum(length ** gamma for length in lengths)
                bound = total * largest ** (gamma - 1)
                assert actual <= bound
                checked += 1
                tight += actual == bound
                strict += actual < bound
    return {
        "checks": checked,
        "equalities": tight,
        "strict_inequalities": strict,
        "gamma_values": [1, 2, 3, 4, 5],
        "scope": "Finite integer-gamma controls; the written proof covers real gamma >= 1",
    }


def check_horizon_substitution() -> dict:
    n = 1 << 16
    g = 1 << 4
    checks = 0
    critical = 0
    beneficial = 0
    neutral = 0
    worsening = 0
    for h, a_numerator, rho_numerator, native_power in itertools.product(
        range(2, 10), range(9), range(9), range(1, 4)
    ):
        a = Fraction(a_numerator, 4)
        rho = Fraction(rho_numerator, 4)
        h0 = n ** h
        h_plus = h0 * g
        raw0 = fourth_root_of_power_two(n ** a_numerator * h0 ** rho_numerator)
        raw_plus = fourth_root_of_power_two(
            n ** a_numerator * h_plus ** rho_numerator
        )
        ratio0 = Fraction(raw0 ** native_power, h0)
        ratio_plus = Fraction(raw_plus ** native_power, h_plus)
        expected_change_exponent = 4 * (native_power * rho - 1)
        assert expected_change_exponent.denominator == 1
        expected_change = power_two(expected_change_exponent.numerator)
        assert ratio_plus / ratio0 == expected_change
        checks += 1
        native_rho = native_power * rho
        if native_rho < 1:
            assert ratio_plus < ratio0
            beneficial += 1
        elif native_rho == 1:
            assert ratio_plus == ratio0
            neutral += 1
        else:
            assert ratio_plus > ratio0
            worsening += 1
        if native_power * (a + rho * h) == h:
            critical += 1
            assert ratio0 == 1
            assert native_rho <= 1  # a >= 0 and h > 0 in this grid
            assert ratio_plus == expected_change
    assert critical > 0
    return {
        "checks": checks,
        "critical_native_exponent_cases": critical,
        "beneficial_factor_cases": beneficial,
        "neutral_factor_cases": neutral,
        "worsening_factor_cases": worsening,
        "scope": "Exact monomial-envelope factors, not lower bounds on actual computation",
    }


def check_critical_example() -> dict:
    # h=7, a=2, rho=5/7. Choose log2(N)=m*m, m=7*k,
    # making g^(rho-1)=2^(-2*k) an exact rational number.
    h = 7
    first_sample_below_one = None
    previous_after_crossing = None
    checks = 0
    sample_at_200 = None
    for k in range(1, 401):
        m = 7 * k
        log2_n = m * m
        log2_n_h_plus = (h + 1) * log2_n + m
        ratio_upper = Fraction(log2_n_h_plus ** 3, 1 << (2 * k))
        if ratio_upper < 1 and first_sample_below_one is None:
            first_sample_below_one = k
        if first_sample_below_one is not None:
            if previous_after_crossing is not None:
                assert ratio_upper < previous_after_crossing
            previous_after_crossing = ratio_upper
        if k == 200:
            sample_at_200 = {
                "k": k,
                "log2_N": log2_n,
                "log2_g": m,
                "ratio_bound_is_less_than_one": ratio_upper < 1,
                "ratio_bound_is_less_than_2_to_minus_300": (
                    ratio_upper < Fraction(1, 1 << 300)
                ),
            }
        checks += 1
    assert first_sample_below_one is not None
    assert sample_at_200 is not None
    assert sample_at_200["ratio_bound_is_less_than_2_to_minus_300"]
    return {
        "checks": checks,
        "first_tested_k_below_one": first_sample_below_one,
        "example": sample_at_200,
        "scope": "Illustrative envelope only; no source compiler is constructed",
    }


def check_rejected_inferences() -> dict:
    # A linear horizon envelope tracks a larger clock exactly.
    n = 1 << 16
    h0 = n ** 4
    g = 1 << 4
    h_plus = h0 * g
    assert Fraction(3 * h0, h0) == Fraction(3 * h_plus, h_plus) == 3

    # Arithmetic cost N^2 H^(1/2) is at exponent 4 when H=N^4.
    # A quadratic native implementation raises its exponent to 8.
    h = Fraction(4)
    a = Fraction(2)
    rho = Fraction(1, 2)
    native_power = 2
    arithmetic_exponent = a + rho * h
    native_exponent = native_power * arithmetic_exponent
    assert arithmetic_exponent == h
    assert native_exponent > h

    # Ordinary H^2 verification grows more rapidly than the clock.
    assert Fraction(h_plus ** 2, h_plus) > Fraction(h0 ** 2, h0)

    # An unspecified subpolynomial factor need not fit the chosen g.
    assert h0 * g ** 2 > h_plus

    return {
        "checks": 5,
        "linear_horizon_factor_cancels": True,
        "native_overhead_cannot_be_omitted": True,
        "superlinear_horizon_envelope_worsens": True,
        "unrestricted_subpolynomial_factor_need_not_fit": True,
        "scope": "Failures of proposed upper-bound arguments, not computation lower bounds",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("results.json"),
        help="JSON report output path",
    )
    args = parser.parse_args()
    groups = {
        "residual_moment_inequality": check_residual_moments(),
        "horizon_substitution_and_native_cost": check_horizon_substitution(),
        "critical_envelope_control": check_critical_example(),
        "rejected_inferences": check_rejected_inferences(),
    }
    result = {
        "status": "passed",
        "total_checks": sum(group["checks"] for group in groups.values()),
        "groups": groups,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "limitations": [
            "No canonical source interpreter was implemented",
            "No source-coverage theorem was established",
            "Finite controls do not prove asymptotic complexity separation",
        ],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "total_checks": result["total_checks"]}))


if __name__ == "__main__":
    main()
