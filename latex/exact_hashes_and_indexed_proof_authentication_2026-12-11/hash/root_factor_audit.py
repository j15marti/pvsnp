#!/usr/bin/env python3
"""Exact finite controls for globally named root-factor fingerprints.

The source is a formal integer polynomial. Sparse expansions and symbolic
bivariate expansions below are independent audit controls, not a claim that
an arbitrary SAT history has a short index. All arithmetic is exact.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
from random import Random
import json


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def add(p, q):
    return trim([(p[i] if i < len(p) else 0) +
                 (q[i] if i < len(q) else 0)
                 for i in range(max(len(p), len(q)))])


def scale(p, c):
    return trim([c*x for x in p])


def mul(p, q):
    if not p or not q:
        return ()
    out = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return trim(out)


def power(p, e):
    assert e >= 0
    out = (1,)
    while e:
        if e & 1:
            out = mul(out, p)
        e //= 2
        if e:
            p = mul(p, p)
    return out


def val(p, x):
    out = 0
    for c in reversed(p):
        out = out*x+c
    return out


def clean(p):
    return {m: c for m, c in p.items() if c}


def monomial(slots):
    counts = Counter()
    for i, e in slots:
        assert e >= 0
        counts[i] += e
    return tuple(sorted((i, e) for i, e in counts.items() if e))


def padd(p, q):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, 0)+c
    return clean(out)


def pmul(p, q):
    out = {}
    for m, c in p.items():
        for n, b in q.items():
            key = monomial(m+n)
            out[key] = out.get(key, 0)+c*b
    return clean(out)


def label(m):
    out = (1,)
    for i, e in m:
        out = mul(out, power((-i, 1), e))
    return out


def fingerprint(p, s):
    out = [() for _ in range(s)]
    for m, c in p.items():
        a = label(m)
        v = (1,)
        for k in range(s):
            out[k] = add(out[k], scale(v, c))
            v = mul(v, a)
    return tuple(out)


def badd(p, q):
    out = dict(p)
    for e, c in q.items():
        out[e] = out.get(e, 0)+c
    return clean(out)


def bscale(p, c):
    return clean({e: c*a for e, a in p.items()})


def bmul(p, q):
    out = {}
    for (j, y), a in p.items():
        for (h, z), b in q.items():
            key = (j+h, y+z)
            out[key] = out.get(key, 0)+a*b
    return clean(out)


def bpower(p, e):
    out = {(0, 0): 1}
    while e:
        if e & 1:
            out = bmul(out, p)
        e //= 2
        if e:
            p = bmul(p, p)
    return out


def embed(p):
    return {(j, 0): c for j, c in enumerate(p) if c}


def rootpoly(p):
    return badd({(0, 1): 1}, bscale(embed(p), -1))


def specialize(p, j):
    out = [0]*(1+max((y for _, y in p), default=-1))
    for (h, y), c in p.items():
        out[y] += c*j**h
    return trim(out)


def family_at(template, j):
    out = {}
    for c, slots in template:
        m = monomial([(val(i, j), val(e, j)) for i, e in slots])
        out[m] = out.get(m, 0)+val(c, j)
    return clean(out)


def fixed_symbolic(template, k):
    out = {}
    for c, slots in template:
        term = embed(c)
        for i, e in slots:
            assert len(e) <= 1
            term = bmul(term, bpower(rootpoly(i), k*(e[0] if e else 0)))
        out = badd(out, term)
    return out


def lagrange_indicator(e, t, d):
    out = {(0, 0): Fraction(1)}
    for u in range(d+1):
        if u != t:
            out = bmul(out, badd(embed(e), {(0, 0): -u}))
            out = bscale(out, Fraction(1, t-u))
    return out


def bounded_symbolic(template, k, d):
    """Small exhaustive pattern construction used only as an audit control."""
    out = {}
    for c, slots in template:
        block = {}
        for ts in product(range(d+1), repeat=len(slots)):
            if sum(ts) > d:
                continue
            term = embed(c)
            for (i, e), t in zip(slots, ts):
                term = bmul(term, lagrange_indicator(e, t, d))
                term = bmul(term, bpower(rootpoly(i), k*t))
            block = badd(block, term)
        out = badd(out, block)
    return out


def main():
    rng = Random(20261212)
    checks = Counter()

    def random_poly(ids, terms, d):
        out = {}
        for _ in range(terms):
            m = monomial([(rng.choice(ids), 1) for _ in range(rng.randrange(d+1))])
            out[m] = out.get(m, 0)+rng.randint(-5, 5)
        return clean(out)

    for _ in range(300):
        ids = rng.sample(range(-20, 21), rng.randint(1, 5))
        p = random_poly(ids, rng.randint(0, 6), rng.randint(0, 4))
        s = max(1, len(p))
        h = fingerprint(p, s)
        assert (not any(h)) == (not p)
        checks['sparse_zero_equivalence'] += 1
        q = p if rng.randrange(4) == 0 else random_poly(ids, rng.randint(0, 6), 3)
        s = max(1, len(p)+len(q))
        assert (fingerprint(p, s) == fingerprint(q, s)) == (p == q)
        checks['difference_support_budget'] += 1
        s = rng.randint(1, 5)
        hp, hq = fingerprint(p, s), fingerprint(q, s)
        assert fingerprint(padd(p, q), s) == tuple(add(a, b) for a, b in zip(hp, hq))
        assert fingerprint(pmul(p, q), s) == tuple(mul(a, b) for a, b in zip(hp, hq))
        checks['addition_homomorphism'] += 1
        checks['multiplication_homomorphism'] += 1
        d = max((sum(e for _, e in m) for m in p), default=0)
        a = max(1, sum(abs(c) for c in p.values()))
        u = max([1]+[abs(i) for i in ids])
        for k, hk in enumerate(hp):
            assert len(hk) <= d*k+1
            assert sum(abs(c) for c in hk) <= a*(u+1)**(d*k)
            checks['degree_and_l1_bound'] += 1

    # Distinct formal monomials have distinct root-product labels.
    seen = set()
    for es in product(range(5), repeat=5):
        if sum(es) <= 4:
            m = tuple((i-2, e) for i, e in enumerate(es) if e)
            a = label(m)
            assert a not in seen
            seen.add(a)
            checks['monomial_label_injection'] += 1

    for s in range(1, 13):
        p = {((i, 1),): (-1)**i*comb(s, i) for i in range(s+1)}
        assert not any(fingerprint(p, s))
        assert fingerprint(p, s+1)[s] == (__import__('math').factorial(s),)
        checks['uncertified_support_failure'] += 1

    for trial in range(90):
        template = []
        for _ in range(rng.randint(1, 3)):
            c = trim([rng.randint(-3, 3) for _ in range(rng.randint(1, 3))])
            slots = []
            for _ in range(rng.randint(0, 2)):
                i = trim([rng.randint(-3, 3) for _ in range(rng.randint(1, 3))])
                slots.append((i, (rng.randint(1, 2),)))
            template.append((c, slots))
        if trial % 3 == 0:
            template += [(scale(c, -1), list(reversed(slots))) for c, slots in list(template)]
        s = len(template)
        eta = max((len(c)-1 for c, _ in template), default=0)
        eta = max(0, eta)
        delta = max([0]+[len(i)-1 for _, slots in template for i, _ in slots])
        d = max([0]+[sum(e[0] for _, e in slots) for _, slots in template])
        count = eta+d*(s-1)*delta+1
        h = count+rng.randint(1, 4)
        symbolic = [fixed_symbolic(template, k) for k in range(s)]
        for k, qk in enumerate(symbolic):
            assert max((j for j, _ in qk), default=0) <= eta+d*k*delta
            assert max((y for _, y in qk), default=0) <= d*k
            checks['fixed_index_symbolic_degrees'] += 1
        all_zero = True
        sample_zero = True
        for j in range(h):
            p = family_at(template, j)
            hj = fingerprint(p, s)
            assert hj == tuple(specialize(qk, j) for qk in symbolic)
            checks['fixed_index_specializations'] += 1
            all_zero = all_zero and not p
            if j < count:
                sample_zero = sample_zero and not any(hj)
        assert sample_zero == all_zero
        checks['fixed_index_sample_theorem'] += 1

    # Alias at addresses 0 and 1 is valid; the required third sample detects 2.
    aliases = [((1,), [((0, 1), (1,))]), ((-1,), [((0, 0, 1), (1,))])]
    assert not family_at(aliases, 0) and not family_at(aliases, 1)
    assert family_at(aliases, 2)
    assert any(fingerprint(family_at(aliases, 2), 2))
    checks['changing_identifier_alias_control'] += 1

    for d in range(1, 5):
        for offset in (-1, 2):
            # Exponents j and d-j are valid on 0..d and have constant sum d.
            template = [((1, 1), [((offset, 1), (0, 1)),
                                      ((3, 2), (d, -1))])]
            for k in range(3):
                qk = bounded_symbolic(template, k, d)
                assert max((j for j, _ in qk), default=0) <= 1+2*d+k*d
                assert max((y for _, y in qk), default=0) <= k*d
                checks['bounded_exponent_symbolic_degrees'] += 1
                for j in range(d+1):
                    assert specialize(qk, j) == fingerprint(family_at(template, j), 3)[k]
                    checks['bounded_exponent_specializations'] += 1

    huge_id = 2**1024+123
    p = {((huge_id, 3),): 1, ((huge_id+1, 3),): -1}
    huge_hash = fingerprint(p, 2)
    assert not huge_hash[0] and huge_hash[1]
    assert len(huge_hash[1]) <= 4
    checks['huge_identifier_direct_hash'] += 1
    # Numerical specialization and modular reduction can destroy soundness.
    p = {((0, 1),): 1, ((0, 2),): -1}
    assert any(fingerprint(p, 2))
    assert all(val(hk, 0) == 0 for hk in fingerprint(p, 2))
    checks['unjustified_y_specialization_failure'] += 1
    checks['boolean_quotient_failure'] += 1
    p = {((0, 1),): 1, ((2, 1),): -1}
    assert fingerprint(p, 2) == ((), (2,))
    assert all(c % 2 == 0 for hk in fingerprint(p, 2) for c in hk)
    checks['modular_identifier_collision_failure'] += 1

    result = {
        'seed': 20261212,
        'arithmetic': 'exact integers and rational numbers',
        'checks': dict(checks),
        'total_checks': sum(checks.values()),
        'failures': 0,
        'huge_identifier_example': {
            'identifier_bits': huge_id.bit_length(),
            'term_count': 2,
            'total_degree': 3,
            'hash_coordinate_count': 2,
            'largest_hash_coefficient_bits': max(abs(c).bit_length() for hk in huge_hash for c in hk)
        },
        'scope': 'Formal integer polynomials. Support, total degree, common source identifiers, and all-index range conditions remain mandatory. Finite controls do not prove a universal solver-to-index transfer.'
    }
    path = Path(__file__).with_name('root_factor_audit.json')
    path.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
