"""Python 3.10+. Run python3 check.py, or pass --export to emit a DIMACS pair."""
import json
import sys
from itertools import product
from pathlib import Path

sys.dont_write_bytecode = True
import mask_check as masks
import move_check


def generate(table, z, u):
    """Emit gate descriptions and truth-table clauses in the same pass."""
    gates, clauses = [], []

    def gate(deps, values):
        v = len(gates) + 1
        gates.append((v, deps, values))
        for k, bits in enumerate(product((0, 1), repeat=len(deps))):
            guard = tuple(-i if b else i for i, b in zip(deps, bits))
            clauses.append(guard + (v if values[k] else -v,))
        return v

    wires = [gate((), (value,)) for value in table]
    coeffs = []
    for a, b in product((0, 1), repeat=2):
        weight = masks.mul(z[0] ^ (1-a), z[1] ^ (1-b))
        coeffs.append(masks.sign_bit(weight, u))
    out = gate((), (0,))
    for c, v in zip(coeffs, wires):
        if c:
            out = gate((out, v), (0, 1, 1, 0))
    return gates, clauses, out


def unit_closure(cnf):
    values = set()
    while True:
        before = len(values)
        for clause in cnf:
            if any(v in values for v in clause):
                continue
            rest = [v for v in clause if -v not in values]
            if not rest:
                return None
            if len(rest) == 1:
                values.add(rest[0])
        if len(values) == before:
            return values


def evaluate(gates):
    values = {}
    for v, deps, lut in gates:
        index = 0
        for dep in deps:
            index = 2*index + values[dep]
        values[v] = lut[index]
    return {i if bit else -i for i, bit in values.items()}


def interpolate(table, z, u):
    def blend(a, b, x):
        return a ^ masks.mul(x, a ^ b)
    x = blend(table[0], table[1], z[1])
    y = blend(table[2], table[3], z[1])
    return masks.sign_bit(blend(x, y, z[0]), u)


def paired(emit):
    total = 0
    here = Path(__file__).resolve().parent
    for tab in product((0, 1), repeat=4):
        for z in product(range(4), repeat=2):
            for u in range(4):
                gates, clauses, output = generate(tab, z, u)
                assignment = evaluate(gates)
                expected = interpolate(tab, z, u)
                assert (output in assignment) == bool(expected)
                export = emit and (tab, z, u) == ((1, 0, 1, 1), (2, 3), 3)
                if export:
                    data = dict(table=tab, point=z, mask=u, gates=gates,
                                output=output, expected=expected)
                    (here/'example.json').write_text(json.dumps(data, indent=2)+'\n')
                for bit in (0, 1):
                    formula = clauses + [(output if bit else -output,)]
                    assert all(1 <= len(c) <= 3 for c in formula)
                    assert unit_closure(formula) == (assignment if bit == expected else None)
                    if export:
                        header = f'p cnf {len(gates)} {len(formula)}\n'
                        body = ''.join(' '.join(map(str,c))+' 0\n' for c in formula)
                        (here/f'example_{bit}.cnf').write_text(header + body)
                total += 1
    print(f"{total} co-generated circuit and 3-CNF pairs checked by unit propagation")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit('Please enable Python assertions')
    paired('--export' in sys.argv)
    move_check.main()
    masks.main()
    print("All checks passed. No asymptotic premise was tested.")
