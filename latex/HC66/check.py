"""Finite HC66 tests. Run python3 check.py. No external packages are required."""
import hashlib
import itertools as it
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Enable Python assertions. Do not run with -O.")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("ascii")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def games():
    # A violation bit of zero means a sound certificate. The inner finder can
    # never return a fake assignment. A menu can fail only in a YES world.
    report = Counter()
    for violation in it.product(range(2), repeat=3):
        for inner in it.product(range(2), repeat=3):
            if any(w > v for w, v in zip(inner, violation)):
                continue
            proposals = [i for i in range(3) if not inner[i]]
            p = bool(proposals)
            for selected in [None] + proposals:
                d = selected is not None
                for menu in (False, True):
                    for target in (False, True):
                        if not target and (not all(violation) or not menu):
                            continue
                        later = menu and (not d or bool(violation[selected]))
                        # HC65 assigns the next-layer hit as the source bit.
                        if later != target:
                            continue
                        assert target and menu
                        chosen_sat = bool(violation[selected]) if d else p
                        assert chosen_sat == p
                        if d:
                            assert not inner[selected] and chosen_sat
                        if not chosen_sat:
                            assert all(inner)
                        report["consistent"] += 1
                        report["inner miss" if d else "outer SAT miss" if p else "outer UNSAT"] += 1
    assert min(report["inner miss"], report["outer SAT miss"], report["outer UNSAT"]) > 0
    print("Three proposals, exhaustive soundness-compatible games:", dict(report))


def models(formula):
    n = max(abs(x) for row in formula for x in row)
    return [bits for bits in it.product((0, 1), repeat=n)
            if all(any(bits[abs(a)-1] == (a > 0) for a in c) for c in formula)]


def write_cnf(filename, clauses):
    n = max(abs(x) for row in clauses for x in row)
    lines = [f"p cnf {n} {len(clauses)}"] + [" ".join(map(str, row)) + " 0" for row in clauses]
    (ROOT / filename).write_text("\n".join(lines) + "\n", encoding="ascii")


def examples():
    # Each candidate is a circuit truth table on one seed bit. The verifier
    # requires reply 1. Candidate 0 fails only on seed 1. Candidate 1 fails
    # on either seed. Candidate 2 fails only on seed 0. The small finder
    # tries the all-zero assignment. This is a finite portfolio surrogate.
    tables = [[1, 0], [0, 0], [0, 1]]
    bad = [[[1]], [[1, -1]], [[-1]]]
    for table, cnf in zip(tables, bad):
        assert [z for z in range(2) if not table[z]] == [v[0] for v in models(cnf)]
    surviving = [j for j, c in enumerate(bad) if (0,) not in models(c)]
    assert surviving == [0]
    # Exact one-hot selection among the surviving indices.
    trigger = [[1, 2, 3], [-1, -2], [-1, -3], [-2, -3]] + [
        [-j-1] for j in range(3) if j not in surviving]
    assert models(trigger) == [(1, 0, 0)]
    traces = []
    for outer_cap in (1, 8):
        # The first surrogate tries 0 everywhere. The second tries all
        # assignments on 3 variables and just zero on single-bit challenges.
        hit = next((x for x in list(it.product((0, 1), repeat=3))[:outer_cap]
                    if x in models(trigger)), None)
        selected = None if hit is None else hit.index(1)
        formula = trigger if hit is None else bad[selected]
        assert models(formula)
        if hit is not None:
            assert (0,) not in models(formula)
        name = "missed_trigger.cnf" if hit is None else "missed_violation.cnf"
        write_cnf(name, formula)
        traces.append(dict(id=len(traces), outer_cap=outer_cap, verified_trigger_witness=hit,
                           selected=selected, error=name, truth_witness=models(formula)[0]))
    (ROOT / "records.json").write_bytes(canonical({"tables": tables, "violations": bad,
        "inner_survivors": surviving, "trigger": trigger, "traces": traces}) + b"\n")
    print("Explicit error examples: trigger satisfiable only at 100, violation only at 1.")
    return traces


def bit(f, x):
    return (f >> x) & 1


