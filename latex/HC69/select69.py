"""Finite selector and quota controls. Run python3 select69.py with assertions.

A literal stores (A, C, D, key, negate). B is a shared table read at key.
The toy trial family is defined by distance to a fixed default table. The
example does not construct or certify a hierarchy interval.
"""
from itertools import product
from random import Random


def wrapper(a, b, c, d):
    return (a | b | c) & ((1 ^ b) | c | d)


def evaluate(lit, table):
    a, c, d, key, neg = lit
    return wrapper(a, table[key], c, d) ^ neg


def active(lit):
    a, c, d, _, _ = lit
    return not c and a != d


def true_support(clause, witness):
    """None means a constant true literal already satisfies the clause."""
    found = set()
    for lit in clause:
        if evaluate(lit, witness):
            if not active(lit):
                return None
            found.add(lit[3])
    return found


def verify_wrapper():
    for a, b, c, d in product((0, 1), repeat=4):
        out = wrapper(a, b, c, d)
        assert out == (c | (d if b else a))
        assert out ^ wrapper(a, 1 ^ b, c, d) == ((1 ^ c) & (a ^ d))
    # Every signed wrapper type can share either of two keys. Exhaust
    # triples, including repetitions, contradictory signs and constants.
    literals = list(product((0, 1), repeat=5))
    states = list(product((0, 1), repeat=2))
    count = 0
    for clause in product(literals, repeat=3):
        for witness in states:
            support = true_support(clause, witness)
            assert (support != set()) == any(evaluate(t, witness) for t in clause)
            if support != set():
                for reply in states:
                    if support is None or any(reply[i] == witness[i] for i in support):
                        assert any(evaluate(t, reply) for t in clause)
            count += 1
    print("Selector truth rows: 16. Signed triple and witness cases:", count)


def make_instance():
    # Ten positions on a cycle. Each edge contributes 52 clauses to both
    # endpoints. Each nontrivial position needs a hit in 104 disjoint sets.
    # An eleventh position passes for every trial table.
    n = 10
    seeds = [[] for _ in range(n)]
    witness = []
    for edge in range(n):
        for j in range(52):
            start = len(witness)
            for k in range(1 + (edge + j) % 3):
                witness.append((edge + j + k) & 1)
            for side in (0, 1):
                clause = []
                for key in range(start, len(witness)):
                    sign = (j + side + key) & 1
                    a = 1 ^ sign ^ witness[key]
                    clause.append((a, 0, 1 ^ a, key, sign))
                while len(clause) < 3:
                    clause.append((0, 1, 0, start, 1))  # constant false
                seeds[(edge + side) % n].append(tuple(clause))
    seeds.append([((0, 1, 0, 0, 0),) * 3])  # constant true
    for seed in seeds[:-1]:
        supports = [true_support(c, witness) for c in seed]
        assert all(supports)
        assert len(supports) == 104
        assert sum(map(len, supports)) == len(set.union(*supports))
    assert all(any(evaluate(t, witness) for t in c) for seed in seeds for c in seed)
    return seeds, witness


def quota(seeds, witness, q, order):
    rng = Random(order)
    n = len(seeds)
    counts, pinned, trace = [0]*n, set(), []
    # The family permits at most 3*q*n pinned replies plus four arbitrary
    # changes elsewhere relative to the complement of the witness. Every
    # nontrivial seed needs 104 changes, so every trial passes < n/5.
    assert 3*q*n + 4 < 104
    while True:
        trial = [bit ^ 1 for bit in witness]
        for key in pinned | set(rng.sample(range(len(witness)), 4)):
            trial[key] = witness[key]
        assert all(any(evaluate(t, trial) for t in clause) for clause in trace)
        failed = [[c for c in seed if not any(evaluate(t, trial) for t in c)]
                  for seed in seeds]
        assert 5 * sum(not bad for bad in failed) < n
        eligible = [i for i in range(n) if counts[i] < q and failed[i]]
        if not eligible:
            break
        i = rng.choice(eligible)
        c = rng.choice(failed[i])
        fresh = true_support(c, witness)
        assert fresh and len(fresh) <= 3 and not (pinned & fresh)
        assert all(trial[k] != witness[k] for k in fresh)
        pinned.update(fresh)
        trace.append(c)
        counts[i] += 1
        assert len(pinned) <= 3 * len(trace) <= 3*q*n
    assert 5 * sum(c < q for c in counts) < n
    assert counts == [q]*(n-1) + [0]
    return len(trace)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    verify_wrapper()
    seeds, witness = make_instance()
    rounds = sum(quota(seeds, witness, q, order)
                 for q in (1, 2, 3) for order in range(8))
    print("Quota checks: 24 runs, 11 positions, 10 saturated per run,",
          rounds, "verified failed clauses. Finite controls only.")
