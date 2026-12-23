#!/usr/bin/env python3
"""Check the three-lane restriction and replay its v6.2 false-NO example."""

import argparse
import json
from copy import deepcopy
from dataclasses import asdict
from itertools import product
from pathlib import Path

from check_nonce_gcr import canonical, primes, valid_witness
from check_witness_gcr import Affine, compile_cnf, integer_witness, solve_linear


ZERO, ONE = Affine(), Affine(bias=1)
REGISTRY = "pvsnp-U3709-isolated"


def single_lane(lane, *, x=0, z=0, y=0, u=ONE):
    row = [(0, 0, 0, ZERO)] * 3
    row[lane] = (x, z, y, u)
    return tuple(row)


def forget_scratch():
    # Apply s_i ^= s_(i+1) simultaneously at the marked lanes.
    return tuple(tuple((0, 1, 0, ONE if mask >> i & 1 else ZERO) for i in range(3))
                 for mask in (5, 4, 7, 4))


def pair_test(u, v):
    return (
        single_lane(2, x=1, u=u),
        single_lane(1, y=1, u=v),
        single_lane(0, z=1),
        single_lane(2, x=1, u=u),
        *forget_scratch(),
    )


def lower(instance):
    rows = []
    for step in instance.rounds:
        if step.table == (0, 1, 1, 0):
            rows.append(single_lane(0, x=1, u=step.controls[0]))
        elif step.table == (0, 1, 0, 1, 0, 1, 0, 0):
            rows.extend(pair_test(*step.controls))
        else:
            raise ValueError("Unsupported OW-SAT-4 round")
    return tuple(rows)


def bind(row, assignment):
    return tuple((x, z, y, query.at(assignment)) for x, z, y, query in row)


def transition(state, row):
    after = []
    for i, (x, z, y, u) in enumerate(row):
        a, b = state[(i + 1) % 3], state[(i + 2) % 3]
        after.append(state[i] ^ (u & (x ^ (a & (z ^ (b & y))))))
    return tuple(after)


def evaluate(rows, assignment, bit=1):
    state = (bit, 0, 0)
    for row in rows:
        state = transition(state, bind(row, assignment))
    return state


SITUATIONS = {
    "start": "Record source, witness or initial state",
    "check": "Check the supplied witness against the arithmetic background",
    "evaluate": "Use the immutable before-state of a simultaneous round",
    "commit": "Install a lane's result at the next state version",
    "finish": "Compare the final state to the source terminal",
}
OPERATIONS = {
    "input": "Record an input without operands",
    "initialize": "From the query initialize the three lanes",
    "check": "Check the arithmetic menus and affine equations on the witness",
    "transition": "Compute all next lanes from the ordered before-state producers",
    "overwrite": "Supersede the lane in slot 1 with its value from the plan in slot 2",
    "report": "Report YES only when the checked witness reaches the terminal",
}


def record_run(sequence, name, instance, rows, witness):
    steps, links = [], []

    def add(context, action, version, label, result, parents=()):
        number = len(steps) + 1
        situation, operation, event = (next(sequence) for _ in range(3))
        steps.append({"i": number, "s": situation, "o": operation, "e": event,
                      "context": f"{context}@1", "action": f"{action}@1",
                      "version": version, "parents": [],
                      "payload": {"label": label, "result": result, "status": "done"}})
        links.append(parents)
        return event

    source = {"instance": asdict(instance), "lanes": 3, "lane_width": 1,
              "rounds": len(rows), "initial_state": [instance.initial, 0, 0]}
    query = add("start", "input", 0, "query", source)
    witness_id = add("start", "input", 0, "witness", witness)
    background = {"anchor": 1, "z": [None] * instance.variables, "target": None}
    if not valid_witness(background, witness):
        raise ValueError("Invalid cyclic arithmetic witness")
    assignment = sum((bit - 1) << i for i, bit in enumerate(witness["U"][:-1]))
    valid = all(form.at(assignment) == rhs for form, rhs in instance.equations)
    checked = add("check", "check", 0, "arithmetic and affine constraints", valid,
                  (query, witness_id))
    state = (instance.initial, 0, 0)
    first = add("start", "initialize", 0, "initial lanes", state, (query,))
    producers = [first] * 3
    for j, row in enumerate(rows, 1):
        bound = bind(row, assignment)
        after = transition(state, bound)
        plan = add("evaluate", "transition", j - 1, "simultaneous lane update",
                   {"before": state, "fields": bound, "after": after},
                   (query, witness_id, *producers))
        producers = [add("commit", "overwrite", j, f"lane {i}", after[i], (old, plan))
                     for i, old in enumerate(producers)]
        state = after
    decision = "YES" if valid and (sum(state) & 1) == instance.target else "NO"
    add("finish", "report", len(rows), "checked terminal parity", decision,
        (query, checked, *producers))

    dependencies = []
    for step, parents in zip(steps, links):
        for slot, parent in enumerate(parents, 1):
            parent_prime, child_prime = next(sequence), next(sequence)
            step["parents"].append(parent_prime)
            dependencies.append({"parent_step": parent, "child_step": step["e"],
                                 "slot": slot, "parent_prime": parent_prime,
                                 "child_prime": child_prime})
    return {"run": name, "source": source, "steps": steps, "dependencies": dependencies}


