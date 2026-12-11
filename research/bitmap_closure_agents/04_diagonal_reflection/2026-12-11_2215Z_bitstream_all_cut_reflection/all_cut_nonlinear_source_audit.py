#!/usr/bin/env python3
"""Finite audit of one source-bound certificate across all cuts and challenges.

This is an exact finite Boolean transition audit, not a benchmark or an
implementation of the repository's canonical native interpreter.  The proof
note supplies the ordinary finite-tape construction and separates its cost.
Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import itertools
import json
from pathlib import Path


SOURCE = {
    "version": 1,
    "model": "finite-alphabet sequential multitape source",
    "input": "scan full input; parse prefix; then read one external flag",
    "size": "m=N, where N is the full external input bit length",
    "flag1": "accept",
    "flag0": [
        "generate x[i] once and store the same x[i] in the X tape",
        "z[i] := x[i] xor (x[i-1] and x[i-2]); missing bits are zero",
        "rewind X and Z; set decoded[-1]=decoded[-2]=a=b=0",
        "at each prefix optionally stop; accept iff a != b",
        "choose y[i] once; use this same bit in both accumulators",
        "decoded[i] := z[i] xor (decoded[i-1] and decoded[i-2])",
        "a := a xor (y[i] and x[i])",
        "b := b xor (y[i] and decoded[i])",
        "at the final prefix accept iff a != b",
    ],
}
SOURCE_BYTES = json.dumps(SOURCE, sort_keys=True, separators=(",", ":")).encode()
SCOPE = {
    "field": "GF(2)",
    "source": "exact SOURCE_BYTES, no arbitrary-program substitution",
    "inputs": "the exact source prefix, external flag 0, any suffix",
    "histories": "all actual independent x choices, all stopping cuts, all y choices",
    "observation": "universal rejection, not individual response values",
    "rule": "finite induction over source-generated X and the inverse scan",
}
SCOPE_BYTES = json.dumps(SCOPE, sort_keys=True, separators=(",", ":")).encode()
PAYLOADS = {
    "source": b"exact-source-and-scope",
    "decode": b"e_i=l_i+e_(i-1)*decoded_(i-2)+x_(i-1)*e_(i-2)",
    "accumulator": b"d_(i+1)=d_i+y_i*e_i",
    "all_cuts": b"zero base; authenticated zero source rows; finite induction; any stop",
}
PARENT_RULES = {
    "source": (),
    "decode": ("source",),
    "accumulator": ("source", "decode"),
    "all_cuts": ("source", "decode", "accumulator"),
}


def bits(value: int, width: int) -> tuple[int, ...]:
    return tuple((value >> i) & 1 for i in range(width))


def encode(x: tuple[int, ...], nonlinear: bool = True) -> tuple[int, ...]:
    p = q = 0
    z = []
    for value in x:
        z.append(value ^ ((p & q) if nonlinear else 0))
        q, p = p, value
    return tuple(z)


def decode(z: tuple[int, ...]) -> tuple[int, ...]:
    p = q = 0
    out = []
    for value in z:
        new = value ^ (p & q)
        out.append(new)
        q, p = p, new
    return tuple(out)


def run_branch(x: tuple[int, ...], cut: int, y: tuple[int, ...],
               *, nonlinear_encoder: bool = True,
               other_y: tuple[int, ...] | None = None,
               flip_acceptance: bool = False) -> dict:
    """Execute a concrete branch, including generation and inverse scanning.

    This checks concrete acceptance with OR semantics across branches in the
    caller.  No cancellation of accepting paths occurs anywhere.
    """
    assert 0 <= cut <= len(x) and len(y) == cut
    z = encode(x, nonlinear_encoder)
    decoded_p = decoded_q = 0
    a = b = 0
    trace = []
    for i in range(cut):
        decoded_i = z[i] ^ (decoded_p & decoded_q)
        left_y = y[i]
        right_y = left_y if other_y is None else other_y[i]
        a ^= left_y & x[i]
        b ^= right_y & decoded_i
        trace.append((i + 1, decoded_i, a, b))
        decoded_q, decoded_p = decoded_p, decoded_i
    accepting = (a != b) ^ flip_acceptance
    return {"accepting": bool(accepting), "a": a, "b": b, "trace": trace}


def audit_local_identities() -> dict:
    decode_cases = 0
    for x, xp, xq, z, dp, dq in itertools.product((0, 1), repeat=6):
        di = z ^ (dp & dq)
        ei, ep, eq = x ^ di, xp ^ dp, xq ^ dq
        residual = z ^ x ^ (xp & xq)
        assert ei == (residual ^ (ep & dq) ^ (xp & eq))
        decode_cases += 1
    accumulator_cases = 0
    for a, b, x, decoded_i, y in itertools.product((0, 1), repeat=5):
        new_difference = (a ^ (y & x)) ^ (b ^ (y & decoded_i))
        assert new_difference == ((a ^ b) ^ (y & (x ^ decoded_i)))
        accumulator_cases += 1
    return {"decode_identity_assignments": decode_cases,
            "accumulator_identity_assignments": accumulator_cases,
            "failures": 0}


def audit_all_cuts(max_width: int) -> dict:
    rows = []
    total = 0
    for m in range(max_width + 1):
        z_images = set()
        count = 0
        reachable_accepting = 0
        for xv in range(1 << m):
            x = bits(xv, m)
            z = encode(x)
            z_images.add(z)
            assert decode(z) == x
            for cut in range(m + 1):
                for yv in range(1 << cut):
                    result = run_branch(x, cut, bits(yv, cut))
                    reachable_accepting += int(result["accepting"])
                    assert not result["accepting"]
                    assert all(a == b for _, _, a, b in result["trace"])
                    count += 1
        assert len(z_images) == (1 << m)
        expected = (1 << m) * ((1 << (m + 1)) - 1)
        assert count == expected
        rows.append({"m": m, "source_histories": 1 << m,
                     "distinct_encoded_histories": len(z_images),
                     "cut_challenge_branches": count,
                     "reachable_accepting_branches": reachable_accepting})
        total += count
    return {"rows": rows, "total_actual_branches_checked": total,
            "failures": 0}


def audit_distinguishability(max_width: int) -> dict:
    pairs = 0
    for m in range(1, max_width + 1):
        for a in range(1 << m):
            for b in range(a + 1, 1 << m):
                differing = (a ^ b) & -(a ^ b)
                assert ((a & differing).bit_count() & 1) != \
                       ((b & differing).bit_count() & 1)
                pairs += 1
    return {"maximum_width": max_width, "distinct_history_pairs_separated": pairs,
            "queries": "a unit-vector challenge at any differing coordinate",
            "failures": 0}


def audit_mutations() -> dict:
    tests = {}
    for m in range(3, 6):
        witnesses = []
        for xv in range(1 << m):
            x = bits(xv, m)
            for cut in range(m + 1):
                for yv in range(1 << cut):
                    y = bits(yv, cut)
                    r = run_branch(x, cut, y, nonlinear_encoder=False)
                    if r["accepting"]:
                        witnesses.append({"x": x, "cut": cut, "y": y})
        assert witnesses
        tests[f"removed_encoder_nonlinearity_m{m}"] = {
            "accepting_branches": len(witnesses), "first": witnesses[0]}
    result = run_branch((1,), 1, (1,), other_y=(0,))
    assert result["accepting"]
    tests["independently_chosen_challenge_copies"] = result
    result = run_branch((), 0, (), flip_acceptance=True)
    assert result["accepting"]
    tests["reversed_terminal_test"] = result
    return {"mutated_sources_detected": len(tests), "tests": tests}


@dataclass(frozen=True)
class Record:
    source: bytes
    scope: bytes
    rule: str
    payload: bytes
    parents: tuple[int, ...]

    def serialize(self) -> bytes:
        return json.dumps({"source": self.source.hex(), "scope": self.scope.hex(),
                           "rule": self.rule, "payload": self.payload.hex(),
                           "parents": self.parents},
                          sort_keys=True, separators=(",", ":")).encode()


@dataclass(frozen=True)
class ReuseEvent:
    event_id: int
    previous_event: int | None
    node_id: int
    scope: bytes
    kind: str

    def serialize(self) -> bytes:
        return json.dumps({"event_id": self.event_id,
                           "previous_event": self.previous_event,
                           "node_id": self.node_id,
                           "scope": self.scope.hex(), "kind": self.kind},
                          sort_keys=True, separators=(",", ":")).encode()


class ExactLedger:
    """Append-only DAG with deliberately colliding candidate-bucket keys.

    Exact immutable records and checked parent identities authorize reuse.
    Concrete execution receipts are a separate scope and are not collapsed.
    """
    def __init__(self) -> None:
        self.nodes: list[Record] = []
        self.events: list[ReuseEvent] = []
        self.buckets: dict[bytes, list[int]] = {}
        self.lookup_comparisons = 0
        self.comparison_bytes_upper = 0

    def append_event(self, node_id: int, scope: bytes, kind: str) -> None:
        assert 0 <= node_id < len(self.nodes)
        assert self.nodes[node_id].scope == scope
        event_id = len(self.events)
        previous = event_id - 1 if event_id else None
        self.events.append(ReuseEvent(event_id, previous, node_id, scope, kind))

    def verify_event(self, event_id: int, claimed: ReuseEvent,
                     expected_node: Record) -> bool:
        if not 0 <= event_id < len(self.events):
            return False
        stored = self.events[event_id]
        if stored.serialize() != claimed.serialize():
            return False
        if stored.event_id != event_id:
            return False
        if stored.previous_event != (event_id - 1 if event_id else None):
            return False
        if not 0 <= stored.node_id < len(self.nodes):
            return False
        node = self.nodes[stored.node_id]
        return (node.serialize() == expected_node.serialize()
                and stored.scope == node.scope)

    def bucket_key(self, record: Record) -> bytes:
        return b"forced collision"

    def lookup(self, record: Record) -> int | None:
        target = record.serialize()
        for node_id in self.buckets.get(self.bucket_key(record), []):
            existing = self.nodes[node_id].serialize()
            self.lookup_comparisons += 1
            self.comparison_bytes_upper += len(target) + len(existing)
            if target == existing:
                return node_id
        return None

    def admit(self, record: Record) -> int:
        if record.source != SOURCE_BYTES or record.scope != SCOPE_BYTES:
            raise ValueError("source or scope mismatch")
        if record.rule not in PAYLOADS or record.payload != PAYLOADS[record.rule]:
            raise ValueError("unchecked inference payload")
        required = PARENT_RULES[record.rule]
        if len(record.parents) != len(required):
            raise ValueError("incorrect parent count")
        for parent_id, parent_rule in zip(record.parents, required):
            if not 0 <= parent_id < len(self.nodes):
                raise ValueError("parent not previously checked")
            parent = self.nodes[parent_id]
            if (parent.rule != parent_rule or parent.source != record.source
                    or parent.scope != record.scope):
                raise ValueError("incorrect checked parent identity or scope")
        existing = self.lookup(record)
        if existing is not None:
            self.append_event(existing, record.scope, "reuse")
            return existing
        node_id = len(self.nodes)
        self.nodes.append(record)
        self.buckets.setdefault(self.bucket_key(record), []).append(node_id)
        self.append_event(node_id, record.scope, "admission")
        return node_id


def audit_exact_ledger() -> dict:
    ledger = ExactLedger()
    source = ledger.admit(Record(SOURCE_BYTES, SCOPE_BYTES, "source",
                                PAYLOADS["source"], ()))
    decoder = ledger.admit(Record(SOURCE_BYTES, SCOPE_BYTES, "decode",
                                 PAYLOADS["decode"], (source,)))
    acc = ledger.admit(Record(SOURCE_BYTES, SCOPE_BYTES, "accumulator",
                             PAYLOADS["accumulator"], (source, decoder)))
    final = Record(SOURCE_BYTES, SCOPE_BYTES, "all_cuts", PAYLOADS["all_cuts"],
                   (source, decoder, acc))
    proof_id = ledger.admit(final)
    initial_size = len(ledger.nodes)
    for _ in range(100):
        assert ledger.admit(final) == proof_id
    assert len(ledger.nodes) == initial_size == 4
    assert len(ledger.events) == 104
    for event_id, event in enumerate(ledger.events):
        assert ledger.verify_event(event_id, event, ledger.nodes[event.node_id])
    last = ledger.events[-1]
    bad_events = {
        "previous_event_identity": ReuseEvent(last.event_id, 0, last.node_id,
                                               last.scope, last.kind),
        "referenced_node_identity": ReuseEvent(last.event_id, last.previous_event,
                                               source, last.scope, last.kind),
        "event_scope": ReuseEvent(last.event_id, last.previous_event,
                                   last.node_id, last.scope + b" changed", last.kind),
    }
    for event in bad_events.values():
        assert not ledger.verify_event(last.event_id, event, final)
    bad = {
        "source_opcode": Record(SOURCE_BYTES.replace(b"accept iff a != b",
                                                       b"accept iff a == b", 1),
                                SCOPE_BYTES, final.rule, final.payload, final.parents),
        "scope": Record(SOURCE_BYTES, SCOPE_BYTES + b" concrete-X-receipt",
                        final.rule, final.payload, final.parents),
        "inference": Record(SOURCE_BYTES, SCOPE_BYTES, final.rule,
                            final.payload + b" invalid", final.parents),
        "parent_role": Record(SOURCE_BYTES, SCOPE_BYTES, final.rule,
                              final.payload, (source, acc, decoder)),
        "missing_parent": Record(SOURCE_BYTES, SCOPE_BYTES, final.rule,
                                 final.payload, (source, decoder, 999)),
    }
    rejected = []
    for name, record in bad.items():
        assert ledger.lookup(record) is None
        try:
            ledger.admit(record)
        except ValueError:
            rejected.append(name)
        else:
            raise AssertionError(f"unsound ledger admission: {name}")
    assert len(rejected) == len(bad)
    # A distinct concrete-X receipt requires its X bytes, even if all digest
    # bucket keys collide. The theorem schema above is deliberately another scope.
    concrete = {b"concrete-receipt:" + bytes(bits(x, 8)) for x in range(256)}
    assert len(concrete) == 256
    return {"digest_buckets": len(ledger.buckets), "exact_checked_nodes": len(ledger.nodes),
            "successful_reuses": 100, "mutation_rejections": rejected,
            "exact_stored_serialization_bytes": sum(len(n.serialize()) for n in ledger.nodes),
            "append_only_event_count": len(ledger.events),
            "append_only_reuse_event_count": sum(e.kind == "reuse" for e in ledger.events),
            "exact_event_serialization_bytes": sum(len(e.serialize()) for e in ledger.events),
            "event_mutation_rejections": list(bad_events),
            "retention_note": "every successful reuse appends and retains its own exact event",
            "lookup_exact_comparisons": ledger.lookup_comparisons,
            "comparison_bytes_upper": ledger.comparison_bytes_upper,
            "distinct_concrete_width8_receipts_retained_if_requested": len(concrete),
            "failures": 0}


def audit_projected_inputs(payload_bits: int = 6, m: int = 5) -> dict:
    # The prefix is fixed. Payload is arbitrary and ignored AFTER a complete
    # external-input scan. Histories/challenges do not count as external inputs.
    rejecting_flag0 = True
    for xv in range(1 << m):
        x = bits(xv, m)
        for cut in range(m + 1):
            for yv in range(1 << cut):
                if run_branch(x, cut, bits(yv, cut))["accepting"]:
                    rejecting_flag0 = False
    assert rejecting_flag0
    external_inputs = 0
    canonical_source_yes = 0
    for flag in (0, 1):
        for payload in range(1 << payload_bits):
            _ = bits(payload, payload_bits)  # explicit complete payload
            source_has_accepting_branch = bool(flag) or not rejecting_flag0
            co_source_bit = not source_has_accepting_branch
            assert co_source_bit == (flag == 0)
            external_inputs += 1
            canonical_source_yes += int(co_source_bit)
    return {"fixed_source_prefix": True, "external_flag_bits": 1,
            "external_payload_bits": payload_bits,
            "distinct_external_inputs": external_inputs,
            "distinct_co_source_yes_inputs": canonical_source_yes,
            "projected_fraction_within_this_prefix": canonical_source_yes / external_inputs,
            "not_claimed": "coverage on the final admission's own code prefix"}


def run(max_width: int) -> dict:
    return {
        "status": "finite checks passed; proof in accompanying Markdown; P versus NP open",
        "source_sha256": hashlib.sha256(SOURCE_BYTES).hexdigest(),
        "source_bytes": len(SOURCE_BYTES),
        "exact_scope_sha256": hashlib.sha256(SCOPE_BYTES).hexdigest(),
        "local_algebra": audit_local_identities(),
        "all_cuts_and_challenges": audit_all_cuts(max_width),
        "response_distinguishability": audit_distinguishability(min(max_width, 8)),
        "hostile_controls": audit_mutations(),
        "exact_source_dag": audit_exact_ledger(),
        "external_input_projection": audit_projected_inputs(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-width", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not 0 <= args.max_width <= 10:
        parser.error("max-width must be between 0 and 10")
    result = run(args.max_width)
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
