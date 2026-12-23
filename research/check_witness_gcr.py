#!/usr/bin/env python3
"""Check witness-selected OW-SAT-4 rounds on the GCR-SAT-v5 cyclic background."""

import argparse
import json
from dataclasses import asdict, dataclass
from itertools import combinations, product
from pathlib import Path
from random import Random

from check_nonce_gcr import Ledger, valid_witness


@dataclass(frozen=True)
class Affine:
    mask: int = 0
    bias: int = 0

    def at(self, witness):
        return ((self.mask & witness).bit_count() & 1) ^ self.bias

    def __xor__(self, other):
        return Affine(self.mask ^ other.mask, self.bias ^ other.bias)


@dataclass(frozen=True)
class Round:
    controls: tuple[Affine, ...]
    table: tuple[int, ...]

    def next_row(self, state, controls):
        index = state + sum(bit << i for i, bit in enumerate(controls, 1))
        return self.table[index]


@dataclass(frozen=True)
class Instance:
    variables: int
    equations: tuple[tuple[Affine, int], ...]
    rounds: tuple[Round, ...]
    initial: int = 1
    target: int = 1

    def admits(self, assignment):
        if any(form.at(assignment) != rhs for form, rhs in self.equations):
            return False
        state = self.initial
        for step in self.rounds:
            controls = [control.at(assignment) for control in step.controls]
            state = step.next_row(state, controls)
        return state == self.target


def solve_linear(equations):
    pivots = {}
    for form, rhs in equations:
        mask = form.mask
        rhs ^= form.bias
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = mask, rhs
                break
            row, bit = pivots[pivot]
            mask ^= row
            rhs ^= bit
        else:
            if rhs:
                return None
    witness = 0
    for pivot, (mask, rhs) in sorted(pivots.items()):
        witness |= (rhs ^ ((witness & mask).bit_count() & 1)) << pivot
    return witness


def unary_function(control, at_zero, at_one):
    constant = Affine(bias=at_zero)
    return constant if at_zero == at_one else control ^ constant


def solve_one_control(instance):
    if any(len(step.controls) != 1 for step in instance.rounds):
        raise ValueError("Expected one witness control per round")
    suffix = list(instance.equations)
    delta = Affine()
    for step in reversed(instance.rounds):
        (control,) = step.controls
        t00, t10, t01, t11 = step.table
        coefficient = unary_function(control, t00 ^ t10, t01 ^ t11)
        offset = unary_function(control, t00, t01)
        witness = solve_linear([*suffix, (coefficient, 0),
                                (offset ^ delta, instance.target)])
        if witness is not None:
            return witness
        suffix.append((coefficient, 1))
        delta ^= offset
    return solve_linear([*suffix, (delta, instance.target ^ instance.initial)])


def reject_pair(a, b):
    return Round((a, b), (0, 1, 0, 1, 0, 1, 0, 0))


def compile_cnf(variables, clauses):
    """Each 3-clause uses odd selector parity and six pair tests."""
    equations, rounds = [], []
    free = Affine(1 << variables)
    toggle = Round((free,), (0, 1, 1, 0))
    rounds.extend((toggle, toggle))
    for clause_id, clause in enumerate(clauses):
        selectors = tuple(Affine(1 << (variables + 1 + 3 * clause_id + i))
                          for i in range(3))
        a, b, c = selectors
        equations.append((a ^ b ^ c, 1))
        rounds.extend(reject_pair(i, j) for i, j in combinations(selectors, 2))
        for chosen, literal in zip(selectors, clause):
            false_literal = Affine(1 << (abs(literal) - 1), int(literal > 0))
            rounds.append(reject_pair(chosen, false_literal))
    return Instance(variables + 1 + 3 * len(clauses), tuple(equations), tuple(rounds))


def integer_witness(variables, assignment):
    width = variables + 1
    bits = [(assignment >> i) & 1 for i in range(variables)] + [1]
    return {"X": [1] * width, "Y": [3 * width] * width, "U": [1 + bit for bit in bits]}