def example():
    instance = compile_cnf(3, ((1, 2, 3),))
    first = solve_linear(instance.equations)
    if first is None:
        raise ValueError("Expected a consistent affine background")
    # x1 and selector e1 are true. g remains free.
    good = (1 << 0) | (1 << 4)
    return instance, (("first-background-witness", first),
                      ("satisfying-witness", good), ("alternate-witness", good | 8))


def document():
    instance, cases = example()
    rows = lower(instance)
    sequence = primes()
    types = [{"category": category, "key": f"{name}@1",
              "prime": next(sequence), "definition": definition}
             for category, defs in (("situation", SITUATIONS), ("operation", OPERATIONS))
             for name, definition in defs.items()]
    runs = [record_run(sequence, name, instance, rows,
                       integer_witness(instance.variables, assignment))
            for name, assignment in cases]
    return {"version": "6.2", "registry": REGISTRY, "void": [], "types": types,
            "unit": "logical inputs, checks, simultaneous updates, lane writes and reports",
            "allocation_order": "types, then for each run step triples and ordered role pairs",
            "runs": runs}


def audit(doc):
    if canonical(doc) != canonical(document()):
        raise ValueError("Allocation, operand binding or semantic replay mismatch")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--emit", type=Path)
    action.add_argument("--check", type=Path)
    args = parser.parse_args()
    if not __debug__:
        parser.exit(1, "Run without -O for the experiment checks\n")
    if args.check:
        audit(json.loads(args.check.read_text(encoding="utf-8")))
        print("Verified v6.2 allocation, operand bindings and replay")
        return

    u, v = Affine(1), Affine(2)
    for bit, a, b in product((0, 1), repeat=3):
        assert evaluate(pair_test(u, v), a + 2 * b, bit) == (bit & (1 ^ (a & b)), 0, 0)
    instance, _ = example()
    rows = lower(instance)
    for assignment in range(1 << instance.variables):
        valid = all(form.at(assignment) == rhs for form, rhs in instance.equations)
        assert (valid and evaluate(rows, assignment) == (1, 0, 0)) == instance.admits(assignment)
    doc = document()
    reports = [run["steps"][-1]["payload"]["result"] for run in doc["runs"]]
    assert reports == ["NO", "YES", "YES"]
    assert doc["runs"][1]["steps"][4]["payload"]["result"]["after"] != (
        doc["runs"][2]["steps"][4]["payload"]["result"]["after"])
    audit(doc)
    altered = deepcopy(doc)
    first, second = altered["runs"][0]["dependencies"][:2]
    second["child_prime"] = first["child_prime"]
    try:
        audit(altered)
    except ValueError:
        pass
    else:
        raise AssertionError("Repeated child role prime was accepted")
    for run in doc["runs"]:
        report = run["steps"][-1]
        print(f"{run['run']}: query {run['steps'][0]['e']}, report {report['e']}, "
              f"{report['payload']['result']}, {len(run['steps'])} steps, "
              f"{len(run['dependencies'])} dependencies")
    if args.emit:
        if args.emit.exists():
            audit(json.loads(args.emit.read_text(encoding="utf-8")))
        else:
            with args.emit.open("x", encoding="utf-8") as output:
                output.write(json.dumps(doc, indent=2) + "\n")


if __name__ == "__main__":
    main()
