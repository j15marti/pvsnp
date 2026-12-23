#!/usr/bin/env python3
"""Replay a prime-indexed OW-SAT-4 trace on the GCR-SAT-v5 chain."""

import argparse
import json
from copy import deepcopy
from itertools import count
from math import isqrt
from pathlib import Path


OLD = {"anchor": 1, "z": [1, 0, 1], "target": 0}
NEW = {"anchor": 1, "z": [0, 0, 1], "target": 0}
WITNESS = {"X": [1, 1, 1, 1], "Y": [12, 12, 12, 12], "U": [1, 1, 1, 2]}


def primes():
    for n in count(2):
        if all(n % d for d in range(2, isqrt(n) + 1)):
            yield n


class Ledger:
    def __init__(self, run):
        self.run = run
        self.steps = []
        self.by_nonce = {}
        self.nonces = primes()

    def add(self, op, label, parents=(), value=None):
        if op == "reuse":
            (source,) = parents
            value = self.by_nonce[source]["value"]
        nonce = next(self.nonces)
        row = {
            "step": len(self.steps) + 1,
            "nonce": nonce,
            "op": op,
            "label": label,
            "parents": list(parents),
            "value": deepcopy(value),
        }
        self.steps.append(row)
        self.by_nonce[nonce] = row
        return nonce

    def document(self):
        return {"version": 5, "run": self.run, "steps": self.steps}


def replay_round(ledger, query_id, query, edge, state_id, row_ids, rows):
    sign = query["z"][edge - 1]
    smaller = int(rows[1] < rows[0])
    first = smaller ^ sign
    round_number = len(query["z"]) + 1 - edge
    for offset, address in enumerate((first, 1 - first)):
        before = rows.copy()
        rows[address] = 2 * round_number + offset
        state_id = ledger.add(
            "overwrite", f"round {round_number}, row {address}",
            (row_ids[address], query_id, state_id),
            {"edge": edge, "sign": sign, "address": address,
             "before": before, "after": rows},
        )
        row_ids[address] = state_id
    return state_id


def suffix_key(query):
    return query["anchor"], tuple(query["z"][1:]), query["target"]


def run_candidate(policy):
    if policy not in ("suffix-cache", "exact"):
        raise ValueError(f"Unknown policy {policy}")
    ledger = Ledger(f"ow-gcr-v5-{policy}")
    old = ledger.add("input", "original terminal query", value=OLD)
    rows = [OLD["anchor"], 1 - OLD["anchor"]]
    state = ledger.add("compute", "initial rows", (old,), rows)
    row_ids = [state, state]
    for edge in range(len(OLD["z"]), 1, -1):
        state = replay_round(ledger, old, OLD, edge, state, row_ids, rows)
    suffix, suffix_rows, suffix_row_ids = state, rows.copy(), row_ids.copy()
    state = replay_round(ledger, old, OLD, 1, state, row_ids, rows)
    old_answer = "YES" if int(rows[1] < rows[0]) == OLD["target"] else "NO"
    old_report = ledger.add("report", "original answer", (old, state), old_answer)
    cache = {suffix_key(OLD): old_report}

    new = ledger.add("overwrite", "replace z1 in terminal query", (old,), NEW)
    reused = ledger.add("reuse", "restore unchanged suffix rows", (suffix,))
    state = replay_round(ledger, new, NEW, 1, reused, suffix_row_ids, suffix_rows)
    if policy == "suffix-cache" and suffix_key(NEW) in cache:
        decision = ledger.add("reuse", "read cached answer", (cache[suffix_key(NEW)],))
    else:
        answer = "YES" if int(suffix_rows[1] < suffix_rows[0]) == NEW["target"] else "NO"
        decision = ledger.add("compute", "check current terminal", (new, state), answer)
    ledger.add("report", "revised answer", (new, state, decision),
               ledger.by_nonce[decision]["value"])
    return ledger.document()