def alignment():
    # Three seed bits. Use two derivative directions and two cosets.
    # Error masks flip the designated positions of the comparison tables.
    cases = 0
    for f, g in it.product(range(256), repeat=2):
        s0 = 5
        shifts = (s0, s0 ^ 1, s0 ^ 2)
        ideal = [sum((bit(f, z ^ s) ^ bit(g, z)) << z for z in range(8)) for s in shifts]
        for noise in ((0, 0, 0), (1, 2, 0), (8, 1, 4)):
            c = [v ^ e for v, e in zip(ideal, noise)]
            derivative = [[bit(c[i], x ^ s0) ^ bit(c[0], x ^ s0)
                           for x in range(8)] for i in (1, 2)]
            # Sum over individual anchors in the coset of each x. This is
            # equivalent to averaging over all independent pairs of anchors.
            bad = 0
            for x in range(8):
                for delta in range(4):
                    pred = bit(f, x ^ delta)
                    if delta & 1:
                        pred ^= derivative[0][x]
                    if delta & 2:
                        pred ^= derivative[1][x ^ (delta & 1)]
                    bad += (pred != bit(f, x))
            cost = 2 * noise[0].bit_count() + noise[1].bit_count() + noise[2].bit_count()
            assert bad <= 2 * cost  # bad/32 <= cost/16
            cases += 1
    print(f"XOR cancellation and integrated error: {cases} function, comparator and noise triples.")


def routing():
    # Uniform 2-bit seeds, partial overlap and unequal fibre multiplicities.
    queries = [[0, 0, 1, 1], [0, 1, 2, 3], [1, 1, 1, 1]]
    weights = [Counter(q) for q in queries]
    limits = {Fraction(0), Fraction(1)}
    for a in range(4):
        total = sum(w[a] for w in weights)
        limits.update(Fraction(sum(w[a] for w in weights[:i]), total) for i in (1, 2))
    limits = sorted(limits)
    cases = 0
    # Predictors are differences from truth. By XOR invariance we may set
    # the true table to zero while exhausting all simultaneous error masks.
    events = []
    for left, right in zip(limits, limits[1:]):
        u = (left + right) / 2
        for tape in range(4):
            order = []
            for a in range(4):
                w = [w[a] for w in weights]
                idx = next(i for i in range(3) if sum(w[:i+1]) > u * sum(w))
                fibre = [z for z in range(4) if queries[idx][z] == a]
                order.append((idx, fibre[tape % len(fibre)], sum(w)))
            events.append((order, (right - left) / 4))
    for masks in it.product(range(16), repeat=3):
        base = sum(x.bit_count() for x in masks)
        errors = [(sum(k * bit(masks[i], z) for i, z, k in order), prob)
                  for order, prob in events]
        assert sum(e * p for e, p in errors) == base
        assert min(e for e, _ in errors) <= base
        cases += 1
    print(f"Common-table routing: {cases} predictor triples, exact rational averaging.")


def spread():
    # All seed sets at width 3, including every ordering of the three
    # coordinates followed by one reversible shear or no shear.
    cases = 0
    for order in it.permutations(range(3)):
        for shear in (False, True):
            perm = [sum(bit(z, a) << j for j, a in enumerate(order)) for z in range(8)]
            if shear:
                perm = [y ^ ((y & 1) << 2) for y in perm]
            assert sorted(perm) == list(range(8))
            for failures in range(256):
                for ell in range(4):
                    seen = {perm[z] >> (3-ell) for z in range(8) if bit(failures, z)}
                    assert len(seen) <= failures.bit_count() <= len(seen) * (1 << (3-ell))
                    cases += 1
    print("Prefix spread:", cases, "failure sets, orderings and widths.")


def components():
    # All ordered triples of nonempty subsets of four addresses. For each
    # true table, count *only* the assignments on the reached addresses.
    cases = 0
    for vertices in it.product(range(1, 16), repeat=3):
        groups = []
        for v in vertices:
            merged = v
            for u in groups[:]:
                if u & v:
                    merged |= u
                    groups.remove(u)
            groups.append(merged)
        covered = vertices[0] | vertices[1] | vertices[2]
        for table in range(16):
            count = sum(all(((table ^ candidate) & v) in (0, v) for v in vertices)
                        for candidate in range(16) if not (candidate & ~covered))
            assert count == (1 << len(groups))
            cases += 1
    print("Exact shared anchors:", cases, "overlap patterns and truth tables.")


def clocks():
    for H in range(1, 19):
        assert sum((1 << k) * (1 + (1 << (H-k))) for k in range(H+1)) == (H+3)*(1 << H)-1
    print("Program allocation: exact count for 18 finite time budgets.")


def main():
    games()
    traces = examples()
    alignment()
    routing()
    spread()
    components()
    clocks()
    names = ["HC66.tex", "HC66.bib", "HC66.pdf", "check.py", "records.json", "ledger.csv",
             "missed_trigger.cnf", "missed_violation.cnf"]
    manifest = {"algorithm": "SHA-256",
                "records": [{"id": r["id"], "digest": digest(canonical(r))} for r in traces],
                "files": {p: digest((ROOT / p).read_bytes()) for p in names}}
    (ROOT / "manifest.json").write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    print("PASS. Finite checks only. Infinitely many satisfiable misses remain unproved.")


if __name__ == "__main__":
    main()
