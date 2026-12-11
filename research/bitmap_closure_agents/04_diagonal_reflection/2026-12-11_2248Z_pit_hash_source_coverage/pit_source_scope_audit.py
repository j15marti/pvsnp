#!/usr/bin/env python3
"""Exact small formal-polynomial and source-scope controls for U1577.

Standard library only. This audit reuses U1577 and U0655/U0656; it claims
no new general theorem, no PIT implementation for unrestricted circuits,
and no simulation of the canonical PACD machine.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


class Poly:
    """Sparse formal multivariate polynomials over GF(2), no Boolean reduction."""

    def __init__(self, terms=()):
        self.terms = frozenset(terms)

    @staticmethod
    def var(name):
        return Poly([((name, 1),)])

    @staticmethod
    def one():
        return Poly([()])

    def __add__(self, other):
        return Poly(self.terms ^ other.terms)

    __sub__ = __add__

    def __mul__(self, other):
        out = set()
        for left in self.terms:
            for right in other.terms:
                exponents = dict(left)
                for name, exponent in right:
                    exponents[name] = exponents.get(name, 0) + exponent
                key = tuple(sorted(exponents.items()))
                if key in out:
                    out.remove(key)
                else:
                    out.add(key)
        return Poly(out)

    def evaluate(self, values):
        answer = 0
        for term in self.terms:
            value = 1
            for name, exponent in term:
                value *= values[name] ** exponent
            answer ^= value & 1
        return answer

    def zero(self):
        return not self.terms

    def encode(self):
        return [list(term) for term in sorted(self.terms)]


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def audit():
    x, x1, x2, h1, h2, z, a, b, y, yp = map(
        Poly.var, ["x", "x1", "x2", "h1", "h2", "z", "a", "b", "y", "yp"]
    )
    ell = z + x + x1 * x2
    e = x + z + h1 * h2
    e1 = x1 + h1
    e2 = x2 + h2
    transport = ell + e1 * h2 + x1 * e2
    decode_residual = e - transport
    accumulator_residual = (a + y * x) + (b + y * (z + h1 * h2)) - ((a + b) + y * e)
    assert decode_residual.zero()
    assert accumulator_residual.zero()

    # Perturb actual source operations while retaining the old certificate.
    no_encoder_nonlinearity = e - ((z + x) + e1 * h2 + x1 * e2)
    no_decoder_nonlinearity = (x + z) - transport
    independent_challenges = (a + y * x) + (b + yp * (z + h1 * h2)) - ((a + b) + y * e)
    bad_residuals = {
        "removed_encoder_nonlinearity": no_encoder_nonlinearity,
        "removed_decoder_nonlinearity": no_decoder_nonlinearity,
        "independent_challenges": independent_challenges,
    }
    assert all(not poly.zero() for poly in bad_residuals.values())

    # Formal zero differs from zero on the Boolean cube, even in one variable.
    boolean_zero = x + x * x
    assert not boolean_zero.zero()
    assert boolean_zero.evaluate({"x": 0}) == 0
    assert boolean_zero.evaluate({"x": 1}) == 0
    # Explicit Boolean ideal lift H(x,zeta)=zeta, zeta <- x^2+x.
    lift_substitution = x * x + x
    assert (boolean_zero - lift_substitution).zero()

    source = {
        "field": "GF(2)",
        "encoder": "z_i=x_i+x_(i-1)*x_(i-2)",
        "decoder": "h_i=z_i+h_(i-1)*h_(i-2)",
        "challenge": "same y_i updates both accumulators",
        "terminal": "accept iff a_j != b_j",
        "bases": "x_-1=x_-2=h_-1=h_-2=a_0=b_0=0",
    }
    scope = {
        "quantifiers": "all finite m, all Boolean X, all 0<=j<=m, all shared Boolean Y",
        "reachable_only": True,
        "output_interface": "rejection predicate only",
    }
    identity = {
        "decode": "e_i=ell_i+e_(i-1)*h_(i-2)+x_(i-1)*e_(i-2)",
        "accumulator": "d_(i+1)=d_i+y_i*e_i",
    }
    record = (canonical(source), canonical(scope), canonical(identity))
    # Every candidate has the same deliberately useless digest. Exact bytes
    # decide reuse here. This is one lookup control, not a replacement ledger.
    def authorized(candidate_source, candidate_scope, candidate_identity):
        candidate_bucket = 0
        stored_bucket = 0
        return candidate_bucket == stored_bucket and record == (
            canonical(candidate_source), canonical(candidate_scope), canonical(candidate_identity)
        )

    assert authorized(source, scope, identity)
    mutations = []
    changed = dict(source, terminal="accept iff a_j == b_j")
    mutations.append(("terminal_polarity", changed, scope, identity))
    changed = dict(source, field="GF(3)")
    mutations.append(("field", changed, scope, identity))
    changed = dict(source, encoder="z_i=x_i")
    mutations.append(("encoder", changed, scope, identity))
    changed = dict(source, challenge="independent y_i and yp_i")
    mutations.append(("challenge_alias", changed, scope, identity))
    changed_scope = dict(scope, output_interface="return X dot Y after source access removed")
    mutations.append(("response_extraction_scope", source, changed_scope, identity))
    changed_scope = dict(scope, reachable_only=False)
    mutations.append(("unreachable_configurations", source, changed_scope, identity))
    changed_identity = dict(identity, decode="e_i=ell_i")
    mutations.append(("inference", source, scope, changed_identity))
    rejections = []
    for name, candidate_source, candidate_scope, candidate_identity in mutations:
        rejected = not authorized(candidate_source, candidate_scope, candidate_identity)
        assert rejected
        rejections.append(name)

    # A terminal flip leaves BOTH algebraic identities unchanged but makes
    # the actual zero-length, zero-accumulator source accepting.
    assert decode_residual.zero() and accumulator_residual.zero()
    terminal_flip_accepts = (0 == 0)
    assert terminal_flip_accepts

    # Enforcing restriction consistency by forward products only moves the
    # zero-lift requirement to the terminal-evaluation law. Check Boolean
    # identities in the formal ring with explicit Boolean ideal reduction.
    consistency_controls = 0
    endpoint_controls = 0
    for n in range(1, 7):
        variables = [Poly.var("a" + str(i)) for i in range(n + 1)]
        products = []
        product = Poly.one()
        for v in variables:
            product = product * v
            products.append(product)
        for j in range(n):
            residual = (Poly.one() + products[j]) * products[j + 1]
            reduced = set()
            for term in residual.terms:
                key = tuple((name, 1) for name, _ in term)
                if key in reduced:
                    reduced.remove(key)
                else:
                    reduced.add(key)
            assert not reduced
            consistency_controls += 1
        assert all(("a0", 1) in term for term in products[-1].terms)
        endpoint_controls += 1

    return {
        "status": "all exact controls passed",
        "scope": "U1577 formal polynomial and exact source/scope lookup controls; no new theorem",
        "formal_U1577_identities": 2,
        "source_mutation_nonzero_residuals": {key: value.encode() for key, value in bad_residuals.items()},
        "Boolean_zero_but_formally_nonzero": boolean_zero.encode(),
        "explicit_Boolean_ideal_lift_checked": True,
        "constant_hash_exact_source_scope_rejections": rejections,
        "terminal_flip_preserves_PIT_but_accepts": terminal_flip_accepts,
        "forward_product_consistency_Boolean_controls": consistency_controls,
        "forward_product_endpoint_controls": endpoint_controls,
        "source_sha256_for_integrity_only": hashlib.sha256(canonical(source)).hexdigest(),
        "scope_sha256_for_integrity_only": hashlib.sha256(canonical(scope)).hexdigest(),
        "limitations": [
            "No general deterministic PIT algorithm implemented.",
            "No proof of source-wide compact IPS coverage.",
            "No canonical PACD bytecode interpreter simulated.",
            "Exact equality, not a hash collision assumption, authorizes reuse.",
            "Ordinary machine, bit-cost and cumulative-memory bounds are not benchmarked by this finite Python audit."
        ],
    }


if __name__ == "__main__":
    result = audit()
    output = Path(__file__).with_name("pit_source_scope_results.json")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