def valid_witness(query, witness):
    """Check the source inequalities, cyclic menus and terminal pin."""
    # A None sign or target denotes an omitted comparison in the relaxed background.
    r = len(query["z"])
    q = 3 * (r + 1)
    if not isinstance(witness, dict) or set(witness) != {"X", "Y", "U"}:
        return False
    x, y, u = (witness[name] for name in ("X", "Y", "U"))
    if any(not isinstance(group, list) or len(group) != r + 1 for group in (x, y, u)):
        return False
    values = [v for triple in zip(x, y, u) for v in triple]
    if any(type(v) is not int or not 1 <= v <= q for v in values):
        return False
    for i, value in enumerate(values):
        successor = values[(i + 1) % q]
        offset = (0, q - 2, 0)[i % 3]
        if value not in {1 + (successor + offset + j - 1) % q for j in (0, 1)}:
            return False
    for i in range(r + 1):
        j = (i + 1) % (r + 1)
        if not 2 * (x[i] + x[j] + y[j]) <= 3 * (q + 1) < 2 * (y[i] + x[j] + y[j]):
            return False

    def modular_comparison(a, b, c):
        return 2 * ((a + b) % (c + 1)) < c + 1

    if modular_comparison(u[-1], x[0], x[1]) != (query["anchor"] == 0):
        return False
    if query["target"] is not None and (
        modular_comparison(u[0], x[0], x[1]) != (query["target"] == 0)
    ):
        return False
    return all(sign is None or modular_comparison(u[i], u[i + 1], x[0]) == (sign == 0)
               for i, sign in enumerate(query["z"]))


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def verify_false_no(document, witness):
    # Reproduce the specified deterministic candidate before treating NO as observed.
    if canonical(document) != canonical(run_candidate("suffix-cache")):
        return False
    report = document["steps"][-1]
    query_id, _, _ = report["parents"]
    query = next(row["value"] for row in document["steps"] if row["nonce"] == query_id)
    return report["value"] == "NO" and valid_witness(query, witness)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--emit", type=Path, help="write both v5 ledgers and the witness")
    mode.add_argument("--verify", nargs=2, type=Path, metavar=("LEDGER", "WITNESS"),
                      help="verify a supplied false-NO certificate")
    args = parser.parse_args()
    if args.verify:
        try:
            document, witness = (json.loads(path.read_text(encoding="utf-8"))
                                 for path in args.verify)
            valid = verify_false_no(document, witness)
        except (OSError, ValueError) as exc:
            parser.exit(1, f"Cannot read certificate: {exc}\n")
        if not valid:
            parser.exit(1, "Invalid false-NO certificate\n")
        print("Verified false NO")
        return

    stale = run_candidate("suffix-cache")
    exact = run_candidate("exact")
    assert verify_false_no(stale, WITNESS)
    assert exact["steps"][-1]["value"] == "YES"
    assert not valid_witness(OLD, WITNESS)
    bad_witness = deepcopy(WITNESS)
    bad_witness["U"][1] = 2
    assert not verify_false_no(stale, bad_witness)

    old_id = stale["steps"][0]["nonce"]
    wrong_query = deepcopy(stale)
    wrong_query["steps"][-1]["parents"][0] = old_id
    assert not verify_false_no(wrong_query, WITNESS)
    wrong_output = deepcopy(stale)
    wrong_output["steps"][-1]["value"] = "YES"
    assert not verify_false_no(wrong_output, WITNESS)
    wrong_state = deepcopy(stale)
    wrong_state["steps"][-3]["value"]["after"].reverse()
    assert not verify_false_no(wrong_state, WITNESS)
    duplicate_nonce = deepcopy(stale)
    duplicate_nonce["steps"][-1]["nonce"] = old_id
    assert not verify_false_no(duplicate_nonce, WITNESS)

    if args.emit:
        args.emit.mkdir(parents=True, exist_ok=True)
        (args.emit / "witness.json").write_text(
            json.dumps(WITNESS, indent=2) + "\n", encoding="utf-8")
    for document in (stale, exact):
        result = document["steps"][-1]
        print(f"{document['run']}: query {result['parents'][0]}, "
              f"report {result['nonce']}, {result['value']}, "
              f"{len(document['steps'])} retained events")
        if args.emit:
            path = args.emit / f"{document['run']}.json"
            path.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
    print("Witness and four altered-ledger checks passed")


if __name__ == "__main__":
    main()
