"""Small exhaustive checks for Local_Horn.tex. Run python3 check.py.

No test makes an asymptotic inference, simulates the diagonal program, checks
general proof generators, or verifies the compression hypothesis.
"""
import sys
from itertools import product

sys.dont_write_bytecode = True
import suffix_check
import meeting_check
import path_check


def clauses(n):
    literals = [s * i for i in range(1, n + 1) for s in (1, -1)]
    for bits in product((False, True), repeat=len(literals)):
        yield frozenset(l for l, use in zip(literals, bits) if use)


def models(n):
    for signs in product((-1, 1), repeat=n):
        yield frozenset(i * s for i, s in enumerate(signs, 1))


def resolve(left, right, pivot):
    assert pivot in left and -pivot in right
    return (left - {pivot}) | (right - {-pivot})


def weaken(old, new):
    assert old <= new
    return new


def literal_counterexample(premises, target):
    if any(-l in target for l in target):
        return False
    return any(target.isdisjoint(choice) and all(-l not in choice for l in choice)
               for choice in product(*premises))


def compile_rule(premises, guard):
    """Run each guard sweep, including the exact resolvent before weakening."""
    if not premises:
        pair = next(l for l in guard if -l in guard)
        return weaken({pair, -pair}, guard)
    remaining = premises[0]
    line = weaken(remaining, guard | remaining)
    for pivot in sorted(remaining):
        child = compile_rule(premises[1:], guard | {-pivot})
        remaining = remaining - {pivot}
        line = weaken(resolve(line, child, pivot), guard | remaining)
    assert line == guard
    return line


def check_implication():
    signed = tuple(clauses(2))
    truth = tuple(models(2))
    total = valid = 0
    for arity in range(3):
        for premises in product(signed, repeat=arity):
            for target in signed:
                total += 1
                refuted = any(all(v & c for c in premises) and not v & target
                              for v in truth)
                assert literal_counterexample(premises, target) == refuted
                if not refuted:
                    assert compile_rule(premises, target) == target
                    valid += 1
    print(f"2 variables, 0 to 2 premises, {total} implications tested, "
          f"{valid} valid instances compiled")


def body(clause):
    return {-l for l in clause if l < 0}


def check_activation():
    horn = [c for c in clauses(3) if sum(l > 0 for l in c) <= 1]
    edges = cases = 0
    for left, right in product(horn, repeat=2):
        for pivot in (v for v in left if v > 0 and -v in right):
            edges += 1
            child = resolve(left, right, pivot)
            bank = body(child)
            assert body(left) <= bank
            line = left
            for v in sorted(body(left)):
                line = resolve({v}, line, v)
            assert line == {pivot}
            assert body(right) <= bank | line
            for truth in models(3):
                if bank <= truth and left & truth:
                    assert body(left) | body(right) | {pivot} <= truth
                    cases += 1
    print(f"3 variables, {edges} Horn resolution steps, "
          f"{cases} activated model/step pairs with satisfied positive parent")


def check_graph(successor, start, T=7):
    """True-record subgraph on a three-cell periodic tape with a frozen state.

    Extra unneeded axioms of a full tableau can be omitted from a refutation.
    Keep occurrence IDs distinct even when the associated clauses are equal.
    """
    lines = []
    parents = []

    def put(clause, links=()):
        index = len(lines)
        assert all(j < index for j in links)
        lines.append(frozenset(clause))
        parents.append(links)
        return index

    def derive(left, right, pivot):
        return put(resolve(lines[left], lines[right], pivot), (left, right))

    def atom(t, pos):
        return 1 + 3 * t + pos % 3

    def q(t):
        return atom(t, 1)

    units = [put({atom(0, pos)}) for pos in range(3)]
    origin_unit = units[1]
    step = {}
    for t in range(T):
        fresh = []
        for j in range(3):
            h = 3 * (T + 1) + 1 + 3 * t + j
            a, b, c = [atom(t, i) for i in (j - 1, j, j + 1)]
            left = put({-a, -b, h})
            right = put({-h, -c, atom(t + 1, j)})
            triple = derive(left, right, h)
            one = derive(units[j - 1], triple, a)
            two = derive(units[(j + 1) % 3], one, c)
            if j == 1:
                step[t + 1] = two
                assert lines[two] == {-q(t), q(t + 1)}
            fresh.append(derive(units[j], two, b))
        units = fresh

    z, other, d = range(6 * T + 4, 6 * T + 7)
    output = put({-q(T), z})
    marker = put({-z, d})
    wrong = put({-other, d})
    anchor = derive(output, marker, z)
    layer = {}
    for j in range(1, T + 1):
        t = T - j
        for v in range(4):
            prev = anchor if j == 1 else layer[j - 1, successor[v]]
            node = derive(step[t + 1], prev, q(t + 1))
            assert lines[node] == {-q(t), d}
            layer[j, v] = node
    last = derive(origin_unit, layer[T, start], q(0))
    end = derive(last, put({-d}), d)
    assert not lines[end]
    assert lines.count({-z, d}) == 1

    ways = []
    for i, links in enumerate(parents):
        ways.append(int(i == marker) + sum(ways[p] for p in links))
    assert ways[end] == 1
    ancestors = {end}
    for i in reversed(range(end + 1)):
        if i in ancestors:
            ancestors.update(parents[i])
    assert marker in ancestors and wrong not in ancestors
    v = start
    expected = [end, last]
    for j in range(T, 0, -1):
        expected.append(layer[j, v])
        for label in range(4):
            assert (layer[j, label] in ancestors) == (label == v)
        v = successor[v]
    expected.extend((anchor, marker))
    actual = [end]
    while actual[-1] != marker:
        link, = [p for p in parents[actual[-1]] if ways[p]]
        actual.append(link)
    assert actual == expected
    return len(layer)


def check_ancestry():
    count = tests = 0
    for successor in product(range(4), repeat=4):
        for start in range(4):
            tests += check_graph(successor, start)
            count += 1
    print(f"256 four-state successor maps, 4 starts, 7 layers, "
          f"{count} unique marker paths, {tests} labeled ancestry tests")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions by running without -O")
    check_implication()
    check_activation()
    suffix_check.main()
    meeting_check.main()
    path_check.main()
    check_ancestry()
    print("All finite checks passed. No asymptotic claim was tested.")
