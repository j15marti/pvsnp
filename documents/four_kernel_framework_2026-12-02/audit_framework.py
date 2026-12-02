#!/usr/bin/env python3
"""Reproduce finite arithmetic and checkpoint controls for this research note.

This program does not test or implement a polynomial SAT/QSAT solver.
It uses exhaustive finite enumeration and exact rational arithmetic.
Run with Python 3.10+; no external packages are required.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def check(condition: bool, message: str):
    if not condition:
        raise RuntimeError(message)


def resource_arithmetic():
    checks = 0
    for k in range(2, 41):
        for tau in map(F, (1, 2, 5, 10)):
            for sigma in (F(0), F(1, 10), F(3, 5), F(9, 10), F(1)):
                # Using only C<=TS yields exactly the classical weighted sum.
                check(tau + sigma + (k - 2) * sigma == tau + (k - 1) * sigma,
                      "Product substitution mismatch")
                checks += 1
                for omega in (F(0), sigma / 2, sigma):
                    old = (tau + (k - 1) * sigma) / k
                    cm = (tau + omega + (k - 2) * sigma) / k
                    check(old - cm == (sigma - omega) / k,
                          "Residency improvement mismatch")
                    if old < 1 and sigma < 1:
                        check(max(F(4, 5), sigma, cm) < 1,
                              "Region containment mismatch")
                    checks += 1
    k, tau, sigma, mu, lam = 10, F(5), F(3, 5), F(51, 10), F(4, 5)
    old = (tau + (k - 1) * sigma) / k
    new = max(lam, sigma, (mu + (k - 2) * sigma) / k)
    check(old == F(26, 25) and new == F(99, 100), "Example score mismatch")
    check(old >= 1 and new < 1 and mu >= tau, "Invalid illustrative point")
    return checks + 2, {"k": k, "tau": str(tau), "sigma": str(sigma),
                        "mu": str(mu), "lambda": str(lam),
                        "time_space_score": str(old), "rca_score": str(new)}


def checkpoint_selection():
    checks = 0
    for steps in range(1, 8):
        for profile in product((1, 2, 3), repeat=steps + 1):
            cumulative = sum(profile)
            for q in range(1, steps + 2):
                selected = []
                # Only complete windows of INTERNAL configuration indices.
                for start in range(1, steps, q):
                    stop = start + q
                    if stop <= steps:
                        selected.append(min(range(start, stop), key=profile.__getitem__))
                volume = sum(profile[t] for t in selected)
                endpoints = [0] + selected + [steps]
                check(volume * q <= cumulative, "Snapshot volume exceeds C/q")
                check(all(b - a <= 2 * q for a, b in zip(endpoints, endpoints[1:])),
                      "Snapshot gap exceeds 2q")
                check(len(selected) * q <= cumulative, "Time directory not charged")
                checks += 1
    return checks


def integer_rounding():
    checks = 0
    for k in range(2, 7):
        for budget in range(1, 25):
            for space in range(1, budget + 1):
                denominator = space ** (k - 2)
                q = budget ** (k - 1) // denominator
                cumulative_cap = budget ** k // denominator
                check(q >= budget, "q below target budget")
                check(q * denominator <= budget ** (k - 1), "Replay budget exceeded")
                check(cumulative_cap <= 2 * budget * q, "Rounding exceeded 2B bank cap")
                checks += 1
    return checks


def endpoint_replay():
    comparisons = 0
    candidate_banks = 0
    for transition in product(range(3), repeat=3):
        for start in range(3):
            for steps in range(1, 7):
                mid = steps // 2
                actual = start
                for _ in range(steps):
                    actual = transition[actual]
                for target in range(3):
                    exists_bank = False
                    for alleged_middle in range(3):
                        left = start
                        for _ in range(mid):
                            left = transition[left]
                        right = alleged_middle
                        for _ in range(steps - mid):
                            right = transition[right]
                        exists_bank |= left == alleged_middle and right == target
                        candidate_banks += 1
                    check(exists_bank == (actual == target), "Connected replay unsound")
                    comparisons += 1
    return comparisons, candidate_banks


def main():
    arithmetic, example = resource_arithmetic()
    snapshots = checkpoint_selection()
    rounding = integer_rounding()
    replay, banks = endpoint_replay()
    result = {
        "status": "PASS",
        "scope": "Finite arithmetic and deterministic snapshot/replay controls only; no SAT/QSAT resource measurement.",
        "exact_resource_checks": arithmetic,
        "exhaustive_checkpoint_profiles_and_windows": snapshots,
        "integer_budget_checks": rounding,
        "replay_comparisons": replay,
        "candidate_checkpoint_banks": banks,
        "illustrative_caps": example,
        "discrepancies": 0,
    }
    output = Path(__file__).with_name("audit_results.json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
