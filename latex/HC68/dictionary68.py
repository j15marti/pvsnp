"""HC68 finite controls. Python 3.10+ with assertions. No external dependencies."""
from itertools import product, combinations
from random import Random
from math import comb

rng = Random(6801)


def apply_hash(rows, x):
    return sum(((r & x).bit_count() & 1) << i for i, r in enumerate(rows))


def matrix(n, k):
    return [rng.randrange(1 << n) for _ in range(k)]


def store_answers(n, pairs):
    stages = []
    entries = dict(pairs)
    while entries:
        w = (2 * len(entries) - 1).bit_length()
        for _ in range(200):
            rows = matrix(n, w)
            buckets = [[] for _ in range(1 << w)]
            for x in entries:
                buckets[apply_hash(rows, x)].append(x)
            isolated = {b[0] for b in buckets if len(b) == 1}
            if 2 * len(isolated) >= len(entries):
                break
        else:
            raise AssertionError("No adequate sample in the finite test.")
        stages.append((rows, [entries[b[0]] if len(b) == 1 else None for b in buckets]))
        for x in isolated:
            del entries[x]
    return stages


def read(stages, x):
    for rows, bits in stages:
        v = bits[apply_hash(rows, x)]
        if v is not None:
            return v
    return 0


def run_hashes():
    n = 4
    tested = 0
    for size in range(1, 9):
        for subset in combinations(range(1 << n), size):
            bits = {x: rng.getrandbits(1) for x in subset}
            stages = store_answers(n, bits)
            assert all(read(stages, x) == b for x, b in bits.items())
            assert sum(2 * len(t) for _, t in stages) < 16 * size
            tested += 1
    print("Exact dictionaries on all nonempty supports through size 8 in 4 bits:", tested)
    n, t, trials = 8, 9, 200
    h = (8*t - 1).bit_length()
    min_pass = 100
    for _ in range(trials):
        queries = [rng.sample(range(1 << n), t) for _ in range(100)]
        domain = sorted(set().union(*queries))
        errors = set(rng.sample(domain, rng.randrange(1, 41)))
        w = (2*len(errors) - 1).bit_length()
        for _ in range(200):
            matrices = [matrix(n, w) for _ in range(h)]
            arrays = [{apply_hash(mat, x) for x in errors} for mat in matrices]
            flips = {x for x in domain if all(apply_hash(mat, x) in a
                     for mat, a in zip(matrices, arrays))}
            assert errors <= flips
            hits = sum(not (set(q) & (flips - errors)) for q in queries)
            if 8 * hits >= 700:
                break
        else:
            raise AssertionError("No adequate repair in the finite test.")
        min_pass = min(min_pass, hits)
    print("Sparse repairs:", trials, "sampled domains, selected repairs passed at least",
          min_pass, "of 100 lists.")


def project():
    # Exhaust all conjunctions of at most three distinct nontautological
    # clauses on three variables, including the empty clause. Codes 1,2
    # denote required values 0,1; 0 denotes absence.
    n = 3
    clauses = list(product(range(3), repeat=n))
    tests = 0
    for d in (1, 2, 3):
        cap = sum(comb(d, j) for j in range(4))
        for count in range(4):
            for formula in combinations(clauses, count):
                def holds(lits, x):
                    return any(s == 1 + v for s, v in zip(lits, x))
                fresh = list(product(range(2), repeat=d))
                old = []
                for size in range(1, min(cap, count)+1):
                    for group in combinations(formula, size):
                        if not any(all(holds(c[:d], a) for c in group) for a in fresh):
                            old.append([c[d:] for c in group])
                for x in product(range(2), repeat=n-d):
                    result = all(any(holds(c, x) for c in group) for group in old)
                    truth = any(all(holds(c, a+x) for c in formula) for a in fresh)
                    assert result == truth
                    tests += 1
    print("Projection versus direct extension, assignment cases:", tests)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run_hashes()
    project()
    print("PASS. Finite controls only.")
