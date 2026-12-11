#!/usr/bin/env python3
"""Exact controls for polynomial templates with affine global variable labels.

Only Python's standard library is used. Small cases are compared with full
formal polynomial expansion over actual integer global IDs. Huge cases use
explicitly cancelling templates and never expand the horizon.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from math import comb
from pathlib import Path
import json
import random
from typing import Optional


Poly = tuple[int, ...]
Label = tuple[int, int]
Monomial = tuple[tuple[int, int], ...]


def peval(p: Poly, j: int) -> int:
    value = 0
    for coefficient in reversed(p):
        value = value * j + coefficient
    return value


def padd(p: Poly, q: Poly) -> Poly:
    return tuple(
        (p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
        for i in range(max(len(p), len(q)))
    )


def pneg(p: Poly) -> Poly:
    return tuple(-a for a in p)


def roots_polynomial(roots: list[int]) -> Poly:
    p: Poly = (1,)
    for root in roots:
        q = [0] * (len(p) + 1)
        for i, a in enumerate(p):
            q[i] -= root * a
            q[i + 1] += a
        p = tuple(q)
    return p


@dataclass(frozen=True)
class Family:
    H: int
    labels: tuple[Label, ...]
    coefficients: tuple[Poly, ...]
    exponents: tuple[tuple[Poly, ...], ...]
    eta: int
    delta: int
    id_bit_cap: Optional[int] = None


@dataclass(frozen=True)
class Prepared:
    family: Family
    labels: tuple[Label, ...]
    groups: tuple[tuple[int, ...], ...]
    exponents: tuple[tuple[Poly, ...], ...]
    exceptional: tuple[int, ...]
    regular_samples: tuple[int, ...]
    D: int
    base: int


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def prepare(f: Family) -> Prepared:
    require(type(f.H) is int and f.H >= 1, "positive integer horizon")
    require(type(f.eta) is int and f.eta >= 0, "nonnegative eta")
    require(type(f.delta) is int and f.delta >= 0, "nonnegative delta")
    require(len(f.labels) >= 1, "nonempty local occurrence dictionary")
    require(len(f.coefficients) >= 1, "positive displayed term budget")
    require(len(f.exponents) == len(f.coefficients), "term counts")
    if f.id_bit_cap is not None:
        require(type(f.id_bit_cap) is int and f.id_bit_cap >= 1, "ID cap")
    for label in f.labels:
        require(len(label) == 2 and all(type(x) is int for x in label),
                "integer affine label parameters")
        A, B = label
        endpoints = (B, A * (f.H - 1) + B)
        require(min(endpoints) >= 0, "negative global ID")
        if f.id_bit_cap is not None:
            require(max(endpoints).bit_length() <= f.id_bit_cap,
                    "declared ID bit cap")
    for c, es in zip(f.coefficients, f.exponents):
        require(1 <= len(c) <= f.eta + 1, "coefficient degree")
        require(all(type(x) is int for x in c), "integer coefficients")
        require(len(es) == len(f.labels), "exponent arity")
        for p in es:
            require(1 <= len(p) <= f.delta + 1, "exponent degree")
            require(all(type(x) is int and x >= 0 for x in p),
                    "nonnegative integer exponent coefficients")

    group_map: dict[Label, list[int]] = {}
    for i, label in enumerate(f.labels):
        group_map.setdefault(label, []).append(i)
    labels = tuple(group_map)
    groups = tuple(tuple(indices) for indices in group_map.values())
    merged = []
    for es in f.exponents:
        row = []
        for group in groups:
            polynomial: Poly = (0,)
            for i in group:
                polynomial = padd(polynomial, es[i])
            row.append(polynomial)
        merged.append(tuple(row))

    events: set[int] = set()
    for u, (Au, Bu) in enumerate(labels):
        for Av, Bv in labels[u + 1:]:
            denominator = Au - Av
            numerator = Bv - Bu
            if denominator != 0 and numerator % denominator == 0:
                j = numerator // denominator
                if 0 <= j < f.H:
                    events.add(j)
    exceptional = tuple(sorted(events))
    require(len(exceptional) <= comb(len(labels), 2), "event count")

    # One degree box is valid after any further merger of label classes.
    D = max(
        sum(peval(p, f.H - 1) for p in row)
        for row in f.exponents
    )
    base = max(2, D + 1)
    degree = f.eta + (len(f.coefficients) - 1) * f.delta
    q = min(f.H - len(events), degree + 1)
    samples = []
    j = 0
    # At most q + |E| candidate addresses are touched.
    while len(samples) < q:
        if j not in events:
            samples.append(j)
        j += 1
    require(j <= q + len(events), "sample enumeration cost")
    return Prepared(
        f, labels, groups, tuple(merged), exceptional, tuple(samples), D, base
    )


def actual_partition(p: Prepared, j: int) -> tuple[tuple[int, ...], ...]:
    classes: dict[int, list[int]] = {}
    for i, (A, B) in enumerate(p.labels):
        classes.setdefault(A * j + B, []).append(i)
    return tuple(tuple(indices) for indices in classes.values())


def jet(
    coefficients: list[int],
    exponent_vectors: list[list[int]],
    base: int,
    order: int,
    metrics: Optional[dict[str, int]] = None,
) -> tuple[int, ...]:
    labels = []
    for row in exponent_vectors:
        value = sum(exponent * pow(base, i) for i, exponent in enumerate(row))
        labels.append(value)
        if metrics is not None:
            metrics["largest_kronecker_bits"] = max(
                metrics.get("largest_kronecker_bits", 0), value.bit_length()
            )
    answer = []
    for r in range(order):
        pieces = [
            coefficient * comb(label, r) if label >= r else 0
            for coefficient, label in zip(coefficients, labels)
        ]
        value = sum(pieces)
        answer.append(value)
        if metrics is not None:
            metrics["largest_hash_summand_bits"] = max(
                metrics.get("largest_hash_summand_bits", 0),
                max((abs(piece).bit_length() for piece in pieces), default=0),
            )
            metrics["largest_hash_output_bits"] = max(
                metrics.get("largest_hash_output_bits", 0),
                abs(value).bit_length(),
            )
    return tuple(answer)


def local_jet(
    p: Prepared,
    j: int,
    merge_at_address: bool,
    metrics: Optional[dict[str, int]] = None,
    base_override: Optional[int] = None,
) -> tuple[int, ...]:
    if merge_at_address:
        classes = actual_partition(p, j)
    else:
        classes = tuple((i,) for i in range(len(p.labels)))
    coefficients = [peval(c, j) for c in p.family.coefficients]
    rows = [
        [sum(peval(es[i], j) for i in group) for group in classes]
        for es in p.exponents
    ]
    return jet(
        coefficients, rows,
        p.base if base_override is None else base_override,
        len(p.family.coefficients), metrics,
    )


def finite_test(p: Prepared) -> dict:
    metrics: dict[str, int] = {}
    records = []
    for j in p.regular_samples:
        value = local_jet(p, j, False, metrics)
        records.append((j, all(x == 0 for x in value)))
    for j in p.exceptional:
        value = local_jet(p, j, True, metrics)
        records.append((j, all(x == 0 for x in value)))
    return {
        "accept": all(ok for _, ok in records),
        "regular_samples": list(p.regular_samples),
        "exceptional_samples": list(p.exceptional),
        "address_tests": len(records),
        "jet_coordinates": len(records) * len(p.family.coefficients),
        "metrics": metrics,
    }


def expand_global(f: Family, j: int) -> dict[Monomial, int]:
    """Independent expansion using the actual global IDs, without slot labels."""
    result: dict[Monomial, int] = defaultdict(int)
    for c, row in zip(f.coefficients, f.exponents):
        coefficient = peval(c, j)
        exponents: dict[int, int] = defaultdict(int)
        for (A, B), p in zip(f.labels, row):
            exponents[A * j + B] += peval(p, j)
        monomial = tuple(sorted((ID, e) for ID, e in exponents.items() if e))
        result[monomial] += coefficient
    return {monomial: c for monomial, c in result.items() if c}


def expansion_jet(
    polynomial: dict[Monomial, int], base: int, order: int
) -> tuple[int, ...]:
    """Canonical global-ID order is independent of the verifier's local order."""
    IDs = sorted({ID for monomial in polynomial for ID, _ in monomial})
    index = {ID: i for i, ID in enumerate(IDs)}
    coefficients = []
    rows = []
    for monomial, coefficient in polynomial.items():
        row = [0] * len(IDs)
        for ID, exponent in monomial:
            row[index[ID]] = exponent
        coefficients.append(coefficient)
        rows.append(row)
    return jet(coefficients, rows, base, order)


