#!/usr/bin/env python3
"""Check finite constants in the H-star construction using exact integers.

This finite check supports the arithmetic audit. It is not a proof for all n.
The mathematical proof is Lemma 3.1 of the accompanying manuscript.
"""

from math import isqrt


def check_parameters(first: int = 64, last: int = 4096) -> None:
    if not 64 <= first <= last:
        raise ValueError("Require 64 <= first <= last")
    for n in range(first, last + 1):
        table_length = 1 << n
        ell = (n - 1).bit_length()
        small_cap = 1 << (ell * ell)
        exact_cap = table_length // (16 * (n + 1))
        radicand = 8 * n * small_cap * table_length
        radius = isqrt(radicand)
        radius += radius * radius < radicand
        conditions = {
            "small_cap <= N/(128n)": small_cap * 128 * n <= table_length,
            "radius <= N/4": 4 * radius <= table_length,
            "exact circuit count exponent <= N/4": (
                2 * n + exact_cap * (4 + 2 * n) <= table_length // 4
            ),
            "small circuit count exponent <= 4ns": (
                2 * n + small_cap * (4 + 2 * n) <= 4 * n * small_cap
            ),
        }
        for statement, holds in conditions.items():
            if not holds:
                raise AssertionError(f"Failed at n={n}: {statement}")
    print(
        f"PASS: four exact-integer inequalities at {last-first+1:,} lengths "
        f"({first} <= n <= {last})."
    )
    print("This verifies finite constants, not the asymptotic proof.")


if __name__ == "__main__":
    check_parameters()
