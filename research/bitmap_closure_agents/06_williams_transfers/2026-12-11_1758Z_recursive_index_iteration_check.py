#!/usr/bin/env python3
"""Exact finite controls for the 2026-12-11 recursive-index iteration.

Standard-library only. Run: python3 2026-12-11_1758Z_recursive_index_iteration_check.py
This is not a PACD interpreter, proof-search solver, or asymptotic benchmark.
"""

from fractions import Fraction
from itertools import product
import json


def ranked_derivations():
    counts = dict(graphs=0, graph_valuations=0, valid_ranked=0,
                  ranked_false_roots=0, unranked_false_roots=0)
    first_bad = None
    for n in range(1, 6):
        for parents in product(range(-1, n), repeat=n):
            counts["graphs"] += 1
            ranked = all(p == -1 or p < i for i, p in enumerate(parents))
            for values in product((False, True), repeat=n):
                counts["graph_valuations"] += 1
                # -1 is an authenticated TRUE leaf, not an assumed hypothesis.
                valid = all(values[i] if p == -1 else
                            (not values[p] or values[i])
                            for i, p in enumerate(parents))
                if valid and ranked:
                    counts["valid_ranked"] += 1
                    counts["ranked_false_roots"] += int(not values[-1])
                elif valid and not values[-1]:
                    counts["unranked_false_roots"] += 1
                    if first_bad is None:
                        first_bad = dict(parents=parents, values=values)
    assert counts["ranked_false_roots"] == 0
    assert first_bad == dict(parents=(0,), values=(False,))
    return dict(counts=counts, first_bad=first_bad)


def index_validation():
    counts = dict(functions=0, address_records=0, rank_matches=0,
                  ancestor_matches=0, ordered_semantic_matches=0)
    for m in range(4):
        q = 1 << m
        for table in product((0, 1), repeat=q):
            counts["functions"] += 1
            expected = sum(table) == 0
            # Every line is FALSE; line 0 is the authenticated FALSE axiom.
            parents = [-1] + [i - 1 if table[i - 1] == 0 else i
                              for i in range(1, q + 1)]
            rank_valid = True
            for i in range(1, q + 1):
                counts["address_records"] += 1
                rank_valid &= (0 <= parents[i] < i)
            assert rank_valid == expected
            counts["rank_matches"] += 1

            # Independent traversal checks only the final line's ancestors.
            seen = set()
            cursor = q
            while cursor != 0 and cursor not in seen:
                seen.add(cursor)
                cursor = parents[cursor]
            ancestors_valid = cursor == 0
            assert ancestors_valid == expected
            counts["ancestor_matches"] += 1

            # Strictly ordered alternative: TRUE, NOT C(0),...,NOT C(q-1).
            # Final FALSE uses this endpoint and the separate FALSE axiom.
            chain = [True] + [not bit for bit in table]
            semantic_valid = all(not a or b
                                 for a, b in zip(chain, chain[1:]))
            final_valid = not (chain[-1] and False) or False
            assert (semantic_valid and final_valid) == expected
            counts["ordered_semantic_matches"] += 1
    assert counts["functions"] == 278
    assert counts["address_records"] == 2122
    return counts