COUNTS: Counter = Counter()


def check_small(f: Family, name: str) -> None:
    p = prepare(f)
    result = finite_test(p)
    full_ok = True
    slow_events = []
    for j in range(f.H):
        actual_IDs = [A * j + B for A, B in p.labels]
        if len(set(actual_IDs)) < len(actual_IDs):
            slow_events.append(j)
        expanded = expand_global(f, j)
        expected_zero = not expanded
        full_ok = full_ok and expected_zero
        actual_hash = local_jet(p, j, j in p.exceptional)
        assert all(x == 0 for x in actual_hash) == expected_zero, (name, j)
        canonical = expansion_jet(expanded, p.base, len(f.coefficients))
        assert all(x == 0 for x in canonical) == expected_zero, (name, j)
        COUNTS["expanded_records"] += 1
        COUNTS["pointwise_local_hash_equivalences"] += 1
        COUNTS["canonical_global_hash_equivalences"] += 1
    assert tuple(slow_events) == p.exceptional, (name, "exception set")
    assert result["accept"] == full_ok, (name, "all-address criterion")
    expected_q = min(
        f.H - len(p.exceptional),
        f.eta + (len(f.coefficients) - 1) * f.delta + 1,
    )
    assert result["address_tests"] == expected_q + len(p.exceptional)
    assert len(set(result["regular_samples"])) == expected_q
    assert not (set(result["regular_samples"]) & set(p.exceptional))
    assert result["address_tests"] <= (
        f.eta + (len(f.coefficients) - 1) * f.delta + 1 + len(p.exceptional)
    )
    regular_addresses = [j for j in range(f.H) if j not in p.exceptional]
    alternate_samples = (
        tuple(regular_addresses[-expected_q:]) if expected_q else ()
    )
    alternate = replace(p, regular_samples=alternate_samples)
    assert finite_test(alternate)["accept"] == full_ok
    COUNTS["alternate_distinct_sample_controls"] += 1
    COUNTS["finite_family_equivalences"] += 1
    COUNTS["valid_small_families" if full_ok else "invalid_small_families"] += 1
    COUNTS["exception_set_comparisons"] += 1
    COUNTS["exact_sample_count_controls"] += 1

    # These use the fixed regular frame even at an exceptional address:
    # they check polynomial degree, not the actual polynomial there.
    for r in range(len(f.coefficients)):
        degree = f.eta + r * f.delta
        values = [
            local_jet(p, j, False)[r]
            for j in range(degree + 2)
        ]
        for _ in range(degree + 1):
            values = [b - a for a, b in zip(values, values[1:])]
        assert values == [0], (name, "degree", r)
        COUNTS["regular_hash_degree_controls"] += 1


