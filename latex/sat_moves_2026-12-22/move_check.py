"""Dependency-free finite controls. Run with python3 move_check.py.

Clauses are tuples or sets of signed integers. Every local implication below
is checked on every valuation of its own support, without global consistency
assumptions. The controls do not test an asymptotic description bound.
"""
from itertools import product


def valuations(variables):
    names = sorted(variables)
    for bits in product((False, True), repeat=len(names)):
        yield frozenset(i if b else -i for i, b in zip(names, bits))


def satisfies(cnf, valuation):
    return all(any(lit in valuation for lit in clause) for clause in cnf)


def implies(premises, conclusion):
    assert len(premises) <= 8
    clauses = tuple(premises) + (conclusion,)
    assert all(len(clause) <= 3 for clause in clauses)
    variables = {abs(lit) for clause in clauses for lit in clause}
    return all(not satisfies(premises, val) or satisfies((conclusion,), val)
               for val in valuations(variables))


def or_gate(out, left, right):
    return ((-left, out), (-right, out), (left, right, -out))


LABELS = (1, -1, 2, -2)
ZERO = 3


def tree(clause, base):
    # Heap layout. Root 1, internal children 2 and 3, signed leaves 4..7.
    wires = {i: base + i for i in (1, 2, 3)}
    wires.update({i: lit if lit in clause else ZERO
                  for i, lit in enumerate(LABELS, 4)})
    gates = {i: or_gate(wires[i], wires[2*i], wires[2*i+1])
             for i in (1, 2, 3)}
    return wires, gates


def propagate(parent, child, pivot=None):
    # For resolution the pivot guard is signed. Weakening has no guard.
    p, pg = parent
    c, cg = child
    guard = () if pivot is None else (pivot,)
    proved = {}
    for i in range(7, 0, -1):
        claim = (-p[i], c[i]) + guard
        if i >= 4:
            support = ((-ZERO,),)
        else:
            support = (proved[2*i], proved[2*i+1]) + pg[i] + cg[i]
        assert implies(support, claim)
        proved[i] = claim
    return proved[1]


def check_trees():
    clauses = [frozenset(lit for lit, keep in zip(LABELS, flags) if keep)
               for flags in product((False, True), repeat=4)]
    resolutions = weakenings = narrow = tautologies = 0
    for a, b in product(clauses, repeat=2):
        pa, pb = tree(a, 3), tree(b, 6)
        if a <= b:
            root = propagate(pa, pb)
            assert implies(((pa[0][1],), root), (pb[0][1],))
            weakenings += 1
        # Positive parent first. Tautological and empty clauses are allowed.
        for v in (1, 2):
            if v not in a or -v not in b:
                continue
            result = (a - {v}) | (b - {-v})
            c = tree(result, 9)
            left = propagate(pa, c, v)
            right = propagate(pb, c, -v)
            assert implies(((pa[0][1],), (pb[0][1],), left, right),
                           (c[0][1],))
            resolutions += 1

    for a in clauses:
        w, gates = tree(a, 3)
        upward = {}
        for i, lit in enumerate(LABELS, 4):
            if lit in a:
                mid = i // 2
                edge = (-lit, w[mid])
                assert implies(gates[mid], edge)
                upward[lit] = (-lit, w[1])
                assert implies((edge,) + gates[1], upward[lit])
        if len(a) <= 3:
            assert implies((tuple(a),) + tuple(upward.values()), (w[1],))
            narrow += 1
        pair = next((v for v in (1, 2) if v in a and -v in a), None)
        if pair is not None:
            assert implies((upward[pair], upward[-pair]), (w[1],))
            tautologies += 1
        if not a:
            for i in (3, 2, 1):
                assert implies(((-w[2*i],), (-w[2*i+1],)) + gates[i], (-w[i],))
            assert implies(((w[1],), (-w[1],)), ())
    # Removing the pivot guard from x => (false OR x) loses soundness.
    assert not implies(((-ZERO,),), (-1, ZERO))
    assert (resolutions, weakenings, narrow, tautologies) == (128, 81, 15, 7)
    print(f"OR trees: {resolutions} resolution steps, {weakenings} weakenings, "
          f"{narrow} narrow sources, {tautologies} tautologies, empty-tree denial")


def translate(clause, substitution):
    return tuple((1 if v > 0 else -1) * substitution[abs(v)-1] for v in clause)


def apply_map(valuation, substitution):
    return frozenset(i if lit in valuation else -i
                     for i, lit in enumerate(substitution, 1))


def check_repairs():
    # First stage requires not all equal. Repair makes x=y, then swap y,z.
    f = ((1, 2, 3), (-1, -2, -3))
    g = f + ((-1, 2), (1, -2))
    h = f + ((-1, 3), (1, -3))
    # t = x XOR y, encoded with t on wire 4.
    xor = ((1, 2, -4), (-1, -2, -4), (-1, 2, 4), (1, -2, 4))
    branches = ((1, 2, 3), (1, -2, -1))
    swap = (1, 3, 2)
    for bit, move in enumerate(branches):
        support = f + xor + ((4 if bit else -4,),)
        for clause in g:
            assert implies(support, translate(clause, move))
    for clause in h:
        assert implies(g, translate(clause, swap))

    uses = [0, 0]
    inputs = [v for v in valuations({1, 2, 3}) if satisfies(f, v)]
    for v in inputs:
        bit = int((1 in v) != (2 in v))
        assert satisfies(xor, v | {4 if bit else -4})
        assert not satisfies(xor, v | {-4 if bit else 4})
        uses[bit] += 1
        after = apply_map(v, branches[bit])
        assert satisfies(g, after) and satisfies(h, apply_map(after, swap))
    assert uses == [2, 4]
    assert any(not satisfies(g, v) for v in inputs)
    print(f"Repairs: {len(inputs)} source models, branch counts {uses}, "
          f"{2*len(g)+len(h)} local target checks over two moves")

    # Choosing the map separately for each target clause is unsound.
    impossible = ((1,), (-1,))
    # Use a fresh constant-true wire. Each map satisfies its own target only.
    for i, move in enumerate(((4, 1, 1), (-4, 1, 1))):
        clause = impossible[i]
        assert implies(g + ((4,),), translate(clause, move))
        assert not implies(g + ((4,),), translate(impossible[1-i], move))
    assert any(satisfies(g, v) for v in valuations({1, 2, 3}))
    assert not any(satisfies(impossible, v) for v in valuations({1, 2, 3}))
    print("Negative controls: missing pivot guard and incoherent clause maps rejected")


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    check_trees()
    check_repairs()


if __name__ == "__main__":
    main()
