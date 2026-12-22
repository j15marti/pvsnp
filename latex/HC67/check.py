"""Finite HC67 checks, Python 3.10+. Run python3 check.py beside both modules."""
import hashlib
import itertools as it
import json
from pathlib import Path

import dynamiccheck
import hashcheck

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Enable Python assertions.")


def models(n, h):
    return [x for x in range(1 << n) if all(
        any(bool(x & (1 << (abs(a) - 1))) == (a > 0) for a in row) for row in h)]


def restrict(h, i, b, rename=False):
    true = i if b else -i

    def encode(a):
        if not rename:
            return a
        return a - 1 if a > 0 else a + 1

    return tuple(tuple(encode(a) for a in row if a != -true) for row in h if true not in row)


def signed_clauses(n):
    for signs in it.product((-1, 0, 1), repeat=n):
        yield tuple(i * sign for i, sign in enumerate(signs, start=1) if sign)


def elimination(n, h):
    # Derive the preceding CNF by taking every pair of specialized clauses.
    count = 0
    while n:
        left, right = [restrict(h, n, b) for b in (0, 1)]
        previous = set()
        for a, b in it.product(left, right):
            merge = set(a).union(b)
            if not any(-x in merge for x in merge):
                previous.add(tuple(sorted(merge, key=abs)))
            count += 1
        projected = {x & ((1 << (n - 1)) - 1) for x in models(n, h)}
        assert set(models(n - 1, previous)) == projected
        h, n = tuple(previous), n - 1
    return count


def finite_formulas():
    # Each finite search tries the first k words. These are control algorithms,
    # not simulations of the universal portfolio on the asymptotic blocks.
    totals, pairs, clocks = 0, 0, []
    families = []
    for n in range(4):
        rows = list(signed_clauses(n))
        family = [h for d in range(4) for h in it.combinations(rows, d)]
        families.append(family)
        totals += len(family)
        for h in family:
            pairs += elimination(n, h)
    for k in range(1, 9):
        misses = edges = 0
        example = None
        for original_n, family in enumerate(families):
            for h in family:
                n = original_n
                sol = models(n, h)
                if any(x < k for x in sol) or not sol:
                    continue
                misses += 1
                found = False
                while n > 0:
                    for b in (0, 1):
                        child = restrict(h, 1, b, rename=True)
                        w = next((x for x in models(n-1, child) if x < k), None)
                        if w is not None:
                            lifted = 2*w+b
                            assert lifted in sol and min(sol) >= k
                            found = True
                            if example is None:
                                example = dict(variables=n, parent=h, child=child, pin=b,
                                               child_word=w, parent_word=lifted)
                            break
                    if found:
                        break
                    h = restrict(h, 1, sol[0] & 1, rename=True)
                    n -= 1
                    sol = models(n, h)
                    assert sol and min(sol) >= k
                assert found
                edges += 1
        assert misses == edges
        clocks.append(dict(k=k, misses=misses, example=example))
    assert all(x['misses'] > 0 for x in clocks[:-1]) and clocks[-1]['misses'] == 0
    print(f"SAT and reverse elimination: {totals} explicit CNFs, {pairs} pairs.")
    print("Small clocks 1..8, missed satisfiable parents:", [x["misses"] for x in clocks])
    return clocks


def games():
    # 0 is no violation, 1 a missed violation, 2 a found violation.
    totals = {"outer error": 0, "inner error": 0, "correct miss": 0}
    for entries in it.product(range(3), repeat=3):
        for local in (0, 1):
            survivors = [i for i, state in enumerate(entries) if state < 2]
            if local:
                survivors.append(3)
            for selected in [None] + survivors:
                later = selected is None or selected == 3 or entries[selected] == 1
                if not later and 0 in entries:
                    continue  # NO targets cannot have a violation-free proposal
                assert later
                sat = bool(survivors) if selected is None else selected == 3 or entries[selected] == 1
                assert sat == bool(survivors)
                if selected is not None:
                    assert sat and (selected == 3 or entries[selected] == 1)
                    totals["inner error"] += 1
                elif sat:
                    totals["outer error"] += 1
                else:
                    assert not local and all(state == 2 for state in entries)
                    totals["correct miss"] += 1
    assert min(totals.values()) > 0
    print("Three proposals and one local defect:", totals)
    return totals


def main():
    clocks = finite_formulas()
    outcomes = games()
    dynamiccheck.test_products()
    for width in (1, 2, 3):
        dynamiccheck.test_stream(width)
    hashcheck.main()
    records = dict(clocks=clocks, outcomes=outcomes)
    (ROOT / "records.json").write_text(json.dumps(records, indent=2, sort_keys=True)+"\n")
    files = ["HC67.tex", "HC67.bib", "HC67.pdf", "check.py", "dynamiccheck.py",
             "hashcheck.py", "ledger.csv", "records.json"]
    hashes = {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in files}
    (ROOT / "manifest.json").write_text(json.dumps(dict(algorithm="SHA-256", files=hashes),
                                                  indent=2, sort_keys=True)+"\n")
    print("PASS. Finite controls only. Unbounded progress is open.")


if __name__ == "__main__":
    main()