def random_families() -> None:
    rng = random.Random(20261211)
    for case in range(360):
        H = rng.randrange(1, 16)
        k = rng.randrange(2, 7)
        eta = rng.randrange(4)
        delta = rng.randrange(3)
        labels = []
        for _ in range(k):
            if labels and rng.random() < 0.23:
                labels.append(rng.choice(labels))
            else:
                A = rng.randrange(-3, 5)
                B = max(0, -A * (H - 1)) + rng.randrange(13)
                labels.append((A, B))

        def coefficient() -> Poly:
            return tuple(rng.randrange(-3, 4) for _ in range(eta + 1))

        def exponent() -> Poly:
            return tuple(rng.randrange(3) for _ in range(delta + 1))

        mode = case % 5
        cs: list[Poly] = []
        es: list[tuple[Poly, ...]] = []
        if mode in (1, 3):
            for _ in range(rng.randrange(1, 4)):
                c = coefficient()
                row = tuple(exponent() for _ in range(k))
                cs.extend((c, pneg(c)))
                es.extend((row, row))
            if mode == 3:
                cs[-1] = padd(cs[-1], (1,))
        elif mode == 2:
            labels[1] = labels[0]
            row1 = [exponent() for _ in range(k)]
            row2 = list(row1)
            row2[0] = padd(row1[0], row1[1])
            row2[1] = (0,)
            c = coefficient()
            cs = [c, pneg(c)]
            es = [tuple(row1), tuple(row2)]
        else:
            for _ in range(rng.randrange(1, 7)):
                cs.append(coefficient())
                es.append(tuple(exponent() for _ in range(k)))
        f = Family(H, tuple(labels), tuple(cs), tuple(es), eta, delta)
        check_small(f, f"random-{case}")