def trace(instance, witness, run):
    ledger = Ledger(run)
    query = ledger.add("input", "explicit affine background and rounds", value=asdict(instance))
    witness_id = ledger.add("input", "cyclic arithmetic witness", value=witness)
    background = {"anchor": 1, "z": [None] * instance.variables, "target": None}
    if not valid_witness(background, witness):
        raise ValueError("Invalid cyclic arithmetic witness")
    assignment = sum((bit - 1) << i for i, bit in enumerate(witness["U"][:-1]))
    constraints = all(form.at(assignment) == rhs for form, rhs in instance.equations)
    checked = ledger.add("check", "cyclic menus and affine equations", (query, witness_id),
                         {"menus": True, "equations": constraints})
    rows = [instance.initial, 1 - instance.initial]
    state = ledger.add("compute", "initial rows", (query,), rows)
    producers = [state, state]
    for r, step in enumerate(instance.rounds, 1):
        controls = [control.at(assignment) for control in step.controls]
        first = step.next_row(int(rows[1] < rows[0]), controls)
        for k, address in enumerate((first, 1 - first)):
            before = rows.copy()
            rows[address] = 2 * r + k
            state = ledger.add(
                "overwrite", f"round {r}, row {address}",
                (producers[address], query, witness_id, state),
                {"round": r, "controls": controls, "address": address,
                 "before": before, "after": rows},
            )
            producers[address] = state
    accepted = constraints and int(rows[1] < rows[0]) == instance.target
    ledger.add("report", "checked answer", (query, checked, state), "YES" if accepted else "NO")
    return ledger.document()


def check_one_control():
    rng = Random(3708)
    for _ in range(1000):
        variables = rng.randrange(1, 7)
        bound = 1 << variables
        equations = tuple((Affine(rng.randrange(bound), rng.randrange(2)), rng.randrange(2))
                          for _ in range(rng.randrange(9)))
        rounds = tuple(Round((Affine(rng.randrange(bound), rng.randrange(2)),),
                             tuple(rng.randrange(2) for _ in range(4)))
                       for _ in range(rng.randrange(9)))
        instance = Instance(variables, equations, rounds, rng.randrange(2), rng.randrange(2))
        witness = solve_one_control(instance)
        assert (witness is not None) == any(instance.admits(w) for w in range(bound))
        assert witness is None or instance.admits(witness)


def check_cnf():
    clauses = [tuple(i * s for i, s in enumerate(signs, 1))
               for signs in product((-1, 1), repeat=3)]
    for count in (1, 2):
        for formula in combinations(clauses, count):
            instance = compile_cnf(3, formula)
            allowed = {w & 7 for w in range(1 << instance.variables) if instance.admits(w)}
            expected = {
                w for w in range(8) if all(
                    any(bool(w & (1 << (abs(lit) - 1))) == (lit > 0) for lit in clause)
                    for clause in formula
                )
            }
            assert allowed == expected
    contradiction = compile_cnf(1, ((1, 1, 1), (-1, -1, -1)))
    assert not any(contradiction.admits(w) for w in range(1 << contradiction.variables))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", type=Path, help="write example v5 ledgers to this directory")
    args = parser.parse_args()
    check_one_control()
    check_cnf()
    instance = compile_cnf(3, ((1, 2, 3),))
    first = solve_linear(instance.equations)
    assert first is not None
    # The candidate checks its first background witness. Another witness sets
    # x1 and the first clause selector, so it survives all pair tests.
    good = (1 << 0) | (1 << 4)
    assert not instance.admits(first) and instance.admits(good)
    rejected = trace(instance, integer_witness(instance.variables, first), "first-witness")
    accepted = trace(instance, integer_witness(instance.variables, good), "accepted-witness")
    other = trace(instance, integer_witness(instance.variables, good | 8), "other-route")
    assert rejected["steps"][-1]["value"] == "NO"
    assert accepted["steps"][-1]["value"] == other["steps"][-1]["value"] == "YES"
    assert rejected["steps"][0]["value"] == accepted["steps"][0]["value"]
    assert accepted["steps"][4]["value"]["address"] != other["steps"][4]["value"]["address"]
    if args.emit:
        args.emit.mkdir(parents=True, exist_ok=True)
    for doc in (rejected, accepted, other):
        report = doc["steps"][-1]
        print(f"{doc['run']}: query {report['parents'][0]}, report {report['nonce']}, "
              f"{report['value']}, {len(doc['steps'])} retained events")
        if args.emit:
            (args.emit / f"{doc['run']}.json").write_text(
                json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    print("1,000 one-control instances and 37 CNF reductions checked")


if __name__ == "__main__":
    main()
