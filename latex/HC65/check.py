"""HC65 finite checks. Use Python 3.10+ with no external packages."""
import hashlib
import itertools as it
import json
from pathlib import Path

root = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Run without -O to enable all checks.")


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("ascii")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def holds(clause, values):
    return any(values[abs(x)] == int(x > 0) for x in clause)


def models(premises, scope):
    for bits in it.product((0, 1), repeat=len(scope)):
        values = dict(zip(scope, bits))
        if all(holds(c, values) for c in premises):
            yield values


def example():
    # These lengths illustrate the inference rule, not the pivot lower bound.
    paths = [list(range(3, 5)), list(range(5, 9)), list(range(9, 17))]
    axioms = []
    for w, path in enumerate(paths):
        for x, y in zip(path, path[1:]):
            axioms.extend([[-x, y], [x, -y]])
        axioms.extend([[path[-1]], [-1 if w & 2 else 1, -2 if w & 1 else 2, -path[0]]])
    return paths, axioms


def derive(paths, axioms):
    rows = []

    def add(clause, parents):
        rows.append(dict(index=len(rows), clause=clause, parents=parents))
        return len(rows) - 1

    for c in axioms:
        add(c, [])
    pairs = []
    for path in paths:
        prev = axioms.index([path[-1]])
        for j in reversed(range(len(path) - 1)):
            x, y = path[j:j + 2]
            prev = add([x], [prev, axioms.index([x, -y])])
        last = next(i for i, c in enumerate(axioms)
                    if len(c) == 3 and c[-1] == -path[0])
        pairs.append(add(axioms[last][:2], [prev, last]))
    for bit in (1, 2):
        add([bit], pairs)
    return rows


def verify(rows, axioms):
    for i, row in enumerate(rows):
        assert row["index"] == i
        parents, out = row["parents"], row["clause"]
        if i < len(axioms):
            assert not parents and out == axioms[i]
            continue
        assert parents and all(0 <= p < i for p in parents)
        clauses = [rows[p]["clause"] for p in parents]
        scope = sorted({abs(x) for c in clauses + [out] for x in c})
        assert all(holds(out, values) for values in models(clauses, scope))
    assert [r["clause"] for r in rows[-2:]] == [[1], [2]]


def check_paths():
    paths, axioms = example()
    assignments = list(models(axioms, range(1, 17)))
    assert len(assignments) == 1 and sum(assignments[0].values()) == 16
    rows = derive(paths, axioms)
    verify(rows, axioms)
    for key, bad in (("parents", [len(rows) - 1]), ("clause", [-2])):
        altered = json.loads(canonical(rows))
        altered[-1][key] = bad
        try:
            verify(altered, axioms)
        except AssertionError:
            continue
        raise AssertionError("A corrupted row passed")
    (root / "rows.json").write_bytes(canonical(rows) + b"\n")
    print(f"Paths: 65536 assignments, 1 model, {len(axioms)} axioms, "
          f"{len(rows) - len(axioms)} derived rows. Both corruptions rejected.")
    for t in range(2, 65):
        K = 1 << t
        sizes = [K**j for j in (6, 12, 18)]
        for w in range(3):
            marks = 5 + K * (3 + (K + 1)**2 + sum(sizes[:w]))
            assert sizes[w] - 1 > K * marks
    print("Gap inequality: all 189 word and parameter pairs passed.")
    return rows


def check_shattering():
    tests = []
    for positions in range(16):
        groups = {}
        for word in range(16):
            x = word & positions
            groups[x] = groups.get(x, 0) | (1 << word)
        tests.append(list(groups.values()))
    for family in range(1 << 16):
        shattered = sum(all(family & mask for mask in groups) for groups in tests)
        assert shattered >= family.bit_count()
    print("Shattering: all 65536 families on four positions passed.")


def check_payoff_masks():
    for truth, r0, r1 in it.product((0, 1), repeat=3):
        reject = (r0, r1)
        twice_payoff = sum((1 if b != truth else -3) * reject[b] for b in range(2))
        assert twice_payoff == r0 + r1 - 4 * reject[truth]
    print("Abstention payoff: all 8 pointwise identities passed.")
    count = 0
    for table in range(256):
        for shifts in it.combinations_with_replacement(range(8), 3):
            bound = max(sum((table >> (x ^ u)) & 1 for u in shifts) for x in range(8))
            assert 8 * bound >= 3 * table.bit_count()
            count += 1
    print(f"Translation: all {count} tables and mask multisets passed.")


def check_intervals():
    total = sound = transition = 0
    for n in range(2, 16):
        for hit in it.product((0, 1), repeat=n):
            total += 1
            yes = hit[1:] + (1 - hit[0],)
            if any(x and not y for x, y in zip(hit, yes)):
                continue
            sound += 1
            assert not hit[0] and yes[-1]
            first = yes.index(1)
            assert not hit[first]
            if hit[-1]:
                assert first + 1 == hit.index(1) and yes[first + 1]
                transition += 1
    print(f"Intervals: {total} hit patterns, {sound} sound, "
          f"{transition} terminal hits, all required transitions verified.")


def main():
    rows = check_paths()
    check_shattering()
    check_payoff_masks()
    check_intervals()
    paths = ("HC65.tex", "HC65.bib", "HC65.pdf", "check.py", "ledger.csv", "rows.json")
    manifest = {"algorithm": "SHA-256", "files": {p: digest((root / p).read_bytes()) for p in paths},
                "rows": [{"index": r["index"], "digest": digest(canonical(r))} for r in rows]}
    (root / "manifest.json").write_bytes(json.dumps(manifest, sort_keys=True, indent=2).encode() + b"\n")
    print("PASS. Finite checks only. H65 remains open.")


if __name__ == "__main__":
    main()