def alias_controls() -> list[dict]:
    examples = []
    for H in range(2, 14):
        special = H // 2
        labels = ((1, 7), (0, 7 + special))
        residual = Family(
            H, labels, ((1,), (-1,)),
            (((1,), (0,)), ((0,), (1,))), 0, 0,
        )
        p = prepare(residual)
        assert p.exceptional == (special,)
        assert not expand_global(residual, special)
        assert not finite_test(p)["accept"]
        assert finite_test(p)["regular_samples"][0] != special
        COUNTS["hidden_alias_sample_controls"] += 1
        check_small(residual, f"hidden-alias-{H}")

        # All regular addresses vanish, but the exceptional address fails.
        c = roots_polynomial([j for j in range(H) if j != special])
        must_check_exception = Family(
            H, labels, (c,), (((1,), (1,)),), H - 1, 0,
        )
        p2 = prepare(must_check_exception)
        assert all(
            all(x == 0 for x in local_jet(p2, j, False))
            for j in p2.regular_samples
        )
        assert not finite_test(p2)["accept"]
        assert expand_global(must_check_exception, special)
        COUNTS["necessary_exception_controls"] += 1
        check_small(must_check_exception, f"necessary-exception-{H}")

        # Every actual record is zero. Its generic slot polynomial is nonzero
        # at the exception, where the two variables genuinely become equal.
        valid_only_after_alias = Family(
            H, labels, (c, pneg(c)),
            (((1,), (0,)), ((0,), (1,))), H - 1, 0,
        )
        p3 = prepare(valid_only_after_alias)
        assert any(local_jet(p3, special, False))
        assert not any(local_jet(p3, special, True))
        assert finite_test(p3)["accept"]
        COUNTS["exceptional_partition_completeness_controls"] += 1
        check_small(valid_only_after_alias, f"alias-completeness-{H}")

    # Distinct affine pairs attain the binomial(k, 2) event bound.
    for k in range(2, 9):
        slopes = [1 << i for i in range(k)]
        offset = 1 << (2 * k)
        H = (1 << k) + 1
        labels = tuple((A, offset - A * A) for A in slopes)
        row0 = tuple((1,) if i == 0 else (0,) for i in range(k))
        row1 = tuple((1,) if i == 1 else (0,) for i in range(k))
        f = Family(H, labels, ((1,), (-1,)), (row0, row1), 0, 0)
        p = prepare(f)
        assert len(p.exceptional) == comb(k, 2)
        COUNTS["sharp_exception_count_controls"] += 1
        check_small(f, f"sharp-events-{k}")
        examples.append({"slots": k, "events": len(p.exceptional), "horizon": H})

    # Many pairs can collide at the same address and produce a single event.
    for k in range(2, 9):
        H, special = 7, 3
        labels = tuple((i, 10 * k - i * special) for i in range(k))
        f = Family(
            H, labels, ((1,),),
            (tuple((1,) for _ in range(k)),), 0, 0,
        )
        p = prepare(f)
        assert p.exceptional == (special,)
        assert len(actual_partition(p, special)) == 1
        assert p.D == k
        COUNTS["simultaneous_alias_controls"] += 1
        check_small(f, f"simultaneous-{k}")
    return examples


def edge_and_rejection_controls() -> None:
    seed = Family(
        4, ((1, 0), (0, 2)), ((1,), (-1,)),
        (((1,), (0,)), ((0,), (1,))), 0, 0,
    )
    invalid = [
        replace(seed, H=0),
        replace(seed, labels=((0, -1), (0, 2))),
        replace(seed, labels=((-1, 0), (0, 2))),
        replace(seed, labels=((0.5, 0), (0, 2))),
        replace(seed, coefficients=((1, 1), (-1,))),
        replace(seed, exponents=(((1, 1), (0,)), ((0,), (1,)))),
        replace(seed, exponents=(((-1,), (0,)), ((0,), (1,)))),
        replace(seed, labels=((0, 8), (0, 2)), id_bit_cap=3),
        replace(seed, eta=-1),
        replace(seed, delta=-1),
        replace(seed, coefficients=()),
        replace(seed, exponents=()),
    ]
    for f in invalid:
        try:
            prepare(f)
        except ValueError:
            COUNTS["rejected_invalid_template_controls"] += 1
        else:
            raise AssertionError("invalid template admitted")

    edges = [
        replace(seed, labels=((0, 0), (2, 1))),  # noninteger collision
        replace(seed, labels=((1, 0), (0, 4))),  # collision just after horizon
        replace(seed, labels=((1, 1), (0, 0))),  # negative collision address
        replace(seed, labels=((2, 1), (2, 2))),  # parallel distinct labels
        replace(seed, labels=((-1, 3), (0, 9))), # valid decreasing label
        replace(seed, labels=((2, 7), (2, 7))),  # globally identical
        replace(seed, H=1, labels=((1, 7), (2, 7))), # all addresses exceptional
    ]
    for i, f in enumerate(edges):
        check_small(f, f"edge-{i}")
        COUNTS["label_endpoint_and_root_controls"] += 1

    # An event can merge two degree-one occurrences into degree two.
    merged_degree = Family(
        1, ((1, 0), (0, 0), (0, 1)), ((1,), (-1,)),
        (((1,), (1,), (0,)), ((0,), (0,), (1,))), 0, 0,
    )
    p = prepare(merged_degree)
    assert p.D == 2 and p.base == 3
    assert expand_global(merged_degree, 0)
    assert not any(local_jet(p, 0, True, base_override=2))
    assert any(local_jet(p, 0, True))
    COUNTS["merged_degree_box_failure_controls"] += 1
    check_small(merged_degree, "merged-degree")

    # The same degree issue already occurs for globally identical labels.
    global_merge = replace(
        merged_degree, H=4, labels=((0, 0), (0, 0), (0, 1))
    )
    p = prepare(global_merge)
    assert len(p.labels) == 2 and p.D == 2 and not p.exceptional
    assert not any(local_jet(p, 0, False, base_override=2))
    assert any(local_jet(p, 0, False))
    COUNTS["globally_merged_degree_controls"] += 1
    check_small(global_merge, "globally-merged-degree")

    # Independently cached singleton frames forget the distinction of names.
    left = jet([1], [[1]], 2, 2)
    right = jet([1], [[1]], 2, 2)
    assert left == right
    common = jet([1, -1], [[1, 0], [0, 1]], 2, 2)
    assert any(common)
    cross_frame = Family(
        6, ((1, 100), (1, 101)), ((1,), (-1,)),
        (((1,), (0,)), ((0,), (1,))), 0, 0,
    )
    assert not finite_test(prepare(cross_frame))["accept"]
    COUNTS["common_frame_controls"] += 1
    check_small(cross_frame, "common-frame")


