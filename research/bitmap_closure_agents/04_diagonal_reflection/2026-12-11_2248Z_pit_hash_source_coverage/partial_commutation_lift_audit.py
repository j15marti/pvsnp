#!/usr/bin/env python3
"""Exact GF(2) word-polynomial controls for two-bucket PIT applicability."""
from itertools import product
import json


def variable(name):
    return frozenset({(name,)})


def add(*polynomials):
    result = set()
    for polynomial in polynomials:
        result.symmetric_difference_update(polynomial)
    return frozenset(result)


def multiply(a, b):
    result = set()
    for ma in a:
        for mb in b:
            word = ma + mb
            if word in result:
                result.remove(word)
            else:
                result.add(word)
    return frozenset(result)


def bucket_image(polynomial, buckets):
    result = set()
    for word in polynomial:
        monomial = tuple(tuple(x for x in word if buckets[x] == b) for b in (0, 1))
        if monomial in result:
            result.remove(monomial)
        else:
            result.add(monomial)
    return frozenset(result)


def main():
    x, y, z = map(variable, ("x", "y", "z"))
    commutator = add(multiply(x, y), multiply(y, x))
    assert commutator
    assert bucket_image(commutator, {"x": 0, "y": 0})
    assert not bucket_image(commutator, {"x": 0, "y": 1})

    variables = ("x", "y", "z")
    pairs = (("x", "y"), ("x", "z"), ("y", "z"))
    triangle_results = []
    for coloring in product((0, 1), repeat=3):
        buckets = dict(zip(variables, coloring))
        nonzero = []
        for a, b in pairs:
            residual = add(multiply(variable(a), variable(b)), multiply(variable(b), variable(a)))
            if bucket_image(residual, buckets):
                nonzero.append(a + b)
        assert nonzero
        triangle_results.append({"buckets": buckets, "nonzero_commutators": nonzero})

    # U1577's state-dependent residual identity already holds before commuting
    # or Boolean quotient relations, with the original ordered products.
    x, z, a, b, ah, bh = map(variable, ("x", "z", "a", "b", "ah", "bh"))
    ell = add(z, x, multiply(a, b))
    e = add(x, z, multiply(ah, bh))
    rhs = add(ell, multiply(add(a, ah), bh), multiply(a, add(b, bh)))
    assert not add(e, rhs)

    # A binary-horizon DAG is not an explicit linear-edge ABP. This records
    # degree only, without constructing the enormous polynomial or ABP.
    squarings = 100
    degree = 1
    for _ in range(squarings):
        degree *= 2
    assert degree == 2 ** squarings
    print(json.dumps({
        "ring": "GF(2), free or two-bucket partially commutative as specified",
        "xy_plus_yx_nonzero_in_same_bucket": True,
        "xy_plus_yx_zero_in_different_buckets": True,
        "two_bucket_colorings_of_three_variables": triangle_results,
        "u1577_ordered_local_identity_zero_in_free_ring": True,
        "repeated_squaring_multiplication_gates": squarings,
        "repeated_squaring_output_degree": degree,
        "minimum_linear_edge_abp_depth_for_this_polynomial": degree,
        "status": "finite symbolic controls passed; no general lift or source coverage proved"
    }, indent=2))


if __name__ == "__main__":
    main()