def signed_and_namespace_controls():
    # Distinct macro-owned extension names admit a common valuation.
    scoped_models = [(a, b) for a, b in product((0, 1), repeat=2)
                     if a == 0 and b == 1]
    aliased_models = [a for a in (0, 1) if a == 0 and a == 1]
    assert scoped_models == [(0, 1)] and aliased_models == []
    # Native repeated bits cannot be treated as separate existential choices.
    actual_products = [x * (1 - x) for x in (0, 1)]
    independent_product = max((0, 1)) * max((1, 0))
    assert actual_products == [0, 0] and independent_product == 1
    consistent_pairs = [(a, b) for a, b in product((0, 1), repeat=2) if a == b]
    assert all((a ^ b) == 0 for a, b in consistent_pairs)
    assert any((a ^ b) != 0 for a, b in product((0, 1), repeat=2))
    # Even accepting-path parity is not universal rejection.
    paths = [1, 1]
    assert sum(paths) % 2 == 0 and any(paths)
    # Degree-two probes do not authenticate an unspecified degree bound.
    probe_points = [v for v in product((0, 1), repeat=3) if sum(v) <= 2]
    assert all(v[0] * v[1] * v[2] == 0 for v in probe_points)
    assert 1 * 1 * 1 == 1
    # A shared input-dependent witness differs from a common constant witness.
    per_address = all(any(w == z for w in (0, 1)) for z in (0, 1))
    constant = any(all(w == z for z in (0, 1)) for w in (0, 1))
    assert per_address and not constant
    return dict(scoped_extension_models=len(scoped_models),
                merged_extension_models=len(aliased_models),
                repeated_native_products=actual_products,
                incorrectly_independent_product=independent_product,
                consistent_repeated_label_assignments=len(consistent_pairs),
                accepting_paths=len(paths), xor_parity=sum(paths) % 2,
                cubic_zero_probes=len(probe_points), cubic_nonzero_point=[1, 1, 1],
                per_address_witness_exists=per_address,
                common_constant_witness_exists=constant)


def macro_address_controls():
    depth = 4
    paths = [p for n in range(1, depth + 1)
             for p in product(range(3), repeat=n)]

    def rank(path):
        return path + (3,) + (0,) * (depth - len(path))

    assert len(paths) == len({rank(p) for p in paths})
    descendants = siblings = 0
    for p in paths:
        for q in paths:
            if len(q) > len(p) and q[:len(p)] == p:
                descendants += 1
                assert rank(q) < rank(p)
            for a, b in zip(p, q):
                if a != b:
                    if a < b:
                        siblings += 1
                        assert rank(p) < rank(q)
                    break
    assert len(paths) == 120 and descendants == 306 and siblings == 6834
    # A small END marker wrongly puts a summary before its body.
    assert (0, -1, 0, 0, 0) < (0, 0, -1, 0, 0)
    return dict(paths=len(paths), descendant_checks=descendants,
                ordered_sibling_checks=siblings, small_end_marker_fails=True)


def exact_energy_dimensions():
    controls = []
    for h in range(1, 11):
        width = 1 << h
        energy = 1 << width  # Sum of amplitude 1 over all width-bit witnesses.
        assert energy.bit_length() == width + 1
        controls.append(dict(h=h, width=width,
                             exact_accumulator_bits=energy.bit_length()))
    normalized_zeroth_moment = Fraction(sum(1 - x for x in (0, 1)), 2)
    assert normalized_zeroth_moment == Fraction(1, 2)
    return dict(binary_width_controls=controls,
                normalized_moment=str(normalized_zeroth_moment))


def buss_williams():
    c, eps = Fraction(17, 10), Fraction(3, 100)
    base = (Fraction(1), c + eps - 1, 1)

    def r(tau):
        mu, nu, ell = tau
        return c * (c + ell * eps) * nu / (c + eps)

    def compose(tau1, tau2):
        mu1, _, _ = tau1
        mu2, nu2, ell2 = tau2
        r1 = r(tau1)
        return (max(mu1, r1 * mu2),
                1 / (1 / ((c + eps) * mu1) + 1 / (r1 * nu2)),
                ell2 + 1)

    tau = compose(base, compose(base, base))
    ratio, space_test = r(tau), c * tau[0] * eps
    assert ratio == Fraction(342112053259, 376018913000)
    assert space_test == Fraction(78544131, 10**9)
    assert ratio < 1 and space_test < 1
    return dict(c=str(c), epsilon=str(eps),
                triple=[str(tau[0]), str(tau[1]), tau[2]],
                R=str(ratio), c_mu_epsilon=str(space_test),
                both_strict_tests=True,
                novelty="verification of a published rule, not a new bound")


def main():
    result = dict(status="all exact finite controls passed",
                  ranked_derivations=ranked_derivations(),
                  index_validation=index_validation(),
                  signed_controls=signed_and_namespace_controls(),
                  macro_addresses=macro_address_controls(),
                  exact_energy_dimensions=exact_energy_dimensions(),
                  buss_williams=buss_williams(),
                  scope="No native PACD interpreter, full macro compiler, "
                        "coverage experiment, or measured resource bound.")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