def huge_control() -> dict:
    H = 1 << 180
    A = 1 << 256
    offset = 1 << 768
    special = (1 << 120) + 3
    labels = (
        (A, offset),
        (A + 1, offset - special),
        (A, offset),
        (A, offset + 1),
    )
    c: Poly = (7, -3, 1)
    d: Poly = (5, 2)
    row0 = ((1, 0, 1), (0,), (2, 1), (1, 1))
    row1 = ((3, 1, 1), (0,), (0,), (1, 1))
    row2 = ((0,), (2, 0, 1), (0,), (0, 1))
    f = Family(
        H, labels, (c, pneg(c), d, pneg(d)),
        (row0, row1, row2, row2), 2, 2,
    )
    p = prepare(f)
    result = finite_test(p)
    assert p.exceptional == (special, special + 1)
    assert len(p.labels) == 3 and p.D == H * H + 3
    assert result["accept"] and result["address_tests"] == 11
    for j in list(p.regular_samples) + list(p.exceptional) + [H - 1]:
        assert not expand_global(f, j)
        COUNTS["huge_pointwise_expansion_controls"] += 1
    changed = replace(f, coefficients=(padd(c, (1,)), pneg(c), d, pneg(d)))
    assert not finite_test(prepare(changed))["accept"]
    assert expand_global(changed, 0)
    COUNTS["huge_family_controls"] += 2
    endpoint_bits = max(
        max(B, A0 * (H - 1) + B).bit_length()
        for A0, B in labels
    )
    return {
        "horizon": str(H),
        "horizon_bits": H.bit_length(),
        "original_slots": len(labels),
        "globally_merged_slots": len(p.labels),
        "displayed_terms": len(f.coefficients),
        "eta": f.eta,
        "delta": f.delta,
        "global_ID_bits": endpoint_bits,
        "common_degree_box_bits": p.D.bit_length(),
        "exceptional_addresses": [str(j) for j in p.exceptional],
        "regular_sample_count": len(p.regular_samples),
        "exceptional_sample_count": len(p.exceptional),
        "address_tests": result["address_tests"],
        "jet_coordinates": result["jet_coordinates"],
        "metrics": result["metrics"],
        "valid_cancellation_template_accepted": True,
        "single_coefficient_corruption_rejected": True,
        "expanded_horizon": False,
    }


def main() -> None:
    random_families()
    sharp_events = alias_controls()
    edge_and_rejection_controls()
    huge = huge_control()
    output = {
        "arithmetic": "exact integer",
        "seed": 20261211,
        "counts": dict(sorted(COUNTS.items())),
        "discrepancies": 0,
        "sharp_event_examples": sharp_events,
        "huge_control": huge,
        "scope": (
            "Declared commutative integer polynomial templates, authenticated "
            "affine global IDs, and common local residual frames. No general "
            "source-binding, solver-history conversion, or lower-bound claim."
        ),
    }
    destination = Path(__file__).with_name("affine_label_results.json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
